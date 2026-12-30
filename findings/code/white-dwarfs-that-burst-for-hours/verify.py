#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables in this folder (standard library only, about ten seconds).
Run: python3 -I -B verify.py"""
import csv, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
def table(n): return list(csv.DictReader(open(os.path.join(HERE, n), encoding='utf-8')))
def series(n):
    d = {}
    for r in table(n): d.setdefault(int(r['sector']), []).append((float(r['btjd']), float(r['flux_e_s'])))
    return {s: ([a for a, _ in v], [b for _, b in v]) for s, v in d.items()}
PC = 3.0857e18
ONE = 4.03e-6 * 10 ** (-.4 * 20.44)                       # erg/s/cm2 in the TESS band for 1 e/s (T = 20.44; Sullivan et al. 2015)
def lum(flux, pc): return 4 * math.pi * (pc * PC) ** 2 * ONE * flux
def uJy(flux): return flux * 10 ** (-.4 * (20.44 + .37 - 23.9))   # TESS e/s to microjansky, AB offset 0.37
def mad(v): m = st.median(v); return 1.4826 * st.median(abs(x - m) for x in v)
def line(x, y):
    mx, my = st.fmean(x), st.fmean(y); b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sum((a - mx) ** 2 for a in x); return my - b * mx, b
def area(x, y): return sum((x[i + 1] - x[i]) * (y[i + 1] + y[i]) / 2 for i in range(len(x) - 1)) * 86400

# ---------------------------------------------------------------- IGR J12123-5802
# burst centre and quiet stretches before and after it, in days from the centre
BURSTS = [(10, 1587.68, (-3, -.9), (1.1, 3.2)), (37, 2307.48, None, (1.6, 3.5)), (64, 3053.09, (-3, -1.), (1.2, 3)),
          (64, 3059.71, (-3, -1.1), (1.1, 2.2)), (100, 4095.55, (-2., -1.1), (1.6, 2.8))]
STAR_T = 16.34                                             # usual TESS magnitude, from the Gaia magnitude and colour
def igr_burst(T, V, tp, b1, b2, pc=2500):
    q = [i for i, t in enumerate(T) if tp + b2[0] < t < tp + b2[1] or (b1 and tp + b1[0] < t < tp + b1[1])]
    if b1: a, b = line([T[i] - tp for i in q], [V[i] for i in q]); V = [v - a - b * (t - tp) for t, v in zip(T, V)]
    else: m = st.median(V[i] for i in q); V = [v - m for v in V]
    c = [i for i, t in enumerate(T) if abs(t - tp) < .35]; p = max(c, key=lambda i: V[i]); pk = sum(sorted(V[p - 1:p + 2])[-2:]) / 2
    def cross(level, s):
        i = p
        while 0 <= i + s < len(T) and V[i] > level * pk: i += s
        j = i - s; return T[i] if V[i] > level * pk else T[i] + (T[j] - T[i]) * (level * pk - V[i]) / (V[j] - V[i])
    x = {(l, s): cross(l, s) for l in (.8, .5, .2, .1) for s in (-1, 1)}; e = [i for i in range(len(T)) if x[.1, -1] <= T[i] <= x[.1, 1]]
    E = area([T[i] for i in e], [V[i] for i in e])
    return dict(T=T, V=V, tp=T[p], pk=pk, noise=mad([V[i] for i in q]), rise=24 * (x[.8, -1] - x[.2, -1]), half=24 * (x[.5, 1] - x[.5, -1]), fall=24 * (x[.2, 1] - x[.8, 1]),
                tenth=x[.1, 1] - x[.1, -1], down=24 * (x[.1, 1] - T[p]), mag=2.5 * math.log10(1 + pk / 10 ** (-.4 * (STAR_T - 20.44))), L=lum(pk, pc), E=lum(E, pc))
def onset(rows, tp):
    """largest jump between the mean of 40 minutes before and 40 minutes after, from 13 to 7 hours before the burst centre"""
    T = [float(r['btjd']) for r in rows]; V = [float(r['flux_e_s']) for r in rows]; best = (0, 0)
    for x in (T[i] - 1 / 288 for i in range(len(T))):
        a = [v for t, v in zip(T, V) if x - 4 / 144 < t < x]; b = [v for t, v in zip(T, V) if x < t < x + 4 / 144]
        if -13 / 24 < x - tp < -7 / 24 and len(a) > 1 and len(b) > 1: best = max(best, (st.fmean(b) - st.fmean(a), x))
    return best
# ---------------------------------------------------------------- 2-minute stars
def her_burst(T, F, t0, share, pc):
    L = []
    for s in (-1, 1):
        m = [i for i, t in enumerate(T) if .25 < (t - t0) * s < 1.]
        if len(m) > 8: v = sorted(F[i] for i in m)[:max(4, int(.4 * len(m)))]; L.append((st.fmean(T[i] for i in m), st.fmean(v)))
    def base(t):
        if len(L) == 1: return L[0][1]
        (a, b), (c, d) = L; return b if t <= a else d if t >= c else b + (d - b) * (t - a) / (c - a)
    y = [f - base(t) for t, f in zip(T, F)]; w = [i for i, t in enumerate(T) if abs(t - t0) < .12]; i = max(w, key=lambda k: y[k]); A = y[i]
    a = e = i
    while a > 0 and y[a - 1] > .5 * A and T[a] - T[a - 1] < .05: a -= 1
    while e < len(T) - 1 and y[e + 1] > .5 * A and T[e + 1] - T[e] < .05: e += 1
    c = d = None; c, d = a, e
    while c > 0 and y[c - 1] > .1 * A and T[i] - T[c] < .4: c -= 1
    while d < len(T) - 1 and y[d + 1] > .1 * A and T[d] - T[i] < .4: d += 1
    star = share * st.median(base(T[k]) for k in w)
    return dict(tp=T[i], A=A, mag=2.5 * math.log10(1 + A / max(star, 1)), half=(T[e] - T[a]) * 24 + 1 / 3, start=T[c], end=T[d], L=lum(A, pc), E=lum(area(T[c:d + 1], y[c:d + 1]), pc))
def pct(v, p):
    v = sorted(v); k = (len(v) - 1) * p; i = int(k); return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * (k - i)
def flares(T, F, share, height=.75, prominence=.45):
    """separate flares higher than 0.75 of the floor (floor: 15th percentile within a day, the star's own share of it)"""
    lo = []; a = b = 0
    for t in T:
        while T[a] <= t - 1: a += 1
        while b < len(T) and T[b] < t + 1: b += 1
        lo.append(pct(F[a:b], .15))
    star = share * st.median(lo); r = [(f - l) / star for f, l in zip(F, lo)]; n = 0; i = 1
    while i < len(r) - 1:
        j = i
        while j + 1 < len(r) and r[j + 1] == r[i]: j += 1
        if r[i] > r[i - 1] and j + 1 < len(r) and r[j] > r[j + 1] and r[i] >= height:
            k = i; lm = r[i]
            while k >= 0 and r[k] <= r[i]: lm = min(lm, r[k]); k -= 1
            k = j; rm = r[i]
            while k < len(r) and r[k] <= r[i]: rm = min(rm, r[k]); k += 1
            n += r[i] - max(lm, rm) >= prominence
        i = j + 1
    return n, max(r), len(T) / 72, star
def ranks(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2
        i = j + 1
    return r
def spearman(x, y):
    a, b = ranks(x), ranks(y); ma, mb = st.fmean(a), st.fmean(b)
    return sum((p - ma) * (q - mb) for p, q in zip(a, b)) / math.sqrt(sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b))
CHECKS = []
def check(name, value, low, high, unit=''):
    ok = low <= value <= high; CHECKS.append(ok); print(f"{'ok  ' if ok else 'FAIL'} {name}: {value:.4g} {unit}  (text: {low:g} to {high:g})")

def main():
    S = {r['star']: r for r in table('stars.csv')}; N = 'IGR J12123-5802'
    print('--', N, '(TESS, ATLAS)'); I = series('tess_igrj12123.csv')
    days = sum(len({int(t * 12) for t in T}) for T, _ in I.values()) / 12; check('days observed by TESS, in 2-hour steps', days, 178.5, 179.5)
    B = [igr_burst(*I[s], tp, b1, b2) for s, tp, b1, b2 in BURSTS]; full = [b for b, k in zip(B, BURSTS) if k[2]]
    for b in B: print(f"     BTJD {b['tp']:.2f}: peak {b['pk']:.0f} e/s = {uJy(b['pk']):.0f} uJy, {b['mag']:.2f} mag, rise 20-80% {b['rise']:.1f} h, above half {b['half']:.1f} h, fall 80-20% {b['fall']:.1f} h, above a tenth {b['tenth']:.2f} d, {b['L']:.1e} erg/s, {b['E']:.1e} erg")
    n = 0                                                  # separate excursions above 40 e/s over the running median of 6 days
    for T, F in I.values():
        U = {}
        for t, f in zip(T, F): U.setdefault(int(t * 12), []).append(f)
        k = sorted(U); m = [st.median(U[a]) for a in k]; hi = [a for a, x in zip(k, m) if x - st.median(y for c, y in zip(k, m) if abs(c - a) < 36) > 40]; n += sum(1 for i, a in enumerate(hi) if i == 0 or a - hi[i - 1] > 12)
    check('bursts above 40 e/s in all sectors', n, 5, 5); check('days per burst', days / n, 35.5, 36.5)
    for f, lo, hi, u in (('mag', .9, 1.95, 'mag'), ('L', 1.1e33, 4.45e33, 'erg/s'), ('E', .57e38, 1.5e38, 'erg')): v = [b[f] for b in B]; check(f'five bursts, smallest {f}', min(v), lo * .97, lo * 1.05, u); check(f'five bursts, largest {f}', max(v), hi * .95, hi * 1.03, u)
    v = [b['tenth'] for b in full]; check('four with the start on record, shortest time above a tenth of the peak', min(v), 1.05, 1.15, 'd'); check('longest', max(v), 1.55, 1.65, 'd'); check('2021 burst, start missing', B[1]['tenth'], .9, 1.0, 'd')
    O = {}
    for r in table('tess_igrj12123_onsets.csv'): O.setdefault(float(r['burst']), []).append(r)
    J = []
    for tp, rows in O.items(): j, x = onset(rows, tp); b = min(B, key=lambda b: abs(b['tp'] - tp)); J.append((j, (b['tp'] - x) * 24))
    check('sudden start, smallest jump', min(j for j, _ in J), 13.5, 15.5, 'e/s'); check('largest jump', max(j for j, _ in J), 20, 21.5, 'e/s'); check('shortest climb from the jump to the peak', min(h for _, h in J), 9, 9.5, 'h'); check('longest climb', max(h for _, h in J), 10.5, 11, 'h')
    A = [r for r in table('atlas_igrj12123.csv') if r['band'] == 'c' and 3059 < float(r['btjd_utc']) < 3060]; f = [float(r['difference_uJy']) for r in A]; t = [float(r['btjd_utc']) for r in A]; b = B[3]
    check('ATLAS, 25 April 2023, mean of four images', st.fmean(f), 865, 875, 'uJy'); check('its error', st.pstdev(f) / 2, 17, 21, 'uJy'); check('span of the four images', (max(t) - min(t)) * 1440, 28, 31, 'min')
    m = st.fmean(t) + 69 / 86400; check('TESS in the same hour', uJy(st.fmean(v for a, v in zip(b['T'], b['V']) if abs(a - m) < .025)), 950, 1020, 'uJy'); check('ATLAS after the TESS peak', (m - b['tp']) * 24, 2, 2.6, 'h')
    check('ATLAS light from the star', math.hypot(st.fmean(float(r['east_arcsec']) for r in A), st.fmean(float(r['north_arcsec']) for r in A)), .18, .28, 'arcsec'); check('nearest neighbour', min(float(r['distance_arcsec']) for r in table('neighbours_igrj12123.csv')), 7, 7.4, 'arcsec')
    f = [float(r['difference_uJy']) for r in table('atlas_igrj12123.csv') if float(r['btjd_utc']) > 3800]; check('ATLAS alone, 4 July 2025', st.fmean(f), 1500, 1580, 'uJy')
    check('dust: more light in the TESS band for 1.95 mag of extinction', 10 ** (.4 * 1.95 * .63), 2.9, 3.3); d = S[N]; check('distance in light-years', float(d['distance_pc']) * 3.26156, 8000, 8300)
    v = [b['down'] for b in full]; check('from the peak down to a tenth, shortest', min(v), 15.5, 16.5, 'h'); check('longest', max(v), 26.7, 27.5, 'h')
    P = table('published_bursts.csv'); mic = [r for r in P if r['type'] == 'micronova']; gat = [r for r in P if r['type'] == 'magnetic gating']; dwn = [r for r in P if r['type'] == 'dwarf nova']; col = lambda t, k: [float(r[k]) for r in t]
    check('stars with published micronovae', len({r['star'] for r in mic}), 8, 8); e = [float(r['energy_erg']) for r in mic]; u = [float(r['duration_d']) for r in mic]
    check('all five energies inside the published range (1 = yes)', all(min(e) < b['E'] < max(e) for b in B), 1, 1); check('all durations inside the published range (1 = yes)', all(min(u) < b['tenth'] < max(u) for b in B), 1, 1)
    check('weakest burst over the strongest published magnetically gated one', min(b['E'] for b in B) / max(float(r['energy_erg']) for r in gat), 40, 46)
    check('dwarf novae of the same list, shortest', min(col(dwn, 'duration_d')), 2.75, 2.85, 'd'); check('longest', max(col(dwn, 'duration_d')), 7.65, 7.75, 'd'); check('all five energies inside their range too (1 = yes)', all(min(col(dwn, 'energy_erg')) < b['E'] < max(col(dwn, 'energy_erg')) for b in B), 1, 1)
    check('faintest of the five peaks over the brightest of these dwarf novae', min(b['L'] for b in B) / max(col(dwn, 'peak_erg_s')), 1.35, 1.5); low = min(col(mic, 'peak_erg_s')); check('faintest peak of a published micronova', low, 1.85e33, 1.95e33, 'erg/s')
    check('peaks below it, dust ignored', sum(b['L'] < low for b in B), 3, 3); check('peaks below it with 1.95 mag of extinction', sum(b['L'] * 10 ** (.4 * 1.95 * .63) < low for b in B), 0, 0)
    q = [float(r['energy_published_erg']) / float(r['energy_same_method_erg']) for r in table('control_bursts.csv')]; check('six known bursters, published energy over ours, smallest', min(q), .95, 1.05); check('largest', max(q), 3.8, 4.3)

    print('-- V1323 Her (ATLAS, ZTF, TESS)'); R = table('outbursts_v1323her.csv'); g = lambda o, s, b: [r for r in R if r['outburst'] == o and r['survey'] == s and r['band'] == b]; mag = lambda r: float(r['mag']); tm = lambda r: float(r['btjd_utc'])
    for o, s, b, lo, hi in (('Oct 2020', 'ATLAS', 'c', 15.88, 15.92), ('Oct 2020', 'ZTF', 'g', 15.88, 15.92), ('Sep 2023', 'ATLAS', 'c', 14.58, 14.62), ('Sep 2023', 'ZTF', 'g', 15.99, 16.03), ('Oct 2024', 'ATLAS', 'o', 14.17, 14.21), ('Oct 2024', 'ZTF', 'g', 14.49, 14.55)): check(f'{o}, brightest {s} {b}', min(map(mag, g(o, s, b))), lo, hi, 'mag')
    check('2023 above the VSX maximum of 15.9 (mean c)', 15.9 - st.fmean(map(mag, g('Sep 2023', 'ATLAS', 'c')[:4])), 1.15, 1.25, 'mag'); check('2024 above it (g)', 15.9 - min(map(mag, g('Oct 2024', 'ZTF', 'g'))), 1.35, 1.45, 'mag')
    pk = max(float(r['flux_uJy']) for r in g('Sep 2023', 'ATLAS', 'c')); before = max(tm(r) for r in g('Sep 2023', 'ATLAS', 'o') if float(r['flux_uJy']) < pk / 2); after = min(tm(r) for r in g('Sep 2023', 'ZTF', 'g') if float(r['flux_uJy']) < pk / 2)
    check('2023: longest possible time above half the peak', after - before, 1.85, 1.9, 'd')
    H = series('tess_v1323her.csv'); sh = {(r['star'], int(r['sector'])): float(r['share_of_star_in_aperture_light']) for r in table('tess_headers.csv')}; L = table('bursts_v1323her.csv')
    X = [her_burst(*H[int(r['sector'])], float(r['btjd_peak']), sh['V1323 Her', int(r['sector'])], float(S['V1323 Her']['distance_pc'])) for r in L]; e = [x['E'] for x in X]
    check('short bursts measured', len(X), 19, 19); check('of these in the table of Bruch (2025)', sum(r['in_bruch_2025'] == 'yes' for r in L), 18, 18); check('smallest energy', min(e), 2.6e36, 3.1e36, 'erg'); check('largest energy', max(e), 1.85e37, 1.96e37, 'erg')
    Z = [r for r in table('ztf_v1323her_short_bursts.csv') if any(x['start'] < float(r['btjd_utc']) + 69 / 86400 < x['end'] for x in X)]; check('short bursts with a ZTF image inside', len({int(tm(r)) for r in Z}), 2, 2); z = [mag(r) for r in Z if r['band'] == 'g']; check('ZTF g inside them, brighter', min(z), 16.55, 16.65, 'mag'); check('fainter', max(z), 16.65, 16.75, 'mag'); check('usual g', float(Z[0]['usual_mag']), 17.95, 18.05, 'mag')

    P = table('tess_atlas_pairs.csv')
    for star, name, lim, nd, best, rho in (('HS 2205+0201', 'tess_hs2205.csv', (97, 97), (50, 51), (4.4, 4.55), (.77, .92)), ('PU CMa', 'tess_pucma.csv', (85, 85), (102.5, 103.5), (3.15, 3.25), (.86, .98))):
        print('--', star, '(TESS, ATLAS)'); W = [flares(T, F, sh[star, s]) for s, (T, F) in series(name).items()]; check('flares', sum(w[0] for w in W), *lim); check('days', sum(w[2] for w in W), *nd); check('brightest point, in units of the floor', 1 + max(w[1] for w in W), *best); c = []
        for s, b in sorted({(r['sector'], r['band']) for r in P if r['star'] == star}):
            q = [r for r in P if (r['star'], r['sector'], r['band']) == (star, s, b)]
            if len(q) > 5: t, x, y = ([float(r[k]) for r in q] for k in ('btjd_utc', 'tess_e_s', 'atlas_uJy')); low = lambda v: [w - min(z for d, z in zip(t, v) if abs(d - a) < 1.6) for a, w in zip(t, v)]; c.append(spearman(x, y)); print(f'     sector {s}, {b}: {len(q)} pairs, rank correlation {c[-1]:.2f}, without the slow part {spearman(low(x), low(y)):.2f}')
        check('rank correlation, lowest', min(c), rho[0], rho[0] + .05); check('highest', max(c), rho[1] - .03, rho[1])
    print(f'\n{sum(CHECKS)} of {len(CHECKS)} checks passed'); print('ALL QUOTED NUMBERS REPRODUCED' if all(CHECKS) else 'SOME NUMBERS DIFFER'); return 0 if all(CHECKS) else 1
if __name__ == '__main__':
    raise SystemExit(main())
