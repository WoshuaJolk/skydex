"""2025 VG39. Recompute tests from standardized forced photometry with NumPy."""
from pathlib import Path
import csv
import numpy as np

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / (name + '.csv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def col(table, key, dtype=float):
    return np.array([r[key] or 'nan' for r in table], dtype=dtype)


def load(name, table, central='S', key='tile'):
    with (HERE / (name + '.csv')).open(encoding='utf-8', newline='') as f:
        assert next(csv.reader(f)) == list(col(table, key, str))
        z = np.genfromtxt(f, delimiter=',').T / 10000
    assert z.shape == (len(table), 1245)
    exact = col(table, central)
    np.testing.assert_allclose(z[:, 0], exact, atol=0.000051, rtol=0)
    z[:, 0] = exact
    return z


def score(dates, weights, z, select=None):
    """One column per trajectory. Date clipping precedes the final sum."""
    ok = np.isfinite(z)
    if select is not None:
        ok &= select[:, None]
    w = np.where(ok, weights[:, None], 0)
    values = np.where(ok, np.clip(z, -3.5, 3.5), 0)
    num = np.zeros(z.shape[1])
    var = np.zeros_like(num)
    ndays = np.zeros_like(num, dtype=int)
    for d in np.unique(dates):
        take = dates == d
        v = (w[take] ** 2).sum(axis=0)
        limit = 4.6 * np.sqrt(v)
        num += np.clip((values[take] * w[take]).sum(axis=0), -limit, limit)
        var += v
        ndays += v > 0
    n = ok.sum(axis=0)
    keep = (n >= 0.8 * n[0]) & (ndays >= 0.8 * ndays[0]) & (var > 0)
    assert keep[0]
    return num[keep] / np.sqrt(var[keep]), n[0], ndays[0]


def test(name, result, ref, controls=None):
    scores, n, nd = result
    t = scores[0]
    c = abs(scores[1:] if controls is None else controls)
    hits = (c >= abs(t)).sum()
    got = (n, nd, t, c.max(), len(c), hits)
    np.testing.assert_allclose(got, ref, atol=.00025, rtol=0, err_msg=name)
    print(f'{name:22} {n:3} {nd:4} {t:8.4f} {c.max():8.4f} {hits:4}/{len(c)}')


def main():
    d = rows('decam')
    dates = col(d, 'date', str)
    old = rows('fitted')
    assert len(old) == 93 and len(set(col(d, 'tile', str))) == len(d) == 17
    for key in ('tile', 'filename'):
        assert len(set(col(d, key, str))) == 17
    assert not set(col(d, 'tile', str)) & set(col(old, 'tile', str))
    assert np.min(abs(col(d, 'mjd')[:, None] - col(old, 'mjd'))) * 86400 > 1
    new = ~np.isin(dates, col(old, 'date', str))
    assert np.array_equal(new, col(d, 'fresh', str) == 'True')
    assert new.sum() == 5 and set(col(d, 'band', str)[new]) == {'Y'}
    first = col(d, 'batch') == 1
    long = load('long', d)
    short = load('short', d, 'earlier')
    ap = load('aperture', d, 'aperture')
    assert (long[:, 0] > short[:, 0]).all()
    assert (long[:, 0] > 0).sum() == 16
    w = col(d, 'weight')
    mag = np.array([{'g':24.5, 'r':23.63, 'Y':23.7}[r['band']] for r in d])
    np.testing.assert_allclose(w, 10 ** (.4 * (col(d, 'zp') - mag)) / col(d, 'noise'))
    print('17/17 higher on the long arc, 16/17 positive. Five dates absent from fit.')
    print('Sample                 N   days   score    max |C|  hits/paths')
    test('DECam long', score(dates,w,long), (17,16,10.06634,3.94901,1235,0))
    test('DECam short', score(dates,w,short), (17,16,.52686,4.35572,1236,806))
    test('First 8', score(dates,w,long,first), (8,8,6.78506,4.46970,1230,0))
    test('Next 9', score(dates,w,long,~first), (9,9,7.64270,3.99810,1187,0))
    test('Next, distinct dates', score(dates,w,long,~np.isin(dates, dates[first])),
         (8,8,6.82817,4.15382,1190,0))
    test('Repeated dates', score(dates,w,long,~new), (12,11,9.75383,4.03400,1241,0))
    test('New dates', score(dates,w,long,new), (5,5,3.87330,4.95535,1228,8))
    test('Aperture', score(dates,w,ap), (17,16,9.77079,3.77722,1235,0))
    test('Paired contrast', score(dates,w,(long-short)/np.sqrt(2)),
         (17,16,7.93846,5.05563,1227,0))
    omitted = [score(dates,w,long,dates != day)[0][0] for day in np.unique(dates)]
    np.testing.assert_allclose(min(omitted), 8.994628, atol=1e-6)
    print(f'Minimum omitting one date {min(omitted):.4f}. Earliest frame {long[dates.argmin(),0]:.4f}.')

    v = rows('vst')
    z = load('vst-long', v, key='key')
    test('VST 2013', score(col(v,'date',str),col(v,'weight'),z),
         (8,4,3.69564,4.68751,1244,9))
    k = z[:,0].argmax()
    follow = [r for r in rows('vst13_off') if r['source'] == v[k]['key']]
    loc = {r['key']:i for i,r in enumerate(v)}
    j = loc[follow[0]['reference']]
    ra, de = col(v,'pta'), col(v,'ptd')
    sep = np.hypot((ra[k]-ra[j])*np.cos(np.deg2rad(de[k])), de[k]-de[j])*3600
    np.testing.assert_allclose([z[k,0], *col(follow,'off')], [5.81528,2.00866,4.83995], atol=1e-5)
    print(f'Fixed position {z[k,0]:.2f} then {col(follow,"off").round(2)}. Predicted shift {sep:.2f} arcsec.')

    p = rows('ps1')
    target = score(col(p,'date',str),col(p,'weight'),col(p,'S')[:,None])
    saved = np.genfromtxt(HERE/'ps1-controls.csv',skip_header=1)
    np.testing.assert_allclose(target[0][0],saved[0])
    test('Pan-STARRS',target,(43,19,3.01569,3.97738,1176,6),saved[1:][np.isfinite(saved[1:])])


if __name__ == '__main__':
    main()
