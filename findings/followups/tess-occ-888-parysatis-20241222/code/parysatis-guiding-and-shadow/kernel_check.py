"""Audit the Parysatis/TESS ephemeris origins at one reception epoch.

python kernel_check.py                         # compact reference
python kernel_check.py --data geo_data          # recompute Horizons + MAST
python kernel_check.py --data geo_data --spk de430_short.bsp de440s_short.bsp
"""
import argparse
import csv
from pathlib import Path

import numpy as np
from astropy.time import Time

UTC = "2024-12-22T18:41:17.458"
T = Time(UTC, scale="utc").tdb
ET = ((T.jd1 - 2451545.0) + T.jd2) * 86400.0
REF = Path(__file__).with_name("kernel_reference.csv")
MISSION = "TESS_EPH_DEF_2025002_21.bsp"


def mission_position(path):
    import spiceypy as sp

    sp.furnsh(str(path))
    try:
        return sp.spkgeo(-95, ET, "J2000", 399)[0][:3]
    finally:
        sp.unload(str(path))


def geometric(path):
    from scipy.interpolate import CubicHermiteSpline

    text = path.read_text()
    if "GEOMETRIC" not in text or "ICRF" not in text or "KM-S" not in text:
        raise ValueError("Check Horizons vector settings in " + str(path))
    rows = text.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()
    # Parse TDB calendar labels. The printed decimal Julian dates are rounded.
    times, vectors = [], []
    for row in rows:
        fields = row.split(",")
        label = fields[1].strip().replace("A.D. 2024-Dec-", "2024-12-")
        times.append(label)
        vectors.append(fields[2:8])
    seconds = (Time(times, format="iso", scale="tdb") - T).sec
    values = np.array(vectors, float)
    return CubicHermiteSpline(
        seconds, values[:, :3], values[:, 3:], extrapolate=False
    )(0.0)


def audit(x):
    # All vectors below refer to exactly the same coordinate time.
    earth = x["tess"] - x["te_rel"]
    sun = x["tess"] + x["sun_tess"]
    wrong = x["parysatis"] - x["tess"]
    local = x["parysatis"] - (x["earth"] + x["te_rel"])
    tests = {
        "Earth inferred from TESS minus DE430": earth - x["earth430"],
        "Sun inferred from TESS minus DE430": sun - x["sun430"],
        "Horizons Earth minus DE440s": x["earth"] - x["earth440"],
        "Horizons Sun minus DE440s": x["sun"] - x["sun440"],
        "DE430 Sun minus DE440s Sun": x["sun430"] - x["sun440"],
        "Direct asteroid/TESS minus mixed SSB": x["tessgeom"] - wrong,
        "Residual after Sun-origin adjustment": x["tessgeom"] - wrong - (sun - x["sun"]),
        "Direct asteroid/TESS minus Earth route": x["tessgeom"] - local,
        "MAST minus Horizons geocentric TESS": x["definitive"] - x["te_rel"],
    }
    print("Reception UTC", UTC, "TDB", T.isot)
    print("All values in km. Columns are ICRF x, y, z, norm.")
    for label, delta in tests.items():
        print(f"{label:40}", *(f"{v:13.7f}" for v in [*delta, np.linalg.norm(delta)]))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data", type=Path, help="directory from geometry_inputs.py")
    p.add_argument("--spk", type=Path, nargs=2, metavar=("DE430", "DE440S"))
    p.add_argument("--save", type=Path, help="export fresh inputs with both flags above")
    a = p.parse_args()
    x = {}
    if a.data:
        for key in ("sun", "earth", "tess", "te_rel", "sun_tess", "parysatis", "tessgeom"):
            x[key] = geometric(a.data / (key + ".txt"))
        x["definitive"] = mission_position(a.data / MISSION)
    if a.spk:
        from jplephem.spk import SPK

        for suffix, path in zip(("430", "440"), a.spk):
            with SPK.open(str(path)) as k:
                emb = k[0, 3].compute(T.jd1, T.jd2)
                x["earth" + suffix] = emb + k[3, 399].compute(T.jd1, T.jd2)
                x["sun" + suffix] = k[0, 10].compute(T.jd1, T.jd2)
    if any(not np.isfinite(u).all() or np.linalg.norm(u) > 1e9 for u in x.values()):
        raise ValueError("Invalid position or event outside the supplied epoch range")
    if a.save:
        if not (a.data and a.spk):
            p.error("--save requires --data and --spk")
        with a.save.open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["name", "utc", "x_km", "y_km", "z_km"])
            for k in sorted(x):
                w.writerow([k, UTC, *x[k]])
    else:
        with REF.open(newline="") as f:
            rows = csv.reader(f)
            next(rows)
            for k, utc, *xyz in rows:
                if utc != UTC:
                    raise ValueError("Reference timestamp mismatch")
                x.setdefault(k, np.array(xyz, float))
    audit(x)


if __name__ == "__main__":
    main()
