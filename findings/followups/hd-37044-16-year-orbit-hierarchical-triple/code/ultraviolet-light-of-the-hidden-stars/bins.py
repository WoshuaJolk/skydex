"""Do the ultraviolet-bright control giants have companions more often? Gaia DR4 binary signs vs ultraviolet excess."""
import io,contextlib,numpy as np
from scipy.stats import fisher_exact
with contextlib.redirect_stdout(io.StringIO()): exec(open('rich.py').read())
T={r['source_id']:r for r in csv.DictReader(open('dr4.csv'))}
print('origins',{k:sum(1 for t in T.values() if t['radial_velocity_origin']==k) for k in set(t['radial_velocity_origin'] for t in T.values())})
fl=lambda x:float(x) if x else np.nan
def sign(i):
    t=T.get(i)
    if t is None:return None
    return (t['radial_velocity_origin'].startswith('nss') , fl(t['rv_renormalised_gof'])>4 , fl(t['ruwe'])>1.25)
def test(name,d,r,cut):
    ok=np.array([i in T for i in d['id']]);s=np.array([sign(i) if o else(False,)*3 for i,o in zip(d['id'],ok)]);b=(r<cut)&ok;q=(np.abs(r)<.12)&ok
    print(f"{name}: UV-bright (excess > {-cut}) {b.sum()}, normal {q.sum()}")
    for j,l in enumerate(('Gaia orbit/trend speed solution','speed scatter gof>4','ruwe>1.25','any')):
        z=s.any(1) if j==3 else s[:,j];a=[z[b].sum(),b.sum()-z[b].sum(),z[q].sum(),q.sum()-z[q].sum()]
        print(f"   {l}: {a[0]}/{b.sum()} = {a[0]/b.sum():.0%} vs {a[2]}/{q.sum()} = {a[2]/q.sum():.0%}  p={fisher_exact([a[:2],a[2:]])[1]:.2g}")
r,sR,v,p=run('model',R,F['colour,Teff,mh,logg,ebv'])
for cut in(-.2,-.3):test('metal-rich',R,r,cut)
X=lambda q:np.array([np.ones_like(q['c'])]+[f(q) for f in F['colour,Teff,mh,logg,ebv']]).T
pa,ra,sa,_=robust(X(A),A['N']-A['G']);print('all-metallicity sample with same model: target',((S['N']-S['G'])-X(S)@pa).round(3),'scatter',round(sa,3))
for cut in(-.2,-.3):test('all metallicities',A,ra,cut)
