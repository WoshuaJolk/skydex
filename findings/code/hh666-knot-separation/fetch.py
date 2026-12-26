"""Access public HST HAP DRC image rows using byte ranges."""

import time
import hashlib
import csv
import requests
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

URL = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/"
SOURCE = np.array([160.96375, -59.9225])
PRODUCTS = dict(
    E05="hst_10241_a9_acs_wfc_f658n_j900a9",
    E14="hst_13390_a9_acs_wfc_f658n_jcdha9",
    E25="hst_17419_11_acs_wfc_f658n_jfag11",
)
S = requests.Session()
S.trust_env = False


def part(f, a, b):
    for k in range(3):
        try:
            with S.get(
                URL + f,
                headers={"Range": f"bytes={a}-{b - 1}"},
                timeout=(20, 180),
                stream=True,
            ) as r:
                if r.status_code != 206:
                    raise ValueError("HTTP status " + str(r.status_code))
                assert r.headers["Content-Range"].startswith(f"bytes {a}-{b - 1}/")
                c = r.content
                assert len(c) == b - a
                return c
        except requests.RequestException:
            if k == 2:
                raise RuntimeError("MAST request failed") from None
            time.sleep(3)


def head(b, pos):
    i = b.index(b"END" + b" " * 77, pos)
    end = ((i + 80 + 2879) // 2880) * 2880
    return fits.Header.fromstring(b[pos:end]), end


def retrieve(label, product, c=SOURCE, half=1100, suffix="_drc.fits"):
    target = Path(f"inputs/{label}.fits")
    if target.exists():
        return
    f = product + suffix
    print("Fetching", f, flush=True)
    a = part(f, 0, 2880 * 100)
    p, i = head(a, 0)
    h, i = head(a, i)
    assert p["NAXIS"] == 0 and h["EXTNAME"] == "SCI" and h["BITPIX"] == -32
    w = WCS(h, naxis=2)
    nx, ny = h["NAXIS1"], h["NAXIS2"]
    x, y = np.rint(w.all_world2pix([c], 0)[0]).astype(int)
    x0 = max(0, x - half)
    x1 = min(nx, x + half)
    y0 = max(0, y - half)
    y1 = min(ny, y + half)
    assert x0 < x1 and y0 < y1
    data = part(f, i + 4 * nx * y0, i + 4 * nx * y1)
    v = np.frombuffer(data, dtype=">f4").reshape(y1 - y0, nx)[:, x0:x1]
    wh = w.slice((slice(y0, y1), slice(x0, x1))).to_header()
    for k in [
        "BUNIT",
        "PHOTFLAM",
        "PHOTPLAM",
        "PHOTFNU",
        "PHOTZPT",
        "EXPSTART",
        "TEXPTIME",
        "EXPTIME",
        "FILTER",
        "FILTER1",
        "FILTER2",
        "ORIENTAT",
    ]:
        if k in h:
            wh[k] = h[k]
        elif k in p:
            wh[k] = p[k]
    wh["PRODNAME"] = f
    wh["X0"] = int(x0)
    wh["Y0"] = int(y0)
    fits.writeto(target, v, wh)


def files():
    for epoch, suffixes in [
        ("E05", ["rn", "rp"]),
        ("E14", ["cs", "cv"]),
        ("E25", ["gu", "gv", "gx", "h0"]),
    ]:
        yield epoch, PRODUCTS[epoch], 1100
        for z in suffixes:
            yield epoch + z, PRODUCTS[epoch] + z, 555
    for m in ["01", "03"]:
        yield "W" + m, f"hst_11501_{m}_wfc3_uvis_f656n_ibcx{m}", 740


def manifest():
    for label, product, half in files():
        v, h = fits.getdata(f"inputs/{label}.fits", header=True)
        assert product + "_drc.fits" == h["PRODNAME"]
        sha = hashlib.sha256(v.astype(">f4").tobytes()).hexdigest()
        yield dict(
            tag=label,
            product=h["PRODNAME"],
            start_mjd=h["EXPSTART"],
            exptime=h["EXPTIME"],
            x0=h["X0"],
            y0=h["Y0"],
            nx=h["NAXIS1"],
            ny=h["NAXIS2"],
            sci_sha256=sha,
        )


def verify():
    expected = {
        row["tag"]: row
        for row in csv.DictReader(
            (Path(__file__).parent / "inputs.csv").read_text().splitlines()
        )
    }
    for row in manifest():
        key = row["tag"]
        if {k: str(v) for k, v in row.items()} != expected[key]:
            raise ValueError(
                f"{key}: archived cutout changed. Inspect the new version before comparing results."
            )


if __name__ == "__main__":
    Path("inputs").mkdir(exist_ok=True)
    for label, product, half in files():
        retrieve(label, product, half=half)
    verify()
