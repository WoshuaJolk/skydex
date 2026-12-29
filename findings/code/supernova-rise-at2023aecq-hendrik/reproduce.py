"""Rebuilds the light curve and the age limits of AT 2023aecq from exposures.csv (one PSF fit per public JWST exposure).
Column names in the file: datei = file, detektor = detector, mjd_beginn = start (MJD), fluss_njy / fehler_njy = flux / error, verworfen = rejected."""
import csv, os
import numpy as np
rows = [r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "exposures.csv"))) if r["verworfen"] == "0"]
D = [(r["filter"], r["detektor"], float(r["mjd_beginn"]), float(r["fluss_njy"]), float(r["fehler_njy"])) for r in rows]
print("F182M, weighted mean per visit and detector (days since MJD 60242)")
q = sorted([d for d in D if d[0] == "F182M" and 60242 < d[2] < 60262], key=lambda d: d[2])
groups, last = [], None
for d in q:
    if last is None or d[2] - last > 0.12: groups.append([])
    groups[-1].append(d); last = d[2]
for g in groups:
    for det in sorted({d[1] for d in g}):
        x = [d for d in g if d[1] == det]; w = np.array([1 / d[4] ** 2 for d in x]); f = np.array([d[3] for d in x])
        e = max(np.median([d[4] for d in x]), f.std(ddof=1) if len(x) > 1 else 0) / len(x) ** 0.5
        print(f"  {np.mean([d[2] for d in x]) - 60242:7.3f}  {det}  {np.sum(w * f) / w.sum():6.0f} +/- {e:3.0f} nJy  ({len(x)} exposures)")
print("Age at the first F182M image, power law through the first 1.24 days")
P = np.array([(0.315, 82, 6, 0), (0.517, 141, 8, 1), (1.239, 269, 10, 1)])
for c in (0, 30, 60):
    y = P[:, 1] - c * P[:, 3]; T = np.arange(-6, 0.31, 0.01); X = []
    for t0 in T:
        best = 9e9
        for n in np.arange(0.4, 2.01, 0.05):
            m = (P[:, 0] - t0) ** n; A = (m * y / P[:, 2] ** 2).sum() / (m * m / P[:, 2] ** 2).sum()
            best = min(best, (((y - A * m) / P[:, 2]) ** 2).sum())
        X.append(best)
    k = T[np.array(X) < min(X) + 4]
    print(f"  assumed excess of detector B4 over B3: {c:2d} nJy -> {24 * (0.315 - k.max()):.0f} to {24 * (0.315 - k.min()):.0f} hours (2 sigma)")
