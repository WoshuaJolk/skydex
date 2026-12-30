# simpler: pixel by pixel ratio (this file / partner), divided by the same ratio of the two finished spectra. Columns the particle touched are left out.
# Light through the fiber: the untouched columns follow the finished spectrum, 0. Particle: the finished spectrum has a bump the untouched columns lack, minus the page's height.
import numpy as np,json
from astropy.io import fits
from scipy.ndimage import binary_dilation
C=299792.458; part={145:(305,35),305:(35,145),35:(145,305),150:(198,264),198:(264,150),264:(150,198),51:(75,),75:(51,)}
ST={11978.01:3.49,10718.94:3.66,16453.05:3.52,10365.51:3.34,16534.98:2.94,12609.76:3.42,12186.46:3.41,16597.25:3.76}; H={11978.01:.053,10718.94:.053,16453.05:.061,10365.51:.043,16534.98:.050,12609.76:.057,12186.46:.052,16597.25:.082}; memo={}
def fin(n):
    if n not in memo:
        h=fits.open(f'raw/r{n}/finished.fits',memmap=True); t=h[1].data; b=h[0].header['ESO QC BERV']; memo[n]=(np.log(np.array(t['WAVE'][0],float)/(1+b/C)),np.nan_to_num(np.array(t['FLUX_EL'][0],float)),b,np.nan_to_num(np.array(t['FLUX_TELL_EL'][0],float)),np.nan_to_num(np.array(t['ATM_TRANSM'][0],float)))
    return memo[n]
def go(lam,i,rr,n,o,second=False,st=None):
    lw,f,b,_,at=fin(n); lo,fo,bo,fto,_=fin(o); r0=int(round(rr)); h=45; rows=np.arange(r0-h,r0+h+1); x=rows-rr; cen=np.load(f'raw/r{n}/orders.npz')['C'][i][rows]; ci=np.rint(cen).astype(int)[:,None]; u=np.arange(-7,8)
    def g(m):
        a=np.load(f'raw/r{m}/slope.npy',mmap_mode='r'); bg=np.median(np.array(a[rows[:,None],ci+np.array([-15,-14,-13,13,14,15])],float),1); return np.array(a[rows[:,None],ci+u[None]],float)-bg[:,None]
    L=np.log(lam/(1+b/C))+(st or ST[lam])*1e-6*x; star=np.interp(L+np.log(1+b/C),lo+np.log(1+bo/C),fto)*np.interp(L,lw,at); Q=g(n)/np.maximum(g(o),1e-3)/((star if STAR else np.interp(L,lw,f))/np.interp(L,lo,fo))[:,None]; far=abs(x)>7; Q=Q/np.median(Q[far],0)[None]-1
    sd=1.48*np.median(abs(Q[far]-np.median(Q[far],0)),0); lev=np.median(Q,1); hit=(Q-lev[:,None]>4*sd[None])&(abs(x)<=7)[:,None]; bad=(abs(Q-lev[:,None])>5*sd[None]); hc=binary_dilation(hit,np.ones((3,3))) if not second else np.zeros_like(hit)
    # a column touched anywhere near counts as touched in the rows +-1; weights 1/sd^2
    w=np.where(hc|(bad&far[:,None])|(Q<-.6)|(g(o)<.2*np.median(g(o))),0,1/sd[None]**2); e=(Q*w).sum(1)/w.sum(1); p=np.polyfit(x[far],e[far],2); e=e-np.polyval(p,x)
    def amp(s): z=np.exp(-.5*((x-s)/1.95)**2); k=abs(x-s)<=5; return (e*z)[k].sum()/(z*z)[k].sum()
    v=np.array([amp(s) for s in np.arange(-38,39) if abs(s)>11]); s=1.48*np.median(abs(v-np.median(v))); A=H[lam]; a=amp(0)
    if STAR: print('   against the star alone, %.2f %d/%d strip %d: untouched columns %+.3f +- %.3f, page %.3f'%(lam,n,o,i,a,s,A)); return
    print('%.2f file %d/%d strip %d: free columns %d..%d of 15 | %+.3f +- %.3f | light 0: %.1f sigma away, particle %+.3f: %.1f sigma away'%(lam,n,o,i,(w>0)[abs(x)<=4].sum(1).min(),(w>0)[abs(x)<=4].sum(1).max(),a,s,abs(a)/s,-A,abs(a+A)/s))
for STAR in(False,True):
    for q in json.load(open('stamps.json')):
        for o in part[int(q['file'])]: go(q['peak'],q['strip'],q['row'],int(q['file']),o)
    for o in(35,145): go(10718.94,13,3723.7,305,o,True,2.74)
