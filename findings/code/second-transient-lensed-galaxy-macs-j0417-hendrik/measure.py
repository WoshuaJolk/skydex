"""Extra light at the position in each Hubble visit. Needs only Python."""
import csv
import math
import os
from statistics import mean, median, stdev
here = os.path.dirname(os.path.abspath(__file__))
img = {}
for line in open(os.path.join(here, "cutouts.csv")):
    if line[0] in "#d":
        continue
    v = line.split(",")
    img.setdefault(v[1], []).append([float(x) for x in v[3:]])
ep = list(csv.DictReader(open(os.path.join(here, "epochs.csv"))))
ref = {e["mjd"]: e["used_as_reference"] == "1" for e in ep}
N = 41
dist = lambda i, j: 0.065 * math.hypot(i - 20, j - 20)
key = {e["mjd"]: next(k for k in img if abs(float(k) - float(e["mjd"])) < 0.006) for e in ep}


def aperture(d):
    ring = median(d[i][j] for i in range(N) for j in range(N) if 0.7 < dist(i, j) < 1.2)
    inside = [d[i][j] for i in range(N) for j in range(N) if dist(i, j) < 0.26]
    return sum(inside) - ring * len(inside)


for e in ep:
    use = [key[m] for m in key if ref[m] and m != e["mjd"]]
    d = [[img[key[e["mjd"]]][i][j] - mean(img[k][i][j] for k in use) for j in range(N)] for i in range(N)]
    f, s = aperture(d), float(e["error_njy"])
    print(f"{e['date']}: {f:.0f} +- {s:.0f} nJy ({f / s:.1f} sigma)" + (", reference visit" if ref[e["mjd"]] else ""))
