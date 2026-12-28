"""Replay SF02803 light profiles with fresh downloads or an existing local cache."""

from pathlib import Path
import csv, argparse, hashlib, subprocess, time, warnings
from urllib.parse import urlsplit
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter, map_coordinates
from check import rows, check, BASE
import fit


def fetch():
    for r in rows("sources"):
        name = Path(r["file"])
        url = r["url"]
        parts = urlsplit(url)
        assert parts.scheme == "https" and parts.netloc in (
            "archive.eso.org",
            "ssd.jpl.nasa.gov",
        )
        assert not name.is_absolute() and ".." not in name.parts
        dest = fit.INPUT / name
        if not dest.exists():
            print("Fetching", name, flush=True)
            dest.parent.mkdir(exist_ok=True, parents=True)
            raw = subprocess.check_output(
                ["curl", "-fsSL", "--max-time", "90", "--max-filesize", "4000000", url]
            )
            if name.suffix == ".fits":
                assert raw.startswith(b"SIMPLE")
            else:
                assert b"$$SOE" in raw and b"Palomar Mountain" in raw
            dest.write_bytes(raw)
            time.sleep(1.5)
        if hashlib.sha256(dest.read_bytes()).hexdigest() != r["sha256"]:
            print("Different response bytes", name)


def measure(row):
    num = row["number"]
    day = int(row["offset_days"])
    t = np.arange(540, 811)
    hfile = fit.INPUT / "horizons" / f"SF02803-{num}.txt"
    data = hfile.read_text().split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()
    assert len(data) == 720 and "Palomar Mountain" in hfile.read_text()
    lines = list(csv.reader(data))[(2 + day) * 144 : (3 + day) * 144]
    assert all(r[0].strip().startswith(f"1989-Oct-{2 + day:02}") for r in lines)
    coords = np.array([[float(r[-8]), float(r[-7])] for r in lines])
    assert np.max(abs(np.diff(coords, axis=0))) < 0.05
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FITSFixedWarning)
        a, h = fits.getdata(fit.INPUT / row["file"], header=True)
        assert h["PLTLABEL"].strip() == "SF02803" and h["PLATEID"].strip() == "A0AN"
        assert float(h["EXPOSURE"]) == 85
        path = CubicSpline(np.arange(144) * 10, WCS(h).all_world2pix(coords, 0))
    v = path(t, 1)
    normal = np.c_[-v[:, 1], v[:, 0]] / np.linalg.norm(v, axis=1)[:, None]
    img = gaussian_filter(a.astype(float), 0.85)
    offsets = np.r_[0, np.arange(-120, -11, 6), np.arange(12, 121, 6)]

    def sample(d):
        z = path(t)[None, :, :] + (offsets + d)[:, None, None] * normal[None, :, :]
        return map_coordinates(img, z.transpose(2, 0, 1)[::-1], order=1, cval=np.nan)

    excess = sample(0) - np.median([sample(k) for k in (-7, -5, 5, 7)], axis=0)
    assert np.isfinite(excess).all()
    use = (t >= 659) & (t <= 723)
    return np.median(excess[:, use], axis=1), excess[0], offsets


def run():
    expected = {r["number"]: r for n in ("inspection", "held-out") for r in rows(n)}
    times = check()
    sources = rows("sources")
    profiles = []
    comparisons = []
    for row in sources:
        if not row["offset_days"]:
            continue
        num = row["number"]
        day = int(row["offset_days"])
        scores, curve, offsets = measure(row)
        ref = expected[num]
        col = {0: "nominal", -1: "minus_1", 1: "plus_1"}[day]
        assert abs(scores[0] - float(ref[col])) < 0.005, (num, col, scores[0], ref[col])
        if day == 0:
            assert abs(max(scores[1:]) - float(ref["control_max"])) < 0.005
            assert int(sum(scores[1:] >= scores[0])) == int(ref["controls_ge"])
            profiles.append([num, row["name"], row["group"], *np.round(curve, 3)])
            comparisons.append([num, *np.round(scores, 4)])
    for name, columns, records in [
        ("along", ["number", "name", "group", *range(540, 811)], profiles),
        ("across", ["number", *offsets], comparisons),
    ]:
        with (BASE / (name + ".csv")).open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(columns)
            w.writerows(records)
    print("Rechecked 15 paths on three dates and 570 displaced tracks.")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument(
        "--fetch",
        action="store_true",
        help="Obtain missing public source files, one request at a time.",
    )
    p.add_argument(
        "--fit",
        action="store_true",
        help="Refit the two ends of each path and repeat the sensitivity tests.",
    )
    args = p.parse_args()
    if args.fetch:
        fetch()
    run()
    if args.fit:
        fit.run()
