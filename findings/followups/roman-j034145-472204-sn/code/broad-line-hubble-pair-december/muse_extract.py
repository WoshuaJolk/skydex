"""Spectrum of the object (stars A and B together) and of the neighbour W from the two public MUSE cubes, with 150 empty places a night treated in the same way.
Usage: muse_extract.py CUBE_21NOV CUBE_22NOV OUTDIR   (cut-outs of 8 arcsec radius from ESO's cut-out service are enough; see README.md)
Writes muse_halpha.csv, muse_blank_places.csv and other_broad_lines.csv."""
import sys
import numpy as np
from astropy.io import fits
from scipy.optimize import least_squares

C = 299792.458
START = {'2019-11-21': (38.3, 43.3), '2019-11-22': (32.0, 46.2)}                 # column and row of the object in the 8 arcsec cut-outs
NARROW = [4861.3, 4921.9, 4958.9, 5006.8, 5015.7, 5197.9, 5200.3, 5270.4, 5411.5, 5517.7, 5537.9, 5754.6, 5875.6, 6300.3, 6312.1, 6363.8, 6548.05, 6562.8, 6583.45,
          6678.15, 6716.44, 6730.82, 7065.2, 7135.8, 7281.4, 7319.9, 7330.2, 7751.1, 8446.4, 8545.4, 8598.4, 8665.0, 8750.5, 8862.8, 9014.9, 9068.6]


def star(xx, yy, x, y, fw, b=2.8):                                              # Moffat profile
    a = fw/2/np.sqrt(2**(1/b) - 1)
    return (b - 1)/np.pi/a**2*(1 + ((xx - x)**2 + (yy - y)**2)/a**2)**-b


def extract(path, guess):
    f = fits.open(path, memmap=True)
    h, d, v = f[1].header, f[1].data, f[2].data
    lam = h['CRVAL3'] + (np.arange(h['NAXIS3']) + 1 - h['CRPIX3'])*h['CD3_3']
    yy, xx = np.mgrid[:d.shape[1], :d.shape[2]].astype(float)
    cm = ((lam > 6440) & (lam < 6545)) | ((lam > 6640) & (lam < 6720)) | ((lam > 6765) & (lam < 6850))
    cont = np.nanmean(d[cm], 0)
    ha = np.nanmean(d[(lam > 6583) & (lam < 6590)], 0) - cont

    def places(im, p0):                                                         # object, W, sky with a slope; free sharpness
        b = (abs(xx - guess[0] - 2) < 11) & (abs(yy - guess[1]) < 10) & np.isfinite(im)

        def res(p):
            a = np.stack([star(xx, yy, p[0], p[1], p[4])[b], star(xx, yy, p[2], p[3], p[4])[b], np.ones(b.sum()), (xx[b] - guess[0])/10, (yy[b] - guess[1])/10], 1)
            return im[b] - a@np.linalg.lstsq(a, im[b], rcond=None)[0]
        return least_squares(res, p0).x
    pc = places(cont, [*guess, guess[0] + 3.9, guess[1] + .6, 4.2])              # continuum
    pl = places(ha, pc)                                                         # narrow line

    def take(px):
        b = (np.hypot(xx - px[0] - (2 if len(px) == 4 else 0), yy - px[1]) < 10) & np.isfinite(cont)
        a = [star(xx, yy, px[0], px[1], pl[4])[b]] + ([star(xx, yy, px[2], px[3], pl[4])[b]] if len(px) == 4 else [])
        w = np.linalg.pinv(np.stack(a + [np.ones(b.sum()), (xx[b] - px[0])/10, (yy[b] - px[1])/10], 1))
        return np.nan_to_num(d[:, b].astype(float))@w.T, np.sqrt(np.nan_to_num(v[:, b].astype(float))@(w.T**2))
    q, e = take((pc[0], pc[1], pl[2], pl[3]))
    rng, blank = np.random.default_rng(7), []
    while len(blank) < 150:
        c = rng.uniform(11, d.shape[2] - 11), rng.uniform(11, d.shape[1] - 11)
        if np.hypot(c[0] - guess[0] - 2, c[1] - guess[1]) >= 13:
            blank.append(take(c)[0][:, 0])
    return lam, q[:, 0], e[:, 0], q[:, 1], np.array(blank)


def red_wing(lam, y):                                                           # +170 to +640 km/s from the narrow line
    v = (lam/6562.80 - 1)*C - 1000
    w, c = (v > 170) & (v < 640), ((v > 1200) & (v < 2600)) | ((v < -1500) & (v > -3000))
    return (np.nansum(y[w]) - w.sum()*np.nanmean(y[c]))*1.25


def sii(lam, y, v0=1130, fw=620):                                               # a line pair at [S II] with the speed and width of the broad H-alpha line
    m = (lam > 6640) & (lam < 6830) & np.isfinite(y)
    w, s = lam[m], fw/2.35482/C
    a = [np.ones(m.sum()), (w - w.mean())/50] + [np.exp(-.5*((w - q*(1 + 1000/C))/(1.12*q/6563))**2) for q in (6678.15, 6716.44, 6730.82)]
    a.append(sum(np.exp(-.5*((w - q*(1 + v0/C))/(s*q))**2) for q in (6716.44, 6730.82)))
    return np.linalg.lstsq(np.stack(a, 1), y[m], rcond=None)[0][-1]*s*6716.44*2.50663*2


def bumps(lam, y, blank, fw):                                                   # matched filter for broad lines, known narrow lines cut out; sigma from the empty places
    err = np.nanstd(blank - np.nanmedian(blank, 1)[:, None], 0)
    ok = np.isfinite(y) & (err > 0) & ((lam < 5790) | (lam > 5990))
    for q in NARROW:
        ok &= abs(lam - q*(1 + 1000/C)) > (18 if q in (6548.05, 6562.8, 6583.45) else 6)
    out, false = [], []
    grid = np.arange(4800, 9300, 6.)
    for x in grid:
        s = fw/2.35482/C*x
        m, core = (abs(lam - x) < 3.5*s + 30) & ok, abs(lam - x) < s
        if (core & ok).sum() < .6*core.sum() or m.sum() < 30:
            out.append((np.nan, np.nan)), false.append(np.full(len(blank), np.nan))
            continue
        a = np.stack([np.exp(-.5*((lam[m] - x)/s)**2), np.ones(m.sum()), (lam[m] - x)/50, ((lam[m] - x)/50)**2], 1)/err[m][:, None]
        k = np.linalg.pinv(a)[0]
        b = (blank[:, m]/err[m])@k
        out.append((k@(y[m]/err[m])/np.nanstd(b), k@(y[m]/err[m])*s*2.50663)), false.append(b/np.nanstd(b))
    return grid, np.array(out), np.nanmax(np.array(false), 0)


if __name__ == '__main__':
    o, z = sys.argv[3], {n: extract(p, START[n]) for n, p in zip(START, sys.argv[1:3])}
    with open(o + '/muse_halpha.csv', 'w') as f:
        f.write('night,wavelength_air_A,object,object_err,neighbour_W,blank_scatter\n')
        for n, (l, y, e, w, b) in z.items():
            m = (l > 6440) & (l < 6880)
            s = 1.4826*np.nanmedian(abs(b[:, m] - np.nanmedian(b[:, m], 1)[:, None]), 0)
            for a in zip(l[m], y[m], e[m], w[m], s):
                f.write(n + ',%.2f,%.1f,%.1f,%.1f,%.1f\n' % a)
    with open(o + '/muse_blank_places.csv', 'w') as f:
        f.write('night,place,red_wing_1e-20_erg_s_cm2,broad_SII_pair_1e-20\n')
        for n, (l, y, e, w, b) in z.items():
            for k, s in [('object', y), ('W', w)] + [('blank%03d' % i, q) for i, q in enumerate(b)]:
                f.write('%s,%s,%.0f,%.0f\n' % (n, k, red_wing(l, s), sii(l, s)))
    with open(o + '/other_broad_lines.csv', 'w') as f:                          # the five highest bumps of 22 November for each width, the same place on 21 November, and the empty places
        f.write('width_km_s,wavelength_A,sigma_22Nov,flux_22Nov_1e-20,sigma_21Nov,flux_21Nov_1e-20,highest_of_each_blank_median,highest_of_all_blanks,share_of_places_where_1e-16_is_5_sigma\n')
        for fw in (1500, 3000, 6000):
            (g, a, h), (_, b, _) = (bumps(z[n][0], z[n][1], z[n][4], fw) for n in ('2019-11-22', '2019-11-21'))
            lim, pk = 5*a[:, 1]/a[:, 0], []
            for i in np.argsort(-np.nan_to_num(a[:, 0], nan=-9)):
                if all(abs(g[i] - g[j]) > 2*fw/C*g[i] for j in pk):
                    pk.append(i)
                if len(pk) == 5:
                    break
            for i in pk:
                f.write('%d,%d,%.1f,%.0f,%.1f,%.0f,%.1f,%.1f,%.2f\n' % (fw, g[i], *a[i], *b[i], np.median(h), h.max(), np.mean(lim[np.isfinite(lim)] < 1e4)))
