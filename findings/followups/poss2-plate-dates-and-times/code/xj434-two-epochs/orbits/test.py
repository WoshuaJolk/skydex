"""Recheck the measured counts on the twin XJ434 patches, one source at a time."""

from pathlib import Path
import csv, argparse, hashlib, subprocess, time, warnings
from urllib.parse import urlsplit
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter, map_coordinates
from ends import INPUT, ROOT, OBJECTS


def rows(name):
    with (ROOT / (name + ".csv")).open(newline="") as f:
        return list(csv.DictReader(f))


def fetch():
    for r in rows("sources"):
        name = Path(r["file"])
        url = r["url"]
        parts = urlsplit(url)
        assert parts.scheme == "https" and parts.netloc in (
            "archive.eso.org",
            "archive.stsci.edu",
            "ssd.jpl.nasa.gov",
        )
        assert not name.is_absolute() and ".." not in name.parts
        dest = INPUT / name
        if not dest.exists():
            print("Fetching", name, flush=True)
            dest.parent.mkdir(exist_ok=True, parents=True)
            data = subprocess.check_output(
                ["curl", "-fsSL", "--max-time", "90", "--max-filesize", "4000000", url]
            )
            if name.suffix == ".fits":
                assert data.startswith(b"SIMPLE")
            else:
                assert b"$$SOE" in data and b"Palomar Mountain" in data
            dest.write_bytes(data)
            time.sleep(1.5)
        if hashlib.sha256(dest.read_bytes()).hexdigest() != r["sha256"]:
            print("Different response bytes", name)


def read(num, dt):
    data = (INPUT / "horizons" / f"SJ07576-{num}.txt").read_text()
    assert "Palomar Mountain" in data
    source = data.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()
    assert len(source) == 720
    selected = list(csv.reader(source))[(2 + dt) * 144 : (3 + dt) * 144]
    date = ["1997-Dec-31", "1998-Jan-01", "1998-Jan-02"][dt + 1]
    assert all(r[0].strip().startswith(date) for r in selected)
    ep = np.array([[float(r[-8]), float(r[-7])] for r in selected])
    assert np.max(abs(np.diff(ep, axis=0))) < 0.05
    path = INPUT / "dss" / f"SJ07576-{num}-{dt}"
    a, h = fits.getdata(str(path) + ".fits", header=True)
    if (num, dt) in {(8379, -1), (2801, 1)}:
        assert h["PLTLABEL"] == ("SJ05037" if num == 8379 else "SJ05691")
        print("Excluded other plate", num, date, h["PLTLABEL"])
        return None
    b, g = fits.getdata(str(path) + "-eso.fits", header=True)
    assert (
        h["PLTLABEL"] == "SJ07576"
        and h["PLATEID"] == "A2N8"
        and float(h["EXPOSURE"]) == 40
    )
    assert (
        g["PLTLABEL"] == "SJ01752"
        and g["PLATEID"] == "A1WR"
        and float(g["EXPOSURE"]) == 90
    )
    dx, dy = [int(h[k] - g[k]) for k in ("CNPIX1", "CNPIX2")]
    assert (dx, dy) == (30, 30)
    assert a.size == 127092 and np.array_equal(
        b[dy : dy + a.shape[0], dx : dx + a.shape[1]], a
    )
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FITSFixedWarning)
        xy = CubicSpline(np.arange(144) * 10, WCS(h).all_world2pix(ep, 0))
    t = np.arange(694, 729)
    v = xy(t, 1)
    normal = np.c_[-v[:, 1], v[:, 0]] / np.linalg.norm(v, axis=1)[:, None]
    img = gaussian_filter(b.astype(float), 0.85)
    offsets = np.r_[0, np.arange(-120, -11, 6), np.arange(12, 121, 6)]

    def sample(d):
        z = (
            xy(t)[None, :, :]
            + [dx, dy]
            + (offsets + d)[:, None, None] * normal[None, :, :]
        )
        return map_coordinates(img, z.transpose(2, 0, 1)[::-1], order=1, cval=np.nan)

    diff = sample(0) - np.median([sample(i) for i in (-7, -5, 5, 7)], axis=0)
    assert np.isfinite(diff).all()
    z = np.median(diff, axis=1)
    return z[0], max(z[1:]), sum(z[1:] >= z[0])


def main():
    p = argparse.ArgumentParser()
    p.add_argument(
        "--fetch",
        action="store_true",
        help="Use the three public services to download missing inputs",
    )
    args = p.parse_args()
    if args.fetch:
        fetch()
    tab = {(int(r["asteroid"]), int(r["offset"])): r for r in rows("switched")}
    assert len(tab) == 22
    for num in OBJECTS:
        for d in [0, -1, 1]:
            response = read(num, d)
            if response is None:
                assert (num, d) not in tab
                continue
            r = tab[num, d]
            for k, v in zip(["score", "strongest", "ge"], response):
                assert abs(float(r[k]) - v) < 0.005, (num, d, k, v, r[k])
        print(num, "checked")
    print("Reproduced 22 exact pixel matches and 22 track scores")


if __name__ == "__main__":
    main()
