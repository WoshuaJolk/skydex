"""nicer.py: is the pulse in NICER's looks at the neighbor 3.7 arcminutes away, October 2024 to May 2025?

python3 nicer.py FOLDER     FOLDER holds nicer/*_cl.evt.gz, srcs.fits.gz, and NICER's calibration files as onaxis.arf (area) and vign.fits (loss off the axis)
The printed text is in nicer.txt. Needs numpy, astropy.
"""
import glob, os, sys
import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.io import fits
from astropy.time import Time

DATA = sys.argv[1]
ra, de = np.radians([150.7615, -26.1430])
way = np.array([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)])
visits = {}
for f in sorted(glob.glob(f"{DATA}/nicer/*_cl.evt.gz")):
    h = fits.open(f)
    H, e = h["EVENTS"].header, h["EVENTS"].data
    if len(e) == 0 or H["EXPOSURE"] < 300:
        continue
    e = e[(e["PI"] >= 80) & (e["PI"] < 400)]                     # 0.8 to 4 keV
    m = np.sort(e["TIME"]) / 86400 + H["MJDREFI"] + H["MJDREFF"]
    g = np.linspace(m[0] - 0.01, m[-1] + 0.01, 60)
    late = get_body_barycentric("earth", Time(g, format="mjd", scale="tt")).xyz.to_value("km").T @ way / 299792.458
    t = (m - m[0]) * 86400 + np.interp(m, g, late)
    visits[os.path.basename(f)[:10]] = (t - t[0], m[0], H["EXPOSURE"], H["DATE-OBS"][:10])
groups = []
for k, v in visits.items():
    if groups and v[1] - visits[groups[-1][-1]][1] < 8:
        groups[-1].append(k)
    else:
        groups.append([k])


def power(t, f):
    b, n = np.unique(np.floor(t).astype(int), return_counts=True)
    return 2 * np.concatenate([abs(np.exp(2j * np.pi * np.outer(f[i : i + 500], b + 0.5)) @ n) ** 2 for i in range(0, len(f), 500)]) / len(t)


print(len(visits), "visits with data on", len({v[3] for v in visits.values()}), "dates")
wide = 1 / 23.1 - 1 / 23.6
for ks in groups:
    step = 0.2 / max(visits[k][0][-1] for k in ks)
    f = np.arange(1 / 23.6, 1 / 23.1, step)
    z = sum(power(visits[k][0], f) for k in ks)
    other = np.array([sum(power(visits[k][0], a + f - f[0]) for k in ks).max() for a in np.r_[np.arange(1 / 60, 1 / 25, wide), np.arange(1 / 21.5, 1 / 9, wide)]])
    print(f"{visits[ks[0]][3]}: {len(ks)} visits, {sum(visits[k][2] for k in ks):.0f} s, {sum(len(visits[k][0]) for k in ks)} photons, highest power {z.max():.1f} at a period of {2 / f[z.argmax()]:.2f} s; "
          f"{len(other)} other windows: middle {np.median(other):.1f}, as high {(other >= z.max()).sum()}")

s = fits.getdata(f"{DATA}/srcs.fits.gz", 1)
row = s[np.hypot((s["RA"] - 150.7612) * 0.898, s["DEC"] + 26.143).argmin()]
a = fits.getdata(f"{DATA}/onaxis.arf")
E, dE = (a["ENERG_LO"] + a["ENERG_HI"]) / 2, a["ENERG_HI"] - a["ENERG_LO"]
rate = sum((float(row[f"EP_{k}_FLUX"]) / (hi - lo) / 1.602e-9 / E * a["SPECRESP"] * dE)[(E >= max(lo, 0.8)) & (E < min(hi, 4))].sum() for k, lo, hi in ((2, 0.5, 1), (3, 1, 2), (4, 2, 4.5)))
w, turn = [], np.radians(np.arange(0, 360, 5))
for q in fits.getdata(f"{DATA}/vign.fits", 1):
    if q["TIP_ANGLE"] <= 60:
        w.append(np.asarray(q["VIGNET"]).reshape(65, 113)[np.rint(abs(22 * np.sin(turn))).astype(int), np.rint(22 * np.cos(turn) + 64).astype(int)].mean())
print(f"June 2025's light would give NICER {rate:.3f} photons per second in the middle of its view, {rate * np.mean(w):.3f} at 3.7 arcminutes ({np.mean(w):.2f} of it)")
