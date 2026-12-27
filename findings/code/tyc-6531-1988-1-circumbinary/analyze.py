"""A possible planet around BOTH stars of a close pair, from the per-visit positions in Gaia DR4.
Reads star.json, gaia_positions.csv, gaia_speeds.csv and neighbours.csv next to it (copies of ESA's public archive),
rebuilds the numbers on the page and writes results.json and outer_orbit.csv.  Needs numpy and scipy; about one minute:  python analyze.py"""
import csv, json, os, warnings
import numpy as np
from scipy.optimize import least_squares, brentq
warnings.simplefilter('ignore'); HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(5); OUT = {}
def say(key, text, **k): OUT.update(k); print('%-22s %s' % (key, text), flush=True)
read = lambda f: list(csv.DictReader(open(os.path.join(HERE, f), encoding='utf8')))
STAR = json.load(open(os.path.join(HERE, 'star.json'), encoding='utf8')); MP = sum(STAR['masses_sun'])
X0 = np.array([STAR['inner_orbit'][k][0] for k in ('period_d', 'eccentricity', 'periastron_d')])      # ESA's orbit of the inner pair ...
SX = 3 * np.array([STAR['inner_orbit'][k][1] for k in ('period_d', 'eccentricity', 'periastron_d')])  # ... which our fit may change; three times ESA's error is a soft limit

# ---- 1. one position per visit: weighted mean of the detector strips within 4 robust sigma of their median (at least 3)
V, rows = {}, []
for r in read('gaia_positions.csv'): V.setdefault(r['visit'], []).append([float(r[k]) for k in ('time_d', 'scan_angle_deg', 'parallax_factor', 'position_mas', 'error_mas')] + [int(r['visit']) >> 15 & 1])
for v in V.values():
    v = np.array(v); md = np.median(v[:, 3]); sd = max(1.4826 * np.median(abs(v[:, 3] - md)), np.median(v[:, 4])); v = v[abs(v[:, 3] - md) < 4 * sd]
    if len(v) >= 3: w = v[:, 4] ** -2.; a = np.radians(v[:, 1].mean()); rows.append((v[:, 0].mean(), np.sin(a), np.cos(a), v[0, 2], a, (v[:, 3] * w).sum() / w.sum(), w.sum() ** -.5, v[0, 5]))
D = np.array(sorted(rows)).T; n = D.shape[1]; SPAN = np.ptp(D[0])

# ---- 2. model of the position along the scan: place, motion, parallax, inner orbit (free), and optional extra parts
def kepler(t, P, e, T0):
    M = 2 * np.pi * (t - T0) / P; u = M + e * np.sin(M)
    for _ in range(15): u = u - (u - e * np.sin(u) - M) / (1 - e * np.cos(u))
    return np.cos(u) - e, np.sqrt(1 - e * e) * np.sin(u)
def design(parts, q, d):                                                    # q = inner period, eccentricity, periastron (, ln outer period, eccentricity, phase)
    t, s, c, pf, a = d[:5]; T = t / 1000; X, Y = kepler(t, *q[:3]); A = [s, c, s * T, c * T, pf, X * s, X * c, Y * s, Y * c]
    if 'harmonics' in parts: M = 2 * np.pi * (t - q[2]) / q[0]; A += [f(k * M) * z for k in (2, 3) for f in (np.cos, np.sin) for z in (s, c)]
    if 'steady' in parts or 'changing' in parts: A += [s * T * T, c * T * T]
    if 'changing' in parts: A += [s * T ** 3, c * T ** 3]
    if 'scan angle' in parts: A += [np.cos(2 * a), np.sin(2 * a), T * np.cos(2 * a), T * np.sin(2 * a)]
    if 'outer' in parts: P = np.exp(q[3]); X, Y = kepler(t, P, q[4], q[5] * P); A += [X * s, X * c, Y * s, Y * c]
    return np.array(A).T
def linear(A, y, w): q = np.sqrt(w); b = np.linalg.lstsq(A * q[:, None], y * q, rcond=1e-10)[0]; return b, y - A @ b
def extra_noise(r, e, p): f = lambda j: (r * r / (e * e + j * j)).sum() - max(len(r) - p, 1); return 0. if f(0) <= 0 else brentq(f, 0, 20)
def one(parts, d, q0, j):
    w = 1 / (d[6] ** 2 + j * j); m = len(q0); lo = np.r_[-np.inf, 0, -np.inf, -np.inf, 0, -np.inf][:m]; hi = np.r_[np.inf, .95, np.inf, np.inf, .8, np.inf][:m]
    s = least_squares(lambda q: np.r_[linear(design(parts, q, d), d[5], w)[1] * np.sqrt(w), (q[:3] - X0) / SX], np.clip(q0, lo + 1e-6, hi - 1e-6), bounds=(lo, hi), x_scale=np.r_[SX, .05, .1, .1][:m], max_nfev=60); return 2 * s.cost, s.x
def fit(parts, d, starts, j=.03):
    c, q = min((one(parts, d, q0, j) for q0 in starts), key=lambda z: z[0])
    for _ in range(3): A = design(parts, q, d); r = linear(A, d[5], 1 / (d[6] ** 2 + j * j))[1]; j = extra_noise(r, d[6], A.shape[1] + len(q)); c, q = one(parts, d, q, j)
    b, r = linear(design(parts, q, d), d[5], 1 / (d[6] ** 2 + j * j)); return dict(q=q, j=j, b=b, r=r, parts=parts)
def elements(b, plx, P, mp=MP):                                             # size (mas), cos tilt, node, periastron angle, mass in Jupiters of a dark outer body
    B, A, G, F = b; u = (A * A + B * B + F * F + G * G) / 2; v = A * G - B * F; a = np.sqrt(u + np.sqrt(max(u * u - v * v, 0))); p, m = np.arctan2(B - F, A + G), np.arctan2(-B - F, A - G); x = 0.
    for _ in range(4): x = a / plx * ((mp + x) / (P / 365.25)) ** (2 / 3)
    return a, np.clip(v / a ** 2, -1, 1), (p - m) / 2, (p + m) / 2, x * 1047.57
# shortest stable outer period around a pair (Holman & Wiegert 1999)
e1, mu = X0[1], STAR['masses_sun'][1] / MP; PC = X0[0] * (1.6 + 5.1 * e1 - 2.22 * e1 ** 2 + 4.12 * mu - 4.27 * e1 * mu - 5.09 * mu ** 2 + 4.61 * e1 ** 2 * mu ** 2) ** 1.5
FREQ = np.arange(1 / 3000, 1 / 6, 1 / (5 * SPAN)); PER = 1 / FREQ; OK = PER > PC
def search(d, f, copies=0):                                                 # gain n ln(chi2 before / after) of one more circular orbit at every period; numbers already in the model stay free to first order
    w = np.sqrt(1 / (d[6] ** 2 + f['j'] ** 2)); A = design(f['parts'], f['q'], d); m0 = A @ f['b']; Z = [A]
    for k, st in enumerate(np.r_[.1 * SX, .005, .02, .01][:len(f['q'])]): q = f['q'].copy(); q[k] += st; Z.append((design(f['parts'], q, d) @ f['b'] - m0)[:, None])
    Q = np.linalg.qr(np.hstack(Z) * w[:, None])[0]; r = d[5] * w; r = r - Q @ (Q.T @ r); C = []
    for P in PER: h = 2 * np.pi * d[0] / P; B = np.array([np.cos(h) * d[1], np.cos(h) * d[2], np.sin(h) * d[1], np.sin(h) * d[2]]).T * w[:, None]; B -= Q @ (Q.T @ B); C.append(np.linalg.qr(B)[0])
    C = np.array(C); g = lambda R: len(r) * np.log((R * R).sum(0) / np.maximum((R * R).sum(0) - (np.einsum('pnk,nm->pkm', C, R) ** 2).sum(1), 1e-9)); G = g(r[:, None])[:, 0]
    if not copies: return G
    R = np.array([rng.permutation(r) for _ in range(copies)]).T; R -= Q @ (Q.T @ R); return G, np.concatenate([g(R[:, i:i + 100])[OK].max(0) for i in range(0, copies, 100)])
def outer(d, f, npeaks, parts=('outer',)):                                  # blind: best periods of the search, then a full fit from each
    g = search(d, f).copy(); g[~OK] = 0; pk = []
    while len(pk) < npeaks: k = g.argmax(); pk.append(PER[k]); g[abs(FREQ - FREQ[k]) < 1.2 / SPAN] = 0
    return fit(parts, d, [np.r_[f['q'], np.log(P), e, h] for P in pk for e in (.1, .4) for h in (0, .33, .67)], f['j'])

# ---- 3. fits and comparisons
f0 = fit((), D, [np.r_[X0[:2], X0[2] + k * X0[0] / 8] for k in range(-3, 5)]); w0 = 1 / (D[6] ** 2 + f0['j'] ** 2); chi = lambda f: (linear(design(f['parts'], f['q'], D), D[5], w0)[1] ** 2 * w0).sum(); gain = lambda f, g=f0: n * np.log(chi(g) / chi(f)); pen = np.log(n)
G, mx = search(D, f0, 1000); fo = outer(D, f0, 4); P2 = np.exp(fo['q'][3]); el = elements(fo['b'][-4:], fo['b'][4], P2); plx = fo['b'][4]
say('data', '%s: %d of %d visits over %.0f days, typical error %.0f microarcsec' % (STAR['name'], n, len(V), SPAN, np.median(D[6]) * 1000), visits=n, span_d=round(SPAN))
say('blind search', 'strongest allowed period %.0f d, gain %.0f; 1000 shuffled copies: 99 %% below %.0f, highest %.0f' % (PER[OK][G[OK].argmax()], G[OK].max(), np.percentile(mx, 99), mx.max()), blind_period=round(PER[OK][G[OK].argmax()]), shuffled_max=round(mx.max()))
say('outer orbit', 'period %.0f d, eccentricity %.2f, shift %.0f microarcsec, tilt %.0f deg, %.1f Jupiter masses; gain %.0f; extra noise per visit %.0f -> %.0f microarcsec' % (P2, fo['q'][4], el[0] * 1000, np.degrees(np.arccos(el[1])), el[4], gain(fo), f0['j'] * 1000, fo['j'] * 1000), best_period=round(P2), best_mass=round(el[4], 1), gain=round(gain(fo)), noise_before=round(f0['j'] * 1000), noise_after=round(fo['j'] * 1000))
say('stability', 'the shortest stable period around this pair is %.0f d; the outer orbit is %.1f times wider than the narrowest stable one' % (PC, (P2 / PC) ** (2 / 3)), shortest_stable_d=round(PC), times_wider=round((P2 / PC) ** (2 / 3), 1))
alt = {m: fit((m,), D, [f0['q']], f0['j']) for m in ('steady', 'changing', 'scan angle', 'harmonics')}; kp = dict(steady=2, changing=4, harmonics=8); kp['scan angle'] = 4; best = gain(fo) - 7 * pen
say('other explanations', 'worse than the orbit by (penalty included): ' + ', '.join('%s %.0f' % (m, best - gain(f) + kp[m] * pen) for m, f in alt.items()), worse_by={m: round(best - gain(f) + kp[m] * pen) for m, f in alt.items()})
fh = fit(('harmonics', 'outer'), D, [fo['q']], f0['j']); say('inner orbit freer', 'gain of the outer orbit with free 2nd and 3rd harmonics of the inner period: %.0f' % gain(fh, alt['harmonics']), gain_with_harmonics=round(gain(fh, alt['harmonics'])))
L, ml = search(D, fo, 300); z = (PER > 80) & (PER < 100); say('left over', 'after the orbit: strongest %.1f d, gain %.0f (99 %% of shuffled copies below %.0f); at 80-100 d %.0f before and %.0f after' % (PER[L.argmax()], L.max(), np.percentile(ml, 99), G[z].max(), L[z].max()), left_over=round(L.max()), near90=[round(G[z].max()), round(L[z].max())])
alone = lambda P: max(n * np.log(chi(f0) / (linear(design(('outer',), np.r_[f0['q'], np.log(P), e, h], D), D[5], w0)[1] ** 2 * w0).sum()) for e in (0, .3, .6, .8) for h in np.arange(0, 1, .1))
LP = [alone(P) for P in (1000, 1300, 1700, 2100, 2800, 4000, 8000, 16000)]; say('longer periods', 'best gain of any orbit between 1000 and 16000 d: %.0f' % max(LP), longer_periods=round(max(LP)))
def surprise(f, te, tr):                                                    # -2 ln(probability) of visits the fit has not seen
    A = design(f['parts'], f['q'], tr); C = np.linalg.pinv((A / (tr[6] ** 2 + f['j'] ** 2)[:, None]).T @ A); B = design(f['parts'], f['q'], te); v = te[6] ** 2 + f['j'] ** 2 + np.einsum('ij,jk,ik->i', B, C, B); r = te[5] - B @ f['b']; return (r * r / v + np.log(v)).sum()
cv = []
for blk in np.array_split(np.arange(n), 10): tr, te = np.delete(D, blk, 1), D[:, blk]; a = fit((), tr, [f0['q']], f0['j']); o = outer(tr, a, 2); c = fit(('changing',), tr, [a['q']], a['j']); cv.append((surprise(a, te, tr) - surprise(o, te, tr), surprise(a, te, tr) - surprise(c, te, tr), np.exp(o['q'][3])))
cv = np.array(cv); say('prediction', 'ten blocks of unseen visits: orbit better by %.0f in -2 ln(probability), better in %d of 10; changing acceleration %+.0f; periods found without each block %.0f-%.0f d' % (cv[:, 0].sum(), (cv[:, 0] > 0).sum(), cv[:, 1].sum(), cv[:, 2].min(), cv[:, 2].max()), prediction=round(cv[:, 0].sum()), blocks_better=int((cv[:, 0] > 0).sum()), prediction_changing=round(cv[:, 1].sum()), periods_blocks=[round(cv[:, 2].min()), round(cv[:, 2].max())])
fa = fit(('steady', 'outer'), D, [fo['q']], fo['j']); A = design(fa['parts'], fa['q'], D); C = np.linalg.pinv((A / (D[6] ** 2 + max(fa['j'], .01) ** 2)[:, None]).T @ A); u = 2 * .36525 ** 2 * 1000; up = np.hypot(*(abs(fa['b'][9:11]) + 3 * np.sqrt(np.diag(C)[9:11]))) * u; far = [np.sqrt(m * 39.48 * plx * 1000 / up) for m in (.3, .5)]
say('far companion', 'with a steady acceleration added, as from a distant companion, the period is %.0f d and the gain rises only to %.0f' % (np.exp(fa['q'][3]), gain(fa)), period_with_acceleration=round(np.exp(fa['q'][3])))
say('curvature', 'below %.0f microarcsec per year^2 (3 sigma): a hidden pair of 0.3 / 0.5 solar masses must be more than %.0f / %.0f au away, %.1f / %.1f arcsec if side by side' % (up, *far, *[x * plx / 1000 for x in far]), hidden_pair_au=[round(x) for x in far], hidden_pair_arcsec=[round(x * plx / 1000, 1) for x in far])

# a faint pair of stars hidden in the same image: its light (fraction f, separation s) shifts the position by f*K(u), u = s*cos(scan angle - direction), so it leaves errors no orbit removes
KS = (lambda u: u * np.exp(-.5 * (u / 90) ** 2), lambda u: u * np.exp(-.5 * (u / 150) ** 2), lambda u: u / (1 + (u / 90) ** 2))   # Lindegren 2022 for faint light; a wider image; an image with strong wings
MG, MM = np.array([3.9, 4.7, 5.7, 6.5, 7.3, 8.3, 9.2, 10, 10.9, 12, 13, 14.9, 17.5]), np.array([1.2, 1, .9, .8, .7, .6, .5, .4, .3, .2, .15, .1, .08])    # absolute G and mass of ordinary stars (rounded from Pecaut & Mamajek 2013)
w = 1 / np.sqrt(D[6] ** 2 + max(fo['j'], .01) ** 2); A = design(fo['parts'], fo['q'], D); m0 = A @ fo['b']; Z = [A]
for k, st in enumerate(np.r_[.1 * SX, .005, .02, .01]): q = fo['q'].copy(); q[k] += st; Z.append((design(fo['parts'], q, D) @ fo['b'] - m0)[:, None])
Q = np.linalg.qr(np.hstack(Z) * w[:, None])[0]; r = D[5] * w; r = r - Q @ (Q.T @ r); blow = max(1, np.sqrt(r @ r / (n - Q.shape[1]))); SEP = np.array([30, 40, 50, 60, 75, 90, 110, 150, 200, 300, 400, 500, 700, 1000, 1500.]); LIM, SIG = [], 0
for s in SEP:
    x = 0
    for p in np.radians(np.arange(0, 360, 10)):
        for K in KS: z = K(s * np.cos(D[4] - p)) * w; z -= Q @ (Q.T @ z); e = (z @ z) ** -.5; v = z @ r * e * e; x = max(x, max(v, 0) + 3 * e * blow); SIG = max(SIG, v / e / blow)
    LIM.append(min(x, 1))
def wobble(f):                                                              # largest shift a pair of ordinary stars (or star + brown dwarf) with this share of the light can make at the outer period
    m = np.interp(STAR['g_mag'] + 5 * np.log10(plx / 100) - 2.5 * np.log10(f), MG, MM); y = np.linspace(.05, 1, 60); y = y[m * y > .02]; mag = lambda v: np.interp(-v, -MM, MG); l = 10 ** (-.4 * (mag(m * y) - mag(m))) * (m * y > .075)
    return ((m * (1 + y) * (P2 / 365.25) ** 2) ** (1 / 3) * abs(y / (1 + y) - l / (1 + l))).max() * plx * f * 1000
WB = np.array([wobble(f) for f in LIM]); near = np.interp(-np.log(el[0] * 1000), -np.log(WB[:9]), SEP[:9]); au = near / plx; rr = np.logspace(.7, 3, 200); ch = max((1 - np.sqrt(1 - np.clip(np.minimum(au, rr ** 3 * up / (39.48 * m * plx * 1000)) / rr, 0, 1) ** 2)).max() for m in (.2, .3, .5))
say('hidden pair', 'strongest sign of a blended star %.1f sigma in %d places; light allowed at 0.1 / 0.2 / 0.5 / 1 arcsec: %s %%; beyond %.2f arcsec (%.0f au) an ordinary pair makes less than the measured shift; nearer ones need a line-up with the star: at most %.1f %% of directions' % (SIG, len(SEP) * 36, ' / '.join('%.2f' % (100 * np.interp(x, SEP, LIM)) for x in (100, 200, 500, 1000)), near / 1000, au, 100 * ch), blend_sigma=round(SIG, 1), hidden_pair_beyond_arcsec=round(near / 1000, 2), hidden_pair_lineup_percent=round(100 * ch, 1), light_allowed_percent={str(int(a)): round(100 * b, 2) for a, b in zip(SEP, LIM)})

# the signal in parts of the data: 1 = full size, 0 = absent
A = design((), fo['q'][:3], D); sg = design(('outer',), fo['q'], D)[:, -4:] @ fo['b'][-4:]
def part(m): B = np.hstack([A, (sg * m)[:, None], (sg * ~m)[:, None]]); C = np.linalg.inv((B * w[:, None] ** 2).T @ B); b = C @ (B.T @ (w ** 2 * D[5])); return ['%.2f +- %.2f' % (b[-2 + k], C[-2 + k, -2 + k] ** .5) for k in (0, 1)]
PT = dict(telescopes=part(D[7] == 0), halves=part(D[0] < np.median(D[0]))); say('parts', 'size of the signal in each telescope %s and %s; in each half of the visits %s and %s' % (*PT['telescopes'], *PT['halves']), parts=PT)

# ordinary stars within one degree, seen in the same scans: do they show it too?
N = {}
for r in read('neighbours.csv'): N.setdefault(r['star'], []).append([float(r[k]) for k in ('time_d', 'scan_angle_deg', 'parallax_factor', 'position_mas', 'error_mas')])
def turn(t, P, s, c): h = 2 * np.pi * t / P; return np.array([np.cos(h) * s, np.cos(h) * c, np.sin(h) * s, np.sin(h) * c]).T
def simple(t, s, c, B, y, e, j, P): v = 1 / (e * e + j * j); c0 = (linear(B, y, v)[1] ** 2 * v).sum(); b, r = linear(np.hstack([B, turn(t, P, s, c)]), y, v); return len(y) * np.log(c0 / (r * r * v).sum()), elements(b[-4:], 1., P)[0] * 1000
own = simple(D[0], D[1], D[2], design((), f0['q'], D), D[5], D[6], f0['j'], P2); res = []
for v in N.values():
    t, a, pf, y, e = np.array(v).T; s, c = np.sin(np.radians(a)), np.cos(np.radians(a)); B = np.array([s, c, s * t / 1000, c * t / 1000, pf]).T; j = .05
    for _ in range(5): r = linear(B, y, 1 / (e * e + j * j))[1]; k = abs(r) < 5 * np.sqrt(e * e + j * j); t, s, c, y, e, B = t[k], s[k], c[k], y[k], e[k], B[k]; r = linear(B, y, 1 / (e * e + j * j))[1]; j = extra_noise(r, e, 5)
    res.append(simple(t, s, c, B, y, e, j, P2))
res = np.array(res); say('neighbours', 'same simple test at the outer period: this star gain %.0f, shift %.0f microarcsec; %d neighbours: middle gain %.0f, shift %.0f; %d of them above gain 20' % (*own, len(res), *np.median(res, 0), (res[:, 0] > 20).sum()), own_simple=[round(x) for x in own], neighbours=dict(stars=len(res), middle_gain=round(np.median(res[:, 0])), middle_shift=round(np.median(res[:, 1])), above_20=int((res[:, 0] > 20).sum()), highest=[round(x) for x in res[res[:, 0].argmax()]]))

# ---- 4. error ranges: Markov chains; the size is given a prior flat in ln(size), all directions equally likely, 10 % error on the stars' mass
def logp(z):
    q, lj = z[:6], z[6]
    if not (PC < np.exp(q[3]) < 4000 and 0 <= q[4] < .9 and 0 <= q[1] < .95 and -7 < lj < -1.5): return -np.inf, None, None
    s = np.sqrt(D[6] ** 2 + np.exp(2 * lj)); A = design(('outer',), q, D) / s[:, None]; K = np.linalg.cholesky(A.T @ A); b = np.linalg.solve(K.T, np.linalg.solve(K, A.T @ (D[5] / s))); r = D[5] / s - A @ b
    return -.5 * (r @ r + (((q[:3] - X0) / SX) ** 2).sum()) - np.log(s).sum() - np.log(np.diag(K)).sum(), b, K
def chain(C, z, m):
    K = np.linalg.cholesky(C); p = logp(z); keep = []
    for _ in range(m):
        y = z + K @ rng.normal(size=7); r = logp(y)
        if np.log(rng.random()) < r[0] - p[0]: z, p = y, r
        keep.append((z, p))
    return keep
z0 = np.r_[fo['q'], np.log(max(fo['j'], .005))]; pilot = chain(np.diag(np.r_[SX / 6, .02, .05, .02, .2] ** 2), z0, 2500); C = np.cov(np.array([k[0] for k in pilot[500:]]).T) * .7 + np.diag(np.r_[SX / 60, .001, .003, .001, .02] ** 2); CH = [chain(C, pilot[-1 - 300 * i][0], 5000)[500:] for i in range(4)]
m_ = np.array([[k[0][[3, 4]] for k in c] for c in CH]); rhat = np.sqrt(1 + m_.mean(1).var(0, ddof=1) / m_.var(1, ddof=1).mean(0)); S_ = []
for c in CH:
    for z, (_, b, K) in c[::6]:
        b = b + np.linalg.solve(K.T, rng.normal(size=len(b))); P = np.exp(z[3]); mp = MP * max(rng.normal(1, .1), .5); a, ci, om, w_, m = elements(b[-4:], b[4], P, mp); _, c1, o1, _, _ = elements(b[5:9], b[4], z[0]); si = np.sqrt(1 - ci ** 2); S1 = np.sqrt(1 - c1 ** 2); ax = ((mp + m / 1047.57) * (P / 365.25) ** 2) ** (1 / 3)
        S_.append((P, z[4], a * 1000, np.degrees(np.arccos(ci)), m, ax, STAR['luminosity_sun'] / ax ** 2, 28.43 * m * si / ((mp + m / 1047.57) ** (2 / 3) * (P / 365.25) ** (1 / 3) * np.sqrt(1 - z[4] ** 2)), *sorted(np.degrees(np.arccos(np.clip(ci * c1 + k * si * S1 * np.cos(om - o1), -1, 1))) for k in (1, -1)), 1 / (a ** 4 * max(si, .05) ** 2)))
S_ = np.array(S_); W = S_[:, -1]
def pct(k, p): i = np.argsort(S_[:, k]); c = np.cumsum(W[i]); return np.interp(np.array(p) * c[-1], c, S_[i, k])
names = ('period_d', 'eccentricity', 'shift_uas', 'tilt_deg', 'mass_jupiter', 'distance_au', 'light_earth', 'pull_m_s', 'angle_low_deg', 'angle_high_deg'); PO = {k: [float('%.3g' % x) if x < 100 else round(x) for x in pct(i, (.5, .16, .84, .025, .975))] for i, k in enumerate(names)}
for k, v in PO.items(): say(k, 'middle %s, 68 %% range %s to %s, 95 %% range %s to %s' % tuple(v))
say('chains', 'agreement of the 4 chains (1 = perfect): %.3f, %.3f; chance that the mass is below 13 Jupiter masses %.3f' % (*rhat, W[S_[:, 4] < 13].sum() / W.sum()), ranges=PO, rhat=[round(x, 3) for x in rhat], below13=round(W[S_[:, 4] < 13].sum() / W.sum(), 3))

# ---- 5. a third star instead of a planet would pull the pair by km/s: Gaia's own speeds; and spots on the star
R = np.array([[float(r[k]) for k in ('time_d', 'speed_km_s', 'error_km_s')] for r in read('gaia_speeds.csv')]).T; cs = lambda t, P, e, T0: (lambda X, Y: (X / np.hypot(X, Y), Y / np.hypot(X, Y)))(*kepler(t, P, e, T0)); c2, s2 = cs(R[0], P2, fo['q'][4], fo['q'][5] * P2); shape = c2 * np.cos(el[3]) - s2 * np.sin(el[3]) + fo['q'][4] * np.cos(el[3])
def speeds(q, j, full=False): A = np.array([np.ones(R.shape[1]), *cs(R[0], *q), shape]).T; w = 1 / (R[2] ** 2 + j * j); b, r = linear(A, R[1], w); return (b, r, np.sqrt(np.linalg.inv((A * w[:, None]).T @ A)[3, 3])) if full else np.r_[r * np.sqrt(w), (q - X0) / (SX / 3)]
j = .3
for _ in range(4): q = least_squares(speeds, X0, x_scale=SX, args=(j,), bounds=([-np.inf, 0, -np.inf], [np.inf, .95, np.inf])).x; b, r, eb = speeds(q, j, True); j = extra_noise(r, R[2], 7)
m3 = STAR['masses_sun'][0]; Mt = MP + m3; star = 29.785 * m3 / Mt * np.sqrt(Mt / (Mt * (P2 / 365.25) ** 2) ** (1 / 3)) * np.sqrt(1 - el[1] ** 2)
say('speeds', '%d speeds: at the outer period %.2f +- %.2f km/s; a third star that hides its shift behind its own light would give about %.0f km/s; inner pair %.1f km/s' % (R.shape[1], b[3], eb, star, np.hypot(b[1], b[2])), speed_outer=[round(b[3], 2), round(eb, 2)], speed_star=round(star))
say('spots', 'the radius of the star is %.0f microarcsec, the wobble %.0f; spots move the centre of light by a few per cent of the radius at most' % (STAR['radius_sun'] * 4.65 * plx, el[0] * 1000), star_radius_uas=round(STAR['radius_sun'] * 4.65 * plx))

# ---- 6. graph: shift of the pair to the east and north in ten parts of the outer orbit
A = design(fo['parts'], fo['q'], D); res = D[5] - A[:, :-4] @ fo['b'][:-4]; ph = (D[0] / P2 - fo['q'][5]) % 1; s = np.sqrt(D[6] ** 2 + fo['j'] ** 2); out = [['series', 'phase', 'shift_microarcsec', 'error']]
for i in range(10):
    k = (ph >= i / 10) & (ph < (i + 1) / 10)
    if k.sum() < 4: continue
    B = np.array([D[1][k], D[2][k]]).T / s[k][:, None]; N = np.linalg.inv(B.T @ B); x = N @ (B.T @ (res[k] / s[k]))
    if np.sqrt(np.diag(N)).max() < .06: out += [['%s' % l, '%.3f' % ph[k].mean(), '%.1f' % (x[m] * 1000), '%.1f' % (np.sqrt(N[m, m]) * 1000)] for m, l in enumerate(('east', 'north'))]
X, Y = kepler(np.linspace(0, 1, 41), 1., fo['q'][4], 0.); B, A_, G_, F = fo['b'][-4:]; out += [[l, '%.3f' % p, '%.1f' % (v * 1000), ''] for l, y in (('model east', B * X + G_ * Y), ('model north', A_ * X + F * Y)) for p, v in zip(np.linspace(0, 1, 41), y)]
csv.writer(open(os.path.join(HERE, 'outer_orbit.csv'), 'w', newline='')).writerows(out); json.dump(OUT, open(os.path.join(HERE, 'results.json'), 'w'), indent=1, default=float)
