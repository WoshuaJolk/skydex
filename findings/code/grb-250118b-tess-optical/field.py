"""Two-stage comparisons for the 13 by 13 sector-88 tile."""
from photometry import *
from scipy.ndimage import uniform_filter,minimum_filter,convolve1d
from scipy.sparse import csr_matrix
import time,io,zipfile
def kernel():
    x=np.arange(-3,4.)
    def g(s):
        v=ndtr((x+.5)/s)-ndtr((x-.5)/s)
        return v/v.sum()
    a=g(.55);b=g(.53)
    p=b[:,None]*a[None,:]
    v=p-1./49.
    w=v/(v*v).sum()
    return a,b,p,v,w

def coords(row,width=7):
    n=width//2
    x=row['center_x']-row['x0'];y=row['center_y']-row['y0']
    assert n+3<=x<row['w']-n-3 and n+3<=y<row['w']-n-3,(x,y)
    return (slice(None),slice(y-n,y+n+1),slice(x-n,x+n+1))

def project(f,row,width=7):
    # Constant and first spatial gradients are orthogonal to this symmetric
    # kernel after removal of the mean. Propagate local variance with w**2.
    a,b,p,v,w=kernel();s=(v*v).sum()
    sl=coords(row,width)
    def conv(z,alpha,beta):
        x=convolve1d(z,alpha,axis=2)
        return convolve1d(x,beta,axis=1)
    def box(z):return uniform_filter(z,size=(1,7,7))
    raw=np.nan_to_num(f,nan=0.,posinf=0.,neginf=0.)
    valid=np.isfinite(f)&(raw>-500.)
    good=minimum_filter(valid,size=(1,7,7))[sl].copy()
    # 32-bit convolution is much less precise than the fluxes in bright fields.
    # Apply this separable operator to 64-bit chunks, then store in float32.
    sig=np.empty(good.shape,dtype='f4');var=np.empty_like(sig)
    for i in range(0,len(f),256):
        block=slice(i,i+256)
        z=raw[block].astype(float);r=np.maximum(z,0.)/158.4+.54
        sig[block]=((conv(z,a,b)-box(z))/s)[sl]
        var[block]=((conv(r,a*a,b*b)-2./49.*conv(r,a,b)+box(r)/49.)/(s*s))[sl]
    assert np.min(var[good])>.01
    return sig,var,good

def qstart(F,V,center):
    # All inputs may be arrays of shape (time, y, x) or one-dimensional.
    x=F[center];v=V[center]
    def total(a,ks):
        z=a[center+ks[0]].astype(float)
        for k in ks[1:]:z+=a[center+k]
        return z
    odd=np.arange(-1,-11,-2);even=np.arange(-2,-11,-2);post=np.arange(1,5)
    a=total(F,odd)/5.;b=total(F,even)/5.;t=total(F,post)/4.
    e=total(V,odd)/25.;d=total(V,even)/25.;u=total(V,post)/16.
    one=(x-a)/np.sqrt(v+e);two=(x-b)/np.sqrt(v+d)
    l1=(t-b)/np.sqrt(u+d);l2=(t-a)/np.sqrt(u+e)
    high=np.minimum(np.minimum(one,two),2.*np.minimum(l1,l2))
    low=-np.maximum(np.maximum(one,two),2.*np.maximum(l1,l2))
    return high,low,one,two,l1,l2

def epochs(t,q):
    j=np.arange(10,len(t)-4)
    mask=(q[j[:,None]+np.arange(-10,5)]==0).all(1)&(abs(t[j+4]-t[j-10]-2800.)<1.)
    return j[mask]

def shape(z,sign):
    # Input shape (number of candidate trials, 15 cadences, 7 rows, 7 columns).
    _,_,p,v,w=kernel()
    trigger=z[:,10];post=z[:,11:];a=z[:,1:10:2].mean(1);b=z[:,:10:2].mean(1)
    def corr(d):
        f=d.reshape(len(d),49)
        y=f-f.mean(1,keepdims=True)
        return (y@v.ravel())/np.maximum(np.linalg.norm(y,axis=1)*np.linalg.norm(v),1.e-8)
    def fit(d):return (w*d).sum((-2,-1))
    def var(d):return ((w*w)*(np.maximum(d,0.)/158.4+.54)).sum((-2,-1))
    c1=sign*np.stack([corr(trigger-a),corr(trigger-b)])
    c2=sign*np.stack([corr(post.mean(1)-a),corr(post.mean(1)-b)])
    pre1=var(z[:,1:10:2]).sum(1)/25.;pre2=var(z[:,:10:2]).sum(1)/25.
    start=sign*np.stack([fit(trigger-a),fit(trigger-b)])
    late=sign*np.stack([fit(post.mean(1)-b),fit(post.mean(1)-a)])
    counts=[]
    for ref,e in [(a,pre1),(b,pre2)]:
        q=sign*fit(post-ref[:,None])/np.sqrt(var(post)+e[:,None])
        counts.append((q>=1.5).sum(1))
    ok=(c1.min(0)>=.7)&(c2.min(0)>=.4)&(np.min(counts,axis=0)>=2)&(start>late).all(0)
    return dict(corr=c1.min(0),rho=c2.min(0),npost=np.min(counts,axis=0),trigger=start.mean(0),
                post=late.mean(0),pre=fit((a+b)/2.),profile=ok)

def inspect(image,stats,row,sign):
    idx=stats['index'].to_numpy()
    ys=stats['y'].to_numpy()-row['y0'];xs=stats['x'].to_numpy()-row['x0']
    dt,dy,dx=np.mgrid[-10:5,-3:4,-3:4]
    stamps=image[idx[:,None,None,None]+dt,ys[:,None,None,None]+dy,xs[:,None,None,None]+dx].astype(float)
    d=shape(stamps,sign)
    for key,value in d.items():stats[key]=value
    return stats
import field
def local(f,t,q):
    a=meta.copy()
    k=a['k0']
    row=dict(a,center_x=tx,center_y=ty,g=g)
    F,V,good=field.project(f,row,width=7)
    j=field.epochs(t,q)
    ok=good[j].copy()
    for d in range(-10,5):ok&=good[j+d]
    guard=(j>=k-15)&(j<=k+180)
    high,low,first,second,third,fourth=field.qstart(F,V,j)
    target=high[np.where(j==k)[0][0],3,3]
    records=[]
    for sign,data in [(1,high),(-1,low)]:
        check=ok&~guard[:,None,None]
        z=data[check]
        hits=np.where(ok&(data>=5.))
        stats=pd.DataFrame(dict(index=j[hits[0]],x=hits[2]+tx-3,y=hits[1]+ty-3,Q=data[hits],guard=guard[hits[0]],sign=sign))
        stats=field.inspect(f,stats,row,sign)
        ids=stats[~stats.guard]
        print('local',sign,'peak',target,'max',z.max(),'count',len(z),'n5',len(ids),'shape',ids.profile.sum(),'ntarget',(z>=target).sum())
        records.append(dict(sign=sign,n=len(z),qmax=z.max(),n5=len(ids),nshape=ids.profile.sum(),ntarget=(z>=target).sum(),value=target))
    m=pd.DataFrame(records)
    same(m,load('local.csv'),.0001,'Spatial comparison')
def broad():
    tests=pd.read_csv(base/'broad-tests.csv');hits=pd.read_csv(base/'broad-peaks.csv')
    a=hits[hits.robust].copy()
    paired=a.groupby(['k','zone','x','y']).agg(n=('scheme','size'),first=('init','min'),tail=('post','min'),ref=('reference','mean')).reset_index()
    q=paired[paired.n>=2]
    print('Paired robust',len(q),q.head(13).round(2).to_string(index=False))
    s=tests.groupby(['zone','k']).agg(pixels=('npix','min'),both=('scheme','size'),retained=('retained','sum'),robust=('robust','sum')).reset_index()
    print('original approximate trials',s.groupby('zone').pixels.sum().to_dict(),'starts',s.groupby('zone').size().to_dict())
    same(q[['k','x','y']],load('paired.csv')[['k','x','y']],0,'Field comparisons')

def run():
    k,f=frame_data()
    z=f[:,3:10,3:10].astype(float)
    _,_,_,_,w=kernel()
    a=(z*w).sum((1,2))
    v=((np.maximum(z,0.)/158.4+.54)*w**2).sum((1,2))
    c=int(np.flatnonzero(k==0)[0])
    val=qstart(a,v,np.array([c]))[0][0]
    check(shape(z[None,c-10:c+5],1)['profile'][0],'Profile test')
    records=load('local.csv')
    same(records.value,[val,val],.0001,'Q at trigger')
    print(f'Local score {val:.3f} versus {records.qmax.iloc[0]:.3f} in {records.n.iloc[0]:,} saved controls')
    broad()
    other=load('recurrence.csv')
    for cadence,rows in other.groupby('cadence'):
        print(f'Other {cadence} s sectors {len(rows)}, starts {rows.valid.sum()}, max Q {rows.high.max():.3f}')
if __name__=='__main__':run()
