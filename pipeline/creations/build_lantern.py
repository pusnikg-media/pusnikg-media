#!/usr/bin/env python3
"""Schnitt für PusnikCreations-Kurzvideos (erstes Stück: "Lantern Courier").

Wiederverwendbar: SPEC unten anpassen (oder --spec datei.json) – Clips, Texte, Blitz-Übergang.
(Vorlage pipeline/kip/build_ep4.py existiert im Repo nicht; Skript von Grund auf geschrieben.)

Aufruf:
  python3 pipeline/creations/build_lantern.py --clips DIR --music music.mp3 \
      --font Montserrat-Bold.ttf --out lantern_courier.mp4 [--spec spec.json]

Ausgabe: 1080x1920, 25 fps, x264 crf 20 preset veryfast, AAC 192k, loudnorm I=-14.
Originalton der Clips bleibt, Musik wird per sidechaincompress geduckt,
dazu ein leises Regen/Wind-Bett (anoisesrc). Stimme wird nie beschleunigt.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

W, H, FPS = 1080, 1920, 25

SPEC = {
    # Reihenfolge = Filmreihenfolge. flash_after: 3-Frame-Weißblende NACH diesem Clip.
    "clips": [
        {"file": "s1.mp4"},
        {"file": "s2.mp4"},
        {"file": "s3.mp4", "flash_after": True},
        {"file": "s4.mp4", "hold_end": 2.0},  # letztes Frame halten (Platz für Schlusstext)
    ],
    # Texte: start/end in Sekunden der Gesamtlänge; "clip"+"clip_start"/"clip_end" = relativ zu einem Clip.
    "texts": [
        {"text": "If this light dies,\nthe whole town goes dark.", "start": 0.0, "end": 1.5,
         "y": 250, "size": 58},
        {"text": "Not yet... not tonight.", "clip": 2, "clip_start": 1.9, "clip_end": 3.9,
         "y": 1480, "size": 64},
        {"text": "Every storm\nneeds a courier.", "from_end": 2.0, "y": 860, "size": 74},
    ],
    "music_volume": 0.75,
    "bed_volume": 0.05,
    "duck": {"threshold": 0.03, "ratio": 8, "attack": 20, "release": 400},
}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("FEHLER: " + " ".join(cmd[:6]) + "\n" + r.stderr[-2000:])
    return r


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(r.stdout.strip())


def has_audio(path):
    r = run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
             "-of", "csv=p=0", path])
    return bool(r.stdout.strip())


def norm_clip(src, dst, hold_end=0.0, flash_in=False, flash_out=False):
    """Clip auf 1080x1920/25fps, Audio 48k stereo; optional Standbild am Ende und Blitz-Fades."""
    d = duration(src)
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}")
    if hold_end:
        vf += f",tpad=stop_mode=clone:stop_duration={hold_end}"
    total = d + hold_end
    if flash_in:
        vf += ",fade=t=in:st=0:d=0.04:color=white"
    if flash_out:
        vf += f",fade=t=out:st={total - 0.04:.3f}:d=0.04:color=white"
    af = "aresample=48000,aformat=channel_layouts=stereo"
    if hold_end:
        af += f",apad=pad_dur={hold_end}"
    if has_audio(src):
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", vf, "-af", af,
               "-t", f"{total:.3f}"]
    else:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", src,
               "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-vf", vf,
               "-map", "0:v", "-map", "1:a", "-t", f"{total:.3f}"]
    cmd += ["-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p",
            "-c:a", "pcm_s16le", dst]
    run(cmd)
    return total


def white_clip(dst, frames=1):
    run(["ffmpeg", "-y", "-loglevel", "error",
         "-f", "lavfi", "-i", f"color=c=white:s={W}x{H}:r={FPS}",
         "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-frames:v", str(frames), "-t", f"{frames / FPS:.3f}",
         "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p",
         "-c:a", "pcm_s16le", dst])


def esc(p):
    return p.replace("\\", "/").replace(":", "\\:").replace("'", "\\'")


def drawtext_chain(texts, offsets, total, font, tmp):
    parts = []
    for i, t in enumerate(texts):
        if "from_end" in t:
            s, e = total - t["from_end"], total
        elif "clip" in t:
            base = offsets[t["clip"]]
            s, e = base + t["clip_start"], base + t["clip_end"]
        else:
            s, e = t["start"], t["end"]
        tf = os.path.join(tmp, f"t{i}.txt")
        with open(tf, "w", encoding="utf-8") as f:
            f.write(t["text"])
        parts.append(
            f"drawtext=fontfile='{esc(font)}':textfile='{esc(tf)}':fontcolor=white:"
            f"fontsize={t.get('size', 64)}:line_spacing=12:text_align=center:x=(w-text_w)/2:y={t['y']}:"
            f"shadowcolor=black@0.85:shadowx=4:shadowy=4:borderw=0:"
            f"enable='between(t,{s:.2f},{e:.2f})'")
    return ",".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", required=True)
    ap.add_argument("--music", required=True)
    ap.add_argument("--font", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--spec")
    a = ap.parse_args()
    spec = dict(SPEC)
    if a.spec:
        spec.update(json.load(open(a.spec)))

    with tempfile.TemporaryDirectory() as tmp:
        segs, offsets, t = [], [], 0.0
        clips = spec["clips"]
        for i, c in enumerate(clips):
            dst = os.path.join(tmp, f"n{i}.mkv")
            flash_in = i > 0 and clips[i - 1].get("flash_after", False)
            d = norm_clip(os.path.join(a.clips, c["file"]), dst, c.get("hold_end", 0.0),
                          flash_in=flash_in, flash_out=c.get("flash_after", False))
            offsets.append(t)
            segs.append(dst)
            t += d
            if c.get("flash_after"):
                w = os.path.join(tmp, f"w{i}.mkv")
                white_clip(w, 1)
                segs.append(w)
                t += 1 / FPS
        lst = os.path.join(tmp, "list.txt")
        with open(lst, "w") as f:
            for s in segs:
                f.write(f"file '{s}'\n")
        cat = os.path.join(tmp, "cat.mkv")
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
             "-c", "copy", cat])
        total = duration(cat)

        dt = drawtext_chain(spec["texts"], offsets, total, a.font, tmp)
        dk = spec["duck"]
        fc = (
            f"[0:v]{dt}[v];"
            f"[0:a]asplit=2[orig][key];"
            f"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume={spec['music_volume']},"
            f"afade=t=out:st={total - 1.5:.2f}:d=1.5[mus];"
            f"[mus][key]sidechaincompress=threshold={dk['threshold']}:ratio={dk['ratio']}:"
            f"attack={dk['attack']}:release={dk['release']}[ducked];"
            f"[2:a]lowpass=f=1800,highpass=f=120,volume={spec['bed_volume']},"
            f"aformat=channel_layouts=stereo[bed];"
            f"[orig][ducked][bed]amix=inputs=3:duration=first:normalize=0,"
            f"loudnorm=I=-14:TP=-1.5:LRA=11,atrim=0:{total:.3f}[a]"
        )
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", cat, "-i", a.music,
             "-f", "lavfi", "-i", f"anoisesrc=c=pink:r=48000:a=0.5:d={total:.2f}",
             "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
             "-r", str(FPS), "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
             "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
             a.out])
    print(f"OK {a.out} ({total:.1f}s)")


if __name__ == "__main__":
    main()
