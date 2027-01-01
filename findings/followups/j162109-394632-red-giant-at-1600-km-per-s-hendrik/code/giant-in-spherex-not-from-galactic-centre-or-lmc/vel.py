"""Velocity of J1621 from each exposure and arm with 123 pipeline templates: template*poly fit in chi2, -3000..3000 km/s."""
import os
import numpy as np, sys
from astropy.io import fits
D=os.environ.get('DATA','data')+'/'; C=299792.458
h=fits.open(D+'templates/spEigenStar-55734.fits'); T=h[0].data.astype(float); H=h[0].header; tl=H['COEFF0']+H['COEFF1']*np.arange(T.shape[1]); nm=[H['NAME%d'%i] for i in range(len(T))]
s=fits.open(D+'sdss/v5_13_2_spectra_full_10730.fits'); V=np.arange(-3000,3001,20.)
SKY=[(5565,5590),(5885,5905),(6295,6308),(6358,6370),(6860,6960),(7160,7340),(7590,7720),(8120,8350),(8940,9900)]
def get(x,lo,hi,skycut=None):
    d=x.data; w=10**d['loglam'].astype(float); iv=d['ivar'].astype(float)
    g=(iv>0)&(w>lo)&(w<hi)
    for a,b in SKY: g&=~((w>a)&(w<b))
    if skycut is not None: g&=d['sky']<np.percentile(d['sky'][(w>lo)&(w<hi)],skycut)
    f=d['flux'].astype(float); return d['loglam'].astype(float)[g],f[g],iv[g]
def scan(l,f,iv,idx,deg):
    x=2*(l-l.min())/(l.max()-l.min())-1; P=np.polynomial.legendre.legvander(x,deg); sw=np.sqrt(iv); b=f*sw; out=np.empty((len(idx),len(V)))
    for a,i in enumerate(idx):
        for j,v in enumerate(V):
            t=np.interp(l-np.log10(1+v/C),tl,T[i],left=0,right=0); M=np.c_[P*(t*sw)[:,None]]; q=np.linalg.lstsq(M,b,rcond=None)[0]; r=b-M@q; out[a,j]=r@r
    return out
M=[i for i,n in enumerate(nm) if n[0]=='M' or n in('Carbon','Ldwarf') or n.startswith(('K5','K4','K3III'))]
def rep(tag,l,f,iv,deg=4,idx=M):
    c=scan(l,f,iv,idx,deg); a,j=np.unravel_index(c.argmin(),c.shape); m=c.min(0); k=np.abs(V-V[j])>300; j2=np.where(k)[0][m[k].argmin()]; z=m[np.abs(V)<160].min()
    e=V[m<m.min()+1]; print('%-26s n=%d best %+.0f [%.0f,%.0f] %s chi2 %.0f (red %.2f) | next %+.0f dchi2 %.0f | rest dchi2 %.0f | 1245: %.0f'%(tag,len(l),V[j],e.min(),e.max(),nm[idx[a]],m.min(),m.min()/len(l),V[j2],m[j2]-m.min(),z-m.min(),m[np.argmin(abs(V-1245))]-m.min()),flush=True); return c
co=s[1]; which=sys.argv[1]
if which=='coadd':
    for t,lo,hi in (('coadd all',5000,8900),('coadd blue',5000,6250),('coadd TiO 6250-7160',6250,7160),('coadd 7340-8120',7340,8120),('coadd CaT 8350-8940',8350,8940),('coadd no CaT',5000,8350)): rep(t,*get(co,lo,hi))
    c=rep('all, sky pixels cut 80%',*get(co,5000,8900,80)); c=rep('CaT, sky pixels cut 75%',*get(co,8350,8940,75))
    c=rep('coadd all deg8',*get(co,5000,8900),deg=8); o=np.argsort(c.min(1)); print('best templates:',[(nm[M[i]],int(V[c[i].argmin()]),int(c[i].min()-c.min())) for i in o])
else:
    for x in s[4:]:
        arm=x.name[:2]; lo,hi=(5000,6250) if arm[0]=='B' else (6250,8900); rep(x.name[:11],*get(x,lo,hi))
        if arm[0]=='R': rep(x.name[:11]+' CaT',*get(x,8350,8940)); rep(x.name[:11]+' TiO',*get(x,6250,8120))
