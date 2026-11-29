"""Clipfabrik: jedes Layout rendert 1080x1920 mit der richtigen Dauer und Ton (Risiko: stiller Fallback/Mass-Rerender)."""
import json, os, pytest
from conftest import ffprobe

WORDS = [{"w": "Hello", "s": 0.6, "e": 1.0}, {"w": "this", "s": 1.1, "e": 1.4}, {"w": "is", "s": 1.5, "e": 1.7}, {"w": "a", "s": 1.8, "e": 1.9},
         {"w": "test.", "s": 2.0, "e": 2.6}]
CAPTION = "Lacy couldn't believe Rug is too SCARED to drive his Rolls-Royce in the RAIN... 😭"


def render(cf, src, tmp, **clip):
    out = str(tmp / "out"); os.makedirs(out, exist_ok=True)
    job = {"name": "t", "min_len": 3, "clips": [dict({"id": "x", "a": 0.5, "b": 4.5, "title": "TEST TITLE"}, **clip)]}
    p = cf.probe(src)
    assert cf.check_clips(job, p["dur"]) == []
    r = cf.render_clip(job, job["clips"][0], src, p, WORDS, out, str(tmp))
    return r, os.path.join(out, r["file"])


@pytest.mark.parametrize("layout", ["native", "full", "framed"])
def test_layout_renders(cf, src_clip, tmp_path, layout):
    extra = {"caption": CAPTION} if layout == "native" else {}
    r, f = render(cf, src_clip, tmp_path, layout=layout, **extra)
    q = ffprobe(f)
    assert (q["w"], q["h"]) == (1080, 1920) and q["vcodec"] == "h264"
    assert abs(q["dur"] - 4.0) < 0.5, q                  # Dauer = b - a
    assert q["audio"], "Originalton fehlt"
    assert r["layout"] == layout and r["ok"] and os.path.exists(os.path.join(os.path.dirname(f), "qa", "t_x.jpg"))


def test_split_layout_with_explicit_facecam(cf, src_clip, tmp_path):
    """Mit festem facecam-Rechteck (kein OpenCV nötig). 'auto' fällt auf synthetischem Material still auf native zurück."""
    r, f = render(cf, src_clip, tmp_path, layout="split", facecam=[0.70, 0.05, 0.28, 0.28], caption=CAPTION)
    q = ffprobe(f)
    assert r["layout"] == "split", "split fiel still auf native zurück"
    assert (q["w"], q["h"]) == (1080, 1920) and abs(q["dur"] - 4.0) < 0.5 and q["audio"]


def test_hook_teaser_adds_duration(cf, src_clip, tmp_path):
    r, f = render(cf, src_clip, tmp_path, layout="native", caption=CAPTION, hook=[3.0, 4.0])
    assert abs(ffprobe(f)["dur"] - 5.0) < 0.6 and r["hook"] == [3.0, 4.0]   # Teaser (1 s) + Clip (4 s)


def test_layouts_differ_visually(cf, src_clip, tmp_path):
    """Schutz gegen 'alle Layouts sehen gleich aus': native und full müssen sich im Bild unterscheiden (Mittel- vs. Randpixel)."""
    import subprocess
    def px(f, x, y):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", "1", "-i", f, "-vf", f"crop=4:4:{x}:{y},format=gray", "-frames:v", "1", "-f", "rawvideo", "-"],
                           capture_output=True); return r.stdout[0]
    d1, d2 = tmp_path / "a", tmp_path / "b"; d1.mkdir(); d2.mkdir()
    _, fn = render(cf, src_clip, d1, layout="native", caption=CAPTION)
    _, ff = render(cf, src_clip, d2, layout="full")
    assert [px(fn, 540, 100), px(fn, 540, 960)] != [px(ff, 540, 100), px(ff, 540, 960)]


def test_check_clips_rejects_bad_jobs(cf):
    bad = {"min_len": 10, "clips": [{"id": "a", "a": 0, "b": 5, "title": "x"},          # zu kurz
                                    {"id": "a", "a": 0, "b": 20, "title": "x"},          # doppelte ID
                                    {"id": "b", "a": 50, "b": 70, "title": "x"},         # hinter dem Ende
                                    {"id": "c", "a": 0, "b": 20},                        # kein Titel/Caption
                                    {"id": "d", "a": 0, "b": 20, "title": "x", "hook": [1, 9]}]}  # Hook > 5 s
    errs = cf.check_clips(bad, 30)
    assert len(errs) == 5, errs


def test_job_sig_is_stable(cf):
    """Goldene Signatur: ändert sie sich, rendert die Clipfabrik ALLE Aufträge neu (Massen-Rerender, Laufzeit/Repo-Größe)."""
    job = json.load(open(os.path.join(os.path.dirname(__file__), "fixtures", "clipjob_golden.json")))
    assert cf.job_sig(job) == "dd0c61a82b21", "job_sig geändert -> alle clipjobs würden neu gerendert (gewollt? dann Golden-Wert anpassen)"


def test_pending_skips_done_and_gave_up(cf, tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("DRIVE_FOLDER", raising=False)
    root = tmp_path / "repo"; (root / "clipjobs").mkdir(parents=True)
    jobs = {n: {"name": n, "source": "https://example.com/" + n + ".mp4", "clips": []} for n in ("new", "done", "dead", "retry")}
    for n, j in jobs.items(): json.dump(j, open(root / "clipjobs" / f"{n}.json", "w"))
    for n, res in {"done": {"ok": True, "attempts": 1}, "dead": {"ok": False, "attempts": 3}, "retry": {"ok": False, "attempts": 2}}.items():
        os.makedirs(root / "clips" / n); json.dump(dict(res, sig=cf.job_sig(jobs[n])), open(root / "clips" / n / "result.json", "w"))
    cf.pending(str(root), str(tmp_path / "in"))
    got = sorted(os.path.basename(p)[:-5] for p in json.loads(capsys.readouterr().out.strip().splitlines()[-1]))
    assert got == ["new", "retry"]   # 'dead' (3 Fehlversuche) wird still übersprungen - der Wächter muss das melden


DRIVE_PAGE = ('<div class="flip-entry"><a href="https://drive.google.com/file/d/%s/view?usp=drive_web" target="_blank">'
              '<div class="flip-entry-info"><div class="flip-entry-title">%s</div></div></a></div>')


def test_drive_folder_parser_fixture(cf, tmp_path, monkeypatch, capsys):
    """Risiko 3: Drive-Ordner-Scrape per Regex. Mit gespeicherter Beispielseite: findet clipjob-*.json, ignoriert andere."""
    monkeypatch.setenv("DRIVE_FOLDER", "FOLDER")
    fid = "A" * 33
    page = (DRIVE_PAGE % (fid, "clipjob-drv1.json") + DRIVE_PAGE % ("B" * 33, "notes.txt")).encode()
    body = json.dumps({"name": "drv1", "source": "https://example.com/x.mp4"}).encode()

    class R:
        def __init__(s, b): s.b = b
        def read(s): return s.b
    def fake(req, timeout=0):
        u = req.full_url if hasattr(req, "full_url") else req
        return R(page if "embeddedfolderview" in u else body)
    import urllib.request; monkeypatch.setattr(urllib.request, "urlopen", fake)
    root = tmp_path / "repo"; (root / "clipjobs").mkdir(parents=True)
    cf.pending(str(root), str(tmp_path / "in"))
    out = capsys.readouterr().out.strip().splitlines()[-1]
    assert [os.path.basename(p) for p in json.loads(out)] == ["drv1.json"]


# --- Review 16.11.2026 (Fable-Nacht): Feinfehler an Wort-/Schnittgrenzen ------------------------------------------------------
def test_snap_to_words_never_cuts_inside_a_word(cf):
    W = [{"w": "car.", "s": 210.0, "e": 210.44}, {"w": "next", "s": 211.0, "e": 211.3}]
    a, b, tail = cf.snap_to_words(200.0, 210.40, 300.0, W)            # end lands inside "car." (0.04 s before its end)
    assert b == pytest.approx(210.56) and tail == pytest.approx(0.12)
    a, b, tail = cf.snap_to_words(210.1, 215.0, 300.0, W)             # start inside the first quarter of a word -> before the word
    assert a == pytest.approx(209.95)
    a, b, tail = cf.snap_to_words(210.3, 215.0, 300.0, W)             # start late in the word -> behind the word
    assert a == pytest.approx(210.47)
    assert cf.snap_to_words(0.0, 5.0, 300.0, [])[:2] == (0.0, 5.0)    # no words (silent source): untouched


def test_fix_word_handles_quotes_possessive_and_case(cf):
    fix = {"Lacey": "Lacy", "rugg": "Rug"}
    assert [cf.fix_word(w, fix) for w in ["Lacey", '"Lacey', "Lacey's", "lacey", "(Rugg)", "Rugg…", "Lacey.", "other"]] == \
        ["Lacy", '"Lacy', "Lacy's", "Lacy", "(Rug)", "Rug…", "Lacy.", "other"]


def test_livewatch_cut_refuses_a_recording_gap():
    from conftest import load
    lw = load("pipeline/clipfabrik/livewatch.py", "livewatch_gap")
    with pytest.raises(Exception, match="gap"):
        lw.cut({1: "/x/1.ts", 2: "/x/2.ts"}, 0.0, 50.0, 70.0, "/tmp/never.mp4")      # segment 0 missing


def test_opencv5_without_cascade_falls_back_instead_of_crashing(cf, src_clip, monkeypatch):
    """16.11.: opencv >= 5 hat kein CascadeClassifier -> facecam 'auto' = None (native) und face_track = None, kein Absturz."""
    import sys, types
    fake = types.ModuleType("cv2")                                     # ohne CascadeClassifier
    monkeypatch.setitem(sys.modules, "cv2", fake)
    p = cf.probe(src_clip)
    assert cf.facecam_rect(src_clip, 0.5, 3.0, p, "auto") is None
    assert cf.face_track(src_clip, 0.5, 3.0, p, 600) is None


# --- Session 2 (16.11. nachts): Review-Reste ---------------------------------------------------------------------------------

def _portrait_src(path):
    """720x1280 (Handy-Hochformat): blau, oben 10 % rot, unten 10 % grün - beide Streifen müssen im Clip sichtbar bleiben."""
    import subprocess
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "color=c=blue:s=720x1280:r=25:d=6",
                        "-f", "lavfi", "-i", "sine=frequency=440:duration=6",
                        "-vf", "drawbox=x=0:y=0:w=720:h=128:color=red:t=fill,drawbox=x=0:y=1152:w=720:h=128:color=lime:t=fill",
                        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", path],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


def _rgb(f, x, y):
    import subprocess
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", "1", "-i", f, "-vf", f"crop=2:2:{x}:{y},format=rgb24", "-frames:v", "1",
                        "-f", "rawvideo", "-"], capture_output=True)
    return tuple(r.stdout[:3])


@pytest.mark.parametrize("layout,fg_y", [("native", 360), ("framed", 400)])
def test_portrait_source_is_not_cropped(cf, tmp_path, layout, fg_y):
    """Hochformat-Quelle: früher wurde nur das Mittelband gezeigt (oben/unten weg). Jetzt ganzes Bild, schmal und mittig."""
    src = str(tmp_path / "p.mp4"); _portrait_src(src)
    r, f = render(cf, src, tmp_path, layout=layout)
    assert r["ok"] and (ffprobe(f)["w"], ffprobe(f)["h"]) == (1080, 1920)
    top, bot = _rgb(f, 540, fg_y + 30), _rgb(f, 540, fg_y + 1200 - 30)
    assert top[0] > 180 and top[2] < 90, f"roter Streifen oben fehlt: {top}"
    assert bot[1] > 180 and bot[2] < 90, f"grüner Streifen unten fehlt: {bot}"


def test_frame_rate_survives_0_over_0(cf):
    """ffprobe meldet bei manchen Streams r_frame_rate '0/0' -> früher ZeroDivisionError statt eines Werts."""
    assert cf.frame_rate({"r_frame_rate": "0/0", "avg_frame_rate": "30000/1001"}) == pytest.approx(29.97, abs=0.01)
    assert cf.frame_rate({"r_frame_rate": "0/0", "avg_frame_rate": "0/0"}) == 30.0
    assert cf.frame_rate({"r_frame_rate": "25/1"}) == 25.0
    assert cf.frame_rate({}) == 30.0


def test_emoji_sequences_are_one_token(cf):
    t = cf.tokens("a 👍🏽 🇩🇪 👨‍👩‍👧 😭‍")
    assert t == ["a", " ", "👍🏽", " ", "🇩🇪", " ", "👨‍👩‍👧", " ", "😭"]
    assert cf.caption_hints("Kai Cenat vs the worker 👍🏽 🇺🇸") == []


def test_caption_box_draws_skin_tone_and_flag_as_one_emoji(cf):
    """Strukturell (schriftunabhängig): Hautton-/Flaggen-/Familien-Emoji braucht im Kasten genau so viel Platz wie ein einfaches."""
    from PIL import Image
    def width(text):
        img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); cf.caption_box(img, text, 600)
        bb = img.getbbox(); return bb[2] - bb[0]
    base = width("Rug is SCARED... 😭 😭 😭")
    assert width("Rug is SCARED... 👍🏽 🇩🇪 👨‍👩‍👧") == base


def test_probe_with_0_over_0_uses_avg_frame_rate(cf, monkeypatch):
    """probe() selbst: '0/0' -> zweite Abfrage avg_frame_rate statt Absturz mit falscher Meldung."""
    import types
    calls = []
    def fake_run(args, **k):
        calls.append(args)
        if "v:0" in args and "json" in args:
            out = '{"streams":[{"width":1280,"height":720,"r_frame_rate":"0/0"}],"format":{"duration":"6.0"}}'
        elif "stream=avg_frame_rate" in args: out = "25/1\n"
        else: out = "aac\n"
        return types.SimpleNamespace(stdout=out, returncode=0)
    monkeypatch.setattr(cf, "run", fake_run)
    p = cf.probe("x.mp4")
    assert p["fps"] == 25.0 and p["w"] == 1280 and p["audio"] and len(calls) == 3


@pytest.mark.parametrize("layout", ["native", "framed"])
@pytest.mark.parametrize("size", ["1280x720", "720x1280", "1080x1350", "1000x1010"])
def test_crop_and_scale_keep_the_aspect_ratio(cf, tmp_path, monkeypatch, layout, size):
    """Kein Verzerren: Seitenverhältnis von crop (Quelle) und scale (Ziel) im Vordergrund gleich (±1 %), für Quer-, Hoch-, 4:5- und fast quadratische Quellen."""
    import re, subprocess
    src = str(tmp_path / "s.mp4")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"testsrc2=size={size}:rate=25:duration=6", "-f", "lavfi", "-i",
                        "sine=frequency=440:duration=6", "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", src],
                       capture_output=True, text=True); assert r.returncode == 0, r.stderr
    calls = []; orig = cf.run
    monkeypatch.setattr(cf, "run", lambda cmd, *a, **k: (calls.append(" ".join(map(str, cmd))), orig(cmd, *a, **k))[1])
    render(cf, src, tmp_path, layout=layout, **({"caption": CAPTION} if layout == "native" else {}))
    fc = next(c for c in calls if "[f0]crop=" in c)
    cw, ch, sw, sh = map(int, re.search(r"\[f0\]crop=(\d+):(\d+)[^,]*,scale=(\d+):(\d+)", fc).groups())
    assert abs((cw / ch) / (sw / sh) - 1) < 0.01, (size, layout, cw, ch, sw, sh)


def test_mini_style_black_background_and_plain_label(cf, src_clip, tmp_path):
    """v7 (19.11.): style mini = Mini-Text ohne Kasten, Hintergrund schwarz statt Unschärfe (virale GTA-6-Reels)."""
    import subprocess
    def gray(f, x, y):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", "1", "-i", f, "-vf", f"crop=8:8:{x}:{y},format=gray", "-frames:v", "1", "-f", "rawvideo", "-"],
                           capture_output=True); return max(r.stdout)
    d1, d2 = tmp_path / "a", tmp_path / "b"; d1.mkdir(); d2.mkdir()
    r, fm = render(cf, src_clip, d1, layout="native", style="mini", caption="Realistic game 🥀")
    _, fb = render(cf, src_clip, d2, layout="native", caption=CAPTION)
    assert r["layout"] == "native" and r["style"] == "mini" and r.get("hints") is None, r
    assert gray(fm, 40, 1800) <= 24, "Hintergrund unten ist nicht schwarz"
    assert gray(fb, 40, 1800) > gray(fm, 40, 1800), "box-Stil hat weiter den unscharfen Hintergrund"


def test_mini_caption_hints(cf):
    assert cf.caption_hints("Realistic game 🥀", 20, "mini") == []
    assert cf.caption_hints("Rockstar cooked 💀", 30, "mini") == []
    assert any("höchstens 5" in h for h in cf.caption_hints("Kai Cenat crashes a plane into the swamp today 😭", 20, "mini"))
    assert any("Emoji" in h for h in cf.caption_hints("Realistic game", 20, "mini"))
    assert cf.caption_hints("Realistic game 🥀") != []   # box-Stil prüft weiter auf ganzen Satz


def test_short_caption_rule_24_11(cf):
    """Seit 24.11.2026: Kontextsatz 3-8 Wörter (Name, Pointe, Emoji), kein „...“ nötig."""
    assert cf.caption_hints("Lacy is SCARED of rain 😭", 20) == []
    assert cf.caption_hints("Kai vs the McDonald's worker 👀", 20) == []
    long = "Lacy couldn't believe Rug is too SCARED to drive his $850,000 Rolls-Royce in the RAIN... 😭💰"
    assert any("höchstens 8" in h for h in cf.caption_hints(long, 20))
    assert any("nur 2" in h for h in cf.caption_hints("Kai screams 😭", 20))
    assert any("2 Emojis" in h for h in cf.caption_hints("Kai vs the worker 😭😭😭", 20))


def test_cta_line_drawn_and_optional(cf, tmp_path):
    """v8 (29.11.): cta = kleine Zeile unter dem Bild; ohne cta bleibt das Overlay unveraendert; zu lang -> Fehler."""
    from PIL import Image
    a, b = str(tmp_path / "a.png"), str(tmp_path / "b.png")
    cf.overlay("TEST TITLE", "", a, fg=(400, 1200)); cf.overlay("TEST TITLE", "", b, fg=(400, 1200), cta="Watch Streamhouse LA on CWETV")
    ia, ib = Image.open(a), Image.open(b)
    band = (0, 1620, 1080, 1760)
    assert ia.crop(band).getbbox() is None, "ohne cta darf unter dem Bild nichts stehen"
    assert ib.crop(band).getbbox() is not None, "cta fehlt unter dem Bild"
    assert ia.crop((0, 0, 1080, 1620)).tobytes() == ib.crop((0, 0, 1080, 1620)).tobytes()
    cf.overlay("", "", str(tmp_path / "c.png"), fg=(656, 608), caption="POV: you ate the last wing", cta="Download CWETV to watch the full episode")
    with pytest.raises(cf.Fail):
        cf.overlay("TEST", "", a, cta="x" * 120)
