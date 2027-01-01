#!/usr/bin/env python3
"""Photon-level audit of "Swift J1922.7-1716 is a pulsar" (finding swift-j1922-443-hz-pulsar).

    python3 findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/audit.py CACHE_FOLDER

Downloads about 160 MB of public NICER and RXTE files into CACHE_FOLDER on the first run and keeps about 200 MB of working files there,
prints every number quoted in the follow-up, and writes amplitude.csv, flare.csv, scan_half_b.csv, position.csv and doppler.csv next to this script.
Needs numpy, scipy, numba, astropy (with pyerfa), jplephem and naif-de440. About 8 minutes on two cores.
"""
import csv, json, sys
from pathlib import Path
import numpy as np
from scipy import stats
from scipy.optimize import minimize
from astropy.coordinates import SkyCoord
import astropy.units as u

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import photons as H
import timing as T

PARENT = HERE.parents[3] / "code" / "swift-j1922-443-hz-pulsar" / "j1922_result.json"
CACHE = Path(sys.argv[1])
CACHE.mkdir(parents=True, exist_ok=True)
if not (CACHE / "nicer.npz").exists():
    H.nicer(CACHE)
if not (CACHE / "rxte.npz").exists():
    H.rxte(CACHE)
z = np.load(CACHE / "nicer.npz")
N = {k: z[k] for k in z.files}
REF = N["ref"].sum()
R = json.loads(PARENT.read_text())
QF = np.array([R["spin_hz"], R["period_s"], R["asini_ls"], (R["tasc_mjd_tdb"] - T.REF_MJD) * 86400])
one = lambda F, n: 2 * abs(F.sum()) ** 2 / n.sum()


def head(text):
    print(f"\n== {text}", flush=True)


def save(name, header, rows):
    with open(HERE / name, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


# ------------------------------------------------------------------ 1. the flare
head("1. The bright event of 7 April 2024")
mon = T.monitors(CACHE, sorted(set(N["obs"].tolist())))
day = N["obs"] == 7204180115
t, pi = N["t"][day], N["pi"][day]
rows, step = [], 20.0
for a, b in N["gti"][N["gobs"] == 7204180115]:
    for x in np.arange(a, b - step / 2, step):
        s = (t >= x) & (t < x + step)
        m = (mon[:, 0] >= x) & (mon[:, 0] < x + step)
        rows.append((REF + (x + step / 2) / 86400, ((pi[s] >= 50) & (pi[s] <= 1000)).sum() / step, ((pi[s] >= 1200) & (pi[s] < 1500)).sum() / step, *np.nanmean(mon[m][:, [1, 3, 4]], 0)))
rows = np.array(rows)
save("flare.csv", ["mjd_tt", "rate_0p5_10_kev", "rate_12_15_kev", "overshoots_per_detector", "cutoff_rigidity", "station_latitude"], [[f"{r[0]:.5f}"] + [f"{v:.2f}" for v in r[1:]] for r in rows])
peak, quiet = rows[:, 2] > 100, rows[:, 2] < 0.3
print(f"12-15 keV rate: up to {rows[:, 2].max():.0f} /s in the event, {rows[quiet, 2].mean():.2f} /s in quiet time of the same day")
print(f"overshoots per detector: up to {rows[:, 3].max():.0f} /s against {rows[quiet, 3].mean():.1f}; cutoff rigidity in the event {rows[peak, 4].min():.2f}-{rows[peak, 4].max():.2f} GeV/c; station latitude {rows[peak, 5].min():.1f} to {rows[peak, 5].max():.1f}")
i1, i2 = np.argmax(rows[:, 1]), np.flatnonzero(rows[:, 0] > 60407.8)[0] + np.argmax(rows[rows[:, 0] > 60407.8, 1])
print(f"two peaks: MJD {rows[i1, 0]:.4f} ({rows[i1, 1]:.0f} /s) and {rows[i2, 0]:.4f} ({rows[i2, 1]:.0f} /s), {(rows[i2, 0] - rows[i1, 0]) * 24:.2f} h apart = {(rows[i2, 0] - rows[i1, 0]) * 1440 / 92.9:.2f} station orbits")
hot = np.zeros(len(t), bool)
for r in rows[peak]:
    hot |= abs(t - (r[0] - REF) * 86400) < step / 2
src = (N["obs"] > 7204180100) & (N["obs"] < 7204180110)
for name, p in (("event", pi[hot]), ("star, 1-24 March", N["pi"][src])):
    a, b = ((p >= 195) & (p < 215)).sum(), ((p >= 235) & (p < 255)).sum()
    print(f"  counts at 2.35-2.55 keV over 1.95-2.15 keV (gold edge of the mirrors between them), {name}: {b / a:.3f} +- {b / a * np.sqrt(1 / a + 1 / b):.3f}")

# ------------------------------------------------------------------ 2. the finding's own selection
head("2. The finding's selection, with our photon times")


def their_pieces():
    """Its rule: pieces up to 600 s, seconds above 1.8 times the piece's median cut. Returns the pieces."""
    s = (N["pi"] >= 50) & (N["pi"] <= 1000)
    tt, ref = N["t"][s], (T.REF_MJD - REF) * 86400
    x, obs = (tt - ref) + N["corr"][s], N["obs"][s]
    X, L, O, S = [], [], [], []
    for a, b in N["gti"]:
        k = max(1, int(np.ceil((b - a) / 600)))
        for q in range(k):
            c, d = a + (b - a) * q / k, a + (b - a) * (q + 1) / k
            i, j = np.searchsorted(tt, [c, d])
            if d - c < 60 or j - i < 100:
                continue
            sec = (tt[i:j] - c).astype(int)
            n = np.bincount(sec)
            m = np.median(n)
            bad = n > max(1.8 * m, m + 8 * np.sqrt(m + 2))
            keep = ~(np.convolve(bad, np.ones(5), "same") > 0)[sec] if bad.any() else np.ones(j - i, bool)
            if keep.sum() >= 100:
                X.append(x[i:j][keep]); L.append(d - c); O.append(obs[i]); S.append(c)
    p = object.__new__(T.Pieces)
    p.x, p.ofs = np.concatenate(X), np.r_[0, np.cumsum([len(q) for q in X])]
    p.n, p.t, p.len, p.obs, p.start = np.diff(p.ofs).astype(float), np.array([q.mean() for q in X]), np.array(L), np.array(O), np.array(S)
    p.lever, p.rate = np.zeros((len(X), 3)), p.n / p.len
    return p


pt = their_pieces()
outb = pt.pick(T.REF_MJD + pt.t / 86400 < 60425)
F = T.sums(outb, QF)
print(f"{len(pt.n)} pieces, {pt.n.sum():.0f} events (finding: 87 and 1410907); outburst power at its ephemeris {one(F, outb.n):.1f} (finding {R['Z2']:.1f})")
hi = outb.rate > 95
print(f"pieces above 95 /s: {hi.sum()}, all from observation {set(outb.obs[hi].tolist())}, {outb.n[hi].sum():.0f} events; without them the power is {one(F[~hi], outb.n[~hi]):.1f} (predicted 435)")

# ------------------------------------------------------------------ 3. our selection, blind halves
head("3. Blind search in each half (flares and light leaks removed)")
good = T.screened(N, mon)
P = T.Pieces(N, good)
mjd = T.REF_MJD + P.t / 86400
out, late = P.pick(mjd < 60425), P.pick(mjd >= 60425)
print(f"good time {np.diff(N['gti'], axis=1).sum():.0f} s, kept {np.diff(good, axis=1).sum():.0f} s; outburst {len(out.n)} pieces, {out.n.sum():.0f} events, {out.len.sum():.0f} s; later {late.n.sum():.0f} events, {late.len.sum():.0f} s")
names = np.unique(out.obs)
A = np.isin(out.obs, names[::2])
halves = {"A": out.pick(A), "B": out.pick(~A)}
found = {}
for h, p in halves.items():
    other = halves["B" if h == "A" else "A"]
    e, q, trials = T.search(p, 442.95, 443.17)
    print(f"half {h}: {trials:.1e} orbits tried; best P = {q[1]:.1f} s, f = {q[0]:.4f} Hz, summed power {e + 2 * len(p.n):.0f} for {2 * len(p.n)}, log10 p = {T.tail(e + 2 * len(p.n), 2 * len(p.n)) + np.log10(trials):.1f} after trials")
    # climb from the scan's best orbit at each of the strongest separate periods, keep the highest
    fr, Q = T.spectra(p, 442.95 - .043, 443.17 + .043)
    t0 = p.t.min()
    nus = np.arange(1 / 60000, 1 / 1500, 0.15 / np.ptp(p.t))
    S = T._scan(Q, p.t - t0, fr[0], fr[1] - fr[0], nus, np.arange(12) * T.TAU / 12, np.arange(0, .0401, .0025), np.arange(442.95, 443.17, 1 / 900))
    if h == "B":
        edge = np.geomspace(1500, 60000, 701)
        cell = np.digitize(1 / nus, edge) - 1
        save("scan_half_b.csv", ["orbital_period_s", "highest_excess_power"], [[f"{1 / nus[cell == c][S[cell == c, 0].argmax()]:.1f}", f"{S[cell == c, 0].max():.1f}"] for c in range(700) if (cell == c).any()])
    peaks = []
    for i in np.argsort(-S[:, 0]):
        if all(abs(nus[i] - v) > 3 / np.ptp(p.t) for v, _ in peaks):
            per = 1 / nus[i]
            peaks.append((nus[i], (S[i, 3], per, S[i, 2] * per / T.TAU / S[i, 3], t0 - (S[i, 1] - np.pi) / T.TAU * per)))
        if len(peaks) == 8:
            break
    fits = sorted((T.polish(p, q_, 4) for _, q_ in peaks), key=lambda v: -v[1])
    q, e = fits[0]
    found[h] = q
    s = T.powers(other, q).sum()
    print(f"  after climbing from its 8 best periods: P = {q[1]:.2f} s, f = {q[0]:.5f} Hz, A = {1e3 * q[2]:.1f} light-ms, excess {e:.0f} (next period {fits[1][1]:.0f})")
    print(f"  the other half, nothing fitted: {s:.0f} for {len(other.n)} pieces (noise {2 * len(other.n)}), log10 p = {T.tail(s, 2 * len(other.n)):.1f}")
rng = np.random.default_rng(12)
ctl = [T.search(halves["B"], f - .11, f + .11)[0] for f in 443.06 + rng.uniform(1, 40, 10) * rng.choice([-1, 1], 10)]
print(f"same blind search of half B around 10 other frequencies: excess {min(ctl):.0f} to {max(ctl):.0f}")

# ------------------------------------------------------------------ 4. phase connection
head("4. One phase for the whole outburst, starting from the blind orbit")
q, _ = T.polish(out, found["B"])
q = T.join(out, q)
q, z1, _ = T.solve(out, q)
q[3] += round((QF[3] - q[3]) / q[1]) * q[1]
amp = np.sqrt(2 * (z1 - 2) / out.n.sum())
sim = T.simulate(out, q, amp, 400)
err = sim[:, :4].std(0)
off = sim[:, :4].mean(0)
print(f"f = {q[0]:.9f} +- {err[0]:.1e} Hz, P = {q[1]:.4f} +- {err[1]:.4f} s, A = {1e3 * q[2]:.3f} +- {1e3 * err[2]:.3f} light-ms, Tasc = MJD {T.REF_MJD + q[3] / 86400:.6f} +- {err[3]:.2f} s")
print("ours minus the finding, in our errors:", np.round((q - QF) / err, 2).tolist(), "; bias of refitted made-up data, in errors:", np.round(off / err, 2).tolist())
print(f"power {z1:.1f}, semi-amplitude {100 * amp:.2f} %, second harmonic {one(T.sums(out, q, 2.0), out.n):.1f}, half frequency {one(T.sums(out, [q[0] / 2, *q[1:]]), out.n):.1f}")
print("finding's errors over ours (f, P, A, Tasc):", np.round(np.array([R['spin_err'], R['period_err'], R['asini_err'], R['tasc_err_s']]) / err, 2).tolist())
F = T.sums(out, q)
g = np.r_[0, np.cumsum(np.diff(out.t) > 30000)]
S = np.array([F[g == j].sum() for j in range(g.max() + 1)]) * np.exp(-1j * np.angle(F.sum()))
ng = np.bincount(g, out.n)
strong = 2 * np.abs(S) ** 2 / ng > 9
turns, sig = np.angle(S) / T.TAU, 1 / (T.TAU * amp / 2 * np.sqrt(2 * ng))
chi, dof = ((turns[strong] / sig[strong]) ** 2).sum(), int(strong.sum()) - 5
print(f"daily phases: chi2 {chi:.1f} for {dof}, p = {stats.chi2.sf(chi, dof):.3f}: scatter {np.sqrt(chi / dof):.1f} times photon noise, so the errors above should be multiplied by that")
sm = T.simulate(out, q, amp, 4000, ("ecc",))
_, ze, xe = T.solve(out, q, ("ecc",))
c0 = ((xe / sm[:, 4:6].std(0)) ** 2).sum()
cs = ((sm[:, 4:6] / sm[:, 4:6].std(0)) ** 2).sum(1)
print(f"eccentricity if free {np.hypot(*xe):.4f} +- {sm[:, 4:6].std():.4f}; made-up circular orbits do as well {100 * np.mean(cs >= c0):.2f} % of the time, {100 * np.mean(cs >= c0 / (chi / dof)):.1f} % with the errors scaled")
sf = T.simulate(out, q, amp, 400, ("fdot",))
_, zf, xf = T.solve(out, q, ("fdot",))
print(f"spin change if free {xf[0]:.1e} +- {sf[:, 4].std():.1e} Hz/s, power +{zf - z1:.1f}")
for lo_ov, lo_h in ((5.0, 10.0), (1.5, 2.0), (1.0, 1.0)):
    v = T.Pieces(N, T.screened(N, mon, over=lo_ov, hard=lo_h))
    v = v.pick(T.REF_MJD + v.t / 86400 < 60425)
    print(f"  screen: overshoots < {lo_ov}, 12-15 keV < {lo_h} /s: {v.n.sum():.0f} events, power at our ephemeris {one(T.sums(v, q), v.n):.1f}")

# ------------------------------------------------------------------ 5. amplitude by day, brightness and energy
head("5. Pulse strength without the flare")
a0 = np.angle(F.sum())
proj = (F * np.exp(-1j * a0)).real
rows = []
for j in range(g.max() + 1):
    s = g == j
    rows.append((T.REF_MJD + (out.t * out.n)[s].sum() / out.n[s].sum() / 86400, 200 * proj[s].sum() / out.n[s].sum(), 100 * np.sqrt(2 / out.n[s].sum()), out.n[s].sum(), out.n[s].sum() / out.len[s].sum()))
D = np.array(rows)
mean = (D[:, 1] / D[:, 2] ** 2).sum() / (1 / D[:, 2] ** 2).sum()
c2 = (((D[:, 1] - mean) / D[:, 2]) ** 2).sum()
print(f"by day: mean {mean:.2f} %, chi2 {c2:.1f} for {len(D) - 1}, p = {stats.chi2.sf(c2, len(D) - 1):.2f}")
apr = D[abs(D[:, 0] - 60407.75) < 0.3]
print("7 April, flare removed:", [f"MJD {r[0]:.2f}: {r[1]:.2f} +- {r[2]:.2f} % of {r[3]:.0f} events" for r in apr])
edges = [0, 30, 45, 55, 65, 75, 200]
B = []
for a, b in zip(edges[:-1], edges[1:]):
    s = (out.rate >= a) & (out.rate < b)
    B.append((out.n[s].sum() / out.len[s].sum(), 2 * proj[s].sum() / out.len[s].sum(), np.sqrt(2 * out.n[s].sum()) / out.len[s].sum(), out.n[s].sum()))
B = np.array(B)
print("by brightness (rate, pulsed rate, error):", [tuple(np.round(r[:3], 2).tolist()) for r in B])
slope = (B[:, 1] * B[:, 0] / B[:, 2] ** 2).sum() / (B[:, 0] ** 2 / B[:, 2] ** 2).sum()
print(f"  pulsed rate = {100 * slope:.2f} % of the rate: chi2 {(((B[:, 1] - slope * B[:, 0]) / B[:, 2]) ** 2).sum():.1f} for {len(B) - 1}; a constant pulsed rate: chi2 {(((B[:, 1] - (B[:, 1] / B[:, 2] ** 2).sum() / (1 / B[:, 2] ** 2).sum()) / B[:, 2]) ** 2).sum():.1f}")
hp = outb.pick(hi)
hs = (T.sums(hp, q) * np.exp(-1j * a0)).real.sum()
save("amplitude.csv", ["rate_per_s", "pulsed_rate_per_s", "error_per_s", "events", "group"],
     [[f"{r[0]:.2f}", f"{r[1]:.3f}", f"{r[2]:.3f}", f"{r[3]:.0f}", "Star, flares removed"] for r in B]
     + [[f"{hp.n.sum() / hp.len.sum():.2f}", f"{2 * hs / hp.len.sum():.3f}", f"{np.sqrt(2 * hp.n.sum()) / hp.len.sum():.3f}", f"{hp.n.sum():.0f}", "Flare data the finding kept"]])
print(f"flare data the finding kept: {hp.n.sum():.0f} events, pulsed rate {2 * hs / hp.len.sum():.2f} +- {np.sqrt(2 * hp.n.sum()) / hp.len.sum():.2f} /s")
for lo, hi_ in ((30, 80), (80, 120), (120, 160), (160, 220), (220, 350), (350, 700)):
    v = T.Pieces(N, good, lo, hi_, nmin=5)
    v = v.pick(T.REF_MJD + v.t / 86400 < 60425)
    print(f"  {lo / 100:.1f}-{hi_ / 100:.1f} keV: {200 * abs(T.sums(v, q).sum()) / v.n.sum():.2f} +- {100 * np.sqrt(2 / v.n.sum()):.2f} %")

# ------------------------------------------------------------------ 6. after the outburst
head("6. After the outburst, phase and frequency left free")
Fl = T.sums(late, q)
dfs = np.arange(-1.2e-6, 1.2e-6, 1e-8)
E = 2 * np.abs(np.exp(-1j * T.TAU * np.outer(dfs, late.t - late.t.mean())) @ Fl) ** 2 / late.n.sum()
top = E.max()
lim = max(a for a in np.arange(0.5, 40, 0.1) if stats.ncx2.cdf(top, 2, late.n.sum() * (a / 100) ** 2 / 2) > 0.0027)
print(f"MJD {T.REF_MJD + late.t.min() / 86400:.0f}-{T.REF_MJD + late.t.max() / 86400:.0f}, {late.n.sum():.0f} events at {late.n.sum() / late.len.sum():.1f} /s: highest power {top:.1f} over {len(dfs)} frequencies; phase fixed: {one(Fl, late.n):.1f}")
print(f"  3-sigma limit {lim:.1f} % of all counts, or {lim / 100 * late.n.sum() / late.len.sum():.2f} pulsed counts per second (outburst: {2 * proj.sum() / out.len.sum():.2f})")

# ------------------------------------------------------------------ 7. position
head("7. Position from the pulse phases, orbit refitted at each step, constant spin")
star = SkyCoord(*H.STAR, unit="deg")
ecl = star.barycentrictrueecliptic
vec = lambda s: s.icrs.cartesian.xyz.value
move = lambda dl, db: vec(SkyCoord(ecl.lon + dl / np.cos(ecl.lat) * u.arcsec, ecl.lat + db * u.arcsec, frame=ecl.frame)) - vec(star)
M = T.partials(out, q)
M = M - (M * out.n[:, None]).sum(0) / out.n.sum()
sc = np.array([1e-8, 0.01, 3e-5, 1.0])
grid = np.round(np.arange(-10, 10.01, 0.25), 2)
Z = []
for d in grid:
    ph = q[0] * (out.lever @ move(d, 0))
    k = np.polyfit(out.t, ph, 1, w=np.sqrt(out.n))
    Z.append(T.climb(F * np.exp(-1j * T.TAU * (ph - np.polyval(k, out.t))), out.n, M, sc, None, 5, 2.0, 1)[1])
Z = np.array(Z)
save("position.csv", ["longitude_offset_arcsec", "one_phase_power"], [[f"{a:.2f}", f"{b:.2f}"] for a, b in zip(grid, Z)])
unit1 = move(1.0, 0)
_, zl, xl = T.solve(out, q, (unit1,))
sl = []
G = T.partials(out, q, (unit1,))
G = G - (G * out.n[:, None]).sum(0) / out.n.sum()
rng = np.random.default_rng(5)
for k in range(300):
    Fs = out.n * amp / 2 + np.sqrt(out.n / 2) * (rng.normal(size=len(out.n)) + 1j * rng.normal(size=len(out.n)))
    sl.append(T.climb(Fs, out.n, G, np.r_[sc, 0.3], None, 3, 1.5, k)[0][4])
print(f"offset from the UVOT star along ecliptic longitude {xl[0]:+.2f} +- {np.std(sl):.2f} arcsec (power {zl:.1f}, {z1:.1f} at the star)")

# ------------------------------------------------------------------ 8. RXTE
head("8. RXTE, 21 October 2005")
X = np.load(CACHE / "rxte.npz")
ref = X["ref"]
seg = [((X[f"t{k}"] - (T.REF_MJD - ref[0] - ref[1]) * 86400) + X[f"corr{k}"], X[f"pha{k}"], X[f"pcu{k}"]) for k in (0, 1)]
ev = [x[(p >= 1) & (p <= 16)] for x, p, _ in seg]


def zx(x, f, a, ta, h=1.0):
    c, s = T._sums(x, np.linspace(0, len(x), 9).astype(np.int64), q[1], a, ta, f, h)
    return float(2 * (c.sum() ** 2 + s.sum() ** 2) / len(x))


Ta = ev[0][0] + np.arange(0, q[1], 40.0)
df = np.arange(-4e-4, 4.01e-4, 1e-4)


def scan(x, f):
    """Best (power, node, frequency offset). Photons are first summed in 0.5 s at frequency f: the orbit moves the phase by under 0.01 turn in that time."""
    w = np.exp(-1j * T.TAU * ((f * x) % 1.0))
    k = ((x - x[0]) * 2).astype(int)
    B = np.bincount(k, w.real) + 1j * np.bincount(k, w.imag)
    tb = x[0] + (np.arange(len(B)) + 0.5) / 2
    th = T.TAU * tb / q[1]
    sh = T.TAU * Ta / q[1]
    lag = q[2] * (np.outer(np.cos(sh), np.sin(th)) - np.outer(np.sin(sh), np.cos(th)))      # A sin(2 pi (t - Tasc) / P)
    best = (-1.0, 0.0, 0.0)
    for d in df:
        S = (np.exp(1j * T.TAU * ((f + d) * lag - d * (tb - tb[0]))) * B).sum(1)
        z_ = 2 * np.abs(S) ** 2 / len(x)
        i = int(z_.argmax())
        if z_[i] > best[0]:
            best = (float(z_[i]), float(Ta[i]), float(d))
    return best


b = scan(ev[0], q[0])
r = minimize(lambda v: -zx(ev[0], q[0] + v[0] * 1e-5, q[2], b[1] + 10 * v[1]), [b[2] * 1e5, 0.0], method="Nelder-Mead")
fx, tx, px = q[0] + r.x[0] * 1e-5, b[1] + 10 * r.x[1], -r.fun
n0 = len(ev[0])
trials = len(Ta) * len(df)
print(f"{n0} events; best power {px:.1f}, p = {trials * np.exp(-px / 2):.1e} after {trials} trials; frequency {fx - q[0]:+.1e} Hz; semi-amplitude {100 * np.sqrt(2 * (px - 2) / n0):.1f} % of all counts")
fixed = max((zx(ev[0], q[0], q[2], a), a) for a in np.arange(tx - 150, tx + 151, 2.0))
print(f"frequency fixed at NICER's: {fixed[0]:.1f}; next {ev[1][-1] - ev[1][0]:.0f} s, nothing fitted: {zx(ev[1], fx, q[2], tx):.1f}")
print("orbit size changed (light-ms, power):", [(round(float(1e3 * a), 1), round(max(zx(ev[0], q[0] + d, a, c) for c in np.arange(tx - 200, tx + 201, 25.0) for d in df), 1)) for a in (0.0, .03, .04, q[2], .054, .064)])
rng = np.random.default_rng(21)
ctl = np.array([scan(ev[0], q[0] + d)[0] for d in rng.uniform(3, 80, 200) * rng.choice([-1, 1], 200)])
print(f"same search at 200 other frequencies: median {np.median(ctl):.1f}, highest {ctl.max():.1f}")
orbits = (q[3] - tx) / q[1]
print(f"orbits between the ascending nodes: {orbits:.3f} +- {orbits * err[1] / q[1]:.3f}; constant period {(q[3] - tx) / round(orbits):.4f} s")
y = seg[0][0][seg[0][2] == 2]
nb = int((y[-1] - y[0]) * 4096)
pw = 2 * np.abs(np.fft.rfft(np.bincount(((y - y[0]) * 4096).astype(int), minlength=nb)[:nb])) ** 2 / len(y)
fr = np.fft.rfftfreq(nb, 1 / 4096)
band = (fr > 400) & (fr < 500)
print(f"as in 2006 (detector unit 2, all channels, no orbit): highest power at 400-500 Hz {pw[band].max():.1f}, noise expects {2 * np.log(band.sum()):.1f}; within 20 mHz of 443.062 Hz {pw[abs(fr - 443.062) < .02].max():.1f}")
yy = zx(y, fx, q[2], tx)
need = 2 * np.log(band.sum() / 0.0027)
print(f"  the same photons with the orbit removed: power {yy:.1f}, semi-amplitude {100 * np.sqrt(2 * (yy - 2) / len(y)):.1f} %; a steady tone would need {100 * np.sqrt(2 * need / len(y)):.1f} % to be found there")

# ------------------------------------------------------------------ 9. frequency along the orbit
head("9. Frequency along the orbit, no orbit removed")


def tone(xs, f, half=0.024, stepf=1e-4):
    """Strongest common frequency: offset (mHz), half-width where the power has dropped by 1 (mHz), chance of the peak."""
    d = np.arange(-half, half + stepf / 2, stepf)
    S = np.zeros(len(d))
    for x in xs:
        c = x.mean()
        w = np.exp(-1j * T.TAU * ((f * x) % 1.0))
        k = np.floor((x - c) * 4).astype(int)
        k0 = k.min()
        h = np.bincount(k - k0, w.real) + 1j * np.bincount(k - k0, w.imag)
        S += 2 * np.abs(np.exp(-1j * T.TAU * np.outer(d, (np.arange(len(h)) + k0 + .5) / 4)) @ h) ** 2 / len(x)
    i = int(S.argmax())
    near = np.flatnonzero((S > S[i] - 1) & (abs(d - d[i]) < 0.004))
    independent = 2 * half * np.median([np.ptp(x) for x in xs])
    return 1e3 * d[i], 1e3 * np.ptp(d[near]) / 2, independent * stats.chi2.sf(S[i], 2 * len(xs))


turn = ((out.t - q[3]) / q[1]) % 1
cut = lambda i: out.x[out.ofs[i]:out.ofs[i + 1]]
parts = 16
blur = 1e3 * T.TAU * q[0] * q[2] / q[1] * T.TAU / parts / np.sqrt(12)        # spread of the frequency inside one part of the orbit
rows, weak = [], 0
for k in range(parts):
    idx = np.flatnonzero((turn * parts).astype(int) == k)
    if len(idx) == 0:
        continue
    v, e, chance = tone([cut(i) for i in idx], q[0])
    if chance > 0.01:
        weak += 1
        continue
    rows.append([(turn[idx] * out.n[idx]).sum() / out.n[idx].sum(), v, np.hypot(e, blur / np.sqrt(len(idx))), "NICER, 2024"])
print(f"NICER: {len(rows)} of {parts} parts of the orbit have a peak with a chance below 1 %; {weak} do not")
span = (ev[0][-1] - ev[0][0]) / 6
for x in [ev[0][(ev[0] >= s) & (ev[0] < s + span)] for s in ev[0][0] + np.arange(6) * span] + [ev[1]]:
    v, e, chance = tone([x], q[0])
    print(f"  RXTE part: {v:+.1f} mHz, chance {chance:.1e}")
    rows.append([((x.mean() - tx) / q[1]) % 1, v, np.hypot(e, blur * parts * np.ptp(x) / q[1]), "RXTE, 2005"])     # the same spread, for the length of this part
save("doppler.csv", ["orbit", "offset_mhz", "error_mhz", "group"], [[f"{a:.4f}", f"{b:.2f}", f"{c:.2f}", d] for a, b, c, d in rows])
K = 1e3 * T.TAU * q[0] * q[2] / q[1]
for name in ("NICER, 2024", "RXTE, 2005"):
    s = np.array([r[:3] for r in rows if r[3] == name], float)
    W = 1 / s[:, 2]
    G = np.stack([np.cos(T.TAU * s[:, 0]), np.sin(T.TAU * s[:, 0]), np.ones(len(s))], 1)
    c, *_ = np.linalg.lstsq(G * W[:, None], s[:, 1] * W, rcond=None)
    chi = (((s[:, 1] - G @ c) * W) ** 2).sum()
    print(f"{name}: half-range {np.hypot(c[0], c[1]):.1f} mHz from {len(s)} points, chi2 {chi:.0f} for {len(s) - 3}; the orbit gives {K:.1f}")
