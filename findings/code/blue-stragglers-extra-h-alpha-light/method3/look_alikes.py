"""Third, own measurement of the extra H-alpha light: the expected H-alpha of a star = median of the 80 stars whose other Balmer lines and Ca K look most alike (no regression). Input: the list of stars and their DESI spectra in 2 angstrom steps (flux f, inverse variance v, number tid); documents the method, does not run from here."""
import numpy as np,pandas as pd,glob
C=299792.458;LAM=np.arange(3640.,9850.,2.)
L=pd.read_parquet('list.parquet',columns=['TARGETID','VRAD','TEFF','LOGG','FEH','SN_R','grp','g_PHOT_VARIABLE_FLAG','RR_SPECTYPE']);L=L[L.grp.isin(['BS','BHB'])&(L.FEH>-3.5)&(L.VRAD.abs()<590)].drop_duplicates('TARGETID').reset_index(drop=True);print(L.grp.value_counts().to_dict())
ix={t:i for i,t in enumerate(L.TARGETID)}
lines=[(4862.68,40,26),(4341.68,34,24),(4102.89,34,24),(3934.77,18,10)];ha=(6564.61,60,42)
def cut(f,iv,v,x0,h,c):
    g=np.arange(-h,h+.1,2.)*1.;l=(x0+g)*(1+v/C);y=np.interp(l,LAM,f);s=np.interp(l,LAM,iv);w=(abs(g)>c)&(s>0)
    if w.sum()<6 or (s<=0).mean()>.15: return None
    p=np.polyfit(g[w],y[w],1);k=np.polyval(p,g)
    return None if (k<=0).any() else (y/k,1/np.maximum(s,1e-9)/k**2)
n=len(L);mx=sum(len(np.arange(-h,h+.1,2.)) for _,h,_ in lines);X=np.full((n,mx),np.nan,'f4');Y=np.full((n,61),np.nan,'f4');E=Y.copy()
for fn in sorted(glob.glob('spectra/*.npz')):
    z=np.load(fn)
    F,V=z['f'],z['v']
    for j,t in enumerate(z['tid']):
        i=ix.get(int(t))
        if i is None: continue
        f=F[j].astype(float);iv=V[j].astype(float);v=L.VRAD[i];p=[cut(f,iv,v,*q) for q in lines];h=cut(f,iv,v,*ha)
        if h is None or any(q is None for q in p): continue
        X[i]=np.concatenate([q[0] for q in p]);Y[i],E[i]=h[0],np.minimum(h[1],1e3)
ok=np.isfinite(X).all(1)&np.isfinite(Y).all(1);print('measured',ok.sum());I=np.flatnonzero(ok);X=np.clip(X[I],-.2,1.6);Y=Y[I];E=E[I];g=np.arange(-60,60.1,2.)/6564.61*C;co=abs(g)<520
# compress lines to 12 components so that noise does not decide who is alike
m=X.mean(0);U,S,Vt=np.linalg.svd((X-m)[::3],full_matrices=False);Z=(X-m)@Vt[:12].T
good=(L.SN_R.values[I]>25);R=np.flatnonzero(good);e=np.zeros(len(I))
ex=np.full(len(I),np.nan);P=np.zeros_like(Y)
bad=np.zeros(len(I),bool)
for rnd in range(3):
    for a in range(0,len(I),1000):
        q=Z[a:a+1000];r=R[~bad[R]];d=(q**2).sum(1)[:,None]+(Z[r]**2).sum(1)[None]-2*q@Z[r].T;d[r[None]==np.arange(a,min(a+1000,len(I)))[:,None]]=1e9;k=r[np.argpartition(d,80,axis=1)[:,:80]];P[a:a+1000]=np.median(Y[k],1)
    use=np.where(E<9,1.,0.);ex=((Y-P)*use)[:,co].sum(1)*2;s=1.4826*np.median(abs(ex-np.median(ex)));bad=abs(ex-np.median(ex))>4*s
sn=L.SN_R.values[I];b=np.digitize(sn,[12,15,20,28,40,60,90]);sc=np.zeros(len(I));pe=np.sqrt(np.where(E<9,E,0)[:,co].sum(1))*2
for k in np.unique(b): u=b==k;md=np.median(ex[u]);sd=1.4826*np.median(abs(ex[u]-md));sc[u]=(ex[u]-md)/np.maximum(sd,pe[u])
D=L.iloc[I].copy();D['ex3']=ex;D['s3']=sc;D['var']=D.g_PHOT_VARIABLE_FLAG.astype(str)=='VARIABLE';D.to_parquet('third.parquet')
for w,l in ((~D['var'],'no Gaia variables'),(D['var']|True,'all')):
    for g_ in ('BS','BHB'): u=D[w&(D.grp==g_)];print(l,g_,len(u),'>5 and >.5A',((u.s3>5)&(u.ex3>.5)).sum(),'%.2f%%'%(100*((u.s3>5)&(u.ex3>.5)).mean()),'<-5',((u.s3<-5)&(u.ex3<-.5)).sum())
