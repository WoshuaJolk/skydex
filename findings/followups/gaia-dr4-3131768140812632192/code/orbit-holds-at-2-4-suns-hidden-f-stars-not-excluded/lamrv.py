"""Speed of the target in the LAMOST spectrum, measured against sister spectra (same night, same spectrograph, known Gaia speed). Every sister is also measured the same way: that gives the true error."""
import csv,sys,numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
from multiprocessing import Pool
C=299792.458;X=np.arange(np.log(3950),np.log(8900),25/C)
def read(o):
    d=fits.open(f'lam/{o}.fits.gz')[0].data;f,iv,w=d[0].astype(float),d[1].astype(float),d[2].astype(float);ok=(iv>0)&np.isfinite(f);y=np.interp(X,np.log(w[ok]),f[ok]);e=np.interp(X,np.log(w[ok]),1/np.sqrt(iv[ok]))
    c=gaussian_filter1d(y,120);return y/c-1,e/c
S=[(r['obsid'],float(r['rv']),float(r['erv']),float(r['bp_rp'])) for r in csv.DictReader(open('sister.csv'))]
BL={'blue 4000-4600':(4000,4600),'4600-5700':(4600,5700),'5000-5400':(5000,5400),'red 6100-6800':(6100,6800),'calcium 8400-8800':(8400,8800),'blue + green':(4000,5700)}
# nebula lines left out, 700 km/s either side
NEB=np.all([abs(X-np.log(n))*C>700 for n in(3970.1,4101.7,4340.5,4363.2,4471.5,4861.3,4958.9,5006.8,5875.6,6300.3,6548,6562.8,6583.5,6678,6716.4,6730.8)],0)
V=np.arange(-400,401,10.)
def cc(a,b,ea,k):      # shift of a against b (km/s)
    i=np.where(k)[0];i=i[(i>60)&(i<len(X)-60)];x=X[i];q=[]
    w=1/np.maximum(ea[i],np.median(ea[i])*.5)**2
    for v in V:
        m=np.interp(x-v/C,X,b);s=(w*m*a[i]).sum()/(w*m*m).sum();q.append((w*(a[i]-s*m)**2).sum())
    q=np.array(q);j=int(np.clip(q.argmin(),2,len(V)-3));p=np.polyfit(V[j-2:j+3]-V[j],q[j-2:j+3],2);return V[j]-p[1]/2/p[0]
D={o:read(o) for o in ['44514156']+[s[0] for s in S]}
def meas(o):       # speed of o against all other sisters
    out={}
    for l,(a,b) in BL.items():
        k=(X>np.log(a))&(X<np.log(b))&~((X>np.log(6860))&(X<np.log(6960)))&NEB;v=[cc(D[o][0],D[s[0]][0],D[o][1],k)+s[1] for s in S if s[0]!=o];out[l]=np.median(v)
    return out
if __name__=='__main__':
    with Pool(8) as p:R=p.map(meas,['44514156']+[s[0] for s in S],chunksize=2)
    T=R[0];print('sisters',len(S))
    for l in BL:
        r=np.array([x[l]-s[1] for x,s in zip(R[1:],S)]);m=np.median(r);sd=1.48*np.median(abs(r-m));print('%-20s target %.1f | sisters: measured - Gaia %.1f, scatter %.1f, share beyond 20 km/s %.2f | corrected target %.1f +- %.1f'%(l,T[l],m,sd,np.mean(abs(r-m)>20),T[l]-m,sd))
