"""Blind geometric linkage for DECam detections. No known positions in the linker."""
from solar import *
import os
def epochdir(k):
    f=Path(os.environ.get('SOUTH_EPOCHS','epochs'))/k
    if not (f/'raw.parquet').exists():f=Path('epochs')/k
    return f
import sys,itertools,time
from scipy.spatial import cKDTree
from collections import defaultdict
trilib=c.CDLL('./trip.so')
tr=trilib.triples;tr.restype=c.c_int
tr.argtypes=[double,double,c.c_int,double,c.c_int,double,c.c_int,double,c.c_int]+[c.c_double]*4
maxhits=250000
def detections(visits,table='raw',mode='base'):
 rows=[]
 for t,r in enumerate(visits.itertuples()):
    a=pd.read_parquet(epochdir(r.key)/(table+'.parquet'))
    a=a[a.good&(a.fsn>=5.)&(a.fitmag.between(15,24.5))].copy()
    if mode=='base':
        a=a[(a.width>-.136)&(a.width<.195)&(a.rms<.067+.91/a.fsn)&(a.offset<.99)]
    a['ep']=t;a['key']=r.key;a['mjd']=r.mjd
    rows.append(a)
 d=pd.concat(rows,ignore_index=True)
 # Static veto on recurring peaks, allowing for astrometric scatter.
 h,e,n=axes(visits.ra.median(),visits.dec.median())
 vec=axes(d.ra.values,d.dec.values)[0]
 d['u']=(vec@e)/(vec@h);d['v']=(vec@n)/(vec@h)
 matches=cKDTree(d[['u','v']].values).query_pairs(.64/sec,output_type='ndarray')
 ids=d.ep.to_numpy()
 remove=np.unique(matches[ids[matches[:,0]]!=ids[matches[:,1]]].flatten())
 d=d.drop(index=remove).reset_index(drop=True)
 t,ob,_,ok=sky(visits.mjd.to_numpy(),['W84']*len(visits));assert ok.all()
 return d,np.c_[ob@e,ob@n,ob@h,t]
def triplets(d,tobs,sign=1,zmin=22.,zmax=550.,mdiff=1.02,tol=.42):
 t=tobs.copy();t[:,:3]*=sign
 ids={k:z.index.values for k,z in d.groupby('ep')}
 cat={k:np.ascontiguousarray(d[['u','v','fitmag']].values[v],dtype='f8') for k,v in ids.items()}
 output=[]
 buf=np.empty((maxhits,9),'f8')
 for i,j,l in itertools.combinations(sorted(ids.keys()),3):
    if t[l,3]-t[i,3]>90:continue
    A,B,C=cat[i],cat[j],cat[l]
    count=tr(np.ascontiguousarray(t[[i,j,l]]),A,len(A),B,len(B),C,len(C),buf,maxhits,zmin,zmax,mdiff,tol)
    if count<0:raise RuntimeError('excessive seed count')
    if count==0:continue
    a=buf[:count].copy()
    for z,k in enumerate([i,j,l]): a[:,z]=ids[k][a[:,z].astype(int)]
    output.append(a)
 if not output:return pd.DataFrame(columns='i j k z vr err w lo hi'.split())
 q=pd.DataFrame(np.vstack(output),columns='i j k z vr err w lo hi'.split())
 for k in ('i','j','k'):q[k]=q[k].astype(int)
 return q
def collect(q,d):
 seen=defaultdict(list);adj=defaultdict(set)
 ids=q[['i','j','k']].to_numpy()
 for i,abc in enumerate(ids):
    for a,b in itertools.combinations(abc,2):
        for j in seen[(a,b)]:
            if max(q.z.iat[i]/q.z.iat[j],q.z.iat[j]/q.z.iat[i])>1.45:continue
            if len(set(d.ep.values[np.r_[ids[j],abc]]))<4:continue
            adj[i].add(j);adj[j].add(i)
        seen[(a,b)].append(i)
 groups=[];nodes=set(adj)
 while nodes:
    cur=nodes.pop();ix={cur};border=[cur]
    while border:
        k=border.pop()
        v=adj[k]-ix
        ix|=v;nodes-=v;border+=list(v)
    groups.append((sorted(set(ids[list(ix)].flatten())),sorted(ix)))
 return sorted(groups,key=lambda x:-len(x[0]))
def load(visits,table='raw',mode='base',truth=False):
 d,t=detections(visits,table,mode)
 if truth:
    d['fake']=-1
    for key,x in d.groupby('key'):
        v=pd.read_csv('seeds/'+key+'.csv')
        dist,j=cKDTree(axes(v.ra,v.dec)[0]).query(axes(x.ra,x.dec)[0])
        d.loc[x.index,'fake']=np.where(dist*sec<.48,v.id.values[j],-1)
 return d,t
def initial(field,table='plant',mode='base',save=True):
 v=pd.read_csv('choices.csv')
 a=v[(v.name=='DEFSuS_'+field)&(v.seq>0)&v.key.map(lambda k:Path('done',k).exists())].sort_values('mjd').reset_index(drop=True)
 if len(a)<3:print('insufficient visits',len(a));return
 ok=table=='plant'
 d,t=load(a,table,mode,ok)
 print(field,table,mode,'visits',len(a),'usable',len(d),d.groupby('ep').size().to_dict(),flush=True)
 if ok:print(d[d.fake>=0].groupby('fake').ep.nunique().value_counts().sort_index().to_dict())
 if save:
    root=Path('links')/(field+'-'+table+'-'+mode+'-'+str(len(a)));root.mkdir(parents=True,exist_ok=True)
    d.to_parquet(root/'input.parquet',index=False);a.to_csv(root/'visits.csv',index=False)
 for sign in [1,-1]:
    t0=time.monotonic()
    q=triplets(d,t,sign=sign)
    if ok:
        v=d.fake.values[q[['i','j','k']].to_numpy(dtype='i8')]
        q['fake']=np.where((v[:,0]==v[:,1])&(v[:,0]==v[:,2]),v[:,0],-1)
    g=collect(q,d)
    print(sign,'triplets',len(q),'chains',len(g),'time',round(time.monotonic()-t0,2),flush=True)
    if ok: print('planted recovered',q[q.fake>=0].fake.nunique(),'triplets',sum(q.fake>=0),'chains',sum(d.loc[x,'fake'].nunique()==1 and d.fake.iat[x[0]]>=0 for x,y in g))
    if save:
      q.to_csv(root/('trip'+str(sign)+'.csv'),index=False)
      (root/('groups'+str(sign)+'.txt')).write_text(''.join(' '.join(map(str,x))+' | '+' '.join(map(str,y))+'\n' for x,y in g))
if __name__=='__main__':initial(*sys.argv[1:])
