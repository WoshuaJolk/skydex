"""Search all signed residuals for template detections and missed predictions."""
from solar import *
import os
def epochdir(k):
    f=Path(os.environ.get('SOUTH_EPOCHS','epochs'))/k
    if not (f/'raw.parquet').exists():f=Path('epochs')/k
    return f
from scipy.spatial import cKDTree
import sys,time
def projections(root,s=1,save=True):
    v=pd.read_csv(root/'visits.csv')
    d=pd.read_parquet(root/'input.parquet')
    a=pd.read_csv(root/('accepted%d.csv'%s))
    if len(a)==0:return
    f=pd.read_csv('defsus.csv')
    visits=f[f.name==v.name.iloc[0]].sort_values('mjd').reset_index(drop=True)
    ts,ob,_,_=sky(visits.mjd.values,['W84']*len(visits))
    states=a[['x','y','z','vx','vy','vz']].values
    traj=Motion(a['T'].iloc[0],ts,ob*s,step=5.)
    paths=np.stack([traj.path(z) for z in states])
    ra,dec=ang(paths)
    dist=norm(paths-axes(visits.ra.values,visits.dec.values)[0])*180/np.pi
    pred=pd.DataFrame({'idx':np.repeat(np.arange(len(a)),len(visits)),'key':np.tile(visits.key.values,len(a)),'ra':ra.ravel(),'dec':dec.ravel(),'sep':dist.ravel()})
    pred=pred[pred.sep<1.18].merge(visits[['key','mjd','date','band','depth','md5sum','exposure']],on='key')
    if save:pred.to_csv(root/('pred%d.csv'%s),index=False)
    idx={k:i for i,k in enumerate(visits.key)}
    tags=[set(d.key.values[list(map(int,row.ids.split()))]) for row in a.itertuples()]
    out=[]
    for row in v.itertuples():
        b=pd.read_parquet(epochdir(row.key)/'raw.parquet')
        b=b[np.isfinite(b.ra)&np.isfinite(b.dec)&(abs(b.fsn)>3.7)].copy()
        p=axes(b.ra.values,b.dec.values)[0];t=cKDTree(p)
        for which,sign in [(row.key,1),(row.ref,-1)]:
            j=idx[which]
            sep,ids=t.query(paths[:,j])
            for i,z in enumerate(ids):
                u=b.iloc[z]
                out.append([i,row.key,which,which in tags[i],ra[i,j],dec[i,j],sep[i]*sec,u.fsn*sign,u.fitmag,u.good,u.width,u.hdu,u.sharper])
    hits=pd.DataFrame(out,columns='idx key epoch fitted pra pde sep snr mag good width hdu sharp'.split())
    if save:hits.to_csv(root/('additional%d.csv'%s),index=False)
    hits['found']=(hits.sep<1.)&(hits.snr>4)&(abs(hits.mag-a.mag.to_numpy()[hits.idx])<1.35)
    b=hits[~hits.fitted]
    z=b[b.found].groupby('idx').epoch.nunique().reindex(a.index).fillna(0)
    print(root,s,len(a),'extra',z.value_counts().to_dict(),flush=True)
    if len(a)<5:print(b['idx key epoch pra pde sep snr mag good'.split()].round(4).to_string(index=False))
    return hits,pred
if __name__=='__main__':
    for r in sys.argv[1:]:
        for s in (1,-1):projections(Path(r),s)
