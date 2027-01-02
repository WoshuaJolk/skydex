"""Offline checks of files, convergence, scores, controls and forecasts. Needs no network and runs no sampling."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
source = Path(__file__).resolve().parent / 'zenodo'
if source.is_dir():
    sys.path.insert(0, str(source))
import hashlib
from audit import R, compute, plain, vector, np, pd, json, f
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
    extract()
    for name in ('clock', 'dynamics', 'nodes'):
        assert (R / (name + '.webp')).stat().st_size < 150000
        with Image.open(R / (name + '.webp')) as im:
            assert im.format == 'WEBP' and im.width >= 1000
            im.load()

# Convergence exactly as the documents state it
diag = json.loads((R / 'diagnostics.json').read_text())
assert diag['converged'] is False and diag['cross_ensemble_converged'] is False
a = pd.read_csv(R / 'agreement.csv').set_index('parameter')
sampled = a[a.sampled]
assert len(sampled) == 20 and sampled.index.tolist() == f.names
over = lambda k: {i: round(v, 3) for i, v in sampled[k].items() if v >= 1.05}
assert over('cross_rhat') == dict(sector_min=1.083, node_u=1.059, M_B=1.057)
assert over('walker_split_rhat_0') == {} and round(sampled.walker_split_rhat_0.max(), 3) == 1.046
assert over('walker_split_rhat_1') == dict(M_B=1.068, fB_in=1.065)
for i in range(2):
    assert diag['modes'][str(i)]['converged'] is False
    d = pd.read_csv(R / f'draws{i}.csv')
    assert abs(d.logp.max() - diag['modes'][str(i)]['MAP_logp']) < 1e-9
    f.setup(R)
    for _, r in d.iloc[::200].iterrows():
        assert abs(f.posterior(vector(r))[0] - r.logp) < 1e-5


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
check(plain(stats), json.loads((R / 'results.json').read_text()))
assert len(f.obs) == 58 and len(f.y) == 72 and len(tables['velocities']) == 20 and int(tables['velocities'].valid.sum()) == 1
s = stats['scores']
assert round(s['triple_map_0']['lnP'], 2) == 569.84 and round(s['triple_map_1']['lnP'], 2) == 569.46
assert stats['whfast_vs_ias15_s'] < .01 and set(tables['forecast'].date_tdb.str[:4]) == {'2027', '2028', '2029'}
assert not [k for k in tables['forecast'] if 'mirror' in k or 'node' in k]
for k, x in tables.items():
    y = pd.read_csv(R / (k + '.csv'))
    assert list(x) == list(y) and len(x) == len(y), k
    for name in x:
        if name != 'date_tdb':
            np.testing.assert_allclose(x[name], y[name], rtol=1e-8, atol=1e-3, err_msg=k + ' ' + name)
print('PASS TIC 333868181,', 'complete archive' if full else 'compact release', '| REBOUND', f.rebound.__version__,
      '| ln P %.2f and %.2f' % (s['triple_map_0']['lnP'], s['triple_map_1']['lnP']),
      '| timing chi2: triple %.1f, light travel time refitted %.0f, linear clock %.0f' % (s['triple_map_0']['timing_chi2'], s['ltte_refitted']['timing_chi2'], stats['clocks']['linear']['chi2']))
