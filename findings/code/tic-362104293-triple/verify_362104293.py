"""Offline integrity, likelihood, observations and forecast checks."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
source=Path(__file__).resolve().parent/'zenodo'
if source.is_dir():sys.path.insert(0,str(source))
import hashlib
from PIL import Image
from audit import R,compute,np,pd,json,f
from chains import extract
from spread import spread
assert __debug__ and f.rebound.__version__=='4.4.10' and f.emcee.__version__=='3.1.6'
manifest=json.loads((R/'checksums.json').read_text())
for name,digest in manifest.items():
    assert hashlib.sha256((R/name).read_bytes()).hexdigest()==digest,name
for x in R.iterdir():
    if x.suffix in ('.py','.md','.csv','.json','.txt'):
        assert b'\r' not in x.read_bytes(),x.name
full=(R/'README.md').exists()
if full:
    for key in ('','initial_'):extract(key)
    for name in ['clock','chain','evidence']:
        path=R/(name+'.webp')
        assert path.stat().st_size<150000
        with Image.open(path) as im:
            assert im.format=='WEBP' and im.width>=1000
            im.load()
    doc=(R/'summary.md').read_text(encoding='utf8')
    assert all(k in doc for k in ['6186','490.58','8.49','5500.99353','2.17'])
else:
    for key,n in [('',2),('initial_',4)]:
        diag=json.loads((R/(key+'diagnostics.json')).read_text())
        for i in range(n):
            x=pd.read_csv(R/f'{key}draws{i}.csv')
            assert abs(x.logp.max()-diag['modes'][str(i)]['MAP_logp'])<1e-7
a=pd.read_csv(R/'agreement.csv')
assert len(a)==22 and a.combined_sigma.max()<.1 and .12<a.pooled_sigma.max()<.13
assert round(a.set_index('parameter').loc['P_out','q50'])==6186
def check(x,y):
    if isinstance(x,dict):
        assert x.keys()==y.keys()
        for k in x:check(x[k],y[k])
    elif isinstance(x,list):
        assert len(x)==len(y)
        for i,j in zip(x,y):check(i,j)
    else:np.testing.assert_allclose(x,y,rtol=1e-5,atol=2e-5)
stats,tables=compute()
check(stats,json.loads((R/'results.json').read_text()))
assert len(f.obs)==50 and len(set(f.groups))==34 and len(f.y)==67
assert round(stats['sector_trend']['z'],2)==8.49
assert round(stats['rv']['A']['rms'],2)==2.17
assert len(tables['forecast'])==76
pairs=tables['events'].pivot(index='sector',columns='secondary',values='linear_oc_min').dropna()
assert len(pairs)==16 and round(pairs.corr().iloc[0,1],3)==-.688
assert round(np.sqrt(np.mean(tables['events'].long_res_min**2)),3)==.402
for k,x in tables.items():
    ref=pd.read_csv(R/(k+'.csv'))
    assert list(x)==list(ref)
    for name in x:
        if name=='date_tdb':assert list(x[name].str[:16])==list(ref[name].str[:16])
        else:np.testing.assert_allclose(x[name],ref[name],rtol=1e-9,atol=2e-5)
np.testing.assert_allclose(spread(),pd.read_csv(R/'spread.csv'),rtol=1e-9,atol=2e-7)
print('PASS TIC 362104293', 'complete archive' if full else 'compact release', 'REBOUND',f.rebound.__version__)
