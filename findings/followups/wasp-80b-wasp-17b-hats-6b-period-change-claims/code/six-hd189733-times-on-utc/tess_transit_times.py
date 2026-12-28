"""Mid-transit times of HD 189733 b in TESS sectors 41, 54 and 81, and a test with shifted transits.
Usage: python tess_transit_times.py FOLDER   (needs numpy, scipy, astropy, batman-package)
FOLDER holds the public SPOC 2-minute files of TIC 256364928 (MAST), any names ending in .fits. Writes tess_times.csv."""
import csv, glob, os, sys
import batman, numpy as np
from astropy.io import fits
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); DAY = 86400.
P, T0, T14 = 2.21857490, 2453955.5256, 0.0760     # days; a start only, the times are free
HALF, TEX = 0.115, 120 / DAY

def shape(x, k, a, b, q1, q2):
    p = batman.TransitParams(); p.t0 = 0; p.per = P; p.rp = k; p.a = a; p.inc = np.degrees(np.arccos(b / a)); p.ecc = 0; p.w = 90
    p.limb_dark = "quadratic"; p.u = [2 * q1**.5 * q2, q1**.5 * (1 - 2 * q2)]
    o = np.argsort(x); y = np.empty(len(x)); y[o] = batman.TransitModel(p, x[o], supersample_factor=7, exp_time=TEX).light_curve(p); return y

def residual(t, y, dt, s, sg):                     # straight baseline solved exactly, for one transit
    m = shape(t - dt, *s); A = np.column_stack([m, m * t]); c = np.linalg.lstsq(A, y, rcond=None)[0]; return (y - A @ c) / sg

def one(t, y, s, sg):                              # time (s) and error (s) of one transit, shape fixed
    ok = np.ones(len(t), bool)
    for _ in range(3):
        f = least_squares(lambda p: residual(t[ok], y[ok], p[0] / DAY, s, sg), [0.], x_scale=5.)
        r = residual(t, y, f.x[0] / DAY, s, sg); ok = abs(r) < 4.5 * max(1, np.std(r[ok]))
    r = r[ok]; e = 1 / np.sqrt((f.jac**2).sum()) * max(1, np.std(r))
    b = [np.mean(r[i:i + 8]) for i in range(0, len(r) - 7, 8)]; return f.x[0], e * max(1, np.std(b) * 8**.5 / np.std(r))   # slow noise

if __name__ == "__main__":
    out = []
    for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.fits"))):
        with fits.open(f) as h:
            assert h[1].header["TIMESYS"] == "TDB"; d = h[1].data; sec = h[0].header["SECTOR"]
            k = (d["QUALITY"] == 0) & np.isfinite(d["PDCSAP_FLUX"]) & np.isfinite(d["TIME"])
            t = d["TIME"][k].astype(float) + 2457000; y = d["PDCSAP_FLUX"][k].astype(float); t0 = T0
        y /= np.median(y); n = np.round((t - t0) / P); x = t - t0 - n * P; W = []
        for i in np.unique(n):
            k = (n == i) & (abs(x) < HALF); oot = k & (abs(x) > T14 / 2 + .004)
            if k.sum() < .93 * 2 * HALF / TEX or (oot & (x < 0)).sum() < 30 or (oot & (x > 0)).sum() < 30: continue
            W.append((int(i), x[k], y[k]))
        sg = np.median([np.median(abs(np.diff(b))) * 1.4826 / 2**.5 for _, a, b in W])
        def joint(p): return np.concatenate([np.clip(residual(a, b, p[5 + j] / DAY, p[:5], sg), -6, 6) for j, (_, a, b) in enumerate(W)])
        s = least_squares(joint, [.155, 8.9, .66, .3, .3] + [0.] * len(W), x_scale=[.001, .1, .02, .1, .1] + [5.] * len(W),
                          bounds=([.1, 6, .3, .01, .01] + [-900] * len(W), [.2, 12, .85, 1, 1] + [900] * len(W))).x[:5]
        r = np.array([one(a, b, s, sg) for _, a, b in W])
        # test: the same transits moved by +60 s must come back 60 s later
        q = np.array([one(a, b * shape(a - (c + 60) / DAY, *s) / shape(a - c / DAY, *s), s, sg)[0] - c for (_, a, b), (c, _) in zip(W, r)])
        w = r[:, 1]**-2; m = (r[:, 0] * w).sum() / w.sum(); chi = ((r[:, 0] - m)**2 * w).sum() / (len(W) - 1); e = w.sum()**-.5 * max(1, chi**.5)
        print(f"sector {sec}: {len(W)} transits, shape {s.round(3)}, scatter/error {chi**.5:.2f}, moved by 60 s and found {q.mean():.2f} s")
        for (i, _, _), (c, ec) in zip(W, r): out.append([sec, i, f"{t0 + i * P + c / DAY:.6f}", f"{ec:.1f}"]); print("  ", *out[-1], f"{c:+.1f}")
        print(f"   mean offset {m:+.2f} +- {e:.2f} s")
    with open(os.path.join(HERE, "tess_times.csv"), "w") as g:
        g.write("sector,cycle,bjd_tdb,err_s\n"); [g.write(",".join(map(str, o)) + "\n") for o in out]
