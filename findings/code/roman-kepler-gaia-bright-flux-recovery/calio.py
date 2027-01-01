"""Copied read-only from code/muse_gaiadr4brightflux/calio.py (deep-field brightflux sibling, 2026-12-13); unmodified logic.
Read selected arrays of a Roman L2 *_cal.asdf straight from the public bucket with HTTP range requests.
A cal file is ~215 MB, of which 'data' (float32), 'dq' (uint32) and 'err' (float16) are ~60-80 MB once lz4-compressed;
only the YAML header, the block index at the end of the file and the wanted binary blocks are transferred. Nothing touches disk.
    arr, meta = read_cal(key, names=("data", "dq", "err"))
meta carries the photometric scale: arr["data"] * meta["njy_per_pix"] = nJy per pixel.
Checked against a full asdf.open() read in the module self-test (python calio.py <key>)."""
import io, re, struct, numpy as np, requests, yaml
B = "https://stpubdata.s3.amazonaws.com/"; UA = {"User-Agent": "python-requests"}
_s = None
def _sess():
    global _s
    if _s is None: _s = requests.Session(); _s.headers.update(UA)
    return _s
def _rng(key, a, b, tries=5):
    for k in range(tries):
        try:
            r = _sess().get(B + key, headers={"Range": "bytes=%d-%d" % (a, b)}, timeout=300); r.raise_for_status(); return r.content
        except Exception as e:
            err = e
    raise err
def _rng_par(key, a, b, nchunk=6):
    """one byte range fetched as nchunk parallel sub-ranges (a single connection to the bucket is limited to a few MB/s)"""
    n = b - a + 1
    if n < 4_000_000 or nchunk <= 1: return _rng(key, a, b)
    from concurrent.futures import ThreadPoolExecutor
    edges = [a + (n * i) // nchunk for i in range(nchunk + 1)]
    def one(i):
        r = requests.get(B + key, headers=dict(UA, Range="bytes=%d-%d" % (edges[i], edges[i + 1] - 1)), timeout=300); r.raise_for_status(); return r.content
    def safe(i):
        for k in range(5):
            try: return one(i)
            except Exception as e: err = e
        raise err
    with ThreadPoolExecutor(nchunk) as pool: parts = list(pool.map(safe, range(nchunk)))
    return b"".join(parts)
def _lz4_asdf(buf, usize):
    """asdf's lz4 block format: repeated [4-byte big-endian compressed length][lz4 block with its own 4-byte LE size prefix]"""
    import lz4.block
    out = bytearray(); i = 0
    while i < len(buf):
        n = struct.unpack(">I", buf[i:i + 4])[0]; i += 4
        out += lz4.block.decompress(buf[i:i + n]); i += n
    return bytes(out[:usize])
def read_cal(key, names=("data", "dq", "err"), head_bytes=300000, nchunk=6):
    head = _rng(key, 0, head_bytes - 1)
    i = head.find(b"\n...\n")
    if i < 0: head = _rng(key, 0, 4 * head_bytes - 1); i = head.find(b"\n...\n")
    y = head[:i].decode("latin1")
    src = {}; dt = {}; shp = {}
    for nm in names:
        m = re.search(r"\n  %s: !core/ndarray-1\.\d\.\d\n((?:    .*\n)+)" % nm, y)
        g = m.group(1); src[nm] = int(re.search(r"source: (\d+)", g).group(1)); dt[nm] = re.search(r"datatype: (\w+)", g).group(1)
        shp[nm] = [int(v) for v in re.search(r"shape: \[([\d, ]+)\]", g).group(1).split(",")]
    g = lambda pat: re.search(pat, y)
    meta = dict(conversion_megajanskys=float(g(r"conversion_megajanskys: ([-\d.eE+]+)").group(1)), pixel_area=float(g(r"pixel_area: ([-\d.eE+]+)").group(1)))
    meta["njy_per_pix"] = meta["conversion_megajanskys"] * meta["pixel_area"] * 1e15
    for k_, pat in (("start", r"start_time: !time/time-1\.\d\.\d (\S+)"), ("end", r"end_time: !time/time-1\.\d\.\d (\S+)"), ("exptime", r"effective_exposure_time: ([-\d.eE+]+)"),
                    ("detector", r"detector: (WFI\d\d)"), ("element", r"optical_element: (\w+)")):
        m = g(pat); meta[k_] = m.group(1) if m else None
    # block index (YAML list of offsets) sits at the very end of the file
    size = int(_sess().head(B + key, timeout=60).headers["Content-Length"])
    tail = _rng(key, size - 4096, size - 1); j = tail.rfind(b"#ASDF BLOCK INDEX")
    offs = yaml.safe_load(tail[j:].decode().split("\n", 2)[2]) if j >= 0 else None
    if offs is None: raise RuntimeError("no block index in " + key)
    out = {}
    for nm in names:
        o = offs[src[nm]]; h = _rng(key, o, o + 53)
        assert h[:4] == b"\xd3BLK", "bad block magic"
        hs = struct.unpack(">H", h[4:6])[0]; flags, comp, alloc, used, dsize = struct.unpack(">I4sQQQ", h[6:38])
        raw = _rng_par(key, o + 6 + hs, o + 6 + hs + used - 1, nchunk)
        comp = comp.rstrip(b"\x00")
        if comp == b"lz4": raw = _lz4_asdf(raw, dsize)
        elif comp == b"": pass
        elif comp == b"zlib":
            import zlib; raw = zlib.decompress(raw)
        else: raise RuntimeError("compression %r not handled" % comp)
        out[nm] = np.frombuffer(raw, dtype=np.dtype(dt[nm]).newbyteorder("<")).reshape(shp[nm])
    return out, meta

if __name__ == "__main__":
    import sys, time, asdf
    key = sys.argv[1] if len(sys.argv) > 1 else "roman/public/1062/L2/r0106201001001005001_0001_wfi01_f158_cal.asdf"
    t = time.time(); a, m = read_cal(key); t1 = time.time() - t
    print("partial read %.1f s" % t1, {k: (v.shape, v.dtype) for k, v in a.items()}, m)
    t = time.time(); full = requests.get(B + key, headers=UA, timeout=600).content; t2 = time.time() - t
    with asdf.open(io.BytesIO(full)) as af:
        R = af["roman"]
        for k in a: print(k, "identical to full read:", bool(np.array_equal(np.asarray(R[k]), a[k], equal_nan=True)))
        print("scale check", float(R["meta"]["photometry"]["conversion_megajanskys"]) * float(R["meta"]["photometry"]["pixel_area"]) * 1e15, m["njy_per_pix"])
    print("full download %.1f s for %.0f MB" % (t2, len(full) / 1e6))
