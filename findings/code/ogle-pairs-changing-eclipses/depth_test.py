"""Do both eclipses of an OGLE pair change depth, and could a wrong catalogue period fake it?

usage: python depth_test.py OGLE-BLG-ECL-223737 [period]   (star and period in days; without a period it is read from list.csv)
Downloads the star's I-band files of the OGLE Collection of Variable Stars (at most three small files) and prints two of the five lines and the light lost in mid-eclipse for every two years.

A = one depth per dip for all years, B = one depth per dip and 2-year block (these depths are relative: the free profile is poorly fixed where few points see mid-eclipse); gain = chi2(A) - chi2(B) - 2 x (extra numbers).
C = two eclipses of constant depth at any period r x P (r = p/q up to 6, and the one-day aliases); margin = chi2(C) - chi2(B).
Line 1: gain >= 25. Line 2: margin >= 25. A star needs three more lines to be listed; they are in five_lines.py, which decides. Line 2 rejects pairs whose true period is near a whole number of sidereal days: from one
site their eclipses slide out of the observed phases for years and seem to stop."""
import csv, os, sys, urllib.request
from fractions import Fraction
import numpy as np
SID = .99726957
RATIOS = sorted({Fraction(p, q) for p in range(1, 7) for q in range(1, 7)})
wrap = lambda x: x - np.round(x)
year = lambda t: 2000 + (t - 1544.5) / 365.25                      # t = HJD - 2450000


def download(star):
    """t, magnitude, OGLE phase (2, 3, 4) from the public per-star files"""
    out = []; reg = 'blg' if '-BLG-' in star else 'gd'
    for v in (2, 3, 4):
        f = f'{star}_{v}.dat'
        if not os.path.exists(f):
            u = f'https://www.astrouw.edu.pl/ogle/ogle4/OCVS/{reg}/ecl/phot_ogle{v}/I/{star}.dat'
            try: x = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'generic-astro-client/1.0'}), timeout=60).read()
            except urllib.error.HTTPError: continue                # not observed in that phase
            open(f, 'wb').write(x)
        a = np.loadtxt(f, usecols=(0, 1), ndmin=2)
        if len(a): t = a[:, 0] - (2450000 if a[0, 0] > 1e6 else 0); out.append((t, a[:, 1], np.full(len(t), v)))
    return [np.concatenate(z) for z in zip(*out)]


def loss(m, season, out=None):
    """share of the light lost, against the season's median outside the dips; scatter per point"""
    D = np.full(len(m), np.nan); s = np.full(len(m), np.nan)
    for q in np.unique(season):
        i = season == q; j = i if out is None else i & out
        if j.sum() < 8: continue
        D[i] = 1 - 10 ** (-.4 * (m[i] - np.median(m[j]))); s[i] = max(1.4826 * np.median(np.abs(D[j] - np.median(D[j]))), .003)
    return D, s


def box(ph, D, s, blk, mask=None, NB=400):
    """centre and half width of the strongest dip; the depth may differ from block to block"""
    ok = np.isfinite(D) if mask is None else np.isfinite(D) & ~mask
    nb = blk.max() + 1; b = np.minimum((ph[ok] * NB).astype(int), NB - 1) + NB * blk[ok]; w = 1 / s[ok] ** 2
    C = np.bincount(b, w, NB * nb).reshape(nb, NB); S = np.bincount(b, w * np.clip(D[ok], -5 * s[ok], None), NB * nb).reshape(nb, NB); best = (0, 0, .01)
    c = np.cumsum(np.c_[C, C, C], 1); z = np.cumsum(np.c_[S, S, S], 1); i = np.arange(NB) + NB
    for h in (1, 2, 3, 4, 5, 7, 10, 14, 19):
        a = c[:, i + h] - c[:, i - h - 1]; d = z[:, i + h] - z[:, i - h - 1]
        q = np.where((a > 0) & (d > 0), d * d / np.maximum(a, 1e-9), 0).sum(0); j = int(q.argmax())
        if q[j] > best[0]: best = (q[j], (j + .5) / NB, (2 * h + 1) / NB / 2)
    return best


def dip(x0, hw, yr, D, s, blk):
    """A and B for one dip: fixed profile of 18 bins, linear drift in phase; returns chi2 of A and B, depths per block"""
    best = None
    for dc in np.linspace(-.6, .6, 5):
        for dr in np.linspace(-.8, .8, 9):
            x = wrap(x0 - (dc + dr * (yr - 2014) / 10) * hw) / hw; a = np.abs(x) < 1.35
            if a.sum() < 8: continue
            b = ((x[a] + 1.35) / .15).astype(int).clip(0, 17); y = D[a]; k = blk[a]; n = k.max() + 1

            def prof(amp, w): return np.bincount(b, w * amp[k] * y, 18) / np.maximum(np.bincount(b, w * amp[k] ** 2, 18), 1e-9)
            err = lambda p: np.sqrt(s[a] ** 2 + (.05 * p[b]) ** 2); chi = lambda r, e: np.minimum((r / e) ** 2, 16).sum()
            one = np.ones(n); p = prof(one, 1 / s[a] ** 2); cA = chi(y - p[b], err(p)); q = p; amp = one
            for _ in range(8):
                e = err(q); m = q[b] / e; num = np.bincount(k, m * y / e, n); den = np.bincount(k, m * m, n); amp = np.where(den > 0, num / np.maximum(den, 1e-9), 0).clip(-.5, 8)
                amp = amp / max(np.average(amp[k], weights=np.maximum(m, 1e-6)), .05); q = prof(amp, 1 / e ** 2)
            cB = chi(y - amp[k] * q[b], err(q)); pk = np.sort(q)[-3:].mean()
            if best is None or cB < best['B']: best = dict(B=cB, a=a, depth=amp * pk, err=pk / np.sqrt(np.maximum(den, 1e-9)), nk=np.bincount(k, minlength=n), n=len(np.unique(k)), drift=dr * hw / 10, shift=dc * hw)
            best['A'] = min(best.get('A', 9e9), cA) if best is not None else cA
    return best


def folded(t, D, s, hwd, P):
    """C: chi2 over all points for at most two dips of constant shape per orbit (each point predicted from the others in its phase bin), best period within 4e-4 of P"""
    T = np.ptp(t); step = .3 * hwd / T; n = max(int(np.ceil(P / (.35 * hwd))), 24); w = 1 / s ** 2; c0 = np.minimum((D / s) ** 2, 16); k = min(8, n // 4); best = (9e9, P); i = np.arange(n)
    for x in np.arange(-4e-4, 4e-4 + step, step):
        b = (((t - t[0]) / (P * (1 + x))) % 1 * n).astype(int); W = np.bincount(b, w, n)[b] - w; S = np.bincount(b, w * D, n)[b] - w * D
        p = np.where(W > 0, S / np.maximum(W, 1e-12), 0); p = np.where(p * np.sqrt(np.maximum(W, 0)) > 3, p, 0)
        c = np.minimum((D - p) ** 2 / (s ** 2 + (.05 * p) ** 2 + np.where(p > 0, 1 / np.maximum(W, 1e-12), 0)), 16)
        g = np.cumsum(np.r_[0, np.tile(np.bincount(b, c0 - c, n), 2)]); g = g[i + k] - g[i]                     # gain of a dip starting at bin i
        j = g.argmax(); far = np.minimum((i - j) % n, (j - i) % n) >= k; tot = c0.sum() - g[j] - max(g[far].max(), 0)
        if tot < best[0]: best = (tot, P * (1 + x))
    return best


def test(t, m, g, P):
    o = np.argsort(t); t, m, g = t[o], m[o], g[o]; yr = year(t); blk = ((yr - 1996) // 2).astype(int); sea = yr.astype(int) * 10 + g; ph = (t / P) % 1
    D, s = loss(m, sea); c1 = box(ph, D, s, blk); c2 = box(ph, D, s, blk, np.abs(wrap(ph - c1[1])) < max(2.5 * c1[2], .03))
    x = [wrap(ph - c1[1]), wrap(ph - c2[1])]; hw = [c1[2], c2[2]]
    far = (np.abs(x[0]) > 1.5 * hw[0]) & (np.abs(x[1]) > 1.5 * hw[1]); D, s = loss(m, sea, far)
    q = far & np.isfinite(D) & (np.abs(D) < 5 * s)                  # light changing between the dips: two harmonics
    H = np.c_[np.ones(len(t)), np.cos(2 * np.pi * ph), np.sin(2 * np.pi * ph), np.cos(4 * np.pi * ph), np.sin(4 * np.pi * ph)]
    D = D - H @ np.linalg.lstsq(H[q] / s[q, None], D[q] / s[q], rcond=None)[0]; k = np.isfinite(D); t, D, s, yr, blk = t[k], D[k], s[k], yr[k], blk[k]; x = [z[k] for z in x]
    d = [dip(x[j], hw[j], yr, D, s, blk) for j in (0, 1)]; d = [z for z in d if z]
    if not d: return None
    extra = sum(z['n'] - 1 for z in d); gain = sum(z['A'] - z['B'] for z in d) - 2 * extra
    ins = np.zeros(len(t), bool)
    for z in d: ins |= z['a']
    allB = np.minimum((D[~ins] / s[~ins]) ** 2, 16).sum() + sum(z['B'] for z in d) + 2 * (extra + len(d))
    hwd = min(hw) * P; alt = {}
    for r in RATIOS: alt[str(r)] = float(r) * P
    for a in (1, -1, 2, -2): alt[f'{a:+d}/day'] = 1 / abs(1 / P + a / SID)
    C = {n: folded(t, D, s, hwd, p) for n, p in alt.items() if p < 500 and p > 4 * hwd}; n = min(C, key=lambda q: C[q][0]); c = C.get('1', (np.nan,))[0]
    return dict(gain=gain, extra=extra, margin=C[n][0] - allB, alt=n, alt_P=C[n][1], constant_at_P=c - allB, dips=d, centre=(c1[1], c2[1]), hw_h=[h * P * 24 for h in hw], P=P, t=t, D=D, s=s, yr=yr, x=x, hw=hw, npts=len(t))


def nights(R):
    """real depth, night by night: mean light lost within 0.45 half widths of mid-dip (this makes nights.csv); rows of (dip, year, light lost, error, points)"""
    rows = []
    for j, z in enumerate(R['dips']):
        h = R['hw'][j]; x0 = R['x'][j] - z['drift'] * (R['yr'] - 2014); near = lambda c: np.abs(wrap(x0 - c * h)) < .45 * h
        best = max(np.linspace(-.8, .8, 17), key=lambda c: R['D'][near(c)].sum() / max(near(c).sum(), 1) ** .5); q = near(best); n = np.round(R['t'][q] / R['P'] - R['centre'][j]).astype(int)
        for u in np.unique(n): i = n == u; rows.append((j + 1, R['yr'][q][i].mean(), R['D'][q][i].mean(), R['s'][q][i].mean() / i.sum() ** .5, int(i.sum())))
    return rows


def blocks(rows):
    """nights gathered in blocks of two years (this makes depths.csv): mean; error from the nights' errors or from their scatter, whichever is larger; number of nights"""
    out = {}
    for j, y, a, e, n in rows: out.setdefault((j, 1996 + 2 * int((y - 1996) // 2)), []).append((a, e))
    return [(j, b, np.mean(v, 0)[0], max(np.sqrt(sum(e * e for _, e in v)) / len(v), np.std([a for a, _ in v], ddof=1) / len(v) ** .5 if len(v) > 1 else 0), len(v)) for (j, b), v in sorted(out.items())]


def show(star, R):
    print(f"{star} P {R['P']:.7f} d, {R['npts']} points | line 1, gain {R['gain']:.0f}: {'yes' if R['gain'] >= 25 else 'no'} | line 2, margin {R['margin']:.0f}: {'yes' if R['margin'] >= 25 else 'no'} (best constant pair at {R['alt_P']:.5f} d, {R['alt']} x P)")
    print('These are two of the five lines. five_lines.py decides.'); B = blocks(nights(R))
    for j in (1, 2): print(f'  light lost in the middle of dip {j}: ' + '  '.join(f'{b}-{(b + 1) % 100:02d}: {a:.3f}+-{e:.3f} ({n} night{"s" * (n > 1)})' for i, b, a, e, n in B if i == j))


if __name__ == '__main__':
    star = sys.argv[1]; P = float(sys.argv[2]) if len(sys.argv) > 2 else next(float(r['period_d']) for r in csv.DictReader(open('list.csv')) if r['star'] == star)
    show(star, test(*download(star), P))
