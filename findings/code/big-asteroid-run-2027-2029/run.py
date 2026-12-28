"""How unusual is the run of big close asteroids from August 2027 to April 2029?

Reads NASA JPL's list of close passes from 1900 to 2200 and writes big-close-asteroids.csv."""
import json
import urllib.request

import numpy as np
import pandas as pd

LD, AU = 384400., 149597870.7                       # Moon's average distance and the astronomical unit, km
URL = ("https://ssd-api.jpl.nasa.gov/cad.api?date-min=1900-01-01&date-max=2200-12-31"
       "&dist-max=0.0066&h-max=22.5&fullname=true&diameter=true&sort=date")
START, END = 2461624.0, 2462241.0                   # 7 August 2027 to 14 April 2029
WINDOW = 620.                                       # days
rng = np.random.default_rng(1)

with urllib.request.urlopen(URL, timeout=100) as f:
    j = json.load(f)
d = pd.DataFrame(j["data"], columns=j["fields"])
for c in ("dist", "dist_min", "dist_max", "h", "jd", "diameter"):
    d[c] = pd.to_numeric(d[c])
d["name"] = d.fullname.str.strip()
d["km"] = (d.dist * AU).round()
d["moon_distances"] = (d.km / LD).round(2)
d["measured"] = d.diameter.notna()
guess = 1329e3 / np.sqrt(0.14) * 10 ** (-d.h / 5)   # width if 14% of light is reflected
d["width_m"] = np.where(d.measured, d.diameter * 1000, guess).round(-1)


def luck(n, k, tries=400000):
    """How often k of n passes scattered at random over 301 years fall within one window."""
    t = np.sort(rng.random((tries, n)) * 301 * 365.25, axis=1)
    return (t[:, k - 1:] - t[:, :n - k + 1] < WINDOW).any(1).mean()


print("width >=  within  passes  in the run  best other 20 months  luck")
for width in (300, 340, 400, 500, 700):
    for limit in (1.05, 2.5):
        t = d[(d.width_m >= width) & (d.moon_distances < limit)].jd.values
        run = (t >= START) & (t <= END)
        rest = t[~run]
        other = max(((rest >= a) & (rest < a + WINDOW)).sum() for a in rest)
        print(f"{width:5d} m  {limit:4.2f} LD  {len(t):4d}  {run.sum():6d}  {other:14d}  {luck(len(t), run.sum()):18.3f}")
g = d[(d.width_m >= 340) & (d.moon_distances < 1.05)].sort_values("jd")
g = g[["name", "cd", "km", "moon_distances", "width_m", "measured", "h", "dist_min", "dist_max"]]
g.to_csv("big-close-asteroids.csv", index=False)
print(g.iloc[:, :7].to_string(index=False))
