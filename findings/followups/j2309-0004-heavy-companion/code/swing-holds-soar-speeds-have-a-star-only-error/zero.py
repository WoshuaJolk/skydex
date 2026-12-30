"""Absolute zero of the SOAR wavelength scale: moonlit sky against the Kitt Peak/Kurucz solar flux atlas (air wavelengths). Expected 0 within 1 km/s (seen from Earth)."""
import csv,sys,numpy as np
from scipy.ndimage import gaussian_filter1d
C=299792.458; Z=np.load('soar_spectra.npz'); R=list(csv.DictReader(open('soar_frames.csv')))
W=[];F=[]
for l in open('phx/solarfluxintwl.asc'):
    p=l.split()
    try: a,b=float(p[0]),float(p[1])
    except Exception: continue
    a=a*10 if a<2000 else a
    if 3800<a<5000: W.append(a);F.append(b)
W=np.array(W);F=np.array(F); gr=np.arange(np.log(3850),np.log(4900),1e-5); S=np.interp(gr,np.log(W),F)
gc=np.arange(np.log(3960),np.log(4850),1e-4); hp=lambda y:y/np.convolve(np.pad(y,150,'edge'),np.ones(301)/301,'valid')-1
T={sg:gaussian_filter1d(S,sg/4300/1e-5) for sg in(.8,1.,1.2)}
def shift(y,a=0,b=None):
    y=hp(y)[a:b]; best=[]
    for sg,t in T.items():
        V=np.arange(-80,81,2.); r=[np.corrcoef(y,hp(np.interp(gc-v/C,gr,t))[a:b])[0,1] for v in V]; i=int(np.argmax(r)); q=np.polyfit(V[max(i-3,0):i+4],r[max(i-3,0):i+4],2); best.append((r[i],-q[1]/2/q[0],sg))
    return max(best)
o=[]
for r in R:
    n=r['frame']; y=np.interp(gc,np.log(Z[n+'_w']),Z[n+'_s']); m=len(gc)//2; c,v,sg=shift(y); o.append(v); print(n,r['night'],'sky %.1f km/s (match %.2f, sigma %.1f A); blue half %.1f, red half %.1f'%(v,c,sg,shift(y,0,m)[1],shift(y,m,None)[1]))
print('mean %.1f, scatter %.1f'%(np.mean(o),np.std(o)))
