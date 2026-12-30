"""Straight-line motion of each object from astrometry.csv, compared with objects.csv."""
import csv, math, os
here = os.path.dirname(os.path.abspath(__file__))
table = lambda name: list(csv.DictReader(open(os.path.join(here, name), encoding="utf-8")))


def fit(t, y, s):
    w = [1 / e ** 2 for e in s]
    sw = sum(w); mt = sum(a * b for a, b in zip(w, t)) / sw; my = sum(a * b for a, b in zip(w, y)) / sw
    sxx = sum(a * (b - mt) ** 2 for a, b in zip(w, t))
    rate = sum(a * (b - mt) * (c - my) for a, b, c in zip(w, t, y)) / sxx
    return rate, sxx ** -0.5, sum(a * (c - my - rate * (b - mt)) ** 2 for a, b, c in zip(w, t, y))


rows, total, dof = table("astrometry.csv"), 0.0, 0
print("object             east  north (arcsec/h)   objects.csv    positions")
for o in table("objects.csv"):
    r = [x for x in rows if x["object"] == o["object"]]
    ra0, dec0 = float(o["ra_deg"]), float(o["dec_deg"])
    t = [(float(x["mjd_utc"]) - float(o["epoch_mjd_utc"])) * 24 for x in r]
    e, ee, c1 = fit(t, [(float(x["ra_deg"]) - ra0) * 3600 * math.cos(math.radians(dec0)) for x in r], [float(x["sigma_ra_arcsec"]) for x in r])
    n, en, c2 = fit(t, [(float(x["dec_deg"]) - dec0) * 3600 for x in r], [float(x["sigma_dec_arcsec"]) for x in r])
    total += c1 + c2; dof += 2 * len(r) - 4
    pe, pn = float(o["motion_east_arcsec_h"]), float(o["motion_north_arcsec_h"])
    print(f"{o['object']:17s} {e:6.3f} {n:6.3f}  +-{max(ee, en):.3f}   {pe:6.3f} {pn:6.3f}   {len(r)}")
    assert abs(e - pe) < 5 * max(ee, .01) and abs(n - pn) < 5 * max(en, .01), o["object"]
print(f"scatter around straight motion: chi2 {total:.0f} for {dof} degrees of freedom")
