"""Is the star 8.8 arcsec from Gaia DR4 5703765158055858944 a wide companion?  Two counts from Gaia DR4 stars within 0.6 deg, G < 18.5.

similar_stars.csv: field stars whose proper motion is within 2 mas/yr of the orbit's centre-of-mass motion (the neighbour itself left out).
close_pairs.csv:   pairs of field stars closer than 120 arcsec with G < 17.5 and 16.5-18.5, RUWE < 1.4, parallaxes within 2 sigma and motions within 0.6 mas/yr.
Run:  python3 wide_pair.py      (needs numpy and pandas; reads results.json; prints the counts and writes wide_pair.json)"""
import json
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
SEPARATION, RADIUS = 8.76, 0.6 * 3600                                  # arcsec
N = dict(motion=(-4.2017, 3.0351), motion_error=0.016, parallax=0.337, parallax_error=0.0324)

m = json.loads((HERE / "results.json").read_text())["all_posterior"]["centre_of_mass_motion"]; mean = np.array([m["east"], m["north"]]); err = np.array([m["east_err"], m["north_err"]])
chi2 = lambda e, n, s: (e - mean[0]) ** 2 / (err[0] ** 2 + s ** 2) + (n - mean[1]) ** 2 / (err[1] ** 2 + s ** 2)
own = float(chi2(*N["motion"], N["motion_error"])); out = dict(difference_mas_yr=float(np.hypot(*(np.array(N["motion"]) - mean))), chi2_of_motion=own)

# 1. An unrelated star: how many field stars match 5703's motion as well, scaled to the area inside 8.76 arcsec
s = pd.read_csv(HERE / "similar_stars.csv"); x = chi2(s.pmra, s.pmdec, s.pm_error); fits = np.abs(s.parallax - .388) < 2 * np.hypot(s.parallax_error, .048)
for lab, lim in (("as_close_in_motion", own), ("motion_chi2_below_6", 6.0)):
    k = x < lim; out["expected_by_chance_" + lab] = dict(stars=int(k.sum()), stars_with_fitting_parallax=int((k & fits).sum()), expected=float(k.sum() * (SEPARATION / RADIUS) ** 2), expected_with_fitting_parallax=float((k & fits).sum() * (SEPARATION / RADIUS) ** 2))

# 2. Ordinary pairs: the share that is real, from the excess over the density of pairs 30-120 arcsec apart
p = pd.read_csv(HERE / "close_pairs.csv"); area = lambda a, b: b * b - a * a; rows = []
for tol in (.15, .20, .25):
    base = p.motion_difference < np.hypot(tol, 1.5 * p.motion_error); far = base & p.separation_arcsec.between(30, 120)
    for lab, cut in (("any distance", base), ("bright star 1.8-5 kpc away", base & p.parallax_bright.between(.2, .55)), ("same, moving 3-8 mas/yr", base & p.parallax_bright.between(.2, .55) & p.motion_bright.between(3, 8))):
        chance = (cut & far).sum() / area(30, 120)
        for a, b in ((5, 8.8), (5, 13)):
            n = int((cut & p.separation_arcsec.between(a, b)).sum()); c = float(chance * area(a, b)); rows.append(dict(motion_tolerance=tol, pairs=lab, separation="%g-%g arcsec" % (a, b), found=n, by_chance=c, share_real=max(0., 1 - c / n) if n else 0.))
out["pairs"] = rows; share = np.array([r["share_real"] for r in rows]); out["share_real_median"] = float(np.median(share)); out["share_real_range"] = [float(share.min()), float(share.max())]
out = json.loads(json.dumps(out), parse_float=lambda v: float("%.4g" % float(v))); (HERE / "wide_pair.json").write_text(json.dumps(out, indent=1) + "\n", newline="\n"); print(json.dumps(out, indent=1))
