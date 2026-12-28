"""Metallicity of HD 37044 from its average Gaia spectrum, read off against comparison giants (leave-one-out tested)."""
import io,contextlib,os,numpy as np
from scipy.ndimage import gaussian_filter1d
with contextlib.redirect_stdout(io.StringIO()): exec(open('seis.py').read())
W=np.arange(847.5,869.0,.025)
def sp(i):
    f=f'sp/{i}.csv'
    if not os.path.exists(f) or 'wavelength' not in open(f).readline():return None
    a=np.genfromtxt(f,delimiter=',',skip_header=1,usecols=(2,3));k=np.isfinite(a[:,1]);y=np.interp(W,a[k,0],a[k,1])
    y=gaussian_filter1d(y,.10/.025)         # 0.10 nm = 35 km/s: hides differences in line broadening
    p=np.polyfit(W-858,y,1);return y/np.percentile(y,90)
I=[i for i in open('twins.txt').read().split() if sp(i) is not None];Y=np.array([sp(i) for i in I]);t=sp('2909176963869265536')
ix={i:j for j,i in enumerate(Q['id'])};j=[ix[i] for i in I]
ca=np.zeros(len(W),bool)
for l in(849.8,854.2,866.2):ca|=np.abs(W-l)<.9
def solve(Yt,Lt,y,use):
    A=np.c_[np.ones(len(Lt)),Lt];C=np.linalg.lstsq(A,Yt[:,use],rcond=None)[0]   # spectrum = c0 + c1 mh + c2 dT
    return np.linalg.lstsq(np.c_[C[1:].T,np.ones(use.sum())],y[use]-C[0],rcond=None)[0][:C.shape[0]-1]
L=np.c_[Q['mh'][j],(Q['T'][j]-4875)/100];print('training giants',len(I),'mh from',L[:,0].min(),'to',L[:,0].max())
for name,use in(('all but the calcium lines',~ca),('blue half',~ca&(W<858)),('red half',~ca&(W>=858)),('everything',np.ones(len(W),bool))):
    o=np.array([solve(np.delete(Y,k,0),np.delete(L,k,0),Y[k],use) for k in range(len(I))]);e=o[:,0]-L[:,0]
    q=solve(Y,L,t,use);print(f"{name}: left-out giants mh error {np.std(e):.3f} (mean {np.mean(e):+.3f}, worst {np.abs(e).max():.2f}) | target mh {q[0]:+.2f} Teff {4875+100*q[1]:.0f}")
near=np.argsort([np.std((y-t)[~ca]) for y in Y])[:6];print('closest spectra: mh, Teff, colour, N-G');
for k in near:print(I[k],L[k,0],Q['T'][j[k]],Q['c'][j[k]].round(3),(Q['N']-Q['G'])[j[k]].round(2),'rms',np.std((Y[k]-t)[~ca]).round(4))
