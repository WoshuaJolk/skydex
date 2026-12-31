#!/usr/bin/env python3
"""Which star do the lines in Gaia's spectra follow: a star of the eclipsing pair, or the third star?

Needs numpy. Downloads two EPOCH_SPECTRUM_RVS files (0.5 MB each) from the ESA Gaia archive, or reads
rvs_<source id>.csv from the folder given as argument. All spectra of a star are shifted by a trial
motion and added; 'gain' is how much better (chi2) the common spectrum then fits than with no motion.
Shuffled dates show what chance gives. About a minute.
"""
import csv, io, math, os, sys, urllib.request, zipfile
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
URL = ("https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&ID=Gaia+DR4+{}"
       "&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv")
C, J2017 = 299792.458, 2457936.5
# source id: name, eclipse period, wide orbit (period, eccentricity, periastron time, argument of periastron of the THIRD star)
# TIC 199632809: Gaia's table lists 348.17 deg, fixed only to within 180 deg; the eclipse clock (165 deg) picks 168.17.
STARS = {"1431986081247699200": ("TIC 199632809", 1.5980432, (1283.43, 0.4876, 576.98, 168.17)),
         "2254791692203484800": ("TIC 259168350", 1.4770131, (1293.52, 0.2732, -467.76, 163.92))}
SWING = {"TIC 199632809": 6.6, "TIC 259168350": 7.6}     # km/s, from the orbit on the sky (check_orbits.py)
SHIFTS = np.arange(-200, 201, 4.0)
GRID = np.arange(math.log(846.6), math.log(869.6), 3 / C)
G = np.exp(-0.5 * (np.arange(-6, 7) * 3 / 8.0) ** 2); G /= G.sum()


def load(sid):
    times = {r["transit_id"]: float(r["bjd"]) for r in csv.DictReader(open(os.path.join(HERE, "spectrum_times.csv")))}
    raw = open(os.path.join(sys.argv[1], f"rvs_{sid}.csv"), "rb").read() if len(sys.argv) > 1 else urllib.request.urlopen(URL.format(sid), timeout=120).read()
    t, Y, I = [], [], []
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        for name in sorted(z.namelist()):
            rows = [r for r in csv.DictReader(io.StringIO(z.read(name).decode())) if r["flux"] and r["flux_error"]]
            w, f, e = (np.array([float(r[k]) for r in rows]) for k in ("wavelength", "flux", "flux_error"))
            ok = np.isfinite(f) & (e > 0); w, f, e = w[ok], f[ok], e[ok]
            x = np.log(w); y = f - np.polyval(np.polyfit(x - x.mean(), f, 2), x - x.mean()); m = abs(f - np.median(f)) < 6 * e
            yb, ib = np.interp(GRID, x[m], y[m]), np.interp(GRID, x[m], 1 / e[m] ** 2)
            step = 3 / (np.median(np.diff(x)) * C)                    # grid points are not independent pixels
            t.append(times[rows[0]["transit_id"]])
            Y.append([np.interp(GRID + v / C, GRID, yb * ib) * step for v in SHIFTS]); I.append([np.interp(GRID + v / C, GRID, ib) * step for v in SHIFTS])
    return np.array(t), np.array(Y), np.array(I)


def wave(t, P, e, Tp, w):
    M = 2 * np.pi * (t - J2017 - Tp) / P; E = M.copy()
    for _ in range(50):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = 2 * np.arctan2(math.sqrt(1 + e) * np.sin(E / 2), math.sqrt(1 - e) * np.cos(E / 2)); w = math.radians(w)
    return np.cos(nu + w) + e * math.cos(w)


for sid, (name, P1, orbit) in STARS.items():
    t, Y, I = load(sid); n = np.arange(len(t))
    def fit(v):
        j = np.clip(np.rint((v + 200) / 4).astype(int), 0, len(SHIFTS) - 1)
        a, b = Y[n, j].sum(0), I[n, j].sum(0); s = np.convolve(a / b, G, "same")
        return float((2 * s * a - s * s * b).sum())
    o = wave(t, *orbit); ph = 2 * np.pi * t / P1; zero = fit(0 * t)
    K = np.arange(-24, 25, 2.0); g = np.array([fit(k * o) - zero for k in K])
    print(f"{name}: {len(t)} spectra, {t.min():.0f} to {t.max():.0f}")
    print("  along the wide orbit, K > 0 = third star, K < 0 = pair; gain:", ", ".join(f"{k:+.0f}: {x:.0f}" for k, x in zip(K, g) if k % 4 == 0))
    best = K[g.argmax()]
    q = np.polyfit(K[abs(K - best) <= 8], g[abs(K - best) <= 8], 2); print(f"  best swing {-q[1] / (2 * q[0]):+.1f} km/s, gain {g.max():.0f}")
    rng = np.random.default_rng(1); sh = [max(fit(k * o[p]) for k in K[::2]) - zero for p in (rng.permutation(len(t)) for _ in range(200))]
    print(f"  dates shuffled 200 times: largest gain {max(sh):.0f}")
    side = lambda w: fit(SWING[name] * w) - fit(-SWING[name] * w)
    real = side(o); sh = np.array([side(o[p]) for p in (rng.permutation(len(t)) for _ in range(1000))])
    print(f"  third star against pair at the expected {SWING[name]} km/s: chi2 {real:.0f} better; shuffled dates reach that in {np.mean(sh >= real):.1%} (scatter {sh.std():.0f})")
    print("  extra swing with the eclipse period (best phase):", ", ".join(f"{k}: {max(fit(best * o + k * np.sin(ph + a)) for a in np.arange(0, 6.28, 0.2)) - zero - g.max():.0f}" for k in (10, 20, 30, 50, 80, 120)))
