"""Read single arrays out of Roman L3 sky-cell coadd ASDF files on the public bucket with HTTP range requests
(header + one binary block), without downloading the whole file.
Generic client name; anonymous; read-only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import re, struct, io, time
import numpy as np, requests, yaml

B = "https://stpubdata.s3.amazonaws.com/"
_s = requests.Session()
_s.headers["User-Agent"] = "python-requests"


def _rng(key, a, b, tries=6):
    for t in range(tries):
        try:
            r = _s.get(B + key, headers={"Range": "bytes=%d-%d" % (a, b)}, timeout=180)
            if r.status_code in (200, 206):
                return r.content
            if r.status_code == 404:
                raise FileNotFoundError(key)
        except FileNotFoundError:
            raise
        except Exception as e:
            if t == tries - 1:
                raise
        time.sleep(1 + 2 * t)
    raise IOError("range failed %s" % key)


def _par(key, a, b, chunk=6 << 20, nthr=10):
    """parallel ranged download (network threads only; no CPU work in the threads)."""
    if b - a + 1 <= chunk:
        return _rng(key, a, b)
    from concurrent.futures import ThreadPoolExecutor
    parts = [(s, min(s + chunk - 1, b)) for s in range(a, b + 1, chunk)]
    def one(p):
        for t in range(6):
            try:
                r = requests.get(B + key, headers={"Range": "bytes=%d-%d" % p, "User-Agent": "python-requests"}, timeout=180)
                if r.status_code in (200, 206) and len(r.content) == p[1] - p[0] + 1:
                    return r.content
            except Exception:
                pass
            time.sleep(1 + 2 * t)
        raise IOError("range failed %s %s" % (key, p))
    with ThreadPoolExecutor(nthr) as ex:
        return b"".join(ex.map(one, parts))


def header(key, size=None, first=400000):
    """Return (yaml_text, block_offsets). block_offsets from the block index at the end of the file."""
    h = _rng(key, 0, first - 1)
    i = h.find(b"\n...\n")
    while i < 0:
        first *= 3
        h = _rng(key, 0, first - 1)
        i = h.find(b"\n...\n")
    ytxt = h[: i + 5].decode("utf-8", "replace")
    first_block = i + 5
    if size is None:
        r = _s.head(B + key, timeout=60)
        size = int(r.headers["Content-Length"])
    tail = _rng(key, max(0, size - 4000), size - 1)
    j = tail.rfind(b"#ASDF BLOCK INDEX")
    offs = [int(x) for x in re.findall(rb"^- (\d+)", tail[j:], re.M)] if j >= 0 else None
    return ytxt, offs, first_block, size


def find_source(ytxt, name):
    """Find the block number ('source: N'), shape, datatype, byteorder of the top-level roman.<name> array by text search."""
    m = re.search(r"\n  %s: !core/ndarray-1\.\d\.\d\n((?:    .*\n)+)" % re.escape(name), ytxt)
    if not m:
        return None
    blk = m.group(1)
    src = int(re.search(r"source: (\d+)", blk).group(1))
    shape = [int(x) for x in re.search(r"shape: \[([\d, ]+)\]", blk).group(1).split(",")]
    dt = re.search(r"datatype: (\w+)", blk).group(1)
    bo = re.search(r"byteorder: (\w+)", blk).group(1)
    return src, shape, dt, bo


def fetch_block(key, off):
    """network part only: returns (compressed bytes, compression tag)"""
    hd = _rng(key, off, off + 5)
    assert hd[:4] == b"\xd3BLK", hd
    hs = struct.unpack(">H", hd[4:6])[0]
    bh = _rng(key, off + 6, off + 6 + hs - 1)
    flags, comp, alloc, used, dsize = struct.unpack(">I4sQQQ", bh[:32])
    raw = _par(key, off + 6 + hs, off + 6 + hs + used - 1)
    return raw, comp.rstrip(b"\0")


def decompress(raw, comp):
    if comp == b"":
        return raw
    if comp == b"zlib":
        import zlib
        return zlib.decompress(raw)
    if comp == b"bzp2":
        import bz2
        return bz2.decompress(raw)
    if comp == b"lz4":
        import lz4.block
        out = io.BytesIO(); p = 0
        while p < len(raw):
            n = struct.unpack(">I", raw[p:p + 4])[0]; p += 4
            out.write(lz4.block.decompress(raw[p:p + n])); p += n
        return out.getvalue()
    raise IOError("unknown compression %r" % comp)


def read_block(key, off, size):
    return decompress(*fetch_block(key, off))


def fetch_raw(key, name="data"):
    """Network-only fetch for use in a prefetch thread; decode() does the CPU part in the caller's thread."""
    ytxt, offs, fb, size = header(key)
    s = find_source(ytxt, name)
    if s is None:
        raise KeyError(name)
    src, shape, dt, bo = s
    raw, comp = fetch_block(key, offs[src])
    return dict(raw=raw, comp=comp, shape=shape, dt=dt, bo=bo)


def decode(d):
    raw = decompress(d["raw"], d["comp"])
    return np.frombuffer(raw, dtype=np.dtype(d["dt"]).newbyteorder("<" if d["bo"] == "little" else ">")).reshape(d["shape"])


def read_array(key, name="data", size=None, hdr=None):
    ytxt, offs, fb, size = hdr or header(key, size)
    s = find_source(ytxt, name)
    if s is None:
        raise KeyError(name)
    src, shape, dt, bo = s
    raw = read_block(key, offs[src], size)
    a = np.frombuffer(raw, dtype=np.dtype(dt).newbyteorder("<" if bo == "little" else ">")).reshape(shape)
    return a


def meta_bits(ytxt):
    """A few scalar metadata values by regex (zero point, exposure time, pixel area)."""
    out = {}
    for k in ("exposure_time", "max_exposure_time", "pixel_area", "conversion_megajanskys", "conversion_megajanskys_uncertainty", "pixel_scale", "pixel_scale_ratio"):
        m = re.search(r"\b%s: ([-+0-9.eE]+)" % k, ytxt)
        if m:
            try: out[k] = float(m.group(1))
            except ValueError: pass
    return out


if __name__ == "__main__":
    import sys
    key = sys.argv[1]
    y, offs, fb, size = header(key)
    print("size", size, "first block", fb, "block offsets", offs)
    for nm in ("data", "err", "weight", "context", "var_poisson", "var_rnoise", "var_flat", "var_sky"):
        print(nm, find_source(y, nm))
    print(meta_bits(y))
    if len(sys.argv) > 2:
        open(sys.argv[2], "w").write(y)
