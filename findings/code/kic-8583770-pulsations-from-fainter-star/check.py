"""Recomputes the numbers of the entry from the three tables beside it. Needs numpy. A second."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
r = 10 ** (-0.4 * (12.546731 - 10.2088995)); share = r / (1 + r); sep = -0.299
bright, comp = -share * sep, (1 - share) * sep
print("companion's share of the light %.3f; expected offset: bright star %+.3f, companion %+.3f pixel" % (share, bright, comp))
ok = True
O = rd("offsets.csv")
for f in sorted({o["frequency_per_day"] for o in O}, key=float):
    v = np.array([float(o["offset_pixel"]) for o in O if o["frequency_per_day"] == f]); a = np.mean([float(o["amplitude_ppm"]) for o in O if o["frequency_per_day"] == f])
    m, e = v.mean(), v.std(ddof=1) / len(v) ** .5
    print("%s per day, %3.0f ppm: offset %+.3f +/- %.3f pixel (%d quarters); from bright star %.1f sigma, from companion %.1f sigma" % (f, a, m, e, len(v), abs(m - bright) / e, abs(m - comp) / e))
    ok &= a < 50 or (abs(m - bright) / e > 4 and abs(m - comp) / e < 2)
K = rd("fake_signals.csv")
for n, x in (("bright star", bright), ("companion", comp)):
    v = np.array([float(o["offset_pixel"]) for o in K if o["placed_on"] == n]); print("fake signals on the %s: %+.3f +/- %.3f (%d)" % (n, v.mean(), v.std(ddof=1) / len(v) ** .5, len(v))); ok &= abs(v.mean() - x) < .02


def orbit(t, P=1631., e=.314, w=6.0 - np.pi, tp=2455710 - 2454833.):
    # Murphy et al. (2018). Their angle differs by half a turn from the "late is positive" sign used here
    M = 2 * np.pi * (t - tp) / P; E = M.copy()
    for _ in range(50): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return (np.cos(E) - e) * np.sin(w) + (1 - e * e) ** .5 * np.sin(E) * np.cos(w)


D = rd("delays.csv"); print("published orbit held, size free (published: 772 s)")
for f in sorted({d["frequency_per_day"] for d in D}, key=float):
    s = [d for d in D if d["frequency_per_day"] == f]; t = np.array([float(d["bkjd"]) for d in s]); k = 86400 / (2 * np.pi * float(f))
    y = -np.unwrap([float(d["phase_rad"]) for d in s]) * k; e = np.array([float(d["phase_err_rad"]) for d in s]) * k
    B = np.column_stack([np.ones(len(t)), (t - t.mean()) / 500, orbit(t)]) / e[:, None]; c, *_ = np.linalg.lstsq(B, y / e, rcond=None)
    x2 = ((y / e - B @ c) ** 2).sum(); c0, *_ = np.linalg.lstsq(B[:, :2], y / e, rcond=None); x0 = ((y / e - B[:, :2] @ c0) ** 2).sum()
    print("  %s per day: %5.0f +/- %2.0f s, chi-square %5.0f (%5.0f without an orbit), %d points" % (f, c[2], np.linalg.inv(B.T @ B)[2, 2] ** .5, x2, x0, len(t)))
    if f.startswith("12.9"): ok &= abs(c[2] - 772) < 50 and x2 < 40
print("least mass of the unseen partner (mass function 0.185):")
for m1 in (1.6, 2.0, 2.4, 3.813):
    lo, hi = 0, 20
    for _ in range(60):
        m = (lo + hi) / 2; lo, hi = (m, hi) if m ** 3 / (m1 + m) ** 2 < .185 else (lo, m)
    print("  pulsating star %.2f Suns: %.2f Suns" % (m1, m))
print("PASS" if ok else "FAIL"); raise SystemExit(not ok)
