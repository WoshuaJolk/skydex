"""Distance and perihelion limits for R1400-S059 from astrometry.csv.
Free linear fit: position, motion and 1/distance; no bound orbit assumed. Needs numpy, pandas, astropy."""
import pathlib
import astropy.units as u
import numpy as np
import pandas as pd
from astropy.coordinates import get_body_barycentric
from astropy.time import Time

AS, GM = 206264.806, 0.01720209895**2
t = pd.read_csv(pathlib.Path(__file__).parent / "astrometry.csv")


def fit(s):
    T = Time(s.mjd_utc.values, format="mjd", scale="utc")
    O = s[["roman_x_au", "roman_y_au", "roman_z_au"]].values
    sun = get_body_barycentric("sun", T).xyz.to_value(u.au).T.mean(0)
    dt = T.mjd - T.mjd.mean()
    a, d = np.radians(s.ra_deg.mean()), np.radians(s.dec_deg.mean())
    los = np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])
    e = np.array([-np.sin(a), np.cos(a), 0]); n = np.cross(los, e)
    r, q = np.radians(s.ra_deg.values), np.radians(s.dec_deg.values)
    w = np.c_[np.cos(q) * np.cos(r), np.cos(q) * np.sin(r), np.sin(q)]
    x, y = w @ e / (w @ los) * AS, w @ n / (w @ los) * AS
    Om = O.mean(0); pe, pn = (O - Om) @ e * AS, (O - Om) @ n * AS
    z, o, W = np.zeros(len(s)), np.ones(len(s)), 1 / np.r_[s.sigma_arcsec, s.sigma_arcsec]
    A = np.r_[np.c_[o, z, dt, z, -pe], np.c_[z, o, z, dt, -pn]]; b = np.r_[x, y]
    c = np.linalg.lstsq(A * W[:, None], b * W, rcond=None)[0]
    C = np.linalg.inv((A * W[:, None]).T @ (A * W[:, None])); res = b - A @ c
    return c, C, los, e, n, Om - sun, res, ((res * W) ** 2).sum() / (2 * len(s) - 5)


def helio(c, los, R):
    return np.linalg.norm(los / c[4] + R)


rng = np.random.default_rng(1)
for name, s in t.groupby("object"):
    c, C, los, e, n, R, res, chi = fit(s)
    S = rng.multivariate_normal(c, C, 20000); D = 1 / S[:, 4]
    r = D[:, None] * los + R; rm = np.linalg.norm(r, axis=1)
    vt = (S[:, 2] / AS * D)[:, None] * e + (S[:, 3] / AS * D)[:, None] * n
    room = 2 * GM / rm - (vt**2).sum(1); ok = room > 0; Q = []
    for f in np.linspace(-0.999, 0.999, 81):  # every bound line-of-sight speed
        v = vt + (f * np.sqrt(np.clip(room, 0, None)))[:, None] * los
        h = np.linalg.norm(np.cross(r, v), axis=1); E = (v**2).sum(1) / 2 - GM / rm; sma = -GM / 2 / E
        Q.append(sma * (1 - np.sqrt(np.clip(1 - h * h / GM / sma, 0, None))))
    Q = np.array(Q)[:, ok]; day = s.mjd_utc.astype(int)
    p = lambda v: "%.1f (95%% %.1f-%.1f)" % (np.median(v), *np.percentile(v, [2.5, 97.5]))
    N = len(s); rr = np.hypot(res[:N], res[N:])
    print(f"{name}: {N} exposures, arc {np.ptp(s.mjd_utc):.2f} d, rms {1000*np.sqrt((rr**2).mean()):.0f} mas, reduced chi2 {chi:.2f}")
    print("  heliocentric distance au:", p(rm))
    print("  leave one day out au:", ", ".join(f"{helio(fit(s[day != k])[0], los, R):.1f}" for k in sorted(set(day))))
    print("  smallest perihelion allowed if bound, au:", p(Q.min(0)), "| largest", p(Q.max(0)))

# Prediction test: fit only detections in the original table (roman-1400-xmm-lss-tnos), predict the rest.
s = t[t.object == "R1400-S059"].reset_index(drop=True); old = s[s.in_parent]
c, C, los, e, n, R, res, chi = fit(old)
print(f"original detections only: {len(old)}, distance {helio(c, los, R):.1f} au")
Om = old[["roman_x_au", "roman_y_au", "roman_z_au"]].values.mean(0)
a, d = np.radians(old.ra_deg.mean()), np.radians(old.dec_deg.mean())
for r in s[~s.in_parent].itertuples():
    w = np.array([np.cos(np.radians(r.dec_deg)) * np.cos(np.radians(r.ra_deg)), np.cos(np.radians(r.dec_deg)) * np.sin(np.radians(r.ra_deg)), np.sin(np.radians(r.dec_deg))])
    dt = r.mjd_utc - old.mjd_utc.mean(); o = np.array([r.roman_x_au, r.roman_y_au, r.roman_z_au]) - Om
    jx = np.array([1, 0, dt, 0, -(o @ e) * AS]); jy = np.array([0, 1, 0, dt, -(o @ n) * AS])
    dx, dy = w @ e / (w @ los) * AS - jx @ c, w @ n / (w @ los) * AS - jy @ c
    print(f"  MJD {r.mjd_utc:.3f}: offset {np.hypot(dx, dy):.3f} arcsec, predicted 1-sigma {np.hypot((jx @ C @ jx)**.5, (jy @ C @ jy)**.5):.3f}")
