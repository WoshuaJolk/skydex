"""Offline checks of files, scores, velocities and forecasts. Needs no network and runs no sampling."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
source = Path(__file__).resolve().parent / 'zenodo'
if source.is_dir():
    sys.path.insert(0, str(source))
import hashlib
from audit import R, compute, plain, np, pd, json, f
from chains import extract

assert __debug__ and f.rebound.__version__ == '4.4.10' and f.emcee.__version__ == '3.1.6'
manifest = json.loads((R / 'checksums.json').read_text())
for name, digest in manifest.items():
    assert hashlib.sha256((R / name).read_bytes()).hexdigest() == digest, name
for x in R.iterdir():
    if x.suffix in ('.py', '.md', '.csv', '.json'):
        raw = x.read_bytes()
        assert b'\r' not in raw and b'\xef\xbb\xbf' not in raw, x.name
full = (R / 'README.md').exists()
if full:
    from PIL import Image
    for key in ('', 'initial_'):
        extract(key)
    for name in ('clock', 'evidence', 'chain'):
        assert (R / (name + '.webp')).stat().st_size < 150000
        with Image.open(R / (name + '.webp')) as im:
            assert im.format == 'WEBP' and im.width >= 1000
            im.load()
for key in ('', 'initial_'):
    diag = json.loads((R / (key + 'diagnostics.json')).read_text())
    assert diag['converged'] is False
    for i in range(2):
        assert abs(pd.read_csv(R / f'{key}draws{i}.csv').logp.max() - diag['modes'][str(i)]['MAP_logp']) < 1e-7
a = pd.read_csv(R / 'agreement.csv').set_index('parameter')
assert set(a.index[a.cross_rhat >= 1.05]) == {'P_out', 'e_out', 'M_C', 'P_in'} and len(a) == 20
assert [round(a.cross_rhat[k], 2) for k in ('P_out', 'e_out', 'M_C', 'P_in')] == [1.28, 1.23, 1.19, 1.14]
assert a.loc['P_out', ['median_0', 'median_1']].round(1).tolist() == [2405.5, 2398.6]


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
        np.testing.assert_allclose(x, y, rtol=1e-4, atol=2e-3, err_msg=where)


stats, tables = compute()
ref = json.loads((R / 'results.json').read_text())
check(plain(stats), ref)
assert len(f.obs) == 162 and len(f.y) == 79 and len(tables['velocities']) == 48
s, rv = stats['scores'], stats['rvs']
assert round(s['refined']['lnP'], 2) == 251.10 and round(s['refined_1']['lnP'], 2) == 250.71 and round(s['mirrored']['lnP'], 2) == 125.32
assert rv['refined']['A']['chi2'] < 63 < 295 < rv['mirrored']['A']['chi2']
assert stats['whfast_vs_ias15_s'] < .01 and set(tables['forecast'].date_tdb.str[:4]) == {'2027', '2028', '2029'}
for k, x in tables.items():
    y = pd.read_csv(R / (k + '.csv'))
    assert list(x) == list(y) and len(x) == len(y), k
    for name in x:
        if name != 'date_tdb':
            np.testing.assert_allclose(x[name], y[name], rtol=1e-8, atol=1e-3, err_msg=k + ' ' + name)
print('PASS TIC 165793290,', 'complete archive' if full else 'compact release', '| REBOUND', f.rebound.__version__, '| refined ln P %.2f, mirrored ln P %.2f' % (s['refined']['lnP'], s['mirrored']['lnP']),
      '| withheld RVS chi2 %.1f, %.1f' % (rv['refined']['A']['chi2'], rv['mirrored']['A']['chi2']))
