"""Encode split members into 1080p proxy segments and publish them as release assets.

  python3 proxy.py MEMBERS_DIR WORK_DIR TAG [SEG_SECONDS] [MANIFEST_OUT]

Newest episode (highest EPn) first. Every finished segment is uploaded at once (gh release upload) so a timeout keeps progress.
Segments are cut at exact keyframes (force_key_frames), mp4 + faststart, CRF 26 veryfast, AAC 128k, max 1080p.
Asset names: sh-ep<N>-<NNN>.mp4 (N from the file name "EP<N>", else the member index).
"""
import json, os, re, subprocess, sys, time

SEG = 840  # 14 min < 15 min: Clipfabrik transcribes the whole segment (hotspot mode only starts above 15 min)


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def ep_num(m):
    x = re.search(r"EP\s*0*(\d+)", m["name"], re.I)
    return int(x.group(1)) if x else m["idx"]


def probe(path):
    r = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration,size",
            "-of", "json", path])
    d = json.loads(r.stdout)
    return {"w": d["streams"][0]["width"], "h": d["streams"][0]["height"], "dur": float(d["format"]["duration"]), "bytes": int(d["format"]["size"])}


def upload(tag, f):
    for i in range(4):
        r = sh(["gh", "release", "upload", tag, f, "--clobber"])
        if r.returncode == 0: return True
        print("upload retry", os.path.basename(f), r.stderr[-300:], flush=True); time.sleep(10 * (i + 1))
    return False


def encode(src, out_dir, ep, seg, tag, info):
    pat = os.path.join(out_dir, f"sh-ep{ep}-%03d.mp4")
    vf = "scale=-2:'min(1080,ih)'"
    cmd = ["ffmpeg", "-nostdin", "-y", "-hide_banner", "-loglevel", "error", "-stats", "-i", src, "-map", "0:v:0", "-map", "0:a:0?", "-vf", vf,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-pix_fmt", "yuv420p", "-g", "48",
           "-force_key_frames", f"expr:gte(t,n_forced*{seg})", "-c:a", "aac", "-b:a", "128k", "-ac", "2",
           "-f", "segment", "-segment_time", str(seg), "-reset_timestamps", "1", "-segment_format", "mp4",
           "-segment_format_options", "movflags=+faststart", pat]
    p = subprocess.Popen(cmd)
    done = []
    def flush(final):
        names = sorted(f for f in os.listdir(out_dir) if re.fullmatch(rf"sh-ep{ep}-\d{{3}}\.mp4", f))
        ready = names if final else names[:-1]  # the newest file is still being written
        for f in ready:
            if f in done: continue
            path = os.path.join(out_dir, f)
            if upload(tag, path):
                n = int(f[-7:-4]); done.append(f)
                info["segments"].append({"asset": f, "start": n * seg, "bytes": os.path.getsize(path),
                                         "url": f"https://github.com/{os.environ.get('GITHUB_REPOSITORY', 'pusnikg-media/pusnikg-media')}/releases/download/{tag}/{f}"})
                os.remove(path); print("uploaded", f, flush=True)
    while p.poll() is None:
        time.sleep(20); flush(False)
    if p.returncode: raise SystemExit(f"ffmpeg failed for EP{ep}")
    flush(True)


def main():
    mdir, work, tag = sys.argv[1:4]
    seg = int(sys.argv[4]) if len(sys.argv) > 4 else SEG
    mout = sys.argv[5] if len(sys.argv) > 5 else os.path.join(work, "streamhouse_proxys.json")
    members = [m for m in json.load(open(os.path.join(mdir, "members.json"))) if m.get("path")]
    members.sort(key=ep_num, reverse=True)
    os.makedirs(work, exist_ok=True)
    manifest = {"updated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "tag": tag, "seg_seconds": seg, "episodes": []}
    old = os.environ.get("PROXY_MANIFEST", "plan/streamhouse_proxys.json")  # keep episodes from earlier runs (new-episode runs only add)
    done = set()
    if os.path.exists(old):
        try: manifest["episodes"] = [e for e in json.load(open(old)).get("episodes", []) if e.get("segments")]
        except Exception: pass
    for m in members: done.add(ep_num(m))
    manifest["episodes"] = [e for e in manifest["episodes"] if e["ep"] not in done]
    for m in members:
        ep = ep_num(m); pr = probe(m["path"])
        info = {"ep": ep, "source_name": m["name"], "source": pr, "segments": []}
        manifest["episodes"].append(info)
        print(f"EP{ep}: {m['name']} {pr}", flush=True)
        encode(m["path"], work, ep, seg, tag, info)
        os.remove(m["path"])  # frees disk for the next one
        json.dump(manifest, open(mout, "w"), indent=1)
        upload(tag, mout)
    print("DONE", json.dumps({e["ep"]: len(e["segments"]) for e in manifest["episodes"]}))


if __name__ == "__main__":
    main()
