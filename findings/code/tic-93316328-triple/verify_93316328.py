"""Offline checks of files, scores, convergence and forecasts. Needs no network and runs no sampling."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
source = Path(__file__).resolve().parent / 'zenodo'
if source.is_dir():
    sys.path.insert(0, str(source))
import hashlib
from audit import R, compute, plain, np, pd, json, f
from aliases import setup, chi2
from chains import extract

assert __debug__ and f.rebound.__version__ == '4.4.10' and f.emcee.__version__ == '3.1.6'
for name, digest in json.loads((R / 'checksums.json').read_text()).items():
    assert hashlib.sha256((R / name).read_bytes()).hexdigest() == digest, name
for x in R.iterdir():
    if x.suffix in ('.py', '.md', '.csv', '.json'):
        raw = x.read_bytes()
        assert b'\r' not in raw and b'\xef\xbb\xbf' not in raw, x.name
full = (R / 'README.md').exists()
if full:
    from PIL import Image
    extract()
    for name in ('clock', 'evidence', 'limits'):
        assert (R / (name + '.webp')).stat().st_size < 150000
        with Image.open(R / (name + '.webp')) as im:
            assert im.format == 'WEBP' and im.width >= 1000
            im.load()

diag = json.loads((R / 'diagnostics.json').read_text())
a = pd.read_csv(R / 'agreement.csv').set_index('parameter')
assert diag['converged'] is False and len(a) == 21
for i, (count, worst, value) in enumerate([(19, 'P_in', 1.174), (21, 'dnode', 2.940)]):
    d, rh = diag['modes'][str(i)], a[f'mode{i}_split_walker_rhat']
    assert d['converged'] is False and (rh > 1.05).sum() == count and rh.idxmax() == worst and round(rh.max(), 3) == value
    np.testing.assert_allclose(rh, [d['split_rhat'][k] for k in a.index], rtol=1e-9)
    assert abs(pd.read_csv(R / f'draws{i}.csv').logp.max() - d['MAP_logp']) < 1e-7


def check(x, y, where=''):
    if isinstance(x, dict):
        assert x.keys() == y.keys(), where
        for k in x:
            check(x[k], y[k], where + '/' + k)
    elif isinstance(x, list):
        assert len(x) == len(y), where
        for i, j in zip(x, y):
            check(i, j, where)
    else:
        np.testing.assert_allclose(x, y, rtol=1e-4, atol=5e-3, err_msg=where)


stats, tables = compute()
check(plain(stats), json.loads((R / 'results.json').read_text()))
s, c = stats['scores'], stats['controls']
assert len(f.obs) == 361 and len(f.y) == 128 and stats['rvs'] == dict(epochs=7, valid=0)
assert round(s['mode0']['lnP'], 2) == 784.00 and round(s['mode1']['lnP'], 2) == 685.12 and round(c['linear']['lnP'], 1) == 529.5
assert s['anchored']['lnL_with_old'] - c['quadratic_with_old']['lnL_with_old'] > 240
assert stats['whfast_vs_ias15_s'] < .05 and stats['interpolation_error_s'] < .05
assert set(tables['forecast'].date_tdb.str[:4]) == {'2027', '2028', '2029'} and not any('mode1' in k for k in tables['forecast'])
for k, x in tables.items():
    y = pd.read_csv(R / (k + '.csv'))
    assert list(x) == list(y) and len(x) == len(y), k
    for name in x:
        if name != 'date_tdb':
            np.testing.assert_allclose(x[name], y[name], rtol=1e-8, atol=1e-3, err_msg=k + ' ' + name)
sets = setup()
m = pd.read_csv(R / 'alias_minima.csv')
g = m[m.data == 'gaia'].chi2.values
assert g[0] < 130 and g[1:].min() > 1900 and np.ptp(m[m.data == 'eclipses'].chi2) < 15
t = pd.read_csv(R / 'aliases.csv')
for name, data in sets.items():
    row = t.iloc[(t.period_d - 422).abs().idxmin()]
    best = min(chi2(data, row.period_d, e, 1053 + k / 20 * row.period_d) for e in (.2, .4) for k in range(20))
    assert abs(best - row[name + '_chi2']) < .01
print('PASS TIC 93316328,', 'complete archive' if full else 'compact release', '| REBOUND', f.rebound.__version__,
      '| ln P Mode 0 %.2f, Mode 1 %.2f, linear %.2f, quadratic %.2f' % (s['mode0']['lnP'], s['mode1']['lnP'], c['linear']['lnP'], c['quadratic']['lnP']),
      '| R-hat above 1.05: 19/21 and 21/21, converged: false')
