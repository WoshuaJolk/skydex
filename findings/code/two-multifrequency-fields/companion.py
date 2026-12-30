"""Recalculate timing, position and flux comparisons for TIC 310631509."""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify1302 import rows, cols


def residual(x, y, e):
    coef = np.linalg.lstsq(x/e[:, None], y/e, rcond=None)[0]
    return (y-x@coef)/e


def calibration():
    for visit in ('3', '5'):
        data = [r for r in rows('uv_offsets') if r['visit'] == visit]
        target, refs = [cols([r for r in data if r['role'] == kind], 'dx dy').T
                        for kind in ('target', 'reference')]
        zero = np.median(refs, axis=0)
        sep = np.linalg.norm(target[0]-zero)
        print('GALEX', visit, len(refs), 'references, corrected offset %.3f arcsec' % sep)
        assert abs(sep - {'3': .173, '5': .111}[visit]) < .001


clock = rows('delays')
years, mode, delay, err = cols(clock, 't mode delay err')
years /= 365.25
err = np.hypot(err, 12.)
band = np.array(['TESS' if r['band'].startswith('TESS') else r['band'] for r in clock])
z = (mode[:, None] == [1, 2]).astype(float)
B = np.column_stack([z*years[:, None]] + [z*(band == b)[:, None] for b in np.unique(band)])


def transfer():
    def waves(p):
        phase = 2*np.pi*years/p
        return np.column_stack([np.sin(phase), np.cos(phase)])

    for name, train in [('first', mode == 1), ('second', mode == 2),
                        ('ZTF', np.isin(band, ['g', 'r']))]:
        def trial(p):
            X = np.column_stack([B, waves(p)])[train]/err[train, None]
            y = delay[train]/err[train]
            a = np.linalg.lstsq(X, y, rcond=None)[0]
            return np.sum((y-X@a)**2), p, a[-2:]

        loss, period, coeff = min((trial(p) for p in np.arange(1.5, 18., .005)),
                                  key=lambda v: v[0])
        test = ~train
        def score(y):
            return np.sum(residual(B[test], y[test], err[test])**2)

        before, after = score(delay), score(delay-waves(period)@coeff)
        print('%s: %.3f yr, %.1f s, other data %.2f -> %.2f' %
              (name, period, np.linalg.norm(coeff), before, after))
        assert abs(after-{'first': 19.17, 'second': 23.64, 'ZTF': 29.52}[name]) < .02


def orbit(r, t):
    P, e, mean, w, node, inc, m1, m2 = cols([r], 'P e mean w node inc_deg M1 M2').ravel()
    inc = np.deg2rad(inc)
    M = 2*np.pi*t/P+mean
    E = M+.85*e*np.sign(np.sin(M))
    for _ in range(12):
        E -= (E-e*np.sin(E)-M)/(1-e*np.cos(E))
    a = (P**2*(m1+m2))**(1/3)
    X = a*(np.cos(E)-e)
    Y = a*np.sqrt(1-e**2)*np.sin(E)
    u, v = X*np.cos(w)-Y*np.sin(w), X*np.sin(w)+Y*np.cos(w)
    east = u*np.cos(node)-v*np.cos(inc)*np.sin(node)
    north = u*np.sin(node)+v*np.cos(inc)*np.cos(node)
    return v*np.sin(inc), east, north


def compare():
    jd, angle, plx, color, along, sig = cols(rows('al'), 'jd angle plx color al err')
    t = (jd-2460000)/365.25
    s, c = np.sin(np.deg2rad(angle)), np.cos(np.deg2rad(angle))
    A = np.column_stack([s, c, s*t, c*t, color])
    obs, sigma = cols(rows('photometry'), 'observed_Jy sigma_Jy')
    totals = {}
    for r in rows('orbit_examples'):
        label, kind = r['test'], r['model']
        model = [v for v in rows('model_flux') if v['test'] == label and v['model'] == kind]
        assert [v['band'] for v in model] == [v['band'] for v in rows('photometry')]
        a, b = cols(model, 'primary_Jy uv_Jy')
        frac = b/(a+b)
        beta = frac[13:18].mean()
        d, bias, m1, m2 = cols([r], 'd bias M1 M2').ravel()
        k = m2/(m1+m2)
        dep = orbit(r, years)[0]
        _, east, north = orbit(r, t)
        scale = k-beta if kind == 'shared' else k*(1-beta)
        photocentre = scale*(east*s+north*c)/d
        sky = along-(1/d+bias)*plx-photocentre
        scores = [np.sum(((a+b-obs)/sigma)**2),
                  np.sum(residual(B, delay-499.00478*k*dep, err)**2),
                  np.sum(residual(A, sky, np.hypot(.075, sig))**2)]
        assert np.allclose(scores, cols([r], 'sed timing astro').ravel(), atol=.003)
        totals[label, kind] = sum(scores)
        print(label, kind, 'FUV fraction %.3f, total %.3f' % (frac[0], sum(scores)))
    for label in ('ref', 'raw'):
        diff = totals[label, 'shared']-totals[label, 'separate']
        print(label, 'score difference %.3f' % diff)
        assert abs(diff-{'ref': .2975, 'raw': .1574}[label]) < .003


if __name__ == '__main__':
    calibration()
    transfer()
    compare()
