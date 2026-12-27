"""core.py: H-alpha core of DESI spectra fitted as a Zeeman triplet. Blind: does not read the Gaia strength. Out: core.csv. Splitting 2.01e-5 A per gauss (sigma components at +-20.1 A per MG)."""
import os,pickle,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__))+'/'; D=pickle.load(open(H+'desi_spec.pkl','rb')); T=pd.read_parquet(H+'desi_targets.parquet').set_index('source_id'); L0=6564.61
DEL=np.r_[0,np.arange(.4,6.01,.2),np.arange(6.5,20.1,.5)]; VS=np.arange(-120,181,10.)
def coadd(S):
    w=S[0]['w']; k=w>6000; n=np.zeros(k.sum()); s=np.zeros(k.sum())
    for q in S:
        if len(q['w'])!=len(w): continue
        iv=np.clip(np.nan_to_num(q['iv'][k]),0,None); s+=np.nan_to_num(q['f'][k])*iv; n+=iv
    return w[k],np.where(n>0,s/np.where(n>0,n,1),np.nan),n
def fit(w,f,n,sig,DELs=DEL,half=32.,VS=VS):
    best=np.full(len(DELs),np.inf); vb=np.zeros(len(DELs)); dp=np.zeros(len(DELs))
    for v in VS:
        y=w-L0*(1+v/299792.458); k=(np.abs(y)<half)&(n>0); Y=y[k]; W=np.sqrt(n[k]); base=np.c_[np.ones(k.sum()),Y,Y*Y,1/(1+(Y/7)**2),1/(1+(Y/18)**2)]
        for i,de in enumerate(DELs):
            g=lambda q:np.exp(-.5*(q/sig)**2); c=(g(Y)+g(Y-de)+g(Y+de))/3; A=np.c_[base,-c]*W[:,None]; b=f[k]*W; x,*_=np.linalg.lstsq(A,b,rcond=None); 
            if x[-1]<0: A=A[:,:-1]; x,*_=np.linalg.lstsq(A,b,rcond=None); x=np.r_[x,0.]
            r=((A@x[:A.shape[1]]-b)**2).sum()
            if r<best[i]: best[i]=r; vb[i]=v; dp[i]=x[-1]/(x[0] if x[0] else 1)
    return best,vb,dp,k.sum()
if __name__=='__main__':
    R=[]; SIG=[.7,.85,1.0,1.2,1.4,1.7,2.0]; X={}
    for i,S in D.items():
        if len(S)==0 or i not in T.index: continue
        w,f,n=coadd(S); k=np.abs(w-L0)<32
        if (n[k]>0).sum()<60: continue
        X[i]=(w,f,n)
    # core width from the comparison group with B=0
    nm=[i for i in X if T.grp[i]=='normal']; tot=[sum(fit(*X[i],s,DELs=np.array([0.]))[0][0] for i in nm) for s in SIG]; sig=SIG[int(np.argmin(tot))]; print('spectra',len(X),'comparison',len(nm),'core sigma',dict(zip(SIG,np.round(tot,0))),'->',sig)
    for i,(w,f,n) in X.items():
        c,v,dp,nn=fit(w,f,n,sig); j=int(np.argmin(c)); sc=c[j]/(nn-7); dc=(c-c[j])/max(sc,1); up=DEL[dc<4].max(); k=np.abs(w-L0)<32; sn=np.nanmedian(f[k]*np.sqrt(n[k])); R.append((i,T.grp[i],T.desi_type[i],T.g_med[i],T.teff_H[i],T.mass_H[i],sn,sc,DEL[j]/2.01e-2,(c[0]-c[j])/max(sc,1),up/2.01e-2,DEL[dc<4].min()/2.01e-2,v[j],dp[j]))
    O=pd.DataFrame(R,columns='source_id grp type g teff mass sn chi2nu B_kG dchi2 Bmax Bmin v depth'.split()); O.to_csv(H+'core.csv',index=False)
    print(O.groupby(['grp','type']).agg(n=('sn','size'),sn=('sn','median'),B=('B_kG','median'),det=('dchi2',lambda s:(s>9).mean()),Bmax=('Bmax','median')).round(2)); print(O[O.type=='DAH'].round(2).to_string())
    # planted splittings in comparison stars: shift-and-add the spectrum's own core is not possible, so noise-free model of the star with its B=0 fit is replaced by the triplet
    rng=np.random.default_rng(3); print('planted fields (30 comparison stars): recovered median and share with dchi2>9')
    for Bk in (0,50,100,200,400):
        o=[]
        for i in nm[:30]:
            w,f,n=X[i]; b,vv,dp,_=fit(w,f,n,sig,DELs=np.array([0.])); v=vv[0]; y=w-L0*(1+v/299792.458); k=(np.abs(y)<32)&(n>0); Y=y[k]; g=lambda q:np.exp(-.5*(q/sig)**2); A=np.c_[np.ones(k.sum()),Y,Y*Y,1/(1+(Y/7)**2),1/(1+(Y/18)**2),-g(Y)]; W=np.sqrt(n[k]); x,*_=np.linalg.lstsq(A*W[:,None],f[k]*W,rcond=None); de=Bk*2.01e-2; f2=f.copy(); f2[k]=f[k]+x[-1]*g(Y)-x[-1]*(g(Y)+g(Y-de)+g(Y+de))/3
            c,_,_,nn=fit(w,f2,n,sig,VS=np.arange(v-60,v+61,20.)); j=int(np.argmin(c)); o.append((DEL[j]/2.01e-2,(c[0]-c[j])/max(c[j]/(nn-7),1)))
        o=np.array(o); print(f'  B {Bk} kG: median {np.median(o[:,0]):.0f}, dchi2>9: {(o[:,1]>9).mean():.2f}')
