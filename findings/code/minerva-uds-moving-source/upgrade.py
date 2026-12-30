"""Refine a shift-stack detection on 12 native-cadence sky-subtracted maps.
This pass ranks trial paths. It is not a significance or precision estimator.
"""
from digital import *
from itertools import product
def cadence(qa):
    t=qa.mjd.to_numpy()
    dt=np.polyfit(np.arange(4),t[1::3],1)[0]*24
    m=t[4]
    return (t-m)*24/dt,(365.05 if m>61000 else 311.366)/3600./dt,dt
def readings(v,y,qa,raw=None,good=None,npts=7):
    t,dur,dt=cadence(qa)
    X=v[:,:2];V=v[:,2:]
    l=dur*((np.arange(npts)+.5)/npts-.5)
    r=np.empty((len(v),12),'f4')
    b=np.empty_like(r) if raw is not None else None
    a=np.empty_like(r) if good is not None else None
    for j,t0 in enumerate(t):
        q=(X+V*t0)[:,None,:]+V[:,None,:]*l[None,:,None]
        xy=np.ascontiguousarray(q[:,:,::-1].transpose(2,0,1),dtype='f4')
        r[:,j]=map_coordinates(y[j],xy,order=1).mean(1)
        if b is not None:b[:,j]=map_coordinates(raw[j],xy,order=1).mean(1)
        if a is not None:a[:,j]=map_coordinates(good[j],xy,order=0).mean(1)
    return r,b,a
def adjusted(raw,v,qa):
    # Trial ranking only, variance and cross-terms are remeasured using controls.
    t,dur,dt=cadence(qa)
    sp=np.sqrt(np.sum(v[:,2:]**2,axis=1))
    f=np.sqrt(1+(.38*dur*sp[:,None])**1.55)**.5
    return f*raw
def objective(r):
    # Avoid a few strong points dominating the optimization.
    l=np.arcsinh(r/6.)*6.
    m=np.clip(l,-11.,11.).reshape(-1,4,3).sum(2)
    return m.sum(1)+.2*np.min(m,axis=1)-.14*np.max(m,axis=1)
def zoom(v,y,qa,stage=1):
    n=len(v)
    res=v.copy()
    for k in ([1.,.55,.26,.12] if stage==1 else [1.,.5,.25]):
        offsets=np.array(list(product([-k,0,k],repeat=4)))*[1.,1.,.74,.74]
        m=len(offsets)
        # Parent position is at triplet 2. Add differential motion about the full midpoint.
        offsets[:,:2]-=.5*offsets[:,2:]
        block=350
        for j in range(0,n,block):
            X=res[j:j+block,None,:]+offsets
            x=X.reshape(-1,4)
            r=readings(x,y,qa,npts=5)[0]
            s=objective(adjusted(r,x,qa)).reshape(-1,m)
            res[j:j+block]=X[np.arange(len(X)),s.argmax(1)]
    return res
def sample_noise(v,y,qa,rng,n=480,mode='random'):
    n0=y.shape[-1]
    t,f,dt=cadence(qa)
    out=[]
    for k in range(0,len(v),70):
        w=v[k:k+70]
        grid=np.repeat(w[:,None,:],n,axis=1)
        if mode=='random':
            delta=np.maximum(abs(w[:,2:])*2.32+6,16.)[:,None,:]
            grid[:,:,:2]=rng.uniform(delta,n0-delta,size=grid[:,:,:2].shape)
        else:
            th=rng.uniform(0.,np.pi*2,(len(w),n))
            r=np.sqrt(rng.uniform(9.**2,110.**2,(len(w),n)))
            grid[:,:,0]+=r*np.cos(th);grid[:,:,1]+=r*np.sin(th)
        r=readings(grid.reshape(-1,4),y,qa)[0]
        out.append(r.reshape(len(w),n,12))
    return np.concatenate(out,axis=0)
def robust_cols(y,axis=1):
    lo,mu,hi=np.nanpercentile(y,[15.8655,50.,84.1345],axis=axis)
    return mu,np.maximum(.05,(hi-lo)/2)
def fine(z,g,w,qa,y,d,refine=True,nt=520):
    if len(d)==0:return pd.DataFrame()
    rng=np.random.default_rng(196)
    orig=d[['x','y','u','v']].to_numpy().astype(float)
    v=zoom(orig,y,qa) if refine else orig
    tr=d.reset_index(drop=True).copy()
    q,r,good=readings(v,y,qa,z,g)
    nc=sample_noise(v,y,qa,rng,nt)
    t,dur,dt=cadence(qa)
    C=w.pixel_scale_matrix*3600
    x,y0,u,m=v.T
    ra,de=w.all_pix2world(x,y0,0)
    tr['x1']=x;tr['y1']=y0;tr['u1']=u;tr['v1']=m
    tr['dx']=norm((orig[:,:2]-v[:,:2]))
    tr['dv']=norm(orig[:,2:]-v[:,2:])
    tr['ra1']=ra;tr['de1']=de
    tr['ve1'],tr['vn1']=(v[:,2:]@C.T/dt).T
    tr['speed1']=norm(tr[['ve1','vn1']].values)
    # real score units measured independently at random field positions with the same motion.
    valid=np.where(good>=.51,1.,0.)
    mm,s=robust_cols(nc)
    sn=(q-mm)/s
    trial=(nc-mm[:,None,:])/s[:,None,:]
    agg=np.sum(np.clip(sn,-7,7)*valid,axis=1)
    back=np.sum(np.clip(trial,-7,7)*valid[:,None,:],axis=2)
    off,dev=robust_cols(back)
    tr['combined']=(agg-off)/dev
    tr['controlsd']=dev
    tr['ntried']=np.count_nonzero(valid,axis=1)
    tr['hits']=np.sum((sn>1.)*(valid>0),axis=1)
    tr['negative']=np.sum((sn<-.6)*(valid>0),axis=1)
    tr['mad']=np.median(abs(sn-np.median(sn,1)[:,None]),axis=1)
    tr['raw_positive']=(r>0).sum(1)
    tr['raw_sat']=(abs(r/qa.noise.to_numpy()[None,:])>18).sum(1)
    bt=np.sum(np.clip(trial,-7,7).reshape(len(tr),nt,4,3),axis=3)
    mu,scale=robust_cols(bt)
    per=(np.sum(np.clip(sn,-7,7).reshape(len(tr),4,3),axis=2)-mu)/scale
    for i in range(4):tr['b'+str(i)]=per[:,i]
    tr['f3']=np.sort(per,axis=1)[:,1]
    tr['fmin']=per.min(1)
    for i in range(12):tr['ts'+str(i)]=sn[:,i]
    # A second hit with parameters moving together is not a new object.
    tr=tr.sort_values('combined',ascending=False).reset_index(drop=True)
    keep=np.ones(len(tr),bool)
    x=tr[['x1','y1','u1','v1']].to_numpy()*[1.,1.,1.5,1.5]
    tree=cKDTree(x)
    for i,p in enumerate(x):
        if keep[i]:
            keep[tree.query_ball_point(p,r=4.75)]=False
            keep[i]=True
    tr['distinct']=keep
    return tr
def compact(q):
    if not len(q):print('no return');return
    k=['ra1','de1','ve1','vn1','combined','hits','raw_positive','b0','b1','b2','b3','negative','ntried']
    print(q.loc[q.distinct,k].head(4).round(dict(ra1=6,de1=6,ve1=4,vn1=4,combined=2,b0=1,b1=1,b2=1,b3=1)).to_string(index=False))
def test():
    from control import stamps
    for tag in ['jw07814001002-a3','jw07814001001-a1','jw07814001012-b4']:
        z,g,w,qa,y=stamps(tag)
        for rev in [False,True]:
            c,h=coarse(y,w,qa,rev=rev)
            q=fine(z,g,w,qa,y,prune(c))
            q.to_csv('ctrl-'+tag+'-'+str(int(rev))+'.csv',index=False)
            print(tag,rev);compact(q)
if __name__=='__main__':test()
