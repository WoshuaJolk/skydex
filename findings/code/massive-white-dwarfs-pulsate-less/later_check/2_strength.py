"""Step 2: maximum-likelihood extra scatter per star. In: tmp/raw.parquet, GF21. Out: tmp/mine.parquet"""
import numpy as np,pandas as pd,polars as pl
R='DATA/'; H=R
x=pd.read_parquet(H+'tmp/raw.parquet'); s=x.source_id.values; t=x.g_obs_time.values; m=x.g_mag.values.astype('f8')*1000; e=1085.7/x.g_flux_over_error.values.astype('f8')
new=np.r_[True,(np.diff(s)!=0)|(np.diff(t)>.35)]; v=np.cumsum(new)-1; nv=np.bincount(v)
# independent differences inside a visit: consecutive non-overlapping pairs (1-2, 3-4, ...), so every transit is used once
pos=np.arange(len(s))-np.flatnonzero(new)[v]; a=np.flatnonzero((pos%2==0)[:-1]&(v[1:]==v[:-1])); d=m[a+1]-m[a]; e2=e[a]**2+e[a+1]**2
P=pd.DataFrame(dict(source_id=s[a],d=d,e2=e2)); n=P.groupby('source_id').size(); g=pl.read_parquet(R+'data/catalogs/gf21/gf21_targets.parquet').filter(pl.col('source_id').is_in(n.index.to_list())).to_pandas().set_index('source_id')
P['G']=g.phot_g_mean_mag.reindex(P.source_id).values; P['T']=g.teff_H.reindex(P.source_id).values
# noise factor k(G): per star median(d^2/e2)/0.4549 of stars at 14,500-24,000 K, smoothed in G
q=P[P['T'].between(14500,24000)]; r=(q.d**2/q.e2).groupby(q.source_id).median()/.4549; Gq=g.phot_g_mean_mag.reindex(r.index).values; o=np.argsort(Gq); Gs=Gq[o]; rs=r.values[o]
cen=np.r_[13,14,15,15.5,16,16.5,17,17.25,17.5,17.75,18,18.25,18.5]; w=.25; k=np.array([np.median(rs[np.argsort(abs(Gs-c))[:300]]) for c in cen]); print('noise variance factor by G',dict(zip(cen.round(2),k.round(2))))
P['var0']=P.e2*np.interp(P.G,cen,k); P=P.sort_values('source_id',kind='stable')
S=np.r_[0,np.arange(1,61,1.),np.arange(65,201,5.)]   # mmag
eps=.03; ids,st=np.unique(P.source_id.values,return_index=True); en=np.r_[st[1:],len(P)]; L=np.zeros((len(ids),len(S)))
D=P.d.values; V=P.var0.values
def N(d,v): return np.exp(-d*d/2/v)/np.sqrt(2*np.pi*v)
for j,sg in enumerate(S):
    vv=V+2*sg*sg; l=np.log((1-eps)*N(D,vv)+eps*N(D,vv+2*100.**2)); L[:,j]=np.add.reduceat(l,st)
b=L.argmax(1); out=pd.DataFrame(dict(source_id=ids,npair=en-st,sig=S[b],dl=L[np.arange(len(ids)),b]-L[:,0]))
# finer: expected value under flat prior on sigma < 60 (used for the mean strength test)
p=np.exp(L[:,:61]-L[:,:61].max(1)[:,None]); out['mean_sig']=(p*S[:61]).sum(1)/p.sum(1)
out['p12']=(p*(S[:61]>=12)).sum(1)/p.sum(1)
np.save(H+'tmp/L.npy',L[:,:61].astype('f4')); out.to_parquet(H+'tmp/mine.parquet'); print(out.describe().to_string())
