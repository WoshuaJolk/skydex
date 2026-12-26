"""SN 2011ja. Fetch public Hubble Advanced Products from MAST, with no account.

Run audit.py in a writable working directory. The script keeps the original FLC
files to retain the WCS distortion tables and DQ bits; from each already-drizzled
DRC it downloads just the header and rows spanning the requested cutout.
"""

from pathlib import Path
import time
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import requests

URL = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/"
SN = [196.296167, -49.524250]  # parent position, deg
PRODUCTS = {
    "V22": "hst_16239_43_wfc3_uvis_f555w_ieec43",
    "V23": "hst_17506_05_wfc3_uvis_f555w_if8c05",
    "I22": "hst_16239_43_wfc3_uvis_f814w_ieec43",
    "U23": "hst_17506_05_wfc3_uvis_f275w_if8c05",
}
SPLIT = {"V22": ["ac", "ag"], "V23": ["hs", "hw"]}
DATA = Path("inputs")
OUT = Path("results")
session = requests.Session()
session.trust_env = False


def request_product(name, start=None, end=None):
    headers = {} if start is None else {"Range": f"bytes={start}-{end - 1}"}
    for trial in range(3):
        try:
            with session.get(
                URL + name, headers=headers, stream=True, timeout=(20, 120)
            ) as r:
                r.raise_for_status()
                if start is not None:
                    assert r.status_code == 206, "MAST must support byte ranges"
                    assert r.headers.get("Content-Range", "").startswith(
                        f"bytes {start}-{end - 1}/"
                    ), "Wrong byte range"
                    data = r.content
                    assert len(data) == end - start
                    return data
                tmp = DATA / (name + ".part")
                with tmp.open("wb") as f:
                    for chunk in r.iter_content(1024**2):
                        f.write(chunk)
                        if f.tell() > 270000000:
                            raise ValueError("Unexpected product size")
                if "Content-Length" in r.headers:
                    assert tmp.stat().st_size == int(r.headers["Content-Length"])
                with fits.open(tmp) as hdul:
                    assert hdul["SCI", 2].data.shape == hdul["DQ", 2].data.shape
                tmp.replace(DATA / name)
                return
        except requests.RequestException as exc:
            if trial == 2:
                raise RuntimeError(f"Failed to retrieve {name} from MAST") from exc
            time.sleep(4)


def header(buf, pos=0):
    last = buf.index(b"END" + b" " * 77, pos)
    nxt = (last + 80 + 2879) // 2880 * 2880
    return fits.Header.fromstring(buf[pos:nxt]), nxt


def crop(label, filename, half):
    target = DATA / (label + ".fits")
    if target.is_file():
        assert fits.getheader(target)["PRODNAME"] == filename
        return
    print("Fetching rows from", filename, flush=True)
    buf = request_product(filename, 0, 2880 * 100)
    ph, pos = header(buf)
    sh, start = header(buf, pos)
    assert ph["NAXIS"] == 0 and sh["EXTNAME"] == "SCI" and sh["BITPIX"] == -32
    w = WCS(sh, naxis=2)
    nx, ny = sh["NAXIS1"], sh["NAXIS2"]
    cx, cy = np.rint(w.all_world2pix([SN], 0)[0]).astype(int)
    x0, y0 = cx - half, cy - half
    assert x0 >= 0 and y0 >= 0 and cx + half <= nx and cy + half <= ny
    data = request_product(filename, start + y0 * nx * 4, start + (cy + half) * nx * 4)
    image = np.frombuffer(data, dtype=">f4").reshape(2 * half, nx)[:, x0 : cx + half]
    hdr = w.slice((slice(y0, cy + half), slice(x0, cx + half))).to_header()
    for key in (
        "EXPTIME",
        "EXPSTART",
        "FILTER",
        "BUNIT",
        "PHOTFLAM",
        "PHOTPLAM",
        "PHOTZPT",
        "ORIENTAT",
        "TEXPTIME",
        "PHOTFNU",
    ):
        if key in sh:
            hdr[key] = sh[key]
        elif key in ph:
            hdr[key] = ph[key]
    hdr["PRODNAME"], hdr["X0"], hdr["Y0"] = filename, int(x0), int(y0)
    fits.writeto(target, image, hdr)


def fetch():
    DATA.mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)
    for label, root in PRODUCTS.items():
        crop(label, root + "_drc.fits", 500)
        for i, suffix in enumerate(SPLIT.get(label, [])):
            crop(label + "ab"[i], root + suffix + "_drc.fits", 240)
            flc = root + suffix + "_flc.fits"
            if not (DATA / flc).is_file():
                print("Fetching", flc, flush=True)
                request_product(flc)
