# blind transit search in QLP light curves (Gaia periods not used): sector-wise search with free phase, then coherent refinement
import json,sys,glob,warnings,numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from scipy.ndimage import median_filter; from concurrent.futures import ProcessPoolExecutor
def star(files):
    O=[]
    for u in files:
        try: d=fits.open('lc/'+u.split('/')[-1])[1].data
        except Exception: continue
        t=d['TIME'].astype(float)+2457000; y=d['SAP_FLUX'].astype(float); k=((d['QUALITY']&~(1<<12|1<<14))==0)&np.isfinite(t)&np.isfinite(y)&(y>0)&~((t>2458346)&(t<2458350)); t,y=t[k],y[k]
        if len(t)<300: continue
        b=np.floor(t*48).astype(int); u_,i=np.unique(b,return_inverse=True); n=np.bincount(i); tb=np.bincount(i,t)/n; yb=np.bincount(i,y)/n; T,F=[],[]
        seg=np.r_[0,np.cumsum(np.diff(tb)>.4)]
        for s in range(seg.max()+1):
            m=seg==s
            if m.sum()<60: continue
            a,c=tb[m],yb[m]; r=c/median_filter(c,59,mode='nearest')-1; r=r[8:-8]; a=a[8:-8]; T+=list(a); F+=list(r)
        if len(T)<200: continue
        T,F=np.array(T),np.array(F); e=1.4826*np.median(abs(F-np.median(F))); q=F<4*e; O.append((T[q],F[q]*1e6,e*1e6))
    return O
def fold(t,wy,w,f,D):
    P=1/f; nb=max(int(P/(D/3)),4); p=((t*f)%1*nb).astype(np.int64); a=np.bincount(p,wy,nb+1)[:nb]; b=np.bincount(p,w,nb+1)[:nb]; A=a+np.roll(a,-1)+np.roll(a,-2); B=b+np.roll(b,-1)+np.roll(b,-2); z=np.where(B>0,-A/np.sqrt(np.where(B>0,B,1)),0); return z,nb
def search(files,fmin=1/20,fmax=1/.55):
    O=star(files)
    if not O: return None
    t=np.concatenate([o[0] for o in O]); y=np.concatenate([o[1] for o in O]); w=np.concatenate([np.full(len(o[0]),1/o[2]**2) for o in O]); t0=t.min(); t=t-t0; wy=w*y; best=[]
    ed=np.cumsum([0]+[len(o[0]) for o in O])
    for D in(.08,.14,.22):
        fr=np.arange(fmin,fmax,D/3/27); st=np.zeros(len(fr))
        for i,f in enumerate(fr):
            for a,b in zip(ed[:-1],ed[1:]): z,_=fold(t[a:b],wy[a:b],w[a:b],f,D); m=z.max(); st[i]+=m*m if m>0 else 0
        st=st-np.convolve(st,np.ones(41)/41,'same'); top=np.argsort(-st)[:25]; span=max(t.max(),5); df=D/4/span; H=D/2/27
        for i in top:
            for f in np.arange(fr[i]-H,fr[i]+H+df,df):
                z,nb=fold(t,wy,w,f,D); j=z.argmax(); best.append((z[j],f,D,t0+((j+1.5)/nb)/f))
    best.sort(reverse=True); z,f,D,T0=best[0]; P=1/f
    # reference time in the middle of the data
    def events(P,T0,D):
        x=(t+t0-T0+P/2)%P-P/2; n=np.round((t+t0-T0)/P); m=abs(x)<D/2; u,i=np.unique(n[m],return_inverse=True); W=np.bincount(i,w[m]); d=-np.bincount(i,wy[m])/W; g=np.bincount(i)>=max(2,.6*D*48); return u[g],d[g],W[g]
    T0+=round((np.median(t)+t0-T0)/P)*P; N=max(t.max()/P/2,1)
    # fine local fit
    for h in(1,.4,.15):
        c=[]
        for dP in np.linspace(-1,1,21)*h*D*.6/N:
            for dT in np.linspace(-1,1,9)*h*D*.4:
                for d_ in D*np.array([.7,.85,1,1.2,1.45]):
                    x=(t+t0-T0-dT+(P+dP)/2)%(P+dP)-(P+dP)/2; m=abs(x)<d_/2; s=w[m].sum()
                    if s>0: c.append((-wy[m].sum()/s**.5,P+dP,T0+dT,d_))
        z,P,T0,D=max(c)
    u,d,W=events(P,T0,D)
    if len(u)<2: return None
    dep=(d*W).sum()/W.sum(); j=np.argmax(d*W**.5); r=np.arange(len(u))!=j; z2=(d*W)[r].sum()/W[r].sum()**.5; odd=u%2==1
    f_=lambda g:((d*W)[g].sum()/W[g].sum(),W[g].sum()**-.5) if g.any() else (np.nan,np.nan); o,v=f_(odd),f_(~odd)
    # red noise from the other phases
    zz,_=fold(t,wy,w,1/P,D); sc=max(1.4826*np.median(abs(zz-np.median(zz))),1)
    return dict(P=P,T0=T0,dur=D*24,depth=dep,z=z/sc,z2=z2/sc,n=len(u),pos=float(np.mean(d>0.3*dep)),odd=o[0],even=v[0],oe=(o[0]-v[0])/np.hypot(o[1],v[1])/sc if odd.any() and (~odd).any() else 0,sectors=len(O),epoch_mid=float(np.median(t)+t0))
def job(r):
    try: q=search(r['files'])
    except Exception as e: return r['g']['source_id'],repr(e)[:80]
    return r['g']['source_id'],q
if __name__=='__main__':
    R=[r for r in json.load(open(sys.argv[1])) if r['files']]; k,n=int(sys.argv[3]),int(sys.argv[4]); R=R[k::n]
    with ProcessPoolExecutor(10) as ex: Z=dict(ex.map(job,R))
    json.dump(Z,open(sys.argv[2],'w')); print(len(Z),'found',sum(isinstance(v,dict) for v in Z.values()),[v for v in Z.values() if isinstance(v,str)][:3])
