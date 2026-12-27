"""Recomputes the numbers of the page from the tables beside it.
Run: uv run --no-project --with numpy,scipy python check.py   (under a minute)"""
import csv, os, numpy as np
from scipy.optimize import minimize
from scipy.stats import mannwhitneyu
D = os.path.dirname(os.path.abspath(__file__))+'/'; AU = 499.00478384  # light-seconds
num = lambda x: float(x) if x not in ('', None) else np.nan
read = lambda f: list(csv.DictReader(open(D+f)))
stars, orbits, fits = read('stars.csv'), read('gaia_orbits.csv'), read('visit_fits.csv')
S = {(s['kic'], float(s['clock_period_d'])): s for s in stars}; rng = np.random.default_rng(1)
col = lambda rows, *k: [np.array([num(r[q]) for r in rows]) for q in k]

def partner(f, m1):
    """mass of the partner (Suns) from the mass function f and the mass m1 of the pulsating star"""
    f, m1 = np.broadcast_arrays(np.asarray(f, float), m1); lo, hi = np.full(f.shape, 1e-4), np.full(f.shape, 1e4)
    for _ in range(80):
        c = np.sqrt(lo*hi); up = c**3/(m1+c)**2 > f; hi = np.where(up, c, hi); lo = np.where(up, lo, c)
    return lo

# ---------- 1. periods ----------
def periods():
    P, eP, p, ep = col([dict(r, e=S[r['kic'], float(r['clock_period_d'])]['clock_period_err']) for r in orbits], 'clock_period_d', 'e', 'orbit_period_d', 'orbit_period_err')
    near = lambda i: abs(p[i]/P-1) < .05; loose = lambda i: abs(p[i]-P) < np.maximum(.05*P, 5*np.hypot(eP, ep[i]))
    I = np.arange(len(P)); kic = np.array([r['kic'] for r in orbits]); mix = [rng.permutation(I) for _ in range(2000)]
    print(f'clocks: {len(stars)} orbits of {len({s["kic"] for s in stars})} stars; with a Gaia DR4 orbit: {len(set(kic))} stars ({len(kic)} pairs)')
    print(f'periods within 5%: {near(I).sum()} pairs, {len(set(kic[near(I)]))} stars; within 5% or 5 sigma: {loose(I).sum()} pairs, {len(set(kic[loose(I)]))} stars')
    print(f'same with orbits dealt out at random: {100*np.mean([near(i).mean() for i in mix]):.1f}% and {100*np.mean([loose(i).mean() for i in mix]):.1f}% of pairs')
    d, sig, n = abs(p/P-1), abs(p-P)/np.hypot(eP, ep), len(P); far = loose(I) & ~near(I)
    print(f'within 10%: {(d < .1).sum()} pairs; not within 5% but within 5 sigma: {far.sum()} pairs, {(far & (sig < 3)).sum()} of them within 3 sigma; neither: {(~loose(I)).sum()} pairs:', ', '.join(f'{k} {a:.0f}/{b:.0f} d' for k, a, b in zip(kic[~loose(I)], P[~loose(I)], p[~loose(I)])))
    J = [S[r['kic'], float(r['clock_period_d'])] for r in orbits]; (e1, s1, w1, u1), (e2, s2, w2, u2) = col(J, 'clock_ecc', 'clock_ecc_err', 'clock_omega_deg', 'clock_omega_err'), col(orbits, 'orbit_ecc', 'orbit_ecc_err', 'orbit_omega_deg', 'orbit_omega_err')
    k = np.where(near(I) & (e1 > .2) & (s2 < .15))[0]; x = (e2-e1)[k]/np.hypot(s1, s2)[k]; h = k[np.hypot(u1, u2)[k] < 30]; turn = lambda a, b: (a-b+90) % 180-90; mix = [rng.permutation(len(k)) for _ in range(2000)]; mih = [rng.permutation(len(h)) for _ in range(2000)]
    print(f'periods within 5%, eccentricity above 0.2: n {len(k)}, median difference of eccentricity {np.median(abs(e2-e1)[k]):.3f} ({np.mean([np.median(abs(e2[k]-e1[k][q])) for q in mix]):.3f} if dealt out at random), {np.median(abs(x))*1.4826:.2f} times the errors')
    print(f'direction of the long axis (half turns ignored): n {len(h)}, median difference {np.median(turn(w2, w1)[h]):+.1f} deg, within 20 deg {100*np.mean(abs(turn(w2, w1)[h]) < 20):.0f}% ({100*np.mean([np.mean(abs(turn(w2[h], w1[h][q])) < 20) for q in mih]):.0f}% at random)')
    return loose(I)

# ---------- 2. parallax offset ----------
def table_sample():
    """single-pulsator stars whose Gaia table orbit has the clock's period; returns arrays for the fit"""
    R = []; seen = set(); P0 = same
    for r, ok in zip(orbits, P0):
        s = S[r['kic'], float(r['clock_period_d'])]
        if not ok or s['pulsators'] != '1' or r['kic'] in seen: continue
        seen.add(r['kic']); e = np.array([num(r['orbit_parallax_err']), num(r['orbit_size_err']), np.radians(num(r['inclination_err']))]); a, b, c = [np.nan_to_num(num(r[k])) for k in ('corr_parallax_size', 'corr_parallax_incl', 'corr_size_incl')]
        R.append((float(r['clock_period_d']), num(s['clock_size_s']), num(s['clock_size_err']), num(r['orbit_size_mas']), np.radians(num(r['inclination'])), num(r['orbit_parallax']), num(s['star_mass']), num(s['gaia_correction']), abs(float(r['orbit_period_d'])/float(r['clock_period_d'])-1) < .05, np.array([[1, a, b], [a, 1, c], [b, c, 1]])*np.outer(e, e), s['kic']))
    P, t, et, a, i, p, m, g, n = [np.array([r[k] for r in R], float) for k in range(9)]; C = np.array([r[9] for r in R]); m = np.where(np.isfinite(m), m, 1.75)
    m2 = partner((t/AU/np.sin(i))**3/(P/365.25)**2, m); ratio = a*np.sin(i)*AU/(t*p); J = np.stack([-1/p, 1/a, 1/np.tan(i)], 1); err = np.sqrt(np.einsum('ni,nij,nj->n', J, C, J)+(et/t)**2)
    return dict(P=P, t=t, et=et, a=a, i=i, p=p, C=C, m2=m2, ratio=ratio, err=err, g=g, near=n > 0, kic=np.array([r[10] for r in R]))
def offset(T, k, mode='add'):
    """size on the sky = (parallax + z) * scale * clock size; extra relative scatter x is fitted too"""
    a, i, p, t, et, C = [T[q][k] for q in ('a', 'i', 'p', 't', 'et', 'C')]; A = t/AU
    def cost(q):
        z, s = (q[0], 1.) if mode == 'add' else (0., q[0]) if mode == 'scale' else (q[0], q[2]); mu = s*(p+z)*A; J = np.stack([-s*A, np.sin(i), a*np.cos(i)], 1)
        v = np.einsum('ni,nij,nj->n', J, C, J)+(mu*et/t)**2+(q[1]*mu)**2; return .5*np.sum((a*np.sin(i)-mu)**2/v+np.log(v))
    r = minimize(cost, {'add': [.05, .05], 'scale': [1., .05], 'both': [.05, .05, 1.]}[mode], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-6, maxiter=4000)); return r.x, r.fun
def visit_offset(lab, lo=0, hi=1e9):
    R = [r for r in fits if r['fit'] == lab and lo <= num(r['clock_period_d']) < hi and num(r['orbit_gain']) > 30 and num(r['clock_misfit']) < 16 and not num(r['neighbour_arcsec']) < 3 and num(r['partner_mass']) < .6 and num(r['ratio_err'])/num(r['ratio']) < .15 and (lab == 'B' or (num(r['partner_mass_err']) < .1 and num(r['inclination_err']) > 0))]
    p, q, e = col(R, 'parallax', 'ratio', 'ratio_err'); z = (q-1)*p; w = 1/((e*p)**2+(.04*p)**2); f = lambda i: (z[i]*w[i]).sum()/w[i].sum(); n = len(z)
    return f(np.arange(n)), np.std([f(rng.integers(0, n, n)) for _ in range(2000)]), np.median(z), n
def offsets():
    T = table_sample(); every = T['m2'] < .6; sure = every & (T['err'] < .15) & (T['P'] < 1500); print('offset: what must be added to the raw DR4 parallax, in mas (partners below 0.6 Suns)')
    for lab, k in (('table orbits, size error < 15%', sure), ('table orbits, size error < 8%', every & (T['err'] < .08)), ('table orbits, size error < 5%', every & (T['err'] < .05)), ('table orbits, no error cut', every), ('  within 5% in period, size < 15%', sure & T['near']), ('  within 5% in period, no cut', every & T['near']), ('  no error cut, P < 500 d', every & (T['P'] < 500)), ('  no error cut, P > 500 d', every & (T['P'] >= 500)), ('  size error < 8%, P < 500 d', every & (T['err'] < .08) & (T['P'] < 500))):
        k = np.where(k)[0]; (z, x), c = offset(T, k); b = np.std([offset(T, rng.choice(k, len(k)))[0][0] for _ in range(100)]); (s, _), cs = offset(T, k, 'scale'); q, _ = offset(T, k, 'both'); print(f'  {lab:33s} n {len(k):3d}: {z:+.4f} +- {b:.4f}, extra scatter {100*abs(x):.1f}%; as a scale instead {s:.3f}, worse by {cs-c:.1f} in log-likelihood; both free {q[0]:+.3f} and {q[2]:.3f}')
    a, b = [np.where(every & k)[0] for k in (T['P'] < 500, T['P'] >= 500)]; x = [offset(T, rng.choice(a, len(a)))[0][0]-offset(T, rng.choice(b, len(b)))[0][0] for _ in range(150)]; print(f'  short periods minus long ones: {np.mean(x):+.3f} +- {np.std(x):.3f}')
    for lab in 'AB':
        for part, lo, hi in (('', 0, 1e9), ('P < 500 d', 0, 500), ('P > 500 d', 500, 1e9)): z, e, m, n = visit_offset(lab, lo, hi); print(f'  per-visit fit {lab} {part:17s} n {n:3d}: {z:+.4f} +- {e:.4f}, median of single stars {m:+.4f}')
    print(f'  Gaia\'s own correction for these stars: {np.nanmean(T["g"][every]):+.4f}')
    R = {r['gaia_dr4']: r for r in orbits if r['orbit_parallax']}; D3 = [dict(r, **{k: R[r['gaia_dr4']][k] for k in ('orbit_parallax', 'orbit_parallax_err')}) for r in read('dr3_parallax.csv')]; p3, e3, c3, u, p4, e4 = col(D3, 'dr3_parallax', 'dr3_parallax_err', 'dr3_correction', 'dr3_ruwe', 'orbit_parallax', 'orbit_parallax_err'); x = p3+c3-p4; w = 1/(e3**2+e4**2+.02**2); f = lambda i: (x[i]*w[i]).sum()/w[i].sum()
    for lab, k in (('all', u > 0), ('DR3 ruwe below 1.4', u < 1.4)): k = np.where(k)[0]; print(f'  corrected DR3 parallax minus raw DR4, {lab}: n {len(k)}, {f(k):+.4f} +- {np.std([f(rng.choice(k, len(k))) for _ in range(1000)]):.4f}, median {np.median(x[k]):+.4f}')
    for lo, hi in ((0, .6), (.6, .8), (.8, 1.1), (1.1, 99)): k = (T['m2'] >= lo) & (T['m2'] < hi) & (T['err'] < .15); print(f'  partner {lo}-{hi} Suns: n {k.sum():3d}, median Gaia size / clock size {np.median((T["ratio"]*T["p"]/(T["p"]+T["g"]))[k]):.2f} (corrected parallax)')
    return T, every, sure

# ---------- 3. speeds ----------
def galactic(ra, de, pr, pd):
    A = np.array([[-.0548755604, -.8734370902, -.4838350155], [.4941094279, -.44482963, .7469822445], [-.867666149, -.1980763734, .4559837762]]); a, d = np.radians(ra), np.radians(de)
    u = np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)]); e = np.array([-np.sin(a), np.cos(a), 0*a]); n = np.array([-np.sin(d)*np.cos(a), -np.sin(d)*np.sin(a), np.cos(d)]); return A@u, A@(pr*e+pd*n)
def speeds(sun=(11.1, 12.24, 7.25), R0=8.18, V=233.):
    """speed across the sky, km/s, against a circular orbit around the Galaxy"""
    ra, de, pr, pd, p, g = col(stars, 'ra', 'dec', 'pmra', 'pmdec', 'parallax', 'gaia_correction'); p = p+np.where(np.isfinite(g), g, .054); u, m = galactic(ra, de, pr, pd); d = 1/p
    x, y = R0-d*u[0], d*u[1]; r = np.hypot(x, y); w = np.array(sun)[:, None]-np.array([V*y/r, V*x/r-V, 0*r]); w = w-(w*u).sum(0)*u; return np.sqrt(((4.740471*d*m+w)**2).sum(0)), d
def groups():
    v, d = speeds(); P, e, t, m, p, n = col(stars, 'clock_period_d', 'clock_ecc', 'clock_size_s', 'star_mass', 'parallax', 'pulsators'); m = np.where(np.isfinite(m), m, 1.75); least = partner((t/AU)**3/(P/365.25)**2, m)
    kic = np.array([s['kic'] for s in stars]); same_kic = {r['kic']+r['clock_period_d'] for r, ok in zip(orbits, same) if ok}; planned = np.array([s['kic']+s['clock_period_d'] not in same_kic for s in stars])
    ok = np.isfinite(v) & (p > .15) & (n == 1) & (P > 150) & (P < 1500); return v, d, m, ok & (e < .25) & (least < .65), ok & (e > .3), ok & (e > .3) & (least < .65), ok & (e < .25) & (least >= .65), planned, np.isin(kic, ['4243984', '6861400', '8500899', '11754974'])
def matched(v, d, m, a, b):
    """each star of a against stars of b within 25% in distance and 0.2 Suns in mass"""
    A, B = np.where(a)[0], np.where(b)[0]
    def med(A, B):
        w = np.zeros(len(v)); used = []
        for i in A:
            k = B[(abs(np.log(d[B]/d[i])) < .25) & (abs(m[B]-m[i]) < .2)]
            if len(k): used.append(i); w[k] += 1/len(k)
        h = np.where(w > 0)[0]; o = h[np.argsort(v[h])]; c = np.cumsum(w[o]); return np.median(v[used]), v[o][np.searchsorted(c, c[-1]/2)], len(used)
    x = med(A, B); r = [np.divide(*med(rng.choice(A, len(A)), np.unique(rng.choice(B, len(B))))[:2]) for _ in range(500)]; return *x, *np.percentile(r, [2.5, 97.5])
def motion():
    v, d, m, low, high, light, heavy, planned, known = groups(); print('speed across the sky, km/s: round orbits (e < 0.25, light partner) against stretched ones (e > 0.3)')
    for lab, a, b in (('all', low, high), ('light partners in both groups', low, light), ('test planned before looking', low & planned, high & planned), ('  the same, light in both', low & planned, light & planned), ('without the known fast stars', low & ~known, high & ~known), ('  the same, light in both', low & ~known, light & ~known), ('round, light against heavier', low, heavy), ('round heavier against stretched', heavy, high), ('stretched, light against heavier', light, high & ~light)):
        r = [np.median(rng.choice(v[a], a.sum()))/np.median(rng.choice(v[b], b.sum())) for _ in range(3000)]; print(f'  {lab:31s} n {a.sum():3d}/{b.sum():3d}: median {np.median(v[a]):.1f} / {np.median(v[b]):.1f}, ratio {np.median(v[a])/np.median(v[b]):.1f} ({np.percentile(r, 2.5):.1f} to {np.percentile(r, 97.5):.1f}), chance {mannwhitneyu(v[a], v[b]).pvalue:.0e}')
        if lab in ('all', 'light partners in both groups', 'test planned before looking'): q = matched(v, d, m, a, b); print(f'      matched in distance and mass  n {q[2]}: {q[0]:.1f} / {q[1]:.1f}, ratio {q[0]/q[1]:.1f} ({q[3]:.1f} to {q[4]:.1f})')
    k = np.where(low | high)[0]; L = low[k]; print(f'  labels shuffled: chance below 1% in {100*np.mean([mannwhitneyu(v[k][q], v[k][~q]).pvalue < .01 for q in (rng.permutation(L) for _ in range(2000))]):.1f}% of trials')
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): same = periods()
if __name__ == '__main__': rng = np.random.default_rng(1); periods(); offsets(); motion()
