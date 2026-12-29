"""Legacy Surveys DR10 sources around each predicted place, from the public tractor files."""
import csv,io,urllib.request,numpy as np,time; from astropy.io import fits; from concurrent.futures import ThreadPoolExecutor as P
R=list(csv.DictReader(open('oldB_R1400-S067.csv'))); U='https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/dr10/south/'
def get(u):
    for t in range(4):
        try: return urllib.request.urlopen(u,timeout=170).read()
        except Exception as y: e=y; time.sleep(5)
    raise SystemExit(u+' '+repr(e))
import gzip,os
if not os.path.exists('bricks.fits.gz'): open('bricks.fits.gz','wb').write(get(U+'survey-bricks-dr10-south.fits.gz'))
b=fits.getdata('bricks.fits.gz'); S=set()
for r in R:
    a,c,d,e=[float(r[k]) for k in('ra_lo','ra_hi','de_lo','de_hi')]; m=.01; k=(b['ra1']<c+m)&(b['ra2']>a-m)&(b['dec1']<e+m)&(b['dec2']>d-m); S|=set(b['brickname'][k])
S=sorted(S); print(len(S),S)
def one(n):
    t=fits.open(io.BytesIO(get(U+f'tractor/{n[:3]}/tractor-{n}.fits')))[1].data; t=t[t['brick_primary']]; f=lambda c:22.5-2.5*np.log10(np.maximum(t['flux_'+c],1e-3)); return np.c_[t['ra'],t['dec'],f('g'),f('r'),f('i'),f('z')]
with P(4) as ex: Z=np.vstack(list(ex.map(one,S)))
Z[Z>29.9]=99; Z=Z[np.nanmin(Z[:,2:],1)<24.3]; np.save('des_src.npy',Z); print(Z.shape,'median r',np.median(Z[:,3][Z[:,3]<90]).round(2))
