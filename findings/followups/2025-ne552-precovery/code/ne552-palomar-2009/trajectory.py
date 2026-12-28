"""Recompute fixed observation schedules from the same 25 input positions."""
from pathlib import Path
import hashlib
if not Path('de440s.bsp').exists():
    import requests
    r=requests.get('https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp',timeout=150)
    r.raise_for_status()
    Path('de440s.bsp').write_bytes(r.content)
assert hashlib.sha256(Path('de440s.bsp').read_bytes()).hexdigest()=='c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2'
from forecast import *
def check(name,site,time,ra,dec):
    d=pd.read_csv(name+'.csv')
    pred=predict(s,d[time].fillna(d.mjd).values,site)
    v=axes(d[ra].values,d[dec].values)[0]
    off=norm(pred-v)*sec
    print(site,len(off),'max separation in arcsec',off.max())
    assert np.isfinite(off).all() and max(off)<.02
check('scores','F51','mid','ra_both','dec_both')
check('ptf_target','I41','mjd','pra','pde')
check('nights','I41','mjd','pta','ptd')
