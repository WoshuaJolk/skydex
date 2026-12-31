"""Sample the public CANUCS posterior FITS images without retaining multi-GB cubes."""

import gzip
import hashlib
import os
import time
import warnings
from http.client import HTTPException
from urllib.request import Request, urlopen

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from catalog import check_file, manifest
from scipy.ndimage import map_coordinates


class RangeReader:
    """Sequential reading of a compressed MAST product with bounded retries."""

    def __init__(self, row):
        self.url = row["url"]
        if not self.url.startswith("https://archive.stsci.edu/hlsps/canucs/dr1/"):
            raise ValueError("Unexpected map archive")
        self.size = int(row["bytes"])
        self.offset = 0
        self.buf = memoryview(b"")
        self.sha = hashlib.sha256()

    def _chunk(self):
        start = self.offset
        end = min(start + 64 * 1024**2, self.size) - 1
        req = Request(
            self.url, headers={"Range": f"bytes={start}-{end}", "Accept-Encoding": "identity"}
        )
        for trial in range(4):
            time.sleep(1.05 if trial == 0 else 4**trial)
            try:
                with urlopen(req, timeout=120) as f:
                    if (
                        f.status != 206
                        or f.getheader("Content-Range") != f"bytes {start}-{end}/{self.size}"
                    ):
                        raise OSError("No HTTP range response. Supply the full local file.")
                    part = f.read(end - start + 2)
                    if len(part) != end - start + 1:
                        raise OSError("Short range")
                break
            except (OSError, HTTPException) as exc:
                if trial == 3:
                    raise
                print(f"Retry {start} after {exc}", flush=True)
        self.sha.update(part)
        self.offset += len(part)
        self.buf = memoryview(bytes(self.buf) + part)

    def read(self, n=-1):
        if n < 0:
            n = self.size - self.offset + len(self.buf)
        while len(self.buf) < n and self.offset < self.size:
            self._chunk()
        part, self.buf = self.buf[:n], self.buf[n:]
        return bytes(part)


def sample_images(h, ra, dec, order, n=100, partial=False):
    """Read the fixed 32-bit image layout in these v1 MEF files."""
    primary = fits.Header.fromfile(h)
    if primary["NAXIS"] != 0:
        raise ValueError("Unexpected primary array")
    values, dates = [], []
    for j in range(n):
        hd = fits.Header.fromfile(h)
        w, height = hd["NAXIS1"], hd["NAXIS2"]
        if (
            hd["BITPIX"] != -32
            or hd["XTENSION"] != "IMAGE"
            or hd["NAXIS"] != 2
            or "BSCALE" in hd
            or "BZERO" in hd
        ):
            raise ValueError("Image layout changed")
        length = w * height * 4
        grid = np.frombuffer(h.read(length), dtype=">f4").reshape(height, w)
        h.read((-length) % 2880)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", FITSFixedWarning)
            x, y = WCS(hd, naxis=2).all_world2pix(ra, dec, 0)
        if j == 0:
            first = x, y
        if not np.allclose(first, (x, y), rtol=0, atol=1e-6):
            raise ValueError("Varying image footprint")
        inside = (x >= 0) & (x < w - 1) & (y >= 0) & (y < height - 1)
        if not partial and not np.all(inside):
            raise ValueError("Out of bounds")
        x, y = x[inside], y[inside]
        v = map_coordinates(grid, [y, x], order=order, output=np.float64)
        if order == 1:
            i, k = x.astype(int), y.astype(int)
            dx, dy = x - i, y - k
            direct = (1 - dy) * ((1 - dx) * grid[k, i] + dx * grid[k, i + 1]) + dy * (
                (1 - dx) * grid[k + 1, i] + dx * grid[k + 1, i + 1]
            )
            if not np.allclose(direct, v, rtol=1e-12, atol=1e-14):
                raise ValueError("Interpolation disagreement")
            if not partial:
                v = direct
        full = np.full_like(ra, np.nan, dtype=float)
        full[inside] = v
        values.append(full)
        dates.append(hd["DATE"])
    return dict(values=np.array(values), dates=np.array(dates), x=first[0], y=first[1])


def sample_cube(cache, row, d, download, order):
    filename = row["url"].rsplit("/", 1)[-1]
    local = cache / filename
    from_disk = local.is_file()
    if from_disk:
        check_file(local, row)
        fp = gzip.open(local, "rb")
    elif download:
        stream = RangeReader(row)
        fp = gzip.GzipFile(fileobj=stream, mode="rb")
    else:
        raise FileNotFoundError(f"Supply {filename} in the cache or pass --download")
    print("Sampling", filename, flush=True)
    with fp as h:
        result = sample_images(h, d["RA"], d["DEC"], order, partial=int(row["mas"]) == 200)
        if h.read(1):
            raise ValueError("Trailing HDUs")
    if not from_disk and (stream.offset != stream.size or stream.sha.hexdigest() != row["sha256"]):
        raise ValueError("Changed or incomplete map product")
    return result


def models(cache, cluster, d, download, order, reuse, mas=600):
    """Reuse only one's own local derived files. Rebuild by omitting --reuse."""
    cache.mkdir(parents=True, exist_ok=True)
    data = []
    rows = {
        r["kind"]: r
        for r in manifest("maps.csv")
        if r["cluster"] == cluster and int(r["mas"]) == mas
    }
    for kind in ("kappa", "gamma"):
        row = rows[kind]
        dest = cache / f"{cluster}-{kind}-order{order}-{row['sha256'][:12]}.npz"
        if not reuse or not dest.is_file():
            result = sample_cube(cache, row, d, download, order)
            temp = dest.with_suffix(".part.npz")
            np.savez_compressed(temp, **result, ids=d["SOURCE"], sha=row["sha256"])
            os.replace(temp, dest)
        with np.load(dest, allow_pickle=False) as f:
            if (
                str(f["sha"]) != row["sha256"]
                or not np.array_equal(d["SOURCE"], f["ids"])
                or f["values"].shape != (100, len(d["SOURCE"]))
            ):
                raise ValueError("Samples do not match this table and manifest")
            data.append({key: f[key] for key in ("values", "dates", "x", "y")})
    for key in ("x", "y"):
        if not np.allclose(data[0][key], data[1][key], atol=1e-5, rtol=0):
            raise ValueError("Incompatible map grids")
    return data
