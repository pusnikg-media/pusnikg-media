"""Dropbox-style ZIP (stored + data descriptor + zip64, written to a non-seekable stream) is split correctly."""
import hashlib, io, os, random, sys, zipfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline", "streamhouse"))
import zipsplit


class Pipe(io.RawIOBase):
    """Write-only, not seekable -> zipfile must use data descriptors like Dropbox does."""
    def __init__(self): self.b = bytearray()
    def writable(self): return True
    def seekable(self): return False
    def write(self, d): self.b += d; return len(d)


def build(members):
    p = Pipe()
    with zipfile.ZipFile(p, "w", zipfile.ZIP_STORED) as z:
        z.writestr(zipfile.ZipInfo("/"), b"")  # Dropbox starts with a "/" directory entry
        for name, data in members:
            with z.open(zipfile.ZipInfo(name), "w", force_zip64=True) as f:
                f.write(data)
    return bytes(p.b)


def test_split(tmp_path):
    rnd = random.Random(7)
    trap = b"PK\x07\x08" + b"\x00" * 20  # looks like a descriptor but its sizes are wrong
    a = rnd.randbytes(3_000_000) + trap + rnd.randbytes(5000) + trap
    b = rnd.randbytes(20_000_000)  # larger than one chunk
    c = b""  # empty member
    z = build([("STREAM HOUSE LA EP1.mp4", a), ("STREAM HOUSE LA EP2.mp4", b), ("EP3 empty.mp4", c)])
    assert zipfile.ZipFile(io.BytesIO(z)).namelist()  # sanity: it is a valid zip
    # feed in awkward 1 MB-ish reads so descriptors straddle chunk edges
    class Slow(io.RawIOBase):
        def __init__(s): s.f = io.BytesIO(z)
        def readable(s): return True
        def read(s, n=-1): return s.f.read(min(n, 777_777))
    res = zipsplit.read_zip(Slow(), str(tmp_path), None, log=lambda s: None)
    assert [m["size"] for m in res] == [len(a), len(b), 0]
    for m, data in zip(res, (a, b, c)):
        assert hashlib.md5(open(m["path"], "rb").read()).hexdigest() == hashlib.md5(data).hexdigest()


def test_only(tmp_path):
    z = build([("a.mp4", b"x" * 1000), ("b.mp4", b"y" * 2000)])
    res = zipsplit.read_zip(io.BytesIO(z), str(tmp_path), {2}, log=lambda s: None)
    assert res[0]["path"] is None and open(res[1]["path"], "rb").read() == b"y" * 2000


def test_skip_names(tmp_path):
    z = build([("EP1.mp4", b"x" * 1000), ("EP2.mp4", b"y" * 2000)])
    res = zipsplit.read_zip(io.BytesIO(z), str(tmp_path), None, log=lambda s: None, skip_names={"EP1.mp4"})
    assert [m["path"] is None for m in res] == [True, False]
