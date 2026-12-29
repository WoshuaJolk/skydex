"""Distance of each object from astrometry.csv: position, motion and parallax, with Roman's own place, no orbit assumed.
The distance is from the barycentre of the Solar System. The pull of the Sun is left out: over 4.4 days it bends the path
by less than 0.001 arcsec. Rows with used_in_fit = 0 have no place (S/N under 3 there, or a fixed source at that place). Needs numpy only."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(open(os.path.join(H, "astrometry.csv"))) if r["used_in_fit"] == "1"]

def fit(R):
    f = lambda *k: np.array([[float(r[x]) for x in k] for r in R])
    t = f("mjd_utc")[:, 0]; p = f("ra_deg", "dec_deg"); s = f("sigma_ra_arcsec", "sigma_dec_arcsec"); s = np.hypot(s, 0.01)
    X = f("roman_x_au", "roman_y_au", "roman_z_au"); t0 = t.mean(); a, d = np.radians(p.mean(0))
    n = np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)]); e = np.array([-np.sin(a), np.cos(a), 0]); b = np.cross(n, e)
    ra, de = np.radians(p.T); u = np.stack([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)], 1)
    x, y = u @ e / (u @ n), u @ b / (u @ n); w = 206265 / s; dt = t - t0; g = 0.02
    for _ in range(30):                       # x = (A + A' dt - g X.e) / (1 - g X.n), g = 1/distance from the barycentre
        den = 1 - g * (X @ n); one, o = np.ones_like(dt), np.zeros_like(dt)
        M = np.concatenate([np.stack([one, dt, o, o, -(X @ e)], 1) / den[:, None] * w[:, :1], np.stack([o, o, one, dt, -(X @ b)], 1) / den[:, None] * w[:, 1:]])
        q = np.linalg.lstsq(M, np.concatenate([x * w[:, 0], y * w[:, 1]]), rcond=None)[0]; new = q[4]
        if abs(new - g) < 1e-10: break
        g = new
    r = M @ q - np.concatenate([x * w[:, 0], y * w[:, 1]]); c = np.linalg.inv(M.T @ M); chi = (r ** 2).sum() / (len(r) - 5)
    return 1 / g, np.sqrt(c[4, 4] * max(chi, 1)) / g ** 2, np.sqrt(chi), dt.max() - dt.min()

print("object   positions  arc(d)  distance(au)  error  scatter/expected  leaving out one day (au)")
for k in sorted({r["object"] for r in rows}):
    R = [r for r in rows if r["object"] == k]; D, E, c, arc = fit(R); day = sorted({r["time_utc"][:10] for r in R})
    L = [fit([r for r in R if r["time_utc"][:10] != x])[0] for x in day if len({r["time_utc"][:10] for r in R} - {x}) > 2]
    print(f"{k}  {len(R):5d}  {arc:9.2f}  {D:10.1f}  {E:7.1f}  {c:12.2f}      " + (f"{min(L):.1f}-{max(L):.1f}" if L else "-"))
