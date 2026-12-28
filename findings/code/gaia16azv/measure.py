"""Recomputes the numbers quoted for Gaia16azv = AT 2016exz from the tables in this folder.
Run: uv run --with numpy,scipy python measure.py"""
import csv, os
import numpy as np
from scipy.optimize import lsq_linear

os.chdir(os.path.dirname(os.path.abspath(__file__)))
rows = lambda f: list(csv.DictReader(open(f)))
col = lambda r, k: np.array([float(x[k]) for x in r])

# 1. light curve
p = rows('gaia_photometry.csv'); day, G, RP, eG = col(p, 'day'), col(p, 'g'), col(p, 'rp'), np.hypot(col(p, 'e_g'), .05)
at = lambda m, a, b: m[(day >= a) & (day <= b)].mean()
print('LIGHT CURVE (Gaia)')
print('  RP: days 0-7 %.2f, day 49 %.2f, day 81 %.2f, day 102 %.2f' % (at(RP, 0, 7), at(RP, 48, 50), at(RP, 80, 82), at(RP, 101, 103)))
print('  rise in RP from day 7 to day 49: %.2f mag; drop from day 81 to day 102: %.2f mag' % (at(RP, 6, 7) - at(RP, 48, 50), at(RP, 101, 103) - at(RP, 80, 82)))
for n, m in (('G', G), ('RP', RP)):
    k = day > 100; e = eG[k] if n == 'G' else np.hypot(col(p, 'e_rp')[k], .05); A = np.vander(day[k], 2) / e[:, None]; c = np.linalg.inv(A.T @ A); s = c @ A.T @ (m[k] / e)
    print('  fading in %s from day 102 to day 255: %.2f +- %.2f mag per 100 days (cobalt-56: 0.98)' % (n, 100 * s[0], 100 * c[0, 0] ** .5))

# 2. infrared: light above the level of the seven (W1, W2) half-years before the alert
w = rows('wise.csv'); print('INFRARED (WISE, extra light above the median of the earlier epochs, Vega magnitudes)'); X = {}
for b in ('1', '2'):
    q = [x for x in w if x['band'] == b]; d, f, e = col(q, 'day'), col(q, 'flux'), col(q, 'error'); base = np.median(f[d < 0]); sd = f[d < 0].std(ddof=1)
    for t in (57.8, 220.7, 422.1):
        i = abs(d - t).argmin(); X[b, t] = f[i] - base; print('  W%s day %.0f: extra flux %.0f +- %.0f = %s' % (b, d[i], X[b, t], np.hypot(e[i], sd), '%.2f mag' % (22.5 - 2.5 * np.log10(X[b, t])) if X[b, t] > 3 * sd else 'not detected'))
print('  W1-W2 of the extra light: day 58 %.2f, day 221 %.2f' % tuple(2.5 * np.log10(X['2', t] / X['1', t]) for t in (57.8, 220.7)))

# 3. calcium: height of the light at 822-846 nm (dip) and 864-892 nm (bump) against a line through 765-805 and 912-945 nm, visit by visit
px = rows('rp_pixels.csv'); lam, res = col(px, 'rp_wavelength_nm'), col(px, 'rp_response'); S = [r for r in rows('gaia_spectra.csv') if r['band'] == 'rp']
V = []
for v in range(12):
    q = [r for r in S if int(r['visit']) == v]; x, y, e = col(q, 'pixel'), col(q, 'flux'), col(q, 'error'); k = (x > 9) & (x < 51); V.append((float(q[0]['day']), x[k], y[k], e[k]))
print('CALCIUM TRIPLET, visit by visit (part of the continuum)'); D = []
for t, x, y, e in V:
    l, r = np.interp(x, range(60), lam), np.interp(x, range(60), res); f, s = y / r, e / r; o = []
    for a, b in ((765, 805), (822, 846), (864, 892), (912, 945)):
        k = (l > a) & (l < b); o.append((f[k].mean(), (s[k] ** 2).sum() ** .5 / k.sum(), l[k].mean()))
    (c1, e1, l1), (d, ed, ld), (h, eh, lh), (c2, e2, l2) = o; line = lambda L: c1 + (c2 - c1) * (L - l1) / (l2 - l1); C = (c1 + c2) / 2; ec = np.hypot(e1, e2) / 2
    print('  day %5.1f: dip %5.2f +- %.2f, bump %5.2f +- %.2f' % (t, (line(ld) - d) / C, np.hypot(ed, ec) / C, (h - line(lh)) / C, np.hypot(eh, ec) / C)); D.append((t, (line(ld) - d) / C, np.hypot(ed, ec) / C))
q = np.array([x[1:] for x in D if x[0] < 8]); w = 1 / q[:, 1] ** 2; print('  dip in days 0-7: together %.2f +- %.2f; visits above 3 sigma alone: %d of %d' % ((q[:, 0] * w).sum() / w.sum(), w.sum() ** -.5, (q[:, 0] > 3 * q[:, 1]).sum(), len(q)))

# 4. speed of the absorbing gas: smooth continuum + calcium emission at the galaxy's redshift + the same three lines in absorption, shifted by u, through ESA's instrument model
M = rows('rp_response.csv'); pw = col(M, 'pixel'); wl = np.array([float(c) for c in M[0] if c != 'pixel']); Q = np.array([[float(r['%d' % c]) for c in wl] for r in M]); c0 = 2.998e5; z = .00244
bb = lambda t: (wl / 800.) ** -5 / np.expm1(1.4387769e7 / (wl * t)) * np.expm1(1.4387769e7 / (800. * t)); dust = lambda a: 10 ** (-.4 * a * .62 * (800. / wl) ** 1.6)
cont = [bb(t) * dust(a) for t in (2500, 3500, 5000, 9000) for a in (0., 3., 6.)]
LINES = (849.8, .5), (854.2, 1.), (866.2, .9)
def shape(u, s): return [np.exp(-.5 * ((wl - c * (1 + z) * (1 + u / c0)) / (c * s / c0)) ** 2) for c, g in LINES]
def emission(s): return sum(g * f for (c, g), f in zip(LINES, shape(0, s)))
def solve(A, b, cap=None):
    """least squares with amplitudes >= 0; the last column, if cap is given, at most cap"""
    n = np.linalg.norm(A, axis=0); hi = np.full(A.shape[1], np.inf)
    if cap: hi[-1] = cap * n[-1]
    r = lsq_linear(A / n, b, bounds=(0, hi)); return 2 * r.cost, r.x / n
print('CALCIUM TRIPLET in RP, 690-1010 nm: smooth continuum + emission at the redshift of the galaxy + absorption shifted by u')
print('  capped: the absorption can take away at most 95% of the smooth light behind it; free: no such limit (not physical)')
for name, a, b in (('days 0-7', -1, 8), ('day 49', 48, 50), ('day 81', 80, 82), ('day 102', 101, 103), ('days 222-255', 220, 256)):
    Y, E, P = [], [], []
    for t, x, y, e in V:
        if a <= t <= b:
            l = np.interp(x, range(60), lam); k = (l > 690) & (l < 1010); g = np.median(y[k]); Y.append(y[k] / g); E.append(np.hypot(e[k] / g, .03 * np.clip(y[k] / g, .3, None))); P.append(np.array([np.interp(x[k], pw, Q[:, j]) for j in range(len(wl))]).T / g)
    Y, E, P = np.concatenate(Y), np.concatenate(E), np.vstack(P); W = lambda f: P @ np.array(f).T / E[:, None]; base = W(cont); smooth, x0 = solve(base, Y / E); emi = min(solve(np.c_[base, W([emission(s)])], Y / E)[0] for s in (1500., 2500., 4000.))
    def shell(u, s, cap):
        x = x0
        for _ in range(3): light = np.array(cont).T @ x[:len(cont)]; c, x = solve(np.c_[base, W([emission(s)]), -W([np.minimum(sum(shape(u, s)), 1) * light])], Y / E, cap)
        return c
    out = []
    for cap in (.95, None):
        g = {u: min(shell(u, s, cap) for s in (1500., 2500., 4000.)) for u in range(-14000, 0, 1000)}; B = min((v, u) for u, v in g.items()); ok = [-u for u, v in g.items() if v < B[0] + 4 * max(1, B[0] / len(Y))]; out.append('%s %.0f at %d km/s (allowed %d to %d)' % ('capped' if cap else 'free', B[0], -B[1], min(ok), max(ok)))
    red = min(shell(u, s, .95) for u in range(1000, 14001, 1000) for s in (1500., 2500., 4000.)); slow, slowfree = (min(shell(-u, s, cap) for u in (300, 600, 1000) for s in (300., 600., 1000., 1500.)) for cap in (.95, None))
    print('  %-12s %3d pixels, chi2: smooth %.0f; emission only %.0f; with absorption toward the blue: %s; slow gas (up to 1000 km/s) capped %.0f, free %.0f; absorption toward the red %.0f' % (name, len(Y), smooth, emi, '; '.join(out), slow, slowfree, red))

# 5. the same dip and bump in all Gaia alerts with two or more usable visits in the first 95 days
T = rows('calcium_test_all_alerts.csv'); n = lambda f: (sum(r['passes'] == 'True' for r in T if f(r['Class'])), sum(bool(f(r['Class'])) for r in T)); print('SAME TEST ON OTHER ALERTS, mean of days -2 to 95 (dip > 0.15 and bump > 0.2, both above 3 sigma)')
for lab, f in (('quasars, active nuclei, novae, cataclysmic variables, tidal disruptions', lambda c: c in ('AGN', 'BL Lac', 'QSO', 'CV', 'Nova', 'TDE')), ('type Ic', lambda c: c == 'SN Ic'), ('other hydrogen-poor core collapse (Ib, Ib/c, IIb, Ic-BL)', lambda c: c in ('SN Ib', 'SN Ib/c', 'SN IIb', 'SN Ic-BL')), ('type II, IIP, IIL', lambda c: c in ('SN II', 'SN IIP', 'SN IIL')), ('type IIn', lambda c: c == 'SN IIn'), ('all typed alerts', lambda c: c != 'unknown')): print('  %s: %d of %d' % ((lab,) + n(f)))
m = lambda f: [r['Name'] for r in T if f(r['Class']) and float(r['dip']) > max(.14, 2.9 * float(r['e_dip'])) and float(r['bump']) > max(.17, 3 * float(r['e_bump']))]
print('  the cut matters: with dip > 0.14 (2.9 sigma) and bump > 0.17, type Ic %d of 15, type II, IIP, IIL %d of 54: %s' % (len(m(lambda c: c == 'SN Ic')), len(m(lambda c: c in ('SN II', 'SN IIP', 'SN IIL'))), ', '.join(m(lambda c: c in ('SN II', 'SN IIP', 'SN IIL')))))

# 6. supernova templates (hidden by 3 to 7 mag of dust): best light curve, best joint fit
F = rows('template_fits.csv'); print('TEMPLATES (%d with enough time coverage)' % len(F))
print('  light curve alone (9 points):', ', '.join('SN %s (%s) %s' % (r['name'], r['type'], r['lightcurve_alone']) for r in sorted(F, key=lambda r: float(r['lightcurve_alone']))[:4]))
print('  spectra and light curve:', ', '.join('SN %s (%s) %s' % (r['name'], r['type'], r['joint_total']) for r in F[:10]))
h = [r for r in F if r['name'] == 'hsiao'][0]; print('  normal type Ia (Hsiao template), light curve alone:', h['lightcurve_alone'])

# 7. SN 2018hna (hydrogen-rich, slow rise like SN 1987A), seen by Gaia itself, as the model: later or earlier by a shift, dimmed by dust
hp = rows('sn2018hna_photometry.csv'); hd = col(hp, 'day'); early = day < 110; fits = []
for sh in range(-20, 121):
    c, o = 0, []
    for m, k in ((G, 'g'), (RP, 'rp')):
        u = [i for i, r in enumerate(hp) if r[k] and r[k] != 'nan']; x = day + sh; y = np.interp(x, hd[u], np.array([float(hp[i][k]) for i in u])); r = m - y; a = r[early].mean(); c += ((r[early] - a) ** 2).sum() / .01; o += [a, r[early].std(), r[~early] - a]
        if x[early].min() < hd[u][0] - 1.5: c += 1e9
    fits.append((c, sh, o))
c, sh, o = min(fits, key=lambda v: v[0]); print('SN 2018hna AS THE MODEL')
print('  light curve to day 102: chi2 %.0f for 18 points (0.1 mag each), Gaia16azv day 0 = SN 2018hna day %d; dimmer by %.2f mag in G and %.2f in RP; scatter %.2f and %.2f mag' % (c, sh, o[0], o[3], o[1], o[4]))
print('  left over on days 222, 222, 255, not used in the fit: G', np.round(o[2], 2), 'RP', np.round(o[5], 2))
CS = rows('comparison_spectra.csv'); AV = np.arange(0, 9.1, .25)
def model(alert, d):
    q = [r for r in CS if r['alert'] == alert and abs(float(r['day']) - d) < 1]; return col(q, 'pixel'), col(q, 'flux'), col(q, 'error')
def match(alert, d, a, b, z=None):
    """chi2 for each A_V: RP spectra of Gaia16azv from day a to b against another alert's averaged spectrum of day d, one free height per visit, 3% floor on both; z: move the other spectrum (SN 2018hna, redshift 0.0024) to redshift z"""
    X, F, Er = model(alert, d)
    if z is not None: lx, r = np.interp(X, range(60), lam), np.interp(X, range(60), res); n = np.argsort(lx); lz = lx * 1.0024 / (1 + z); F, Er = (np.interp(lz, lx[n], (v / r)[n]) * r for v in (F, Er))
    out = np.zeros(len(AV)); N = 0
    for t, x, y, e in V:
        if a <= t <= b:
            l = np.interp(x, range(60), lam); k = (l > 690) & (l < 1010); g = np.median(y[k]); xx, yy, ee = x[k], y[k] / g, np.hypot(e[k] / g, .03 * np.clip(y[k] / g, .3, None)); N += k.sum()
            for i, av in enumerate(AV):
                du = 10 ** (-.4 * av * .62 * (800. / l[k]) ** 1.6); f = np.interp(xx, X, F) * du; fe = np.hypot(np.interp(xx, X, Er), .03 * np.interp(xx, X, abs(F))) * du; h = np.median(f); f, fe = f / h, fe / h; w = 1 / (ee ** 2 + fe ** 2); out[i] += (w * (yy - (w * f * yy).sum() / (w * f * f).sum() * f) ** 2).sum()
    return out, N
seq = [match('Gaia18dff', d, a, b) for d, a, b in ((31, -1, 8), (83, 48, 50), (83, 80, 82), (126, 101, 103), (237, 220, 256))]; tot = sum(x[0] for x in seq)
print('  spectra on five dates, one dust value: chi2 %.0f for %d pixels at A_V %.2f; by date %s' % (tot.min(), sum(x[1] for x in seq), AV[tot.argmin()], ', '.join('%.0f/%d' % (x[0].min(), x[1]) for x in seq)))
print('  the same with SN 2018hna moved to another redshift (its own is 0.0024):', ', '.join('%.4g: %.0f' % (z, sum(match('Gaia18dff', d, a, b, z)[0] for d, a, b in ((31, -1, 8), (83, 48, 50), (83, 80, 82), (126, 101, 103), (237, 220, 256))).min()) for z in (0, .0024, .005, .01, .02, .03, .04)))
print('  first week alone (144 pixels):', '; '.join('%s day %.0f: %.0f' % (nm, d, match(al, d, -1, 8)[0].min()) for al, nm, d in (('Gaia18dff', 'SN 2018hna', 0), ('Gaia18dff', 'SN 2018hna', 31), ('Gaia17bmy', 'SN 2017eaw (IIP)', 67), ('Gaia19ayk', 'SN 2019yz (Ic)', 0), ('Gaia15aer', 'Gaia15aer (Ic)', 4.8), ('Gaia18blv', 'red nova AT 2018bwo', 0), ('Gaia18blv', 'red nova AT 2018bwo', 34.5), ('Gaia17dkh', 'red nova AT 2017jfs', 0), ('Gaia17dkh', 'red nova AT 2017jfs', 24.3))))
Z = rows('typed_alerts_match.csv'); print('  typed alerts with enough visits for the light-curve test: %d; best:' % len(Z), ', '.join('%s (%s) %s' % (r['name'], r['type'], r['lightcurve_chi2_18pts']) for r in Z[:3]), '| best without hydrogen lines (Ia, Ib, Ic, IIb): %s' % ', '.join('%s (%s) %s' % (r['name'], r['type'], r['lightcurve_chi2_18pts']) for r in [r for r in Z if r['type'] in ('SN Ic', 'SN Ib', 'SN Ib/c', 'SN IIb', 'SN Ia', 'SN Ia-pec', 'SN Iax', 'SN Ic-BL')][:2]))
print('  among them: type Ia %d, type Ib, Ic and IIb together %d' % (sum(r['type'] == 'SN Ia' for r in Z), sum(r['type'] in ('SN Ic', 'SN Ib', 'SN Ib/c', 'SN IIb', 'SN Ic-BL') for r in Z)))

# 8. distance and brightness
for d, src in ((8.5, 'Updated Nearby Galaxy Catalog'), (10 ** (.2 * 30.05 - 5), 'Cosmicflows-4')):
    print('BRIGHTNESS at %.1f Mpc (%s): %.1f million light-years; 82 arcsec = %.1f kpc; peak M_RP for A_V 4 to 7 (A_RP = 0.6 A_V): %.1f to %.1f' % (d, src, d * 3.2616, d * 1e3 * 82 / 206265, 16.59 - 5 * np.log10(d * 1e5) - 2.4, 16.59 - 5 * np.log10(d * 1e5) - 4.2))

# 9. a second telescope
print('SKYMAPPER images at the place')
for r in rows('skymapper.csv'):
    c, n, zp = float(r['counts_at_place']), float(r['noise_of_blank_places']), float(r['zero_point']); print('  day %7s, %s, %s s: %s' % (r['day'], r['band'], r['exposure_s'], '%.1f times the noise, %s = %.2f +- %.2f' % (c / n, r['band'], zp - 2.5 * np.log10(c), np.hypot(1.0857 * n / c, float(r['star_scatter']) / float(r['stars']) ** .5)) if c > 5 * n else 'nothing, 5 sigma limit %s %.1f' % (r['band'], zp - 2.5 * np.log10(5 * n))))
