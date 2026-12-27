"""H-alpha core excess of single spectra (TEST.md, amendment 3). The H-alpha profile is predicted from the same star's H-beta, H-gamma, H-delta and Ca K profiles; training on all stars of all groups with outliers clipped.
usage: ha.py <list.parquet> <spectrum dir> <id column in the files: tid|sid> <id column in the list> <velocity column km/s> <out.parquet> [plant]"""
import sys,glob,numpy as np,pandas as pd
LAM=np.arange(3640.,9850.,2.0); C=299792.458
IN=[(4862.7,46,34),(4341.7,40,30),(4102.9,40,30),(3934.8,22,14)]; HA=(6564.6,64,46)   # line, half width, half width free of continuum fit
def cut(f,v,vel,x0,hw,core):
    """rest-frame profile on a 2 A grid (km/s steps fixed to the line), divided by a line through both wings"""
    g=x0+np.arange(-hw,hw+1,2.0); l=LAM/(1+vel/C); a=np.searchsorted(l,g[0])-2; b=np.searchsorted(l,g[-1])+2; k=slice(max(a,0),b); ok=v[k]>0
    if ok.mean()<.8: return g,None,None
    y=np.interp(g,l[k][ok],f[k][ok]); e=np.interp(g,l[k][ok],1/v[k][ok]); w=np.abs(g-x0)>core; q=np.polyfit(g[w]-x0,y[w],1); c=np.polyval(q,g-x0)
    # masked bins inside: mark
    near=np.interp(g,l[k],ok.astype(float))<.6; e=np.where(near,np.inf,e)
    if not np.all(c>0): return g,None,None
    return g,y/c,e/c**2
def build(P,d,kf,kl,vc):
    I={int(t):i for i,t in enumerate(P[kl])}; n=len(P); m=sum(len(np.arange(-h,h+1,2)) for _,h,_ in IN); X=np.full((n,m),np.nan,'f4'); XV=X.copy(); mh=len(np.arange(-HA[1],HA[1]+1,2)); Y=np.full((n,mh),np.nan,'f4'); V=Y.copy(); NB=np.full((n,4),np.nan,'f4'); vel=P[vc].fillna(0).clip(-600,600).values
    for fn in sorted(x for D in d.split(',') for x in glob.glob(D+'/*.npz') if '.t.' not in x):
        z=np.load(fn); F,W=z['f'],z['v']
        for j,t in enumerate(z[kf]):
            i=I.get(int(t))
            if i is None or np.isfinite(Y[i,0]): continue
            f,v=F[j].astype(float),W[j].astype(float); p=[cut(f,v,vel[i],*q) for q in IN]; h=cut(f,v,vel[i],*HA)
            if h[1] is None or any(q[1] is None for q in p): continue
            X[i]=np.concatenate([q[1] for q in p]); XV[i]=np.concatenate([np.where(np.isfinite(q[2]),q[2],1) for q in p]); Y[i]=h[1]; V[i]=np.where(np.isfinite(h[2]),h[2],9)
            for a,x0 in enumerate((6585.3,6718.3,6732.7,5877.2)):   # [N II], [S II], He I: equivalent width / error in +-4 A
                g,y,e=cut(f,v,vel[i],x0,14,5)
                if y is not None: c=np.abs(g-x0)<4.1; NB[i,a]=(y[c]-1).sum()/np.sqrt(np.minimum(e[c],9).sum())
        print(fn[-12:],np.isfinite(Y[:,0]).sum(),flush=True)
    return X,XV,Y,V,NB
g=HA[0]+np.arange(-HA[1],HA[1]+1,2.0); vg=(g/HA[0]-1)*C; CO=np.abs(vg)<520; NA=np.abs(vg)<260
def predict(X,Y,sn,n_it=6,lam=30.,seed=0):
    """cross-validated ridge (5 folds) with clipping of stars whose core departs from the prediction; S/N-weighted"""
    ok=np.isfinite(Y[:,0])&np.isfinite(X).all(1); r=np.random.default_rng(seed); fold=r.integers(0,5,len(X)); A=np.clip(X,-.5,2.5).astype(float); P=np.full(Y.shape,np.nan); use=ok.copy(); w0=np.clip(sn,5,60)**2
    A=np.concatenate([A,A[:,::3]**2],1); mu=np.nanmean(A[ok],0); sd=np.nanstd(A[ok],0)+1e-3; A=np.where(np.isfinite(A),(A-mu)/sd,0); A=np.c_[np.ones(len(A)),A]
    for it in range(n_it):
        for k in range(5):
            t=use&(fold!=k); W=w0[t][:,None]/w0[t].mean(); H=(A[t]*W).T@A[t]+lam*np.diag(np.r_[0,np.ones(A.shape[1]-1)]); B=np.linalg.solve(H,(A[t]*W).T@Y[t].astype(float)); u=ok&(fold==k); P[u]=A[u]@B
        E=np.nansum((Y-P)[:,CO],1)*2; s=1.4826*np.median(np.abs(E[ok]-np.median(E[ok]))); use=ok&(np.abs(E-np.median(E[ok]))<4*s)
    return P,ok
def measure(Y,V,P):
    R=Y-P; Ev=np.where(V<8,V,np.nan); out={}
    for n,m in(('E',CO),('En',NA)): out[n]=np.nansum(np.where(np.isfinite(Ev[:,m]),R[:,m],0),1)*2; out[n+'_s']=np.sqrt(np.nansum(Ev[:,m],1))*2
    q0=1-P; wi=(np.abs(vg)>560)&(np.abs(vg)<2000); iv=np.where((V<8)&wi,1/V,0); dl=(np.nan_to_num(R)*q0*iv).sum(1)/np.maximum((q0**2*iv).sum(1),1e-9); out['dil']=dl; out['dil_s']=1/np.sqrt(np.maximum((q0**2*iv).sum(1),1e-9))   # light of a companion without H-alpha: shallower wings
    out['Ec']=out['E']-np.clip(np.where(dl>2*out['dil_s'],dl,0),0,.6)*np.nansum(q0[:,CO],1)*2   # core excess after taking that dilution away
    out['nmask']=(V[:,CO]>=8).sum(1); q=np.where(CO,R,0); out['pk']=q.max(1); out['vpk']=vg[q.argmax(1)]; rr=np.where(np.isfinite(R),R,0)[:,CO]; pos=np.clip(rr,0,None); out['vc']=(pos*vg[CO]).sum(1)/np.maximum(pos.sum(1),1e-6); out['nbin']=(rr>.03).sum(1); out['wing']=np.nansum(np.where(~CO,R,0),1)*2; return pd.DataFrame(out)
def zs(D,sn,fit=None):
    b=np.digitize(sn,[12,15,20,28,40,60,90]); z=np.full(len(D),np.nan); f=np.ones(len(D),bool) if fit is None else fit
    for k in np.unique(b):
        i=b==k; t=i&f&np.isfinite(D.E.values)
        if t.sum()<20: t=f&np.isfinite(D.E.values)
        m=np.median(D.E.values[t]); s=1.4826*np.median(np.abs(D.E.values[t]-m)); ph=np.median(D.E_s.values[t]); z[i]=(D.E.values[i]-m)/np.sqrt(np.maximum(s**2,D.E_s.values[i]**2+max(s**2-ph**2,0)))
    return z
if __name__=='__main__':
    P=pd.read_parquet(sys.argv[1]).reset_index(drop=True); X,XV,Y,V,NB=build(P,sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5]); sn=P[sys.argv[7] if len(sys.argv)>7 and sys.argv[7]!='plant' else 'SN_R'].values; Q,ok=predict(X,Y,sn); D=measure(Y,V,Q); D.loc[~ok,['E','En']]=np.nan; D['Z']=zs(D,sn); D[['zNII','zSII1','zSII2','zHeI']]=NB
    np.savez(sys.argv[6].replace('.parquet','.npz'),Y=Y,P=Q.astype('f4'),V=V,g=g,vg=vg,X=X); O=pd.concat([P,D],axis=1); O.to_parquet(sys.argv[6]); print('measured',ok.sum(),'of',len(P)); q=O[ok&(O.FEH>-3.5).values&(O.VRAD.abs()<590).values]
    if 'grp' in q:
        print(q.groupby('grp').apply(lambda x: pd.Series(dict(n=len(x),z5=(x.Z>5).sum(),zm5=(x.Z<-5).sum(),z4=(x.Z>4).sum(),zm4=(x.Z<-4).sum(),E_med=x.E.median(),E_mad=1.4826*(x.E-x.E.median()).abs().median()))).round(3).to_string())
