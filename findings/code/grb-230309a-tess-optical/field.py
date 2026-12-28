"""An integer-pixel two-stage test in 12 public TESScut tiles.

The offline path recomputes the reference event from the attached calibrated
frames, then checks the field summaries. The network path regenerates them.
"""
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

def coords(row,width=25):
    n=width//2
    x=row['center_x']-row['x0'];y=row['center_y']-row['y0']
    assert n+3<=x<row['w']-n-3 and n+3<=y<row['w']-n-3,(x,y)
    return (slice(None),slice(y-n,y+n+1),slice(x-n,x+n+1))

def project(f,row,width=25):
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
def evaluate(f,q,t,row,target,verbose=False):
    F,V,good=project(f,row)
    j=epochs(t,q)
    x=row['center_x'];y=row['center_y'];tx,ty=targets[row['g']][-2:]
    dt=j-row['k0'];yy,xx=np.indices((25,25));xx+=x-12;yy+=y-12
    close=(xx-tx)**2+(yy-ty)**2<=64
    threshold=float(target['Q']);selection=min(5.,threshold)
    summaries=[];tails=[];real=[]
    start=time.perf_counter()
    for i in range(0,len(j),192):
        mid=j[i:i+192];k=mid-row['k0']
        ok=good[mid].copy()
        for d in range(-10,5):ok&=good[mid+d]
        guard=close[None,:,:]&(k[:,None,None]>=-15)&(k[:,None,None]<=180)
        allowed=ok&~guard
        h,l,one,two,b,c=qstart(F,V,mid)
        points=np.sum(allowed)
        for sign,test in [(1,h),(-1,l)]:
            kept=allowed&(test>=selection)
            z=test[allowed]
            if not len(z):continue
            counts=dict(tag=row['tag'],sign=sign,n_points=int(points),n_masked=int((ok&guard).sum()),n_seq=len(mid),
                  max_q=float(z.max()),q5=int((z>=5.).sum()),q7=int((z>=7.).sum()),q10=int((z>=10.).sum()),
                  q15=int((z>=15.).sum()),q20=int((z>=20.).sum()),q_target=int((z>=threshold).sum()),
                  q_target_times=int((allowed&(test>=threshold)).any((1,2)).sum()),n_profile=0,n_profile_target=0)
            a0,a1,a2=np.where(kept|(ok&guard&(test>=selection)))
            data=[]
            for v in range(0,len(a0),512):
                ix=(a0[v:v+512],a1[v:v+512],a2[v:v+512]);a,d,e=ix
                stats=pd.DataFrame(dict(tag=row['tag'],sign=sign,index=mid[a],k=k[a],x=xx[d,e],y=yy[d,e],
                    first=sign*one[ix],second=sign*two[ix],post1=sign*b[ix],post2=sign*c[ix],Q=test[ix],guard=guard[ix]))
                stats=inspect(f,stats,row,sign);data.append(stats)
            if data:
                allstats=pd.concat(data,ignore_index=True)
                article=allstats[~allstats.guard]
                fixed=allstats[allstats.guard]
                prof=article[article.profile]
                if len(article):
                    counts.update(n_profile=len(prof),n_profile_target=int((prof.Q>=threshold).sum()),
                       max_profile=float(prof.Q.max()) if len(prof) else 0.,
                       n_profile7=int((prof.Q>=7.).sum()),n_profile10=int((prof.Q>=10.).sum()),
                       n_profile15=int((prof.Q>=15.).sum()),n_profile20=int((prof.Q>=20.).sum()))
                    tails.append(pd.concat([article.nlargest(20,'Q'),prof.nlargest(20,'Q')]).drop_duplicates())
                if len(fixed):real.append(fixed.nlargest(30,'Q'))
            summaries.append(counts)
    stats=pd.DataFrame(summaries)
    top=[]
    if tails:
        allrows=pd.concat(tails,ignore_index=True)
        for sign,k in allrows.groupby('sign'):
            top.extend([k.nlargest(50,'Q'),k[k.profile].nlargest(50,'Q')])
    if real:top.append(pd.concat(real,ignore_index=True))
    details=pd.concat(top,ignore_index=True).drop_duplicates() if top else pd.DataFrame(columns=['tag','sign','index','x','y','k','Q','guard','profile'])
    if row['i']==0 and row['j']==0:
        r=details[(details.k==0)&(details.x==tx)&(details.y==ty)&(details.sign==1)]
        assert len(r)==1 and abs(r.Q.iloc[0]-threshold)<1.e-6,(r,target)
    summary=[]
    for sign,part in stats.groupby('sign'):
        values={k:(part[k].max() if k.startswith('max_') else part[k].sum()) for k in part.columns if k not in ('tag','sign')}
        summary.append(dict(tag=row['tag'],sign=sign,target=threshold,**values))
    nom=pd.DataFrame(summary)
    print(row['tag'],'elapsed',round(time.perf_counter()-start,1),nom[['sign','n_points','q_target','n_profile_target','max_q']].round(3).to_dict('records'),flush=True)
    if verbose:print(details.nlargest(5,'Q').round(2).to_string(index=False))
    return nom,details
def operators(f,row,valid,t):
    g=row['g'];tx,ty=targets[g][-2:]
    n=len(f);w=f.shape[1];f=f.reshape(n,-1)
    center=load('centroids.csv')
    point=center[center.grb==g].iloc[0]
    sx,sy=point.ax-tx,point.ay-ty
    sky=np.nanmedian(f,axis=1)
    stable=valid&(np.abs(t)>3.*3600.)&(sky<np.nanpercentile(sky[valid],65))
    median=np.nanmedian((f-sky[:,None])[stable],axis=0).reshape(w,w).astype(float)
    gy,gx=np.gradient(median)
    master=np.median(sky[stable])
    kernels=['quadratic','registered','aperture']
    cy,cx=np.indices((25,25));wx=cx.ravel()+tx-12;wy=cy.ravel()+ty-12
    allmaps={key:np.zeros((len(wx),w*w)) for key in kernels}
    yy,xx=np.indices((w,w));xx+=row['x0'];yy+=row['y0']
    for j,(u,v) in enumerate(zip(wx,wy)):
        x=xx-u-sx;y=yy-v-sy
        # Use all available pixels inside radius four in detector axes.
        # The extreme edge of the nominal grid has only one 8-pixel side.
        mask=(abs(xx-u)<=4)&(abs(yy-v)<=4)
        assert mask.sum()>=64
        p=PRF(g,u+sx,v+sy)(x,y)
        r=np.hypot(x,y)
        W=1./np.sqrt(np.maximum(median[mask]+master,1.)/158.4+.54)
        cols=[p,np.ones_like(x),x,y,x*x,x*y,y*y]
        for key in kernels:
            if key=='registered':cols=cols+[median-median.mean(),gx,gy]
            if key!='aperture':
                b=np.column_stack([a[mask] for a in cols])
                a=np.linalg.pinv(b*W[:,None],rcond=1.e-9)[0]*W
            else:
                a=(r[mask]<=2.25).astype(float)
                skyarea=(r[mask]>=3.5)&(r[mask]<=5.25)
                a-=skyarea*a.sum()/skyarea.sum()
                a/=a@p[mask]
            allmaps[key][j,mask.ravel()]=a
    return wx,wy,sky,{k:csr_matrix(v) for k,v in allmaps.items()}
def target():
    offset,f=frame_data();m=meta['central'];idx=int(np.flatnonzero(offset==0)[0])
    a,b,ok=project(f,m,1);one=np.array([idx])
    check(ok[idx-10:idx+5].all(),'Expected intact event pixels')
    q,neg,first,second,p1,p2=qstart(a[:,0,0],b[:,0,0],one)
    x=m['center_x']-m['x0'];y=m['center_y']-m['y0']
    shapecheck=shape(f[None,idx-10:idx+5,y-3:y+4,x-3:x+4].astype(float),1)
    check(shapecheck['profile'][0],'Event profile')
    return dict(g=g,Q=float(q[0]),first=first[0],second=second[0],post1=p1[0],post2=p2[0])
def preview():
    obs=target()
    saved=load('controls.csv')
    tiles=load('tiles.csv')
    check(len(tiles)==12 and saved.tag.nunique()==12,'Grid count')
    same(saved.target,obs['Q'],1.e-6,'Two-stage event score')
    for sgn in [1,-1]:
        z=saved[saved.sign==sgn];q=z.max_q.max()
        check(z.q_target.sum()==0 and q<obs['Q'],'Field controls')
        print(f"Q {obs['Q']:.3f} versus {sgn:+d} controls {q:.3f} max in {int(z.n_points.sum()):,} correlated pixel starts")
    return obs
def verify_field(f,q,t,row):
    g=row['g'];center=row['k0'];tx,ty=targets[g]
    valid=(q==0)&np.isfinite(f).all((1,2))&(np.min(f,axis=(1,2))>-500.)
    x,y,sky,matrices=operators(f,row,valid,t)
    far=np.hypot(x-tx,y-ty)>=4.
    j=np.flatnonzero((x==tx)&(y==ty))[0]
    saved=load('field-stacks.csv')
    for method,M in matrices.items():
        values=(M@np.nan_to_num(f.reshape(len(f),-1)).T).astype(float)
        cs=np.concatenate([np.zeros((len(x),1)),np.cumsum(values,axis=1)],axis=1)
        total=lambda a,b:cs[:,b+1]-cs[:,a]
        cover=np.r_[0,np.cumsum(valid)]
        count=lambda a,b:cover[b+1]-cover[a]
        for a,b,c,d in [(-10,-1,0,0),(-20,-11,1,4),(-29,-21,5,9),(-65,-30,10,45),(-200,-66,46,180),(-507,-201,181,487)]:
            idx=np.arange(-a,len(f)-d)
            ok=(count(idx+a,idx+b)==b-a+1)&(count(idx+c,idx+d)==d-c+1)&valid[idx]
            ok&=abs(t[idx+d]-t[idx+a]-200.*(d-a))<=3.
            ok&=abs(idx-center)>max(400,2*max(-a,d))
            idx=idx[ok]
            controls=total(idx+c,idx+d)/(d-c+1)-total(idx+a,idx+b)/(b-a+1)
            k=np.arange(len(t))-center
            pre=valid&(k>=a)&(k<=b)&(abs(t-t[center]-200.*k)<3.)
            post=valid&(k>=c)&(k<=d)&(abs(t-t[center]-200.*k)<3.)
            signal=values[:,post].mean(1)-values[:,pre].mean(1)
            score=(signal-np.median(controls,axis=1))/mad(controls,axis=1)
            reference=saved[(saved.method==method)&(saved.start==c)].iloc[0]
            same(signal[j],reference.signal,.0003,'Neighborhood stack')
            same(score[j],reference.score,.0003,'Neighborhood score')
            same((score[far]>=score[j]).sum(),reference.n_score,0,'Spatial comparison')
    print('Central field stacks reproduced')
def rebuild(single=False):
    import archive
    thresholds=preview()
    saved=load('controls.csv')
    for row in load('tiles.csv').to_dict('records'):
        central=row['i']==0 and row['j']==0
        if single and not central:continue
        flux,flags,phase,meta2=archive.mast(row)
        computed,_=evaluate(flux,flags,phase,row,thresholds)
        for key in ['n_points','n_masked','q_target','max_q','n_profile_target','n_profile','q5']:
            x=computed.sort_values('sign')[key]
            y=saved[saved.tag==row['tag']].sort_values('sign')[key]
            same(x,y,.00001,'Grid statistic '+key)
        if central:verify_field(flux,flags,phase,row)
        del flux,flags,phase
if __name__=='__main__':preview()
