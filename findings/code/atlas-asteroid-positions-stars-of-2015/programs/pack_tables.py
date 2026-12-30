"""Small tables for the public pack: cells.csv (station, year, cell: number, middle east and north, mean time) and the size of the shift in 2026"""
import csv, sys, numpy as np
from exam_asteroids import pix, motions
z = dict(np.load(sys.argv[1])); k = ~np.isin(z["number"], np.unique(np.load(sys.argv[2])["number"])) & (np.hypot(z["dra"], z["dde"]) < 1500) & np.isin(z["code"], [b"T05", b"T08", b"M22", b"W68", b"R17", b"G96", b"F51", b"F52", b"V00", b"I41"]); z = {c: v[k] for c, v in z.items()}; c = pix(z["ra"], z["dec"]); M = motions(); yr = 2000 + (z["jd"] - 2451545) / 365.25; Y = np.floor(yr).astype(int); at = np.isin(z["code"], [b"T05", b"T08", b"M22", b"W68", b"R17"])
s = np.hypot(*M[c].T) * (yr - 2015.5); q = at & (Y == 2026); print("ATLAS 2026: positions", q.sum(), "shift middle %.0f mas, one in ten over %.0f, largest %.0f; mean east %.0f north %.0f" % (np.median(s[q]), np.percentile(s[q], 90), s[q].max(), (-M[c][q, 0] * (yr[q] - 2015.5)).mean(), (-M[c][q, 1] * (yr[q] - 2015.5)).mean()))
u, inv, n = np.unique(np.stack([np.unique(z["code"], return_inverse=True)[1], Y, c], 1), axis=0, return_inverse=True, return_counts=True); inv = inv.ravel(); o = np.argsort(inv, kind="stable"); e = np.cumsum(n); b = np.r_[0, e[:-1]]; codes = np.unique(z["code"]); w = csv.writer(open("pack/cells.csv", "w")); w.writerow(["station", "year", "cell", "positions", "mean_time", "east_mas", "north_mas"]); m = 0
for i in range(len(u)):
    if n[i] < 5: continue
    j = o[b[i]:e[i]]; w.writerow([codes[u[i, 0]].decode(), u[i, 1], u[i, 2], n[i], round(yr[j].mean(), 2), round(np.median(z["dra"][j]), 1), round(np.median(z["dde"][j]), 1)]); m += 1
print(m, "rows")
