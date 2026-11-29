"""Streaming ZIP splitter for Dropbox folder downloads (stored members + data descriptors, zip64, NO range requests).

  curl -L <dropbox ...dl=1> | python3 zipsplit.py OUTDIR [--only 1,3] [--skip-file names.txt]

Dropbox streams "STREAM HOUSE LA EP1.mp4" as stored (method 0) with flag 8 and zero sizes in the local header,
so the end of a member is only known from the data descriptor that follows it.  A descriptor candidate (PK\\x07\\x08)
is accepted ONLY if its 64-bit (or 32-bit) sizes equal the bytes read so far - random video bytes cannot fake that.
Members are written to OUTDIR/<nn>_<safe name>; members not in --only are read and discarded.  Stdlib only.
"""
import os, re, struct, sys, zlib

SIG_LOCAL, SIG_DD, SIG_CD, SIG_EOCD = b"PK\x03\x04", b"PK\x07\x08", b"PK\x01\x02", b"PK\x05\x06"
CHUNK = 8 << 20


class Reader:
    def __init__(self, f):
        self.f, self.buf, self.eof = f, bytearray(), False

    def fill(self, n):
        while len(self.buf) < n and not self.eof:
            c = self.f.read(CHUNK)
            if not c: self.eof = True
            else: self.buf += c
        return len(self.buf) >= n

    def take(self, n):
        if not self.fill(n): raise EOFError("stream ended early")
        out = bytes(self.buf[:n]); del self.buf[:n]; return out


def safe(name):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", os.path.basename(name)).strip("_") or "member"


def find_end(b, n, eof):
    """Data descriptor search in buffer b (n bytes of this member were already flushed before b).
    -> ("end", p, descriptor_len, crc) | ("wait", p) candidate needs more bytes | ("none", None)"""
    s = 0
    while True:
        p = b.find(SIG_DD, s)
        if p < 0: return ("none", None)
        if len(b) < p + 24 and not eof: return ("wait", p)
        crc = struct.unpack("<I", b[p + 4:p + 8])[0]
        if len(b) >= p + 24:
            a, c = struct.unpack("<QQ", b[p + 8:p + 24])
            if a == c == n + p: return ("end", p, 24, crc)
        if len(b) >= p + 16:
            a, c = struct.unpack("<II", b[p + 8:p + 16])
            if a == c == n + p: return ("end", p, 16, crc)
        s = p + 1


def read_zip(f, outdir, only=None, log=print, skip_names=()):
    """Split the stream. Returns [{"idx", "name", "size", "path"|None}] (idx counts files, not directories)."""
    r, members, idx = Reader(f), [], 0
    while True:
        if not r.fill(4) or bytes(r.buf[:4]) != SIG_LOCAL: break  # central directory / end
        h = r.take(30)
        flag, comp = struct.unpack("<HH", h[6:10])
        crc_h, cs, us, nl, el = struct.unpack("<IIIHH", h[14:30])
        name = r.take(nl).decode("utf-8", "replace"); r.take(el)
        isdir = name.endswith("/")
        if not isdir: idx += 1
        want = not isdir and (only is None or idx in only) and name not in skip_names  # skip_names: episodes that already have proxys
        path = os.path.join(outdir, f"{idx:02d}_{safe(name)}") if want else None
        out = open(path, "wb") if want else None
        n, c = 0, 0
        if not (flag & 8):  # sizes known in the header: copy exactly
            left = cs
            while left:
                r.fill(min(left, CHUNK)); b = r.take(min(left, CHUNK, len(r.buf)))
                n += len(b); left -= len(b); c = zlib.crc32(b, c)
                if out: out.write(b)
        else:
            if comp != 0: raise SystemExit(f"{name}: method {comp} + data descriptor cannot be split (stored members only)")
            while True:
                r.fill(CHUNK)
                b = r.buf
                res = find_end(b, n, r.eof)
                if res[0] == "end":
                    _, p, dl, crc_d = res
                    c = zlib.crc32(bytes(b[:p]), c)
                    if out: out.write(b[:p])
                    n += p; del b[:p + dl]
                    if crc_d != c: log(f"WARN {name}: crc mismatch")
                    break
                limit = res[1] if res[0] == "wait" else len(b) - 24  # keep a tail: a descriptor may straddle the edge
                if res[0] == "wait" and limit == 0 and not r.eof:
                    r.fill(len(b) + CHUNK); continue
                if limit <= 0:
                    if r.eof: raise EOFError(f"{name}: no data descriptor before end of stream")
                    r.fill(len(b) + CHUNK); continue
                c = zlib.crc32(bytes(b[:limit]), c)
                if out: out.write(b[:limit])
                n += limit; del b[:limit]
        if out: out.close()
        if isdir:
            log(f"dir {name!r}"); continue
        log(f"member {idx}: {name!r} {n} bytes {'-> ' + path if path else '(skipped)'}")
        members.append({"idx": idx, "name": name, "size": n, "path": path})
    return members


if __name__ == "__main__":
    a = sys.argv[1:]
    only = None
    if "--only" in a:
        only = {int(x) for x in a[a.index("--only") + 1].split(",")}
    outdir = a[0]
    os.makedirs(outdir, exist_ok=True)
    import json
    skip = set()
    if "--skip-file" in a:  # one member name per line (already encoded episodes)
        skip = {l.strip() for l in open(a[a.index("--skip-file") + 1], encoding="utf-8") if l.strip()}
    res = read_zip(sys.stdin.buffer, outdir, only, log=lambda s: print(s, flush=True), skip_names=skip)
    json.dump(res, open(os.path.join(outdir, "members.json"), "w"), indent=1)
