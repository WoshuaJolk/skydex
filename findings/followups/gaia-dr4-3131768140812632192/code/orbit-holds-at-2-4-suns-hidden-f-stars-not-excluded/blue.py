"""Is F-star light mixed into the blue LAMOST spectrum of the giant?
Spectrum = mean of 80 giants with nearly the same temperature, gravity and metals + their trends with those three + shift + blur + f x (F dwarf - giant).
f(wavelength) is the light share. Each giant is fitted the same way with itself left out and with noise added to match the target; F light is planted in them."""
import csv,sys,numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
from multiprocessing import Pool
from lit import light,MM,GG
C=299792.458;X=np.arange(np.log(3850),np.log(5750),50/C);L=np.exp(X)
# lines of the Rosette Nebula (hydrogen, oxygen, neon, helium): 550 km/s either side left out, also from the smooth level
NEB=(3868.8,3889.1,3967.5,3970.1,4026.2,4101.7,4340.5,4363.2,4471.5,4861.3,4958.9,5006.8);OK=np.all([abs(np.log(L/(n*(1+0*L))))*C>550 for n in NEB],0)
smo=lambda y:gaussian_filter1d(y*OK,50)/gaussian_filter1d(OK*1.,50)
def read(o,rv):
    d=fits.open(f'lam/{o}.fits.gz')[0].data;f,iv,w=d[0].astype(float),d[1].astype(float),d[2].astype(float);ok=(iv>0)&np.isfinite(f);x=np.log(w[ok])-rv/C;y=np.interp(X,x,f[ok]);e=np.interp(X,x,1/np.sqrt(iv[ok]))/np.sqrt(50/C/np.median(np.diff(np.log(w[ok]))))
    c=smo(y);return y/c,abs(e/c)
def rd(f):return [r for r in csv.DictReader(open(f)) if r['rv']]
GI=rd('giants.csv');FD=rd('fdwarfs.csv');Gs=[read(r['obsid'],float(r['rv'])) for r in GI];Fs=[read(r['obsid'],float(r['rv'])) for r in FD];P=np.array([[(float(r['teff'])-4770)/50,(float(r['logg'])-2.58)/.1,(float(r['feh'])+.21)/.1] for r in GI]);Y=np.array([g[0] for g in Gs]);FM=np.mean([f[0] for f in Fs],0);T,TE=read('44514156',39.42)
bad=np.array([np.median(abs(y-np.median(Y,0))/np.median(Y,0)) for y in Y]);keep=bad<4*np.median(bad);Y=Y[keep];P=P[keep];N=[g[1] for g,k in zip(Gs,keep) if k]
W={'3900-4200':(3900,4200),'4200-4500':(4200,4500),'4500-5000':(4500,5000),'5000-5600':(5000,5600)}
# light share of one or two normal stars beside the giant: absolute G of the giant .35; colours of a 4750 K giant and of normal stars (Pecaut & Mamajek)
rows=[l.split() for l in open('mam.txt')];h=next(r for r in rows if r and r[0]=='#SpT');TT=[r for r in rows if len(r)>25 and r[0][0] in 'AFGK' and r[0].endswith('V') and r[0]!='#SpT']
num=lambda s:float(s) if s.replace('.','').replace('-','').replace('+','').isdigit() else np.nan
ms=np.array([[num(r[h.index('Msun')]),num(r[h.index('Mv')]),num(r[h.index('B-V')]),num(r[h.index('U-B')])] for r in TT]);ms=ms[np.isfinite(ms).all(1)];ms=ms[ms[:,0].argsort()]
def share(m,n=2,mg=.35):
    mv,bv,ub=[np.interp(m,ms[:,0],ms[:,i]) for i in(1,2,3)];gv=mg+.27;s=[]
    for a,b in((mv,gv),(mv+bv,gv+1.08),(mv+bv+ub,gv+1.08+.95)):q=n*10**(-.4*(a-b));s.append(np.log(q))
    q=np.exp(np.interp(L,[3650,4400,5500],[s[2],s[1],s[0]]));return q/(1+q)
def fit(y,e,idx,w):
    k=(L>w[0])&(L<w[1])&OK;Z=Y[idx];Q=np.c_[np.ones(len(idx)),P[idx]];co=np.linalg.lstsq(Q,Z,rcond=None)[0];m=co[0];sc=(Z-Q@co).std(0);A=np.array([m,*co[1:],np.gradient(m),np.gradient(np.gradient(m)),FM-m,np.linspace(-1,1,len(m))*m]).T[k]
    s=1/np.hypot(e[k],sc[k]);p=np.linalg.lstsq(A*s[:,None],y[k]*s,rcond=None)[0];r=(y[k]-A@p)*s;return p[6]/p[0],np.mean(r*r)
def ctl(a):
    j,f,seed=a;g=np.random.default_rng(seed);y=Y[j]*(1-f)+FM*f if f is not None else Y[j];x=np.sqrt(np.maximum(TE**2-N[j]**2,0));y=y+g.normal(0,1,len(y))*x;i=np.r_[:j,j+1:len(Y)]
    return [fit(y,np.hypot(x,N[j]),i,w)[0] for w in W.values()]
def scale():     # true noise of the target against its listed noise, window by window, from the misfit left after the fit
    global TE
    for w in W.values():
        k=(L>=w[0])&(L<w[1]);f=1.
        for _ in range(6):f*=np.sqrt(fit(T,TE*f,np.arange(len(Y)),w)[1]*1.05)
        TE=np.where(k,TE*min(f,1.5),TE);print('noise factor',w,'%.2f'%f)
if __name__=='__main__':
    scale()
    print('giants',len(Y),'F dwarfs',len(Fs),'| noise of the target per 50 km/s pixel by window',['%.3f'%np.median(TE[(L>a)&(L<b)]) for a,b in W.values()])
    t=[fit(T,TE,np.arange(len(Y)),w) for w in W.values()]
    kinds={'two of 1.22':share(1.22),'1.8 + white dwarf':share(1.8,1),'1.45 + 1.0 white dwarf':share(1.45,1),'three of .82':share(.82,3)}
    with Pool(8) as p:
        c=np.array(p.map(ctl,[(j,None,j+100*s) for j in range(len(Y)) for s in(0,1)]));res={k:np.array(p.map(ctl,[(j,f,j) for j in range(len(Y))])) for k,f in kinds.items()}
    sd=lambda v:(np.percentile(v,84,axis=0)-np.percentile(v,16,axis=0))/2
    for i,w in enumerate(W):print('%s target f %+.3f (misfit %.2f) | plain giants %+.3f scatter %.3f | '%(w,*t[i],np.median(c[:,i]),sd(c)[i])+' | '.join('%s: expected %.3f found %+.3f'%(k,np.mean(f[(L>W[w][0])&(L<W[w][1])]),np.median(res[k][:,i])) for k,f in kinds.items()))
    S=np.cov(c.T);S=np.linalg.inv(S);t=np.array([x[0] for x in t])-np.median(c,0)
    for k,f in kinds.items():
        m=np.median(res[k],0)-np.median(c,0);e=1/np.sqrt(m@S@m);a=(m@S@t)*e*e;q=((c-np.median(c,0))@S@m)*e*e;q2=((res[k]-np.median(c,0))@S@m)*e*e
        print('%-24s all windows: target has %.2f of the expected light, plain giants %.2f +- %.2f, planted %.2f +- %.2f; share of plain giants at or above target %.2f, share of planted at or below target %.2f'%(k,a,np.median(q),sd(q),np.median(q2),sd(q2),np.mean(q>=a),np.mean(q2<=a)))
