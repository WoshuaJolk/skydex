"""measure.py : recomputes the numbers of this follow-up from the small tables beside it (needs numpy and scipy). Fluxes in nJy or microJy, as printed."""
import csv, json, numpy as np
from scipy.ndimage import map_coordinates, maximum_filter, median_filter, minimum_filter
from scipy.optimize import least_squares
H = 15; yy, xx = np.mgrid[-H:H + 1, -H:H + 1]; med = lambda e: (np.median(e), 1.4826 * np.median(abs(e - np.median(e))))
def clean(a, xa, b, xb, sa):
    """frame a with cosmic-ray pixels replaced from frame b (shifted onto a): a pixel is hit if it is above b by 4 sigma + 1.5 x the local step of b"""
    o = map_coordinates(b, [yy + H + xb[1] - xa[1], xx + H + xb[0] - xa[0]], order=1, mode='nearest')
    step = np.maximum(maximum_filter(o, 3) - o, o - minimum_filter(o, 3)); hit = a - o > 4 * sa + 1.5 * step
    grow = maximum_filter(hit.astype(int), 3).astype(bool) & (a - o > 1.5 * sa); hit |= grow; return np.where(hit, o, a), hit
def aper(im, x, r): return (im * np.clip(r + .5 - np.hypot(xx - x[0], yy - x[1]), 0, 1)).sum()
def visit(e, x, k, r):
    """two frames of one visit (electrons), exact places, nJy per electron, radius in pixels: raw flux of each frame, cleaned mean, pixels replaced in the aperture, sky noise; nJy"""
    im, sd = [], []
    for q, p in zip(e, x):
        d = np.hypot(xx - p[0], yy - p[1]); g = q[(d > 8) & (d < 15)]
        for _ in range(6): m = np.median(g); s = 1.4826 * np.median(abs(g - m)); g = g[abs(g - m) < 3 * s]
        im.append(q - m); sd.append(s)
    a, ha = clean(im[0], x[0], im[1], x[1], sd[0]); b, hb = clean(im[1], x[1], im[0], x[0], sd[1]); n = [int((h & (np.hypot(xx - p[0], yy - p[1]) < r)).sum()) for h, p in ((ha, x[0]), (hb, x[1]))]
    return aper(im[0], x[0], r) * k[0], aper(im[1], x[1], r) * k[1], (aper(a, x[0], r) * k[0] + aper(b, x[1], r) * k[1]) / 2, n, np.hypot(*sd) / 2 * np.sqrt(np.pi) * r * k[0]
def table(f): return list(csv.DictReader(open(f)))
def main():
    R = {}; fr = table('hubble_frames.csv'); px = table('hubble_pixels.csv'); gal = table('hubble_galaxies.csv')
    for f in ('F606W', 'F435W'):
        v = [q for q in fr if q['filter'] == f]; E = [np.array([[float(p['c%d' % c]) for c in range(31)] for p in px if p['frame'] == q['frame']]) for q in v]; X = [(float(q['x0']), float(q['y0'])) for q in v]; K = [float(q['nJy_per_electron']) for q in v]
        sh = np.array([[float(q['shift_E_arcsec']), float(q['shift_N_arcsec'])] for q in v]); print('==', f, 'MJD', [q['mjd'] for q in v], '| the two frames of visit 1 disagree by %.2f arcsec, of visit 2 by %.2f' % (np.hypot(*(sh[0] - sh[1])), np.hypot(*(sh[2] - sh[3]))))
        for r in (3, 4, 5):
            v1, v2 = visit(E[:2], X[:2], K[:2], r), visit(E[2:], X[2:], K[2:], r); a, b = v1[2], v2[2]; T = np.sqrt(a * b); p1, p2 = [np.hypot(v[4], np.sqrt(v[2] * k / 2)) for v, k in ((v1, K[0]), (v2, K[2]))]        # sky noise and photon noise of the mean of two frames
            g = np.array([[float(q['visit1_r%d' % r]), float(q['visit2_r%d' % r])] for q in gal if q['filter'] == f]); m = np.sqrt(np.clip(g, 1, None).prod(1)); g = g[(m > T / 2) & (m < T * 2)]; q = g[:, 0] / g[:, 1]; sc = med(np.log(q))[1]
            ratio = a / b; er = ratio * np.hypot(p1 / a, p2 / b)
            print('  r = %.2f arcsec: visit 1 frames %.0f %.0f, cleaned %.0f +- %.0f (pixels replaced %s); visit 2 frames %.0f %.0f, cleaned %.0f +- %.0f (%s); ratio %.2f +- %.2f' % (r * .05, *v1[:3], p1, v1[3], *v2[:3], p2, v2[3], ratio, er))
            print('      comparison galaxies within a factor 2: %d, median ratio %.3f, scatter %.3f, range %.2f to %.2f, as large as the transient: %d' % (len(q), np.median(q), sc, q.min(), q.max(), (q >= ratio).sum()))
            R['%s_r%d' % (f, r)] = dict(first=round(a, 1), first_err=round(p1, 1), second=round(b, 1), second_err=round(p2, 1), ratio=round(ratio, 3), ratio_err=round(er, 3), comparison_n=len(q), comparison_median=round(float(np.median(q)), 3), comparison_scatter=round(float(sc), 3), comparison_min=round(float(q.min()), 2), comparison_max=round(float(q.max()), 2), as_large=int((q >= ratio).sum()))
    print("== the archive's combined F606W images against the numbers above (r = 0.2)"); c = table('archive_combined.csv')
    own = [(R['F606W_r4']['first'], R['F606W_r4']['second'])] + [(float(q['visit1_r4']), float(q['visit2_r4'])) for q in gal if q['filter'] == 'F606W']; own = np.array(own)
    for i, n in enumerate(('4_December', '17_December')):
        q = np.array([float(p['combined_%s_nJy' % n]) for p in c]); t = own[:, i]; s = np.isfinite(q) & (np.arange(len(q)) > 0) & (t > 250) & (t < 1200); g = (q / t)[s]
        print('  %-12s transient %.0f nJy = %.2f of the light found here; %d galaxies: median %.2f, 16 to 84 percent %.2f to %.2f' % (n, q[0], q[0] / t[0], s.sum(), np.median(g), *np.percentile(g, [16, 84]))); R['archive_' + n] = dict(transient=round(float(q[0] / t[0]), 2), galaxies=round(float(np.median(g)), 2))
    print('== later images, r = 0.2 arcsec, not corrected for the light outside'); A = np.genfromtxt('later_apertures.csv', delimiter=',', names=True)
    for k in A.dtype.names:
        v, mir, e = A[k][0], A[k][1], A[k][2:]; e = e[np.isfinite(e)]; z, s = med(e); print('  %-22s transient %.0f +- %.0f nJy, mirror place across the galaxy %.0f, empty places %d' % (k, v - z, s, mir - z, len(e))); R[k] = dict(nJy=round(float(v - z), 1), err=round(float(s), 1), mirror=round(float(mir - z), 1))
    w = 780.7 * (1545.4 / 780.7) ** (np.log(1.58 / 1.154) / np.log(1.989 / 1.154)); s = R['Roman_F158']; lim = max(s['nJy'], 0) + 3 * s['err']; lt = lim * .85 / .68
    print('  Webb level at 1.58 micron in December 2025, between F115W 780.7 and F200W 1545.4 nJy (r = 0.22, parent entry): %.0f nJy; Roman 3 sigma limit %.0f nJy, or %.0f if the aperture holds 0.68 of the light against 0.85: at least %.1f times fainter' % (w, lim, lt, w / lt)); R['roman_factor'] = round(float(w / lt), 1)
    print('== Webb grism, 6 x 311 s, microJy'); G = np.genfromtxt('grism_spectra.csv', delimiter=',', names=True); lam = G['wavelength_um']; f, fo, fe = G['transient'], G['transient_exposures_135'], G['transient_exposures_246']
    names = [n for n in G.dtype.names if n.startswith('empty')]; near = {q['row']: q for q in table('grism_empty_rows.csv')}; mean = lambda f, a, b: f[(lam >= a) & (lam < b)].mean()
    for a, b in ((3.95, 4.15), (4.2, 4.85), (3.95, 4.85)):
        e = np.array([mean(G[n], a, b) for n in names if float(near[n]['neighbours_%.2f_%.2f' % (a, b)]) < 1.5]); print('  %.2f to %.2f micron: %.2f +- %.2f (scatter of %d empty rows, their mean %.2f); exposures 1, 3, 5: %.2f, exposures 2, 4, 6: %.2f' % (a, b, mean(f, a, b), e.std(), len(e), e.mean(), mean(fo, a, b), mean(fe, a, b)))
        R['grism_%.2f_%.2f' % (a, b)] = dict(uJy=round(mean(f, a, b), 2), err=round(e.std(), 2), rows=len(e), odd=round(mean(fo, a, b), 2), even=round(mean(fe, a, b), 2))
    print('  lines: matched filter on the spectrum minus its running median; noise = scatter of the same filter on empty rows'); q = (lam > 3.95) & (lam < 4.85); dl = lam[1] - lam[0]; rows = [n for n in names if float(near[n]['neighbours_3.95_4.85']) < 1.5]
    for sig, name in ((1.5, 'narrow (sigma 1.5 pixels, 240 km/s wide)'), (6, 'sigma 6 pixels, 940 km/s wide'), (20, 'sigma 20 pixels, 3100 km/s wide')):
        x = np.arange(-int(4 * sig), int(4 * sig) + 1); g = np.exp(-x ** 2 / 2 / sig ** 2); g /= (g ** 2).sum(); F = lambda f: np.convolve(f - median_filter(f, 301, mode='nearest'), g, 'same'); E = np.array([F(G[n]) for n in rows]); s = np.sqrt(median_filter((E ** 2).mean(0), 101, mode='nearest')); z = F(f) / s; m = np.array([(x / s)[q].max() for x in E]); i = np.where(q)[0][z[q].argmax()]
        lim = 5 * np.median(s[q]) * np.sqrt(2 * np.pi) * sig * dl * 1e-29 * 2.99792458e14 / 4.4 ** 2        # microJy x micron to erg/s/cm2
        print('   %-42s best %.1f sigma at %.3f micron; best on %d empty rows: median %.1f, highest %.1f; 5 sigma = %.1e erg/s/cm2' % (name, z[i], lam[i], len(rows), np.median(m), m.max(), lim)); R['line_%s' % sig] = dict(best=round(float(z[i]), 1), at=round(float(lam[i]), 3), empty_median=round(float(np.median(m)), 1), empty_max=round(float(m.max()), 1), limit5=float('%.2g' % lim))
    print('  at z = 0.37267 the band 3.95 to 4.85 micron is %.2f to %.2f micron at rest; Br-beta (2.626) would fall at %.2f and Br-alpha (4.052) at %.2f micron' % (3.95 / 1.37267, 4.85 / 1.37267, 2.6259 * 1.37267, 4.0523 * 1.37267))
    print('== can one black body give the light of December 2025? Total light in microJy, 5% floor: Hubble 0.59 micron interpolated to 13 December, Webb images (parent entry, r = 0.45), grism 4.05 micron')
    l = np.array([.5921, 1.154, 1.989, 3.563, 4.05]); u = (61023. - 61013.55) / (61026.99 - 61013.55); v1, v2 = R['F606W_r4']['first'], R['F606W_r4']['second']; F = np.array([v1 * (v2 / v1) ** u / 1e3 / .84, .879 / .92, 1.774 / .91, 4.808 / .93, R['grism_3.95_4.15']['uJy']]); E = np.hypot(.05 * F, [.03, .03, .02, .05, .5])
    B = lambda T, w: l ** -3. / np.expm1(np.minimum(14387.8 / l / T, 600)) * w ** 3 * np.expm1(14387.8 / w / T)          # f_nu, 1 at wavelength w
    one = min((least_squares(lambda p: (p[0] * B(p[1] * 1e3, 1.989) - F) / E, [2, t]) for t in (1, 2, 4)), key=lambda q: q.cost); two = min((least_squares(lambda p: (p[0] * B(p[1] * 1e3, 1.154) + p[2] * B(p[3] * 1e3, 3.563) - F) / E, [.8, t, 4, .9]) for t in (3, 5, 8)), key=lambda q: q.cost)
    print('  points', np.round(F, 2), '; one body: chi-square %.0f for 3 degrees of freedom; two bodies: %.1f for 1, %.0f and %.0f K at rest if z = 0.37267' % (2 * one.cost, 2 * two.cost, two.x[1] * 1372.67, two.x[3] * 1372.67)); R['one_black_body_chi2'] = round(float(2 * one.cost)); R['two_bodies'] = dict(chi2=round(float(2 * two.cost), 1), K=[round(float(two.x[i] * 1372.67)) for i in (1, 3)])
    json.dump(R, open('results.json', 'w'), indent=1)
if __name__ == '__main__': main()
