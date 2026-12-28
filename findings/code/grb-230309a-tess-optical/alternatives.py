"""Tests of localization, field-star alternatives and measured apparent motion."""
from photometry import *

def leave_out(anchors):
    star=anchors[['dx','dy','zp']].to_numpy()
    c=star.mean(0)
    alt=np.array([np.delete(star,i,0).mean(0) for i in range(len(star))])-c
    xp=detector.all_pix2world(np.array(targets[g])-(c[:2]+alt[:,:2]),0)
    center=detector.all_pix2world([np.array(targets[g])-c[:2]],0)[0]
    d=SkyCoord(*center,unit='deg').separation(SkyCoord(xp[:,0],xp[:,1],unit='deg')).arcsec
    z=anchors.zp.to_numpy()
    print(f'Calibration leave-one-out centroid shift <= {d.max():.3f} arcsec. Stellar zeropoint MAD scale {mad(z):.3f} mag')
    rates=load('rates.csv')
    r=rates[(rates.kstart==0)&(rates.calibration=='all')].iloc[0]
    statistical=(2.5/np.log(10.))*r.scatter/r.rate
    same(np.median(z)-2.5*np.log10(r.rate),r.mag,1.e-5,'Initial magnitude')
    print(f'Initial T = {r.mag:.3f} +/- {statistical:.3f} statistical mag, no extinction or early-time losses correction')
    return d

def hypotheses(shift,sky):
    k,cube=frame_data()
    tx,ty=targets[g]
    yy,xx=np.indices(cube.shape[1:])
    x=xx.ravel()+meta['x0']-tx
    y=yy.ravel()+meta['y0']-ty
    data=cube[(k>=-10)&(k<=4)].reshape(15,-1).astype(float)
    model=load('centroids.csv')
    operation=Joint(g,x,y)
    diff,v=images(data)
    best=operation.measure(diff,v)
    frozen=load('fixed-positions.csv',dtype={'label':str})
    chi=[]
    for r in frozen.itertuples(index=False):
        a=detector.all_world2pix([[r.ra,r.dec]],0)[0]+shift-[tx,ty]
        _,c,amp,_=operation.measure(diff,v,near=a,mode='fixed')
        chi.append(c-best['chi'])
        same(amp,[r.first,r.tail],.002,'Forced response rates')
    same(chi,frozen.dchi,.02,'Candidate locations')
    print('Fixed-position increases in weighted residual sum')
    for r,d in zip(frozen.itertuples(index=False),chi):
        if r.label!='free':print(f'  {r.label} at {r.separation:.2f} arcsec  {d:.2f}')
    dist=[]
    gauss_ref=load('gaussian-tie.csv').iloc[0]
    for r in model.itertuples(index=False):
        kinds={'joint':(0,1),'trigger':(0,),'tail':(1,)}
        mode=Joint(g,x,y,r=r.radius,quadratic=r.quadratic)
        origin=shift
        if r.mode=='gauss':
            mode.response=lambda u,v: gaussian(u,v,gauss_ref.field_sx,gauss_ref.field_sy)
            origin=[gauss_ref.dx,gauss_ref.dy]
        z=mode.measure(*images(data,r.scheme),channels=kinds[r.channels])
        cur=detector.all_pix2world([np.array(targets[g])+[z['ux'],z['uy']]-origin],0)[0]
        same(cur,[r.ra,r.dec],1.e-5,'Alternate centroid')
        if r.channels=='joint':dist.append(SkyCoord(*sky,unit='deg').separation(SkyCoord(*cur,unit='deg')).arcsec)
    print(f'Maximum joint estimator spread from nominal {max(dist):.3f} arcsec in {len(dist)} fits')
    return chi

def motion():
    # These stacks each have a distinct reference, unlike the light-curve fits.
    p=load('motion-pixels.csv')
    w=load('time-positions.csv')
    q=load('motion.csv')
    estimates=[]
    for row in w.itertuples(index=False):
        r=p[p.k==row.start]
        op=Joint(g,r.x.to_numpy(),r.y.to_numpy(),r=3)
        z=op.measure((r.after-r.before).to_numpy()[None,:],r.variance.to_numpy()[None,:],channels=(0,))
        if row.end<=180:
            same([z['ux'],z['uy'],z['first']],[row.ux,row.uy,row.first],.0007,'Position fit')
        if row.end<=180 and z['first']>3.*z['se0']:estimates.append(dict(t=row.mean_t,**z))
    d=pd.DataFrame(estimates)
    out=[]
    for axis in ['x','y']:
        b=d['u'+axis].to_numpy()
        e=d['e'+axis].to_numpy()
        A=np.column_stack([np.ones_like(b),(d.t-d.t.iloc[0]).to_numpy()/3600.])
        C=np.linalg.pinv((A/e[:,None]).T@(A/e[:,None]))
        z=C@A.T@(b/e**2)
        c=q[q.axis==axis].iloc[0]
        factor=np.linalg.norm(detector.pixel_scale_matrix[:,0 if axis=='x' else 1])*3600.
        same([z[1],np.sqrt(C[1,1])],[c.slope,c.sigma],.00004,'Apparent motion')
        print(f'{axis} {len(b)}-stack slope {z[1]:.5f} +/- {np.sqrt(C[1,1]):.5f} pixel/h, approximate {factor*z[1]:.2f} +/- {factor*np.sqrt(C[1,1]):.2f} arcsec/h')
        out.append(z)
    return out

def neighbors(sky):
    target=SkyCoord(*sky,unit='deg')
    for name in ['legacy','delve']:
        z=load(name+'.csv')
        d=target.separation(SkyCoord(z.ra,z.dec,unit='deg')).arcsec
        same(d,z.arcsec,.0001,'Field-source separation')
        count=int((d<=4.).sum())
        if name=='delve':count=count,int(((d<=4.)&(z.ndet>=10)).sum())
        print(f'{name}: closest {d.min():.2f} arcsec, counts within four arcsec {count}')
    z=load('other-catalogs.csv')
    for key,sub in z.groupby('survey'):
        print(f'{key}: nearest listed {sub.arcsec.min():.2f} arcsec')

def projection_check():
    rows=load('operators.csv')
    p=meta['main']
    y,x=np.indices((17,17))
    x=x.ravel()+p['x0'];y=y.ravel()+p['y0']
    fitted=load('centroids.csv').iloc[0]
    for method,xc,yc in [('prf',fitted.ax,fitted.ay),('gaussian',800.10718753,1660.00109531)]:
        a=x-xc;b=y-yc
        if method=='prf':
            profile=PRF(g,xc,yc)(a,b)
            same(profile,rows.profile,2.e-6,'Mission response template')
        else:profile=gaussian(a,b,.53173364,.50489360)
        for n in ([3,4] if method=='prf' else [4]):
            mask=(abs(x-800)<=n)&(abs(y-1660)<=n)
            columns=[profile,np.ones_like(a),a,b]
            if n==4:columns.extend([a*a,a*b,b*b])
            proj=np.zeros_like(a)
            proj[mask]=np.linalg.pinv(np.column_stack(columns)[mask])[0]
            key='quadratic' if method=='prf' and n==4 else method
            same(proj,rows[key],1.e-5,key+' projection')
        rad=np.hypot(a,b)
        area=(rad<=2.25).astype(float)
        sky=(rad>=3.5)&(rad<=5.25)
        area-=sky*area.sum()/sky.sum()
        key='aperture' if method=='prf' else 'circle'
        same(area/(area@profile),rows[key],1.e-5,key+' projection')
    for key in ('prf','quadratic','registered','aperture'):
        same([rows[key].sum(),rows[key]@rows.profile],[0.,1.],.00001,'Projection normalization')
    print('Response and aperture projections checked')

def crowding(sky):
    from scipy.spatial import cKDTree
    p=load('legacy.csv')
    target=SkyCoord(*sky,unit='deg')
    dx,dy=target.spherical_offsets_to(SkyCoord(p.ra,p.dec,unit='deg'))
    tree=cKDTree(np.column_stack([dx.arcsec,dy.arcsec]))
    y,x=np.mgrid[-60:61,-60:61]
    r=np.hypot(x,y)
    keep=(r>=12)&(r<=60)
    count=tree.query_ball_point(np.column_stack([x[keep],y[keep]]),4.,return_length=True)
    print(f'In {len(count):,} shifted 4-arcsec apertures: {(count>=1).mean():.2%} contain one or more Legacy entries and {(count>=2).mean():.2%} at least two')

def run(solution):
    result,sky,shift,lag,anchors=solution
    projection_check()
    crowding(sky)
    leave_out(anchors)
    hypotheses(shift,sky)
    motion()
    neighbors(sky)
if __name__=='__main__':run(astrometry())
