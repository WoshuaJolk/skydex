"""Pixel cutouts from remote L2 cal.asdf images using HTTP range requests.

The cal files (~207 MB) store their arrays as lz4-compressed ASDF blocks made of 4 MiB
chunks.  For a small cutout we fetch only: the YAML header (to find which block holds
'data' / 'dq' and the photometric conversion), the block index at the end of the file,
the 1-2 chunks of the science array that contain the wanted rows (~4-8 MB), and the (small)
DQ block.  Nothing is written to disk here; the caller stores the small cutouts.
"""
import os, re, struct, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import lz4.block

NX = 4088
CHUNK = 4 * 1024 * 1024


def _block_header(key, off):
    b = http_range(key, off, off + 53)
    assert b[:4] == b"\xd3BLK", "bad block magic"
    hs = struct.unpack(">H", b[4:6])[0]
    flags, comp, alloc, used, datasz = struct.unpack(">I4sQQQ", b[6:38])
    return off + 6 + hs, comp, used, datasz


def _read_chunks(key, start, used, datasz, k0, k1):
    """Return decompressed bytes of chunks k0..k1 (inclusive) of an lz4 ASDF block whose
    compressed payload starts at byte `start`."""
    # predicted offsets assume all chunks have the same compressed length as chunk 0
    h = http_range(key, start, start + 7)
    L0 = struct.unpack(">I", h[:4])[0]
    off = start + k0 * (4 + L0)
    ok = False
    if off + 8 <= start + used:
        h = http_range(key, off, off + 7)
        L = struct.unpack(">I", h[:4])[0]; U = struct.unpack("<I", h[4:8])[0]
        nlast = datasz - k0 * CHUNK
        ok = (U == min(CHUNK, nlast)) and (abs(int(L) - int(L0)) < 0.2 * L0)
    if not ok:                                   # walk the chunk chain from the start
        off = start
        for k in range(k0):
            L = struct.unpack(">I", http_range(key, off, off + 3))[0]
            off += 4 + L
    out = []
    # fetch generously (2 chunks worth + margin), then parse
    need = (k1 - k0 + 1)
    buf = http_range(key, off, min(off + need * (4 + int(1.05 * L0)) + 64, start + used - 1))
    p = 0
    for k in range(k0, k1 + 1):
        L = struct.unpack(">I", buf[p:p + 4])[0]
        if p + 4 + L > len(buf):
            buf += http_range(key, off + len(buf), off + p + 4 + L - 1)
        out.append(lz4.block.decompress(buf[p + 4:p + 4 + L]))
        p += 4 + L
    return b"".join(out)


def _read_block_all(key, off):
    start, comp, used, datasz = _block_header(key, off)
    buf = http_range(key, start, start + used - 1)
    if comp[:3] != b"lz4":
        return buf
    out = []; p = 0
    while p < len(buf):
        L = struct.unpack(">I", buf[p:p + 4])[0]
        out.append(lz4.block.decompress(buf[p + 4:p + 4 + L])); p += 4 + L
    return b"".join(out)


def fetch_cutout(exp, det, xc, yc, half=20, want_dq=True, sizes=None, key=None):
    """Cutout of the calibrated image centred on integer pixel (xc, yc) (0-indexed, x=column).
    Returns dict(data (2h+1,2h+1) float32 in DN/s, dq, x0, y0, njy_per_dn (per pixel),
    start_time).  Pixels outside the detector are NaN.  `key` (full bucket key of the
    L2 cal file) is required in this adaptation (any program/filter/detector)."""
    if key is None:
        key = f"roman/public/{exp[:5]}/L2/{exp}_{det}_cal.asdf"
    head = http_range(key, 0, 120000)
    i = head.find(b"\xd3BLK")
    tail = None
    if i < 0:                                    # long header (e.g. embedded calibration logs): use the block index for its length
        tail = http_range(key, suffix=4096)
        j0 = tail.find(b"#ASDF BLOCK INDEX"); first = int(re.findall(rb"\n- (\d+)", tail[j0:])[0])
        head = http_range(key, 0, first + 3); i = first
    yaml = head[:i].decode("utf8", "replace")
    src = {}
    for m in re.finditer(r"\n  (\w+): !core/ndarray-[\d.]+\s*\n?\s*\{?([^\n]*(?:\n    [^\n]*){0,6})", yaml):
        s = re.search(r"source: (\d+)", m.group(2))
        if s: src[m.group(1)] = int(s.group(1))
    conv = float(re.search(r"conversion_megajanskys: ([-\d.eE+]+)", yaml).group(1))
    parea = float(re.search(r"pixel_area: ([-\d.eE+]+)", yaml).group(1))
    st = re.search(r"start_time: !time/time-[\d.]+ ['\"]?([\dT:.\-]+)", yaml)
    if tail is None: tail = http_range(key, suffix=4096)
    j = tail.find(b"#ASDF BLOCK INDEX")
    offs = [int(v) for v in re.findall(rb"\n- (\d+)", tail[j:])]
    xc, yc = int(round(xc)), int(round(yc))
    y0, y1 = max(0, yc - half), min(NX - 1, yc + half)
    x0, x1 = max(0, xc - half), min(NX - 1, xc + half)
    out = dict(x0=xc - half, y0=yc - half, njy_per_dn=conv * parea * 1e15, start_time=st.group(1) if st else None)
    cut = np.full((2 * half + 1, 2 * half + 1), np.nan, "f4")
    start, comp, used, datasz = _block_header(key, offs[src["data"]])
    b0, b1 = y0 * NX * 4, (y1 + 1) * NX * 4
    if comp[:3] == b"lz4":
        k0, k1 = b0 // CHUNK, (b1 - 1) // CHUNK
        raw = _read_chunks(key, start, used, datasz, k0, k1)
        arr = np.frombuffer(raw, "<f4", count=(b1 - b0) // 4, offset=b0 - k0 * CHUNK).reshape(y1 - y0 + 1, NX)
    else:
        arr = np.frombuffer(http_range(key, start + b0, start + b1 - 1), "<f4").reshape(y1 - y0 + 1, NX)
    cut[y0 - (yc - half):y1 - (yc - half) + 1, x0 - (xc - half):x1 - (xc - half) + 1] = arr[:, x0:x1 + 1]
    out["data"] = cut
    if want_dq:
        if "_DQ_CACHE" not in globals():
            globals()["_DQ_CACHE"] = {}
        if key not in globals()["_DQ_CACHE"]:
            globals()["_DQ_CACHE"][key] = np.frombuffer(_read_block_all(key, offs[src["dq"]]), "<u4").reshape(NX, NX).copy()
        dq = globals()["_DQ_CACHE"][key]
        dcut = np.zeros((2 * half + 1, 2 * half + 1), "u4")
        dcut[y0 - (yc - half):y1 - (yc - half) + 1, x0 - (xc - half):x1 - (xc - half) + 1] = dq[y0:y1 + 1, x0:x1 + 1]
        out["dq"] = dcut
    return out
