from images14 import *
import ctypes as c
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
base=Path(__file__).resolve().parent
pursue=c.CDLL(str(base/'pursue.so'))
f32=np.ctypeslib.ndpointer(dtype=np.float32,flags='C_CONTIGUOUS')
i32=np.ctypeslib.ndpointer(dtype=np.int32,flags='C_CONTIGUOUS')
cpp=pursue.search14;cpp.argtypes=[f32,c.c_int,i32,c.c_int,c.c_float,c.c_int,c.c_int,c.c_int,i32,c.c_int,f32,i32];cpp.restype=c.c_int
def grid(w,qa,near=29,far=350,lo=.17,hi=3.3,rev=False):
    m=qa.mjd.to_numpy()
    t=(m-m.mean())*24
    rate=np.polyfit(np.repeat(np.arange(4),3),t,1)[0]
    dt=np.median(np.diff(t.reshape(4,3),axis=1))
    C=w.pixel_scale_matrix*3600
    peak=int(hi*rate/np.linalg.norm(C[:,0]))+2
    X=np.mgrid[-peak:peak+1,-peak:peak+1].reshape(2,-1).T
    v=X@C.T/rate
    z,cen,esc=cone(*w.wcs.crval,m.mean(),near,far)
    a=np.linalg.norm(v[:,None,:]-cen[None,:,:],axis=2)-esc
    sel=(norm(v)>=lo)&(norm(v)<hi)&(np.min(a,axis=1)<.04)
    X=X[sel];v=v[sel];a=a[sel]
    if rev:v=-v;X=-X
    inner=np.round(X*dt/rate).astype(int)
    use=norm(inner)>0
    # Reference point at the center of the second triplet
    dither=(t[1::3]-t[4])/rate
    swaps=np.rint(X[:,None,:]*dither[None,:,None]).astype(int)
    orders=np.column_stack([inner,swaps.reshape(-1,8)])
    info=pd.DataFrame(dict(ve=v[:,0],vn=v[:,1],speed=norm(v),u=X[:,0],v=X[:,1],qx=inner[:,0],qy=inner[:,1],low=z[(a<.04).argmax(1)],high=z[len(z)-1-(a<.04)[:,::-1].argmax(1)]))
    sorte=np.lexsort((inner[:,1],inner[:,0]))
    idx=sorte[use[sorte]]
    return np.ascontiguousarray(orders[idx],dtype='i4'),info.iloc[idx].reset_index(drop=True)
def coarse(y,w,qa,rev=False,near=29,threshold=6.15,cap=4.85,min3=1.6,far=350,lo=.17,hi=3.3):
    orders,info=grid(w,qa,near,far,lo,hi,rev)
    size=len(orders);tt=time.monotonic()
    print('search',size,'trajectories',len(np.unique(orders[:,:2],axis=0)),'kernels',near,rev,threshold,flush=True)
    n=y.shape[1];assert y.shape==(12,n,n)
    res=np.empty((900000,8),dtype='i4');diag=np.zeros((size,8),'f4');stats=np.zeros((size,2),'i4')
    dt=np.median(np.diff(qa.mjd.to_numpy().reshape(4,3),axis=1))*86400
    duration=365.05 if qa.mjd.mean()>61000 else 311.366
    ret=cpp(y,n,orders,size,duration/dt,round(20*threshold),round(10*min3),round(10*cap),res,len(res),diag,stats)
    print('returned',ret,'max velocity count',stats[:,1].max(),'ops (billion)',stats[:,0].sum()/1.e9,'elapsed',round(time.monotonic()-tt,2),flush=True)
    if ret<0:raise ValueError('range exceeded: '+str(ret))
    q=pd.DataFrame(res[:ret],columns=['velid','x','y','cs','a','b','c','d'])
    q['coarse']=q.cs/20.
    q=pd.concat((q,info.iloc[q.velid].reset_index(drop=True)),axis=1)
    ra,de=w.all_pix2world(q.x.values,q.y.values,0)
    q['ra']=ra;q['de']=de;q['mjd']=qa.mjd.iloc[4];q['rev']=bool(rev)
    summary=pd.concat((info,pd.DataFrame(diag,columns=['mu1','s1','mu2','s2','mu3','s3','mu4','s4']),pd.DataFrame(stats,columns=['npix','nhits'])),axis=1)
    summary['rev']=bool(rev)
    return q,summary
def prune(q):
    if not len(q):return q.assign(count=np.array([],dtype=int))
    d=q.sort_values('coarse',ascending=False,kind='stable').reset_index(drop=True)
    # Use a joint position + velocity metric. Keep separate angular rates if in doubt.
    xy=d[['x','y','u','v']].to_numpy()*[1.,1.,1.5,1.5]
    tree=cKDTree(xy)
    live=np.ones(len(d),bool);members=np.zeros(len(d),int)
    for i,v in enumerate(xy):
        if not live[i]:continue
        near=tree.query_ball_point(v,r=3.6)
        live[near]=False;live[i]=True;members[i]=len(near)
    d['count']=members
    return d[live].reset_index(drop=True)
def run(tag,start=29,rev=True):
    z,g,w,qa,y=save(tag)
    root=Path('runs')/tag
    tables=[];diag=[]
    for sign in ([False,True] if rev else [False]):
        q,s=coarse(y,w,qa,rev=sign,near=start)
        d=prune(q)
        print('pruned',len(d),'best',d[['ve','vn','ra','de','coarse','count']].head(6).round(5).to_string(index=False),flush=True)
        tables.append(d);diag.append(s)
    u=pd.concat(tables,ignore_index=True);u.to_csv(root/'raw.csv',index=False)
    pd.concat(diag,ignore_index=True).to_parquet(root/'coverage.parquet',index=False,compression='zstd')
    return z,g,w,qa,y,u
if __name__=='__main__':run(sys.argv[1],*map(int,sys.argv[2:]))
