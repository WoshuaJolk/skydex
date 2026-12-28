"""Rebuild exact native WFI image, error and DQ crops with public MAST ranges.

Choose a local cache and an optional subset. Data are checked against the hash
of the original ASDF YAML and the combined uncompressed four arrays. A different
pipeline version can change the native values. Never mix vintages.
"""

from pathlib import Path
from datetime import datetime, timezone
import sys, re, json, hashlib, random, requests, time, struct, ctypes
import numpy as np, pandas as pd

source = Path(__file__).resolve().parent / "wfi_data"
mast = "https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product"
rng = random.Random(101)
out = Path(sys.argv[1]).resolve() / "wfi" if len(sys.argv) > 1 else Path("cache/wfi")
LZ = ctypes.CDLL("liblz4.so.1").LZ4_decompress_safe
LZ.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
LZ.restype = ctypes.c_int
receipts = []


def manifest():
    return pd.read_csv(source / "exposures.csv", float_precision="round_trip")


def verify(r):
    file = r.exposure + "_cal.asdf"
    path = out / (r.id + "-" + r.exposure + ".npz")
    prefix = (out / (file + ".MAST")).read_bytes().split(b"\xd3BLK")[0]
    z = np.load(path)
    assert hashlib.sha256(prefix).hexdigest() == r.yaml_sha256, ("header", file)
    assert int(z["x"]) == round(r.x_pix) and int(z["y"]) == round(r.y_pix)
    assert int(z["h"]) == r.h
    values = hashlib.sha256()
    for k in ["data", "err", "dq", "dq2"]:
        v = z[k]
        assert v.shape == (2 * r.h + 1, 2 * r.h + 1)
        values.update(v.tobytes(order="C"))
    assert values.hexdigest() == r.native_sha256, ("image", file)


def main():
    if len(sys.argv) < 2:
        raise SystemExit("wfi_source.py CACHE [blink|on|all]")
    mode = sys.argv[2] if len(sys.argv) > 2 else "blink"
    assert mode in ["blink", "on", "all"]
    out.mkdir(parents=True, exist_ok=True)
    d = manifest()
    if mode == "blink":
        d = d[d.blink]
    if mode == "on":
        d = d[d.on]
    for r in d.itertuples(index=False):
        assert 4 <= r.h <= 350
        capture(r, h=r.h)
        verify(r)
    print(len(d), "verified WFI crops")


def basecall(file, lo, hi=None):
    hdr = f"bytes={lo}-{hi-1}" if hi is not None else f"bytes={lo}"
    with requests.get(
        mast,
        params={"product_name": file},
        headers={"Range": hdr},
        stream=True,
        timeout=95,
    ) as r:
        if r.status_code != 206:
            raise IOError(str(r.status_code))
        m = re.fullmatch(r"bytes (\d+)-(\d+)/(\d+)", r.headers["Content-Range"])
        start, end, size = map(int, m.groups())
        assert start == (lo if lo >= 0 else size + lo)
        assert end + 1 == (hi if hi is not None else size)
        assert end - start < 60e6
        data = r.content
        assert len(data) == end + 1 - start
        return data, size


def gettag():
    return datetime.now(timezone.utc).strftime("%H:%M:%S")


def fetch(file, lo, hi=None):
    for attempt in range(4):
        if (out / "STOPWFI").exists():
            raise InterruptedError("STOPWFI")
        try:
            b, s = basecall(file, lo, hi)
            receipts.append(
                dict(
                    file=file,
                    start=lo if lo >= 0 else s + lo,
                    stop=hi if hi is not None else s,
                    size=s,
                    sha256=hashlib.sha256(b).hexdigest(),
                )
            )
            time.sleep(rng.uniform(0.4, 0.9))
            return b, s
        except (IOError, requests.exceptions.RequestException) as ex:
            if str(ex) == "429":
                (out / "STOPWFI").touch()
                raise
            if str(ex) in ["400", "404", "403"] or attempt == 3:
                raise
            delay = rng.uniform(0.7, 1.3) * (6.0 + 9.0 * attempt)
            print(
                gettag(), "defer", file, lo, str(ex)[:70], round(delay, 1), flush=True
            )
            time.sleep(delay)


def block(raw, lo, hi):
    fmt, sz, flags, comp, alloc, used, total, md = struct.unpack(
        ">4sHI4sQQQ16s", raw[:54]
    )
    assert fmt == b"\xd3BLK" and sz == 48 and flags == 0 and comp == b"lz4\0"
    assert alloc + 54 == hi - lo and used <= alloc
    n = struct.unpack(">I", raw[54:58])[0]
    un = struct.unpack("<I", raw[58:62])[0]
    return int(un), int(used), int(total), md


def chunks(b, counts, start=0):
    i = start
    rows = []
    for N in counts:
        n = struct.unpack(">I", b[i : i + 4])[0]
        m = struct.unpack("<I", b[i + 4 : i + 8])[0]
        assert m == N and n >= 4 and i + n + 4 <= len(b)
        outbuf = ctypes.create_string_buffer(m)
        l = LZ(b[i + 8 : i + 4 + n], outbuf, n - 4, m)
        assert l == m
        rows.append(outbuf.raw)
        i += 4 + n
    return b"".join(rows), i


def probe(file, lo, hi, key):
    fp = out / (file + "." + key + ".probe")
    if not fp.exists():
        b, _ = fetch(file, lo, lo + 128)
        fp.write_bytes(b)
    b = fp.read_bytes()
    un, used, total, md = block(b, lo, hi)
    limits = [min(un, total - j) for j in range(0, total, un)]
    sizes = np.array([n + n // 255 + 16 + 8 for n in limits])
    slack = sizes.sum() - used
    print(gettag(), "block", key, un, len(limits), used, total, slack, flush=True)
    assert 1024 <= un <= 12 * 1024 * 1024 and slack >= 0
    return limits, sizes, int(slack), used, total, md


def extract(file, desc, key, x, y, h):
    lo, hi, dt, nx, ny = desc
    assert h <= x < nx - h and h <= y < ny - h
    lim, sizes, slack, used, total, md = probe(file, lo, hi, key)
    assert total == nx * ny * dt.itemsize
    row = nx * dt.itemsize
    j = (y - h) * row // lim[0]
    k = min(len(lim), ((y + h + 1) * row + lim[0] - 1) // lim[0])
    assert k - j >= 1
    maxstart = int(sizes[:j].sum())
    minstart = max(0, maxstart - slack)
    maxstop = min(used, int(sizes[:k].sum()))
    assert maxstart - minstart < min(lim[:-1]) * 0.4 and maxstop - minstart < 21e6
    b, _ = fetch(file, lo + 54 + minstart, lo + 54 + maxstop)
    pattern = struct.pack("<I", lim[j])
    solutions = []
    for m in re.finditer(re.escape(pattern), b[: maxstart - minstart + 8]):
        i = m.start() - 4
        if i < 0 or i > maxstart - minstart:
            continue
        if j == 0 and i != 0:
            continue
        try:
            c, stop = chunks(b, lim[j:k], start=i)
            if k == len(lim) and minstart + stop != used:
                continue
            if stop - minstop(sizes, slack, minstart, k) < -1:
                continue
            solutions.append(c)
        except (AssertionError, struct.error):
            continue
    assert len(solutions) == 1, (file, key, len(solutions), minstart, maxstart, maxstop)
    raw = solutions[0]
    offset = (y - h) * row - j * lim[0]
    z = np.frombuffer(raw, dt, count=(2 * h + 1) * nx, offset=offset).reshape(
        2 * h + 1, nx
    )[:, x - h : x + h + 1]
    return z.copy()


def minstop(sizes, slack, start, k):
    return int(sizes[:k].sum()) - slack - start


def full(raw, desc, x, y, h):
    lo, hi, dt, nx, ny = desc
    un, used, total, md = block(raw, lo, hi)
    assert total == nx * ny * dt.itemsize
    lim = [min(un, total - j) for j in range(0, total, un)]
    b, pos = chunks(raw, lim, start=54)
    assert pos == 54 + used and len(b) == total
    # For a compressed ASDF block the checksum covers exactly used_size compressed bytes.
    assert md == hashlib.md5(
        raw[54 : 54 + used], usedforsecurity=False
    ).digest() or md == bytes(16)
    return (
        np.frombuffer(b, dt)
        .reshape(ny, nx)[y - h : y + h + 1, x - h : x + h + 1]
        .copy()
    )


def capture(r, h=79):
    global receipts
    file = r.exposure + "_cal.asdf"
    dest = out / (r.id + "-" + r.exposure + ".npz")
    if dest.exists():
        return
    receipts = []
    info, header = metadata(file)
    x, y = round(r.x_pix), round(r.y_pix)
    i, j = info["dq"][0], info["dq2"][1]

    def field(key):
        return re.search(key + r": ([\d\.eE+\-]+)", header).group(1)

    args = dict(
        filename=file,
        id=r.id,
        x=int(x),
        y=int(y),
        refx=r.x_pix,
        refy=r.y_pix,
        ra=r.ra_deg,
        de=r.dec_deg,
        h=h,
        mjd=r.mjd_utc_mid,
        mag=r.mag_ab,
        snr=r.snr,
        exposure=float(field("effective_exposure_time")),
        area=float(field("pixel_area")),
        photmjsr=float(field("conversion_megajanskys")),
    )

    def stored(key, loader):
        p = dest.with_suffix("." + key + ".tmp.npy")
        if not p.exists():
            start = len(receipts)
            value = loader()
            p.with_suffix(".json").write_text(json.dumps(receipts[start:], indent=1))
            np.save(p, value)
        return np.load(p)

    for key in ("data", "err"):
        args[key] = stored(key, lambda: extract(file, info[key], key, x, y, h))

    def dqload():
        b, _ = fetch(file, i, j)
        return np.stack(
            [
                full(b[info[key][0] - i : info[key][1] - i], info[key], x, y, h)
                for key in ("dq", "dq2")
            ]
        )

    args["dq"], args["dq2"] = stored("masks", dqload)
    dest.with_suffix(".json").write_text(
        json.dumps(
            dict(
                header_sha=hashlib.sha256(header.encode()).hexdigest(),
                receipts=[
                    json.loads(p.read_bytes())
                    for p in sorted(dest.parent.glob(dest.stem + ".*.tmp.json"))
                ],
            ),
            indent=1,
        )
    )
    np.savez_compressed(dest, **args)
    for p in dest.parent.glob(dest.stem + ".*.tmp.npy"):
        p.unlink()
    print(
        gettag(),
        "ok",
        r.id,
        r.exposure,
        args["data"].shape,
        round(float(np.nanmedian(args["data"])), 6),
        int(args["dq"][h, h]),
        flush=True,
    )


def metadata(file):
    fp = out / (file + ".MAST")
    if not fp.exists():
        b, _ = fetch(file, 0, 98304)
        fp.write_bytes(b)
    head = fp.read_bytes()
    i = head.index(b"\xd3BLK")
    text = head[:i].decode()
    assert "filename: " + file in text
    foot = out / (file + ".footer.json")
    if not foot.exists():
        data, size = fetch(file, -512)
        offsets = list(
            map(int, re.findall(rb"- (\d+)", data.split(b"#ASDF BLOCK INDEX")[-1]))
        )
        assert offsets[0] == i and len(offsets) >= 14
        foot.write_text(
            json.dumps(
                dict(
                    size=size, offsets=offsets, sha256=hashlib.sha256(data).hexdigest()
                ),
                indent=2,
            )
        )
    offsets = json.loads(foot.read_text())["offsets"]
    ret = {}
    for name in ["data", "dq", "dq2", "err"]:
        m = re.search(
            r"^  "
            + name
            + r": !core/ndarray-.+?\n    source: (\d+)\n    datatype: (\w+)\n    byteorder: little\n    shape: \[(\d+), (\d+)\]",
            text,
            re.M,
        )
        i = int(m.group(1))
        Y, X = map(int, m.groups()[2:4])
        dtype = np.dtype(m.group(2)).newbyteorder("<")
        assert X == Y == 4088
        ret[name] = (offsets[i], offsets[i + 1], dtype, X, Y)
    return ret, text


if __name__ == "__main__":
    main()
