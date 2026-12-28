"""Prints the measured numbers of the page from the small tables in this folder. Needs numpy and scipy; no download. About a minute."""
import csv
import warnings
import numpy as np
from scipy.ndimage import map_coordinates, shift
from scipy.optimize import least_squares

C = 299792.458
warnings.filterwarnings('ignore', message='All-NaN slice')     # neighbours outside a detector


def rows(name):
    with open(name) as f:
        return list(csv.DictReader(f))


# 1. Roman: change between the three dates, object against its neighbours ------------------------------------------------
def roman():
    with open('roman_flux.csv') as f:
        raw = list(csv.reader(f))
    names = raw[0][5:]
    flux = np.array([[float(c) if c else np.nan for c in r[5:]] for r in raw[1:]])
    band, epoch = np.array([r[1] for r in raw[1:]]), np.array([int(r[2]) for r in raw[1:]])
    near = np.array([float(r['nearest_arcsec']) for r in rows('roman_sources.csv')])
    io = names.index('object')
    change, use, track = {}, {}, {}
    print('ROMAN, aperture radius 0.275 arcsec; magnitudes fainter = positive')
    for b in ('f062', 'f087', 'f106', 'f129', 'f158', 'f184', 'f213'):
        x, k = flux[band == b], epoch[band == b]
        med = np.nanmedian(x, 0)
        cal = (med > 400) & (near > .4) & (np.isfinite(x).mean(0) > .8)      # stars that set the zero point of each exposure
        cal[io] = False
        zp = np.ones(len(x))
        with np.errstate(all='ignore'):
            for _ in range(6):
                q = np.mean([np.nanmedian((x[:, cal]/zp[:, None])[k == j], 0) for j in (0, 1, 2)], 0)
                zp = np.array([np.nanmedian(r[cal]/q) for r in x])
                zp /= zp.mean()
            good = np.isfinite(x).sum(0) > 0
            m = np.full((3, x.shape[1]), np.nan)
            for j in (0, 1, 2):
                y = (x/zp[:, None])[k == j]
                n = np.isfinite(y).sum(0)
                m[j] = np.where(n > 0, np.nansum(y, 0)/np.maximum(n, 1), np.nan)
            for p in ((0, 1), (1, 2), (0, 2)):
                change.setdefault(p, []).append(-2.5*np.log10(m[p[1]]/m[p[0]]))
        c = good & (med > .3*med[io]) & (med < 4*med[io]) & (near > .3)
        c[io] = False
        use[b] = c
        sc = [1.4826*np.nanmedian(abs(v[c] - np.nanmedian(v[c]))) for v in (change[0, 1][-1], change[1, 2][-1])]
        print(f'  {b}: exposures {[int((k == j).sum()) for j in (0, 1, 2)]}, 5 to 16 Nov {change[0, 1][-1][io]:+.2f}, 16 Nov to 15 Dec {change[1, 2][-1][io]:+.2f}; neighbours scatter by {sc[0]:.2f} and {sc[1]:.2f}')
    for p, t in (((0, 1), '5 to 16 November'), ((1, 2), '16 November to 15 December'), ((0, 2), '5 November to 15 December')):
        q = np.array(change[p][:5])
        c = np.array([use[b] for b in ('f062', 'f087', 'f106', 'f129', 'f158')]) & np.isfinite(q)
        ok = c.sum(0) >= 4
        n = np.array([q[c[:, i], i].mean() for i in np.where(ok)[0]])
        track[p] = (q[:, io].mean(), {int(i): q[c[:, i], i].mean() for i in np.where(ok)[0]})
        print(f'  mean of F062 to F158, {t}: object {q[:, io].mean():+.2f} mag; {ok.sum()} neighbours scatter by {n.std():.3f}, largest {abs(n).max():.2f}; object / scatter {abs(q[:, io].mean())/n.std():.1f}')
    return track


# 2. MUSE: the broad H-alpha line ----------------------------------------------------------------------------------------
HA = (6548.05, 6562.80, 6583.45)


def fit(l, y, e, broad=True):
    m = (l > 6480) & (l < 6690)
    w, y, e = l[m], y[m], e[m]

    def lin(p):
        a = [np.ones(m.sum()), (w - w.mean())/50] + [np.exp(-.5*((w - q*(1 + p[0]/C))/(p[1]*q/6563))**2) for q in HA]
        if broad:
            a.append(np.exp(-.5*((w - 6562.8*(1 + p[2]/C))/(p[3]/2.35482/C*6562.8))**2))
        a = np.stack(a, 1)
        k = np.linalg.lstsq(a/e[:, None], y/e, rcond=None)[0]
        return k, (y - a@k)/e
    best = None
    for v in (1000, 1200):
        for f in (400, 900):
            r = least_squares(lambda p: lin(p)[1], [1000, 1.1] + ([v, f] if broad else []), x_scale=[20, .1] + ([100, 200] if broad else []),
                              bounds=([900, .8] + ([600, 200] if broad else []), [1150, 2.2] + ([1600, 4000] if broad else [])))
            if best is None or r.cost < best.cost:
                best = r
    return best.x, lin(best.x)[0], 2*best.cost


def muse():
    t, blank = rows('muse_halpha.csv'), rows('muse_blank_places.csv')
    print('MUSE, broad H-alpha of the object (stars A and B together); fluxes in 1e-20 erg/s/cm2')
    for night in ('2019-11-21', '2019-11-22'):
        g = lambda k: np.array([float(r[k]) for r in t if r['night'] == night])
        l, y, e, b = g('wavelength_air_A'), g('object'), g('object_err'), g('blank_scatter')
        w = {r['place']: (float(r['red_wing_1e-20_erg_s_cm2']), float(r['broad_SII_pair_1e-20'])) for r in blank if r['night'] == night}
        q = np.array([v for k, v in w.items() if k.startswith('blank')])
        print(f"  {night}: red wing (+170 to +640 km/s) object {w['object'][0]:.0f}, neighbour W {w['W'][0]:.0f}, {len(q)} blank places scatter {q[:, 0].std():.0f}, largest {abs(q[:, 0]).max():.0f}")
        for name, err in (('equal weights', np.full(l.size, np.median(b))), ('error-weighted', np.hypot(1.3*e, .02*np.maximum(y, 0)))):
            p, k, chi = fit(l, y, err)
            chi0 = fit(l, y, err, False)[2]
            print(f'    fit, {name}: centre {p[2]:.0f} km/s, narrow lines {p[0]:.0f} km/s, width (FWHM) {p[3]:.0f} km/s, flux {k[-1]*p[3]/2.35482/C*6562.8*2.50663*1e-20:.2e}; chi2 {chi0:.0f} without, {chi:.0f} with the broad line')
        print(f"    same profile at the [S II] pair: {w['object'][1]:.0f} +- {q[:, 1].std():.0f}")


# 3. Hubble, 26 July 2015: could the 2019 line have been there as a point source? ------------------------------------------
def hubble():
    im, info = {}, {r['image']: {k: float(v) for k, v in r.items() if k != 'image'} for r in rows('hubble_2015_info.csv')}
    for r in rows('hubble_2015.csv'):
        im.setdefault(r['image'], {})[int(r['row']), int(r['column'])] = float(r['uJy'])
    im = {k: np.array([[v[i, j] for j in range(max(c for _, c in v) + 1)] for i in range(max(r for r, _ in v) + 1)]) for k, v in im.items()}
    n, ee = 20, .845                                                           # half size of the star image; share of light inside 0.16 arcsec

    def psf(k):
        c = im[k + '_star'].copy()
        yy, xx = np.mgrid[-n:n+1, -n:n+1]
        r = np.hypot(xx, yy)
        c -= np.median(c[(r > 14) & (r < 19)])
        w = np.clip(c, 0, None)*(r < 2.6)
        s = shift(c, (-(w*yy).sum()/w.sum(), -(w*xx).sum()/w.sum()), order=3)
        s[r > 9] = 0
        return s/s[r <= 4].sum()
    c5, c6 = im['F547M_object'], im['F657N_object']
    yy, xx = np.mgrid[:31, :31]
    put = lambda p, x, y: map_coordinates(p, [yy - y + n, xx - x + n], order=3, mode='constant')
    i5, i6 = info['F547M'], info['F657N']
    dx, dy = i6['B_minus_A_columns'], i6['B_minus_A_rows']
    m5 = np.hypot(xx - i5['star_A_column'], yy - i5['star_A_row']) < 9
    m6 = np.hypot(xx - i6['star_A_column'], yy - i6['star_A_row']) < 9.5
    p5 = psf('F547M')

    def two(p):
        a = np.stack([put(p5, p[0], p[1])[m5], put(p5, p[0] + dx, p[1] + dy)[m5], np.ones(m5.sum())], 1)
        k = np.linalg.lstsq(a, c5[m5], rcond=None)[0]
        return k, (c5[m5] - a@k)/i5['noise_uJy_per_pixel']
    r = min((least_squares(lambda p: two(p)[1], [i5['star_A_column'] + a, i5['star_A_row'] + b]) for a in (-1, 1, 3) for b in (-1, 1)), key=lambda t: t.cost)
    cont, off = two(r.x)[0], r.x - [i5['star_A_column'], i5['star_A_row']]
    print(f'HUBBLE 2015: continuum (F547M) star A {cont[0]/ee:.2f}, star B {cont[1]/ee:.2f} uJy')

    def run(p6, where, line, img=c6):
        def f(p):
            x, y = i6['star_A_column'] + p[0], i6['star_A_row'] + p[1]
            a, b, s1, s2, th, q = p[2:8]
            u, v = xx - i6['star_A_column'] - a, yy - i6['star_A_row'] - b
            u, v = u*np.cos(th) + v*np.sin(th), -u*np.sin(th) + v*np.cos(th)
            neb = np.exp(-((u/s1)**2 + (v/s2)**2)**(q/2))                      # smooth nebula, peaked or flat-topped
            sa, sb = put(p6, x, y), put(p6, x + dx, y + dy)
            d, pt = img - cont[0]*sa - cont[1]*sb, sa if where == 'A' else sb
            col = [neb[m6], np.ones(m6.sum())]
            if line is None:
                col.append(pt[m6])
            else:
                d = d - line*ee*pt
            a_ = np.stack(col, 1)
            k = np.linalg.lstsq(a_, d[m6], rcond=None)[0]
            return np.r_[(d[m6] - a_@k)/i6['noise_uJy_per_pixel'], (p[0] - off[0])/.5, (p[1] - off[1])/.5], k
        best = None
        for s0 in (3., 5.):
            for q0 in (1.7, 3.):
                for a0, b0 in ((-1, -.5), (1, 1)):
                    t = least_squares(lambda p: f(p)[0], [*off, a0, b0, s0, s0*.9, .1, q0], bounds=([-3, -3, -6, -6, 1.5, 1.5, -1.6, 1.], [3, 3, 6, 6, 12, 12, 1.6, 6.]))
                    if best is None or t.cost < best.cost:
                        best = t
        return 2*best.cost, f(best.x)[1][-1]/ee
    print('  a point source with the flux of the 2019 broad line would add 1.2 uJy in F657N; rise of chi2 when it is put in, against the best fit')
    for star in ('F657N', 'F547M'):
        p6 = psf(star)
        for w in 'AB':
            c0, b0 = run(p6, w, None)
            print(f'  star image from {star}, at {w}: best {b0:+.2f} uJy; chi2 rises by {run(p6, w, .6)[0] - c0:.0f} at half strength, {run(p6, w, 1.2)[0] - c0:.0f} at full strength')


if __name__ == '__main__':
    roman()
    muse()
    hubble()
    print('POSITION of the varying light minus star A (arcsec, east and north), one row per filter: varying_light_position.csv')
    q = np.array([[float(r['east_arcsec']), float(r['north_arcsec'])] for r in rows('varying_light_position.csv')])
    print(f'  mean E {q[:, 0].mean():+.3f} N {q[:, 1].mean():+.3f}, scatter {q[:, 0].std(ddof=1):.3f} {q[:, 1].std(ddof=1):.3f}; star B is at E +0.088 N -0.094')
