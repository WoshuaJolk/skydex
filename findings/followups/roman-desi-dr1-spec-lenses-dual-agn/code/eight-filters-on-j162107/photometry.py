"""Direct native-pixel photometry without a PSF fit or a Sérsic model."""
from extract import *
from scipy.ndimage import map_coordinates

def measure(job):
    b,v,k,e=job
    z=np.load('strips/'+stem(*job)+'.npz')
    im=z['data'].astype(float)*float(z['scale'])
    dq=z['dq']
    im[(dq&1)!=0]=np.nan
    t,xy,_=catalog(job)
    uv=t[['x_psf','y_psf']].values-[0,int(z['y0'])]
    # Local Jacobian from nearby catalogue objects. Anchor to A and B.
    i=np.argsort(np.linalg.norm(xy,axis=1))[:25]
    mat=np.linalg.lstsq(np.c_[xy[i],np.ones(len(i))],uv[i],rcond=None)[0][:2]
    ids=cKDTree(xy).query(target[:2])[1]
    a,bb=uv[ids]
    g=target[2]
    # Three off-source apertures at equal distance from A, away from B
    theta=np.radians([60,120,180])
    ref=np.outer(np.cos(theta),g)+np.outer(np.sin(theta),[-g[1],g[0]])
    assert np.min(np.linalg.norm(ref-target[1],axis=1))>1.35
    y,x=np.mgrid[-40:41,-40:41]
    x+=round(a[0]); y+=round(a[1])
    vals=im[y,x]; flags=dq[y,x]
    uv_grid=np.stack([x,y],axis=2)
    inv=np.linalg.inv(mat)
    en=(uv_grid-a)@inv
    def r(c):
        return np.linalg.norm(en-c,axis=2)
    sky=(r([.5,.6])<3.65)&(r(target[0])>1.65)&(r(target[1])>1.65)&(r(g)>1.65)
    bg=np.nanmedian(vals[sky])
    row=dict(band=b,visit=v,det=k,exp=e,sky=bg)
    def flux(center,radius):
        delta=uv_grid-center
        mask=np.linalg.norm(delta,axis=2)<6
        offsets=(np.indices((10,10)).reshape(2,-1).T-4.5)/10
        loc=delta[mask,None,:]+offsets
        w=(np.linalg.norm(loc@inv,axis=2)<radius).mean(axis=1)
        ok=np.isfinite(vals[mask])
        if not ok[w>0].all(): return np.nan
        return np.sum(w[ok]*(vals[mask][ok]-bg))
    for n,cen in zip('AB',[a,bb]):
        row[n+'dq']=int(np.bitwise_or.reduce(flags[np.linalg.norm((uv_grid-cen)@inv,axis=2)<.35]))
        for rad in [20,30,40]:
            row[n+str(rad)]=flux(cen,rad/100)
    for n,c in zip('GXYZ',[g,*ref]):
        row[n+'40']=flux(a+c@mat,.4)
    # Common sky grid for display only. No resampling enters the flux ratios.
    d=np.arange(-50,51)*.055
    grid=np.stack(np.meshgrid(d,d),axis=2)@mat+a
    cut=map_coordinates(im-bg,[grid[:,:,1],grid[:,:,0]],order=1,cval=np.nan)/abs(np.linalg.det(inv))
    return row,cut
if __name__=='__main__':
    rows=[]
    for b in ('f106','f158','f184'):
        stamps=[]
        for job in jobs(pair):
            if job[0]!=b: continue
            row,cut=measure(job)
            rows.append(row)
            stamps.append(cut)
        np.savetxt(b+'.csv',np.nanmedian(stamps,axis=0),delimiter=',',fmt='%.1f')
    pd.DataFrame(rows).to_csv('apertures.csv',index=False,float_format='%.4f')
