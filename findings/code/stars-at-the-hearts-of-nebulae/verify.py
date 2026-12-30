#!/usr/bin/env python3
"""Recomputes the numbers quoted in the entry from the tables in this folder. Standard library only."""
import csv, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); BAD = []
def table(n): return list(csv.DictReader(open(os.path.join(HERE, n))))
def col(T, k): return [float(r[k]) if r[k] not in ('', 'nan') else math.nan for r in T]
def check(label, value, lo, hi, quoted):
    ok = lo <= value <= hi; print(('ok   ' if ok else 'FAIL ') + f'{label}: {value:.4g}  (text: {quoted})')
    if not ok: BAD.append(label)
def solve(A, b):
    n = len(b); M = [r[:] + [v] for r, v in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda q: abs(M[q][i])); M[i], M[p] = M[p], M[i]
        for q in range(n):
            if q != i:
                f = M[q][i]/M[i][i]; M[q] = [x - f*y for x, y in zip(M[q], M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
def lsq(cols, y, w=None):
    w = w or [1.]*len(y); A = [[sum(k*a*b for k, a, b in zip(w, p, q)) for q in cols] for p in cols]
    return solve(A, [sum(k*a*b for k, a, b in zip(w, p, y)) for p in cols])
def line(x, y):
    m = sum(x)/len(x); c = lsq([[1.]*len(x), [a - m for a in x]], y); r = [b - c[0] - c[1]*(a - m) for a, b in zip(x, y)]
    s = math.sqrt(sum(q*q for q in r)/(len(x) - 2)); return c[1], s/math.sqrt(sum((a - m)**2 for a in x)), s

print('Hen 2-70')
d = table('hen270_decam_i.csv'); y, m, n = col(d, 'year'), col(d, 'mag_diff'), col(d, 'neighbour_star')
base = st.median(b for a, b in zip(y, m) if a < 2017.5); f = {round(a, 2): b - base for a, b in zip(y, m)}
check('DECam i, fade in January 2024', f[2024.08], 2.40, 2.55, '2.5 mag'); check('  it is the deepest point', max(f.values()) - f[2024.08], 0, 0, 'deepest')
check('DECam i, fade in June 2025', f[2025.46], 1.95, 2.10, '2.0 mag'); check('DECam images', len(d), 17, 17, '17')
check('neighbour 7.5 arcsec away, largest change', max(abs(q - st.median(n)) for q in n), 0, .08, 'below 0.08 mag')
g = table('hen270_gaia.csv'); y, G = col(g, 'year'), col(g, 'G'); early = [b for a, b in zip(y, G) if a < 2017.3]
check('Gaia G before 2017.3', st.median(early), 15.715, 15.725, '15.72'); check('  scatter', st.stdev(early), 0, .025, '0.02'); check('Gaia G, end of 2019', st.median(b for a, b in zip(y, G) if a > 2019.75) - st.median(early), .75, .85, '0.8 mag fainter')
w = table('hen270_wise.csv'); y, W1, W2 = col(w, 'year'), col(w, 'W1'), col(w, 'W2'); b1 = st.median(b for a, b in zip(y, W1) if 2014 < a < 2017.6); b2 = st.median(b for a, b in zip(y, W2) if 2014 < a < 2017.6); fw = dict(zip([round(a, 2) for a in y], [b - b1 for b in W1]))
check('WISE 3.4 micron, January 2024', fw[2024.06], 1.25, 1.35, '1.3 mag'); check('WISE 3.4 micron, deepest', max(fw.values()), 1.3, 1.45, '1.4 mag'); check('WISE 4.6 micron, deepest', max(b - b2 for b in W2), .83, .93, '0.9 mag')
check('3.4 micron fade over i fade, January 2024', fw[2024.06]/f[2024.08], .47, .58, 'about half')

print('UVQS J1847')
s = table('uvqs1847_dupont_spectrum.csv'); wl, fl, er = col(s, 'wavelength_A'), col(s, 'counts'), col(s, 'error')
def ew(l0, others=()):
    k = [i for i, x in enumerate(wl) if abs(x - l0) < 35 and all(abs(x - o) > 9 for o in others)]; x = [wl[i] - l0 for i in k]; yy = [fl[i] for i in k]; ww = [1/er[i]**2 for i in k]; best = None
    for c in [.25*q for q in range(0, 17)]:
        for sg in [1.2 + .1*q for q in range(0, 11)]:
            p = lsq([[math.exp(-.5*((a - c)/sg)**2) for a in x], [1.]*len(x), x], yy, ww); r = sum(v*(b - p[0]*math.exp(-.5*((a - c)/sg)**2) - p[1] - p[2]*a)**2 for a, b, v in zip(x, yy, ww))
            if best is None or r < best[0]: best = (r, p[0]*sg*math.sqrt(2*math.pi)/p[1], 2.3548*sg)
    return best[1]
E = dict(o4363=ew(4363.21, (4340.5,)), hb=ew(4861.33), o4959=ew(4958.91, (5006.8,)), o5007=ew(5006.84, (4958.9,)))
for k, lo, hi, q in (('o4363', 8.8, 10., '9.4'), ('hb', 12.6, 14, '13'), ('o4959', 22, 24, '23'), ('o5007', 68, 72, '70')): check('equivalent width (Angstrom) ' + k, E[k], lo, hi, q)
x = table('uvqs1847_gaia_lowres.csv'); lam, F = col(x, 'wavelength_nm'), col(x, 'flux_W_m2_nm'); idx = [2, 5, 6, 7] + list(range(13, 23)) + list(range(29, 34)); lx = [math.log(lam[i]) for i in idx]
c0, c1 = lsq([[1.]*len(idx), lx], [math.log(F[i]) for i in idx]); cont = lambda A: math.exp(c0 + c1*math.log(A/10))*100  # erg/s/cm2/Angstrom
R = (E['o4959']*cont(4958.9) + E['o5007']*cont(5006.8))/(E['o4363']*cont(4363.2)); check('[O III] (4959+5007)/4363', R, 5.8, 6.8, '6.3')
def ratio(T, n):  # three-level O++ (rates and collision strengths as in Osterbrock & Ferland)
    k = 8.617e-5; q = 8.629e-6/math.sqrt(T); A10, A21, A20 = 2.7e-2, 1.71, .223; q10, q20, q21 = q*2.29/5, q*.29, q*.58
    q01, q02, q12 = q*2.29/9*math.exp(-2.51/k/T), q*.29/9*math.exp(-5.35/k/T), q*.58/5*math.exp(-2.84/k/T)
    N = solve([[-(A10 + n*q10 + n*q12), A21 + n*q21], [n*q12, -(A21 + A20 + n*(q20 + q21))]], [-n*q01, -n*q02]); return N[0]*A10/4993*4363/(N[1]*A21)
def density(T):
    a, b = 3., 8.5
    for _ in range(60): c = (a + b)/2; a, b = (c, b) if ratio(T, 10**c) > R else (a, c)
    return 10**a
check('density for gas at 20,000 K', density(2e4), 1.5e6, 2.7e6, '2 million per cm3'); check('density for gas at 10,000 K', density(1e4), .6e7, 1.3e7, '10 million per cm3')
hb = E['hb']*cont(4861.3); D = 6*3.086e21; L = 4*math.pi*D**2*hb; size = []
for n in (2e6, 1e7):
    M = L*1.4*1.67e-24/(n*1.24e-25); size.append((3*M/(1.4*1.67e-24*n)/4/math.pi)**(1/3)/1.496e13); print(f'     density {n:.0e}: glowing gas {M/1.989e33:.1e} solar masses, radius {size[-1]:.0f} au, {size[-1]*1.496e8/20/3.156e7:.1f} years at 20 km/s')
check('radius (au), dense case', size[1], 8, 13, '10'); check('radius (au), thin case', size[0], 25, 35, '30'); check('years at 20 km/s, longest', size[0]*1.496e8/20/3.156e7, 6, 8, 'under ten years')
p = table('uvqs1847_spherex.csv'); lm, fx, fe = col(p, 'wavelength_um'), col(p, 'flux_mJy'), col(p, 'error_mJy'); bw = col(p, 'bandwidth_um')
fg = col(p, 'flagged_pixels')
for nm, l0, lo, hi, q in (('He I 1.083', 1.0833, 3.8, 4.7, 'four times'), ('Brackett alpha, 3 September 2026', 4.0523, 1.45, 1.7, '1.6 times')):
    on = max(b for a, b, z, v in zip(lm, fx, bw, fg) if abs(a - l0) < z and not v); off = st.median(b for a, b, z in zip(lm, fx, bw) if 1.3*z < abs(a - l0) < 4*z); check('SPHEREx, light in the line over light beside it, ' + nm, on/off, lo, hi, q)
P = {r['band']: (float(r['wavelength_um']), float(r['magnitude']), float(r['error'] or 0)) for r in table('uvqs1847_photometry.csv')}; X = [.4, .6, .8, 1., 1.21, 1.43, 1.82, 2.05, 2.27, 2.7, 3.3, 3.7, 4., 4.35, 4.6, 5., 5.5, 6.5, 7.]; Y = [.36, .6, .9, 1.2, 1.6, 2., 3.1, 3.66, 4.1, 4.9, 5.9, 6.6, 7.4, 9., 9.9, 9., 8.2, 8.1, 8.4]
def dust(l): u = 1/l; i = max(j for j in range(len(X) - 1) if X[j] <= u); return Y[i] + (Y[i+1] - Y[i])*(u - X[i])/(X[i+1] - X[i])
fit = []
for eb in (.04, .07, .10, .15):
    best = None
    for T in range(20000, 100001, 2500):
        z = []; ww = []
        for b in ('FUV', 'NUV', 'u', 'v', 'g', 'r', 'i'):
            l, mag, e = P[b]; nu = 2.998e14/l; B = math.pi*2*6.626e-27*nu**3/2.998e10**2/(math.exp(6.626e-27*nu/1.381e-16/T) - 1); z.append(mag + 2.5*math.log10(B) + 48.6 - dust(l)*eb); ww.append(1/e**2)
        a = sum(p*q for p, q in zip(z, ww))/sum(ww); chi = sum(q*(p - a)**2 for p, q in zip(z, ww)); r = 10**(-.2*a)*D/6.957e10
        if best is None or chi < best[0]: best = (chi, T, r, r*r*(T/5772)**4)
    fit.append(best); print(f'     E(B-V) {eb}: {best[1]} K, radius {best[2]:.2f}, luminosity {best[3]:.0f} (Sun = 1, at 6 kpc), chi2 {best[0]:.1f}')
check('temperature, lowest', min(q[1] for q in fit), 25000, 60000, 'some 40,000 K or more'); check('luminosity, lowest', min(q[3] for q in fit), 200, 2000, 'hundreds of Suns')

print('PPA J1809-3233')
g = [(a, b) for a, b in zip(col(table('ppa1809_gaia.csv'), 'year'), col(table('ppa1809_gaia.csv'), 'G')) if b == b]; sg, eg, rg = line(*map(list, zip(*g))); check('Gaia G, mag per year', -sg, .0335, .0365, '0.035'); check('  error', eg, .001, .0016, '0.001'); check('  scatter around the line', rg, 0, .015, '0.01')
u = table('ppa1809_decam_r.csv'); q = [(float(r['year']), float(r['mag_diff'])) for r in u if float(r['comparison_scatter']) < .025]; sd, ed, rd = line(*map(list, zip(*q))); check('DECam r, mag per year', -sd, .0365, .039, '0.038'); check('  error', ed, 0, .0011, '0.001'); check('DECam images used', len(q), 12, 12, '12')
check('DECam, total June 2015 to July 2024', q[0][1] - st.median(b for a, b in q if a > 2024), .32, .37, '0.34 mag')
c = col(table('ppa1809_decam_comparison_slopes.csv'), 'slope_mag_per_year'); check('comparison stars', len(c), 536, 536, '536'); check('  that brighten as fast', sum(v <= sd for v in c), 0, 0, 'none'); check('  median slope', abs(st.median(c)), 0, .001, '0')

print('V886 Her')
v = [(float(r['year']), r['camera'], float(r['B_mag'])) for r in table('v886her_plates.csv')]
def med(a, z, cam=None): return [m for t, k, m in v if a <= t < z and cam in (None, k)]
for a, z, lo, hi, t in ((1900, 1906, 10.06, 10.10, '10.08'), (1920, 1938, 9.90, 9.94, '9.92'), (1985, 1990, 11.33, 11.40, '11.37')): m = med(a, z); check(f'plates {a}-{z - 1}, B ({len(m)} plates, error {1.2533*st.stdev(m)/math.sqrt(len(m)):.3f})', st.median(m), lo, hi, t)
five = {a: st.median(med(a, a + 5)) for a in range(1895, 1955, 5)}; check('brightest five years start in', min(five, key=five.get), 1925, 1930, '1925 to 1934'); print('     five-year medians', {a: round(m, 2) for a, m in five.items()})
C = table('v886her_control_stars.csv')
for cam, k1, k2, t1, t2 in (('ac', 'ac_1922_37_minus_1899_1910', 'ac_1944_53_minus_1922_37', '0.17 brighter', '0.25 fainter'), ('ai', 'ai_1922_37_minus_1899_1910', 'ai_1944_53_minus_1922_37', '0.25 brighter', '0.26 fainter')):
    A, B, Z = (st.median(med(a, z, cam)) for a, z in ((1899, 1911), (1922, 1938), (1944, 1954))); up = B - A; down = Z - B; x1 = [q for q in col(C, k1) if q == q]; x2 = [q for q in col(C, k2) if q == q]
    check(f'camera {cam}, 1899-1910 to 1922-37', -up, .15, .27, t1); check(f'camera {cam}, 1922-37 to 1944-53', down, .24, .28, t2); check(f'  of {len(x1)} control stars as extreme', sum(q <= up for q in x1), 0, 0, 'none'); check(f'  of {len(x2)} control stars as extreme', sum(q >= down for q in x2), 0, 0, 'none')
z = {r['source']: float(r['B_mag']) for r in table('v886her_other_telescopes.csv')}; check('fade from the maximum to 2006 (photoelectric)', z['photoelectric 2006'] - st.median(med(1920, 1938)), 1.80, 1.90, '1.85 mag'); check('Tycho 1991', z['Tycho-2'], 11.40, 11.42, '11.41'); check('photoelectric 2000', z['photoelectric 2000'], 11.65, 11.67, '11.66'); check('photoelectric 2006', z['photoelectric 2006'], 11.76, 11.78, '11.77'); check('APASS 2012', z['APASS'], 11.86, 11.88, '11.87')
print('\nALL QUOTED NUMBERS REPRODUCED' if not BAD else '\nNOT REPRODUCED: ' + ', '.join(BAD)); raise SystemExit(bool(BAD))
