"""Is there a second eclipse halfway between the dips, as there would be if 1.468 days were the full period of two stars? Needs numpy, astropy.
Usage: python3 halfway.py CUTOUT_FOLDER      writes halfway.csv: for each cycle the light lost within 0.4 hours of halfway, in percent,
against a parabola through the light from 1.4 to 4 hours before and after."""
import csv, os, sys
import numpy as np
from second_survey import clock
from tess_photometry import light_curve, stars

r = stars()["3908"]; P, T0 = clock("TOI-3908"); out = []
for s in (49, 50, 76, 77):
    t, f = light_curve(f"{sys.argv[1]}/3908_s{s}.zip", float(r["ra"]), float(r["dec"])); n = np.floor((t - T0) / P); h = (t - T0 - (n + .5) * P) * 24
    for e in np.unique(n):
        i, o = (n == e) & (abs(h) < .4), (n == e) & (abs(h) > 1.4) & (abs(h) < 4)
        if i.sum() >= 2 and (h[o] < 0).sum() >= 6 and (h[o] > 0).sum() >= 6:
            out.append((s, int(e), f"{100 * (1 - np.mean(f[i] / np.polyval(np.polyfit(h[o], f[o], 2), h[i]))):.4f}"))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "halfway.csv"), "w", newline="") as g:
    w = csv.writer(g); w.writerow(["sector", "cycle", "light_lost_percent"]); w.writerows(out)
