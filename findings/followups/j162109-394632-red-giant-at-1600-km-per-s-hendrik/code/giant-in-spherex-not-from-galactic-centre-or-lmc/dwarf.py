"""Best fit of dwarf, carbon and giant templates at any speed; same pixels, same polynomial."""
import numpy as np, glob, os
from astropy.io import fits
D=os.environ.get('DATA','data')+'/'; C=299792.458; V=np.arange(-3000,3001,20.)
h=fits.open(D+'templates/spEigenStar-55734.fits'); H=h[0].header; L=H['COEFF0']+H['COEFF1']*np.arange(h[0].data.shape[1]); T={H['NAME%d'%i]:(L,h[0].data[i].astype(float)) for i in range(123) if H['NAME%d'%i][:2] in('M0','M1','M2','M3','M4') or H['NAME%d'%i].startswith('K5')}
f0=sorted(glob.glob(D+'templates/pyh/*.fits'))
for f in f0:
    x=fits.open(f)[1]; n=[c.lower() for c in x.columns.names]; d=x.data
    lg=d[x.columns.names[[i for i,c in enumerate(n) if 'log' in c][0]]].astype(float); T['dwarf '+os.path.basename(f)[:-5]]=(lg,d[x.columns.names[[i for i,c in enumerate(n) if 'flux' in c][0]]].astype(float))
d=fits.open(D+'sdss/v5_13_2_spectra_full_10730.fits')[1].data; l=d['loglam'].astype(float); w=10**l; iv=d['ivar'].astype(float); g=(iv>0)&(w>5400)&(w<8900)
for a,b in [(5565,5590),(5885,5905),(6295,6308),(6358,6370),(6860,6960),(7160,7340),(7590,7720),(8120,8350)]: g&=~((w>a)&(w<b))
l,f,iv=l[g],d['flux'][g].astype(float),iv[g]; x=2*(l-l[0])/(l[-1]-l[0])-1; P=np.polynomial.legendre.legvander(x,4); s=np.sqrt(iv); R=[]
for n,(tl,t) in T.items():
    t=np.nan_to_num(t); c=[]
    for v in V:
        q=np.interp(l-np.log10(1+v/C),tl,t); M=P*(q*s)[:,None]; r=f*s-M@np.linalg.lstsq(M,f*s,rcond=None)[0]; c.append(r@r)
    c=np.array(c); R.append((c.min(),n,V[c.argmin()],c[np.abs(V)<160].min()))
R.sort(); print('pixels',len(l)); [print('%7.0f  %-28s %+5.0f km/s   at rest %.0f'%(a,b,c,e)) for a,b,c,e in R[:60]]
