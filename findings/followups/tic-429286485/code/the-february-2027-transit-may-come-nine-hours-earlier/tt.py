# own light curves from the full-frame cutouts and the middle time of each transit, in up to four reductions
import glob,json,warnings,numpy as np
from astropy.io import fits
from scipy.optimize import least_squares,minimize_scalar
from multiprocessing import Pool
warnings.filterwarnings('ignore')
T0={(9,1):1544.8579,(9,2):1561.2199,(36,1):2297.2147,(63,1):3017.1458,(63,2):3033.4998,(90,1):3753.1029,(90,2):3769.4612,(100,1):4080.3472,(100,2):4096.7049}
EX={9:1800,36:600,63:200,90:200,100:200}
def own(s):
    d=fits.open(glob.glob('tc/tess-s%04d*'%s)[0])[1].data; q=fits.open('lc/QLP_%d_%d.fits'%(s,EX[s]))[1].data; m=dict(zip(q['CADENCENO'],q['TIME'])); t=np.array([m.get(c,np.nan) for c in d['CADENCENO']]) if 'CADENCENO' in d.names and d['CADENCENO'].max()>0 else q['TIME']
    if np.isfinite(t).mean()<.5: t=q['TIME'] if len(q)==len(d) else d['TIME']
    F=d['FLUX'].astype(float); im=np.nanmedian(F,0); y,x=np.mgrid[:13,:13]; r=np.hypot(y-6,x-6); py,px=np.unravel_index(np.where(r<2.5,im,-9).argmax(),im.shape); r=np.hypot(y-py,x-px); ap=r<=2.3; bg=(r>4.5)&(im<np.nanpercentile(im[r>4.5],40)); b=np.nanmedian(F[:,bg],1); f=np.nansum(F[:,ap],1)-b*ap.sum(); ok=np.isfinite(t)&(d['QUALITY']==0)&np.isfinite(f)&(f>0); return t[ok],f[ok]/np.median(f[ok]),b[ok]
def pub(n,s,ex,col='SAP_FLUX'):
    try: d=fits.open('lc/%s_%d_%d.fits'%(n,s,ex))[1].data
    except FileNotFoundError: return None
    c=col if col in d.names else 'FLUX'; f=d[c].astype(float); ok=np.isfinite(d['TIME'])&np.isfinite(f)
    if 'QUALITY' in d.names: ok&=(d['QUALITY']&0b1111111111)==0 if n!='QLP' else d['QUALITY']&4095==0
    return d['TIME'][ok],f[ok]/np.median(f[ok]),None
def trap(t,t0,dep,T14,k,ex):   # trapezoid with rounded floor, averaged over the exposure
    o=0; n=7 if ex>300 else 3
    for u in (np.arange(n)-(n-1)/2)/n*ex/86400: x=abs(t+u-t0)/(T14/2); m=np.clip((1-x)/k,0,1); o=o+dep*m*(1+.12*(np.sqrt(np.clip(1-x*x,0,1))-.75))/n
    return 1-o
def cut(c,t0,w=.45):
    t,f=c[0],c[1]; k=abs(t-t0)<w; return t[k],f[k]
def solve(t,f,t0,sh,ex,deg=3,free=True):
    dep,T14,kk=sh
    def r(p):
        m=trap(t,p[0],p[1] if free else dep,T14,kk,ex); x=(t-t0)/.45; A=np.vander(x,deg+1)*m[:,None]; c=np.linalg.lstsq(A,f,rcond=None)[0]; return f-A@c
    b=None
    for g in np.arange(-.06,.061,.015):
        q=least_squares(r,[t0+g,dep],bounds=([t0-.12,0],[t0+.12,.01]),x_scale=[.003,2e-4],diff_step=1e-6)
        if b is None or q.cost<b.cost: b=q
    return b.x,r(b.x)
def err(t,f,t0,sh,ex,n=60):   # shifted residuals put back on the model
    p,z=solve(t,f,t0,sh,ex); g=np.random.default_rng(0); o=[]; m=f-z
    for i in g.integers(1,len(t)-1,n):
        zz=np.roll(z,i)*g.choice([-1,1]); r=lambda q:np.nan; 
        def res(q): mm=trap(t,q[0],q[1],sh[1],sh[2],ex); A=np.vander((t-t0)/.45,4)*mm[:,None]; y=m+zz; return y-A@np.linalg.lstsq(A,y,rcond=None)[0]
        o.append(least_squares(res,p,x_scale=[.003,2e-4],diff_step=1e-6).x)
    return p,np.std(o,0),z.std()
def shape(L):   # common depth, length, slope from all transits of our curves
    def tot(p): return np.concatenate([solve_fixed(t,f,t0,p,ex) for t,f,t0,ex in L])
    def solve_fixed(t,f,t0,p,ex): i=[l[2] for l in L].index(t0); m=trap(t,t0+p[3+i],p[0],p[1],p[2],ex); A=np.vander((t-t0)/.45,4)*m[:,None]; w=1/np.std(np.diff(f)); return (f-A@np.linalg.lstsq(A,f,rcond=None)[0])*w
    return least_squares(tot,[.0019,.145,.12]+[0]*len(L),bounds=([0,.08,.02]+[-.1]*len(L),[.01,.25,.5]+[.1]*len(L)),x_scale=[1e-4,.005,.05]+[.003]*len(L)).x[:3]
def job(a): k,n,t,f,sh=a; p,e,s=err(t,f,T0[k],sh,EX[k[0]] if n!='SPOC120' else 120); return k,n,p.tolist(),e.tolist(),float(s),len(t)
if __name__=='__main__':
    C={}
    for s in EX:
        C[s]={'own':own(s),'QLP':pub('QLP',s,EX[s]),'TARS':pub('TARS',s,EX[s]),'TSPOC':pub('TESS-SPOC',s,EX[s])}
        if s==36: C[s]['SPOC120']=pub('SPOC',36,120,'PDCSAP_FLUX')
    sh=shape([(*cut(C[k[0]]['own'],T0[k]),T0[k],EX[k[0]]) for k in T0]); print('common shape: depth %.0f ppm, length %.2f h, slope share %.2f'%(sh[0]*1e6,sh[1]*24,sh[2]))
    js=[(k,n,*cut(c,T0[k]),sh) for k in T0 for n,c in C[k[0]].items() if c is not None and len(cut(c,T0[k])[0])>20]
    with Pool(9) as p: R=p.map(job,js,chunksize=1)
    for k,n,p_,e,s,m in R: print('S%-3d %d %-8s mid %.4f +- %.4f d, minus entry %+.1f +- %.1f min, depth %.0f +- %.0f ppm, scatter %.0f ppm'%(*k,n,p_[0],e[0],(p_[0]-T0[k])*1440,e[0]*1440,p_[1]*1e6,e[1]*1e6,s*1e6))
    json.dump(R,open('tt.json','w'))
