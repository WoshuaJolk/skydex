"""Compare SPHEREx photometry of J1621 and control stars with IRTF library spectra (giants, dwarfs, carbon star)."""
import numpy as np,pandas as pd,glob,os
O=os.environ.get('DATA','data')+'/'; d=pd.read_csv(O+'spx/phot.csv'); d=d[np.isfinite(d.f)&(d.e>0)&(d.chi<4)&(d.lam<3.9)]
T={}
for f in sorted(glob.glob(O+'irtf/*_*.txt')):
    a=np.array([[float(x) for x in l.split()[:3]] for l in open(f,errors='ignore') if l.strip() and l.lstrip()[0].isdigit()]); w,F,e=a[:,0],a[:,1],a[:,2]; k=(F>0)&(F<1)&np.isfinite(F)&(e<.2*F); T[os.path.basename(f)[:-4]]=(w[k],F[k]*w[k]**2)
print({k:(round(v[0].min(),2),round(v[0].max(),2)) for k,v in T.items()})
def model(t,lam,dl,v=0):
    w,F=T[t]; w=w*(1+v/299792.458); o=np.full(len(lam),np.nan)
    for i,(l,b) in enumerate(zip(lam,dl)):
        k=(w>l-b/2)&(w<l+b/2)
        # leave out bins falling in the library's telluric gaps
        if k.sum()>=4 and l>w[0]+b and w[k].max()-w[k].min()>.6*b: o[i]=F[k].mean()
    return o
def fit(q,tilt,v=0):
    R=[]; M={t:model(t,q.lam.values,q.dlam.values,v) for t in T}; ok=np.all([np.isfinite(m) for m in M.values()],0)
    f=q.f.values[ok]; e=np.hypot(q.e.values[ok],.03*np.abs(np.median(f))); x=np.log(q.lam.values[ok]/1.6)
    for clip in range(3):
        P={}
        for t,m in M.items(): A=np.c_[m[ok],m[ok]*x][:,:1+tilt]/e[:,None]; p=np.linalg.lstsq(A,f/e,rcond=None)[0]; P[t]=f/e-A@p
        b=min(P,key=lambda t:np.sum(np.clip(np.abs(P[t]),0,4)**2)); g=np.abs(P[b])<4
        if g.all(): break
        f,e,x=f[g],e[g],x[g]; idx=np.where(ok)[0][~g]; ok[idx]=False
    return {t:float((r**2).sum()) for t,r in P.items()},len(f)
G=lambda c:min((c[t],t) for t in c if 'III' in t and t[0]=='M'); V=lambda c:min((c[t],t) for t in c if 'V_' in t)
for s in sorted(d.star.unique()):
    q=d[d.star==s]; 
    if len(q)<100: continue
    for tilt in (0,1):
        c,n=fit(q,tilt,1600 if s==0 else 0); g,v=G(c),V(c); print('star %3d tilt %d n=%d S/N %.1f  giant %s %.0f  dwarf %s %.0f  dwarf-giant %+.0f'%(s,tilt,n,(q.f/q.e).median(),g[1],g[0],v[1],v[0],v[0]-g[0]),(' | '+' '.join('%s %.0f'%(t,x) for t,x in sorted(c.items(),key=lambda z:z[1]))) if s==0 else '')
q=d[d.star==0]; r=np.random.default_rng(1)
for tilt in (0,1):
    B=[]
    for _ in range(120): c,n=fit(q.sample(len(q),replace=True,random_state=int(r.integers(1e9))),tilt,1600); B.append(V(c)[0]-G(c)[0])
    print('bootstrap dwarf-giant, tilt',tilt,np.percentile(B,(2.5,16,50,84,97.5)).round(0),'fraction favouring a dwarf %.3f'%np.mean(np.array(B)<0))
# index: CO 2.30-2.42 against 2.10-2.28 ; H2O shoulder; binned spectrum
b=np.r_[.75:1.1:.05,1.1:2.5:.07,2.5:3.9:.2]; rows=[]
for a,z in zip(b[:-1],b[1:]):
    k=q[(q.lam>=a)&(q.lam<z)]
    if len(k)>1: w=1/k.e**2; m=(k.f*w).sum()/w.sum(); g=np.abs(k.f-m)<4*k.e; w=w[g]; rows.append(((k.lam[g]*w).sum()/w.sum(),(k.f[g]*w).sum()/w.sum(),max(w.sum()**-.5,k.f[g].std()/max(1,g.sum())**.5),g.sum()))
p=pd.DataFrame(rows,columns='um uJy err n'.split()); p.to_csv(O+'spx/binned.csv',index=False,float_format='%.3f'); print(p.round(2).to_string())
def co(l,f,e): a=(l>2.29)&(l<2.42); c=(l>2.08)&(l<2.28); wa,wc=1/e[a]**2,1/e[c]**2; A=(f[a]*wa).sum()/wa.sum(); C=(f[c]*wc).sum()/wc.sum(); return A/C,A/C*np.hypot(wa.sum()**-.5/A,wc.sum()**-.5/C)
print('CO ratio star %.3f +- %.3f'%co(q.lam.values,q.f.values,q.e.values)); k=(q.lam>2)&(q.lam<2.5)
for t in T: m=model(t,q.lam[k].values,q.dlam[k].values,1600); g=np.isfinite(m); print('   ',t,'%.3f'%co(q.lam[k].values[g],m[g],q.e[k].values[g])[0])
