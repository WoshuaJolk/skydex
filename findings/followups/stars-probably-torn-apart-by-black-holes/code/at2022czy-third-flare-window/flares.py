"""AT 2022czy: when did the two flares start, how do they compare, and what do the 2026 images say about a third?

Run from any folder:  python3 flares.py        (numpy only; about 20 seconds)
Reads images.csv, autumn_2026_extra.csv, flares_host_subtracted.csv, swift_xrays.csv, swift_ultraviolet.csv next to it.
Writes aligned.csv (chart) and third_flare_limits.csv."""
import csv, datetime, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
iso = lambda m: (datetime.date(1858, 11, 17) + datetime.timedelta(int(round(m)))).isoformat()


def table(name):
    with open(os.path.join(H, name), encoding='utf8') as f:
        rows = list(csv.DictReader(f))
    def col(k):
        try:
            return np.array([float(r[k]) for r in rows])
        except ValueError:
            return np.array([r[k] for r in rows])
    return {k: col(k) for k in rows[0]}


I = table('images.csv')
sig = np.hypot(I['blank_spot_scatter_uJy'], .3 * I['pixel_error_uJy'])
atlas = np.char.startswith(I['telescope'], 'atlas')


def nights(mask, clip=True):
    """Weighted mean per night: mjd, flux, error, number of images."""
    out, d = [], np.floor(I['mjd'])
    for n in np.unique(d[mask]):
        k = np.flatnonzero(mask & (d == n)); w = sig[k]**-2; m = np.average(I['flux_uJy'][k], weights=w)
        if clip and len(k) > 2:
            g = abs(I['flux_uJy'][k] - m) < 4 * sig[k]
            if g.sum() > 1: k, w = k[g], w[g]
            m = np.average(I['flux_uJy'][k], weights=w)
        out.append((I['mjd'][k].mean(), m, w.sum()**-.5, len(k)))
    return np.array(out)


# 1. Start of each flare: quiet level, then a rise (t - t0)^n up to a top, nightly ATLAS orange fluxes
def start(year, quiet, lo, hi, tops, starts):
    o = atlas & (I['filter'] == 'o')
    q = np.zeros(len(o), bool)
    for a, b in quiet: q |= (I['mjd'] > a) & (I['mjd'] < b)
    Q = nights(o & q, False); qm = np.average(Q[:, 1], weights=Q[:, 2]**-2)
    scale = max(1, np.sqrt(np.median(((Q[:, 1] - qm) / Q[:, 2])**2) / .455))
    N = nights(o & (I['mjd'] > lo) & (I['mjd'] < hi), False); t, f, w = N[:, 0], N[:, 1], (N[:, 2] * scale)**-2
    res = {}
    for n in (1, 1.5, 2):
        C = np.full((len(starts), len(tops)), 1e9)
        for i, a in enumerate(starts):
            for j, b in enumerate(tops):
                if b > a + 5:
                    x = np.clip((t - a) / (b - a), 0, 1)**n
                    A = np.array([[w.sum() + .25, (w * x).sum()], [(w * x).sum(), (w * x * x).sum()]])
                    p = np.linalg.solve(A, [(w * f).sum() + qm * .25, (w * f * x).sum()])
                    C[i, j] = (w * (f - p[0] - p[1] * x)**2).sum() + (p[0] - qm)**2 * .25
        L = np.exp(-.5 * (C - C.min())); l = L.sum(1) / L.sum(); c = np.cumsum(l); rise = tops[None] - starts[:, None]
        r = (L * rise).sum() / L.sum(); rs = np.sqrt((L * (rise - r)**2).sum() / L.sum())
        lo_, mid, hi_ = starts[np.searchsorted(c, [.05, .5, .95])]
        print('  %d, rise power %.1f: start MJD %.1f (%s), 90%% range %.1f to %.1f; rise lasts %.0f +- %.0f d; chi2 %.0f for %d nights'
              % (year, n, mid, iso(mid), lo_, hi_, r, rs, C.min(), len(t)))
        res[n] = (starts, l)
    return res


print('1. Start of the flares')
A = start(2022, [(59540, 59612)], 59585, 59653, np.arange(59630, 59652.1), np.arange(59600, 59630.1, .5))
B = start(2024, [(60310, 60440), (60640, 60700)], 60395, 60475, np.arange(60455, 60474.1), np.arange(60425, 60458.1, .5))
rng = np.random.default_rng(0)
for n in A:
    d = rng.choice(B[n][0], 50000, p=B[n][1]) - rng.choice(A[n][0], 50000, p=A[n][1])
    print('  interval for rise power %.1f: %.0f +- %.0f d' % (n, d.mean(), d.std()))
S1, S2 = 59616.5, 60444.5                     # middle of the three rise shapes; +-2.5 and +-4.5 d
print('  adopted %.1f +- 2.5 and %.1f +- 4.5, so %.0f +- 5 d; a strict repeat starts %s' % (S1, S2, S2 - S1, iso(2 * S2 - S1)))

# 2. The flares side by side
F = table('flares_host_subtracted.csv'); ora = (F['band'] == 'orange') & (F['error_uJy'] < 30)
print('2. Orange light above the quiet level (microjansky) against days since the start'); num = den = 0
edges = [0, 10, 20, 30, 40, 50, 60, 75, 90, 110, 130, 150, 170]
for a, b in zip(edges[:-1], edges[1:]):
    v = []
    for fl, s in ((1, S1), (2, S2)):
        k = ora & (F['flare'] == fl) & (F['mjd'] - s >= a) & (F['mjd'] - s < b); w = F['error_uJy'][k]**-2
        v.append((np.average(F['excess_uJy'][k], weights=w), w.sum()**-.5) if k.any() else (np.nan, np.nan))
    print('  day %3d to %3d: 2022 %6.1f +- %4.1f   2024 %6.1f +- %4.1f' % (a, b, *v[0], *v[1]))
    if np.isfinite(v[1][0]): num += v[1][0] * (b - a); den += v[0][0] * (b - a)
print('  light of the 2024 flare over that of 2022, first 75 days: %.2f' % (num / den))

# 3. What the 2026 images allow
t24 = [-400, 0, 12, 18, 22, 28, 40, 48, 57, 70, 100, 160, 400]; f24 = [0, 0, 38, 57, 64, 65, 45, 38, 20, 12, 5, 0, 0]
t22 = [-400, 0, 8, 15, 24, 35, 45, 55, 67, 82, 100, 120, 140, 160, 175, 230, 400]; f22 = [0, 0, 35, 102, 129, 130, 112, 110, 98, 86, 78, 70, 54, 31, 20, 0, 0]
P = []
for flt, mask, k, floor in (('o', atlas & (I['filter'] == 'o'), 1., 4.), ('c', atlas & (I['filter'] == 'c'), .8, 4.), ('cat', ~atlas, 1., 8.)):
    N = nights(mask & (I['mjd'] > 61041)); e = np.maximum(1.5 * N[:, 2], floor); g = e < 60
    if flt == 'cat': e = np.hypot(e, 5)
    q = N[:, 0] < 61230; q0 = np.average(N[q & g, 1], weights=e[q & g]**-2)
    print('  2026 quiet level %s: %.1f microjansky (%d nights)' % (flt, q0, g.sum()))
    P += [(t, f - q0, s, k, flt) for t, f, s, ok in zip(N[:, 0], N[:, 1], e, g) if ok]
X = table('autumn_2026_extra.csv')
P += [(t, x, s, 1.3 if f == 'g' else 1., f) for t, x, s, f in zip(X['mjd'], X['excess_uJy'], X['error_uJy'], X['filter'])]
pt, px, pe, pk = (np.array([p[i] for p in P]) for i in range(4))


def size(s, tt, ff):
    """Best size of a flare starting at s in units of the template, its error, and the 95% upper limit."""
    m = pk * np.interp(pt - s, tt, ff); d = (m**2 / pe**2).sum()
    if d < 1e-9: return np.nan, np.inf, np.inf
    a = (m * px / pe**2).sum() / d
    return a, d**-.5, max(a, 0) + 1.645 * d**-.5


rows = []
for s in np.arange(61060, 61400, 5.):
    rows.append((iso(s), iso(s + 22), s, size(s, t24, f24)[2], size(s, t22, f22)[2]))
with open(os.path.join(H, 'third_flare_limits.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['start', 'peak', 'start_mjd', 'limit95_in_units_of_2024_flare', 'limit95_in_units_of_2022_flare'])
    for r in rows: w.writerow([r[0], r[1], '%.0f' % r[2]] + ['%.2f' % v if np.isfinite(v) else 'none' for v in r[3:]])
a24 = [r for r in rows if not r[3] < 1]; a22 = [r for r in rows if not r[4] < 1]
print('3. Starts for which a third flare is NOT excluded at 95%')
print('  like 2024:', ', '.join(r[0] for r in a24)); print('  like 2022:', ', '.join(r[0] for r in a22))
s3 = 2 * S2 - S1
print('  started on schedule (%s): like 2024 %.2f +- %.2f, below %.2f; like 2022 %.2f +- %.2f, below %.2f' % (iso(s3), *size(s3, t24, f24), *size(s3, t22, f22)))

# 3b. Was there an earlier passage, one interval before 2022?
s0 = 2 * S1 - S2; m_ = atlas & (I['mjd'] > 58700) & (I['mjd'] < 59100); E_ = []
for flt, k in (('o', 1.), ('c', .8)):
    N = nights(m_ & (I['filter'] == flt)); E_ += [(t, f, max(1.5 * e, 4.), k, flt == 'o', flt == 'c') for t, f, e, n in N]
E_ = np.array([p for p in E_ if p[2] < 60], float); w = E_[:, 2]**-2
print('   Earlier passage, start %s (%d nights from %s to %s):' % (iso(s0), len(E_), iso(E_[:, 0].min()), iso(E_[:, 0].max())))
for lab, tt, ff in (('like 2024', t24, f24), ('like 2022', t22, f22)):
    for s in (s0 - 20, s0, s0 + 20, s0 + 40):
        M = np.array([E_[:, 3] * np.interp(E_[:, 0] - s, tt, ff), E_[:, 4], E_[:, 5]]); K = np.linalg.inv((M * w) @ M.T); p = K @ ((M * w) @ E_[:, 1])
        print('     %s, start %s: size %.2f +- %.2f, below %.2f' % (lab, iso(s), p[0], K[0, 0]**.5, max(p[0], 0) + 1.645 * K[0, 0]**.5))

# 4. Ultraviolet glow between the flares and X-rays
U = table('swift_ultraviolet.csv'); sh = (U['sharp'] == 1) | (U['sharp'] == 1.)
print('4. Ultraviolet (microjansky, galaxy included), sharp images')
for flt, a, b, lab in (('uw2', 60100, 60170, 'mid-2023'), ('uw2', 60620, 60630, 'Nov 2024'), ('uw2', 60700, 60780, 'early 2025'), ('um2', 60100, 60170, 'mid-2023')):
    k = sh & (U['filter'] == flt) & (U['mjd'] > a) & (U['mjd'] < b)
    if k.any():
        w = U['error_uJy'][k]**-2; m = np.average(U['flux_uJy'][k], weights=w); w2 = U['neighbour_error_uJy'][k]**-2
        print('  %s %-10s %5.1f +- %.1f (%d visits); neighbour galaxy %.1f +- %.1f' % (flt, lab, m, w.sum()**-.5, k.sum(), np.average(U['neighbour_uJy'][k], weights=w2), w2.sum()**-.5))
V = table('swift_xrays.csv')
for a, b, lab in ((59600, 59800, 'first flare'), (60000, 60440, 'between the flares'), (60450, 60530, 'second flare'), (60600, 60680, 'late 2024'), (60680, 60800, 'early 2025')):
    k = (V['mjd'] > a) & (V['mjd'] < b); n, bg, ex = V['counts'][k].sum(), V['background_counts'][k].sum(), V['exposure_s'][k].sum()
    print('  X-rays %-18s %2d visits, %.2f +- %.2f counts per 1000 s' % (lab, k.sum(), (n - bg) / ex * 1e3, np.sqrt(max(n, 1)) / ex * 1e3))

# 5. Chart table: both flares and the 2026 images on one clock
with open(os.path.join(H, 'aligned.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['days_since_start', 'excess_uJy', 'error_uJy', 'flare'])
    for fl, s, lab in ((1, S1, '2022 flare'), (2, S2, '2024 flare')):
        k = ora & (F['flare'] == fl) & (F['error_uJy'] < 20) & (F['mjd'] - s > -50) & (F['mjd'] - s < 180)
        for t, x, e in zip(F['mjd'][k] - s, F['excess_uJy'][k], F['error_uJy'][k]): w.writerow(['%.1f' % t, '%.1f' % x, '%.1f' % e, lab])
    k = (pt - s3 > -50) & (pt - s3 < 90) & (pe < 30)
    for t, x, e in sorted(zip(pt[k] - s3, px[k], pe[k])): w.writerow(['%.1f' % t, '%.1f' % x, '%.1f' % e, '2026, if a flare began on 20 August'])
