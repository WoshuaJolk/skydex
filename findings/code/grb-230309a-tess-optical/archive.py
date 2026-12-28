"""Public-data reconstruction. This module makes requests only when called."""
from photometry import *
import io,time,gzip,zipfile
from scipy.ndimage import convolve
def get(url,limit,brange=None,sha=None):
    import requests
    check(url.startswith('https://'),'Public HTTPS input required')
    headers={}
    if brange is not None:headers['Range']=f'bytes={brange[0]}-{brange[1]-1}'
    for attempt in range(4):
        try:
            with requests.get(url,headers=headers,stream=True,timeout=(15.,180.)) as r:
                if r.status_code==429:
                    raise RuntimeError('Archive rate limited. Retry later following Retry-After '+str(r.headers.get('Retry-After','')))
                r.raise_for_status()
                if brange is not None:check(r.status_code==206,'Server did not return the requested byte range')
                check(int(r.headers.get('Content-Length',0))<=limit,'Oversize input')
                data=io.BytesIO()
                for b in r.iter_content(131072):
                    data.write(b)
                    check(data.tell()<=limit,'Oversize input')
                v=data.getvalue()
                if sha is not None:check(hashlib.sha256(v).hexdigest()==sha,'Changed source bytes')
                return v
        except requests.RequestException:
            if attempt==3:raise
            time.sleep(3.*2**attempt)
def by_name(name):
    z=load('sources.csv')
    row=z[z.source==name].iloc[0]
    return get(row.url,int(row.bytes),sha=row.sha256)
def mast(row):
    # Different archive packaging dates may change entire FITS file hashes.
    # Match the scientific FLUX payload as little-endian float32, frame first.
    raw=get(row['url'],270000000)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        member=next(n for n in z.namelist() if n.endswith('.fits'))
        check(z.getinfo(member).file_size<270000000,'Oversize FITS member')
        data=z.read(member)
    del raw
    with fits.open(io.BytesIO(data)) as h:
        d=h[1].data;h1=h[1].header
        check(h[0].header['CAMERA']==4 and h[0].header['CCD']==2,'Instrument')
        check(h[0].header['SECTOR']==row.get('sector',62),'Sector')
        check(row['x0']==h1['1CRV5P']-1 and row['y0']==h1['2CRV5P']-1,'Detector crop')
        clock=d['TIME'].astype(float)-d['TIMECORR'].astype(float)
        t=(clock-(Time(meta['trigger_utc'],scale='utc').tdb.jd-2457000.))*86400.
        q=d['QUALITY'].astype(int)
        f=d['FLUX'].astype('<f4')
        check(hashlib.sha256(f.tobytes()).hexdigest()==row['flux_sha256'],'Changed FLUX array')
    return f,q,t,clock
def calibration():
    from astropy.io.fits import Header
    src=load('sources.csv')
    for path in sorted(base.glob('prf-*.csv')):
        a,b=path.stem.split('-')[1:]
        name=next(k for k in src.source if k.endswith('row'+a+'-col'+b.zfill(4)+'.fits'))
        raw=by_name(name)
        image=fits.getdata(io.BytesIO(raw)).astype(float)
        check(image.shape==(117,117),'Mission response dimensions')
        normal=image.reshape(13,9,13,9).sum((0,2))
        image/=np.tile(normal,(13,13))
        same(image,np.loadtxt(path,delimiter=','),2.e-9,'PRF grid')
    payload=get(meta['header_url'],meta['header_bytes'],(0,meta['header_bytes']),meta['header_sha256'])
    reader=io.BytesIO(payload)
    primary=Header.fromfile(reader);image=Header.fromfile(reader)
    for key,value in meta['header'].items():
        check(primary.get(key,image.get(key))==value,'Header keyword '+key)
    print('Header and four PRF grids verified')
def localization():
    raw=by_name('ipn_hpx.fits.gz')
    sparse=load('ipn.csv')
    with gzip.open(io.BytesIO(raw),'rb') as h:
        fits.Header.fromfile(h)
        header=fits.Header.fromfile(h)
        check(header['NSIDE']==2048 and header['ORDERING']=='RING','HEALPix geometry')
        check(header['TFORM1']=='1024E','HEALPix encoding')
        length=12*2048**2
        ids=[];weights=[]
        for start in range(0,length,2**18):
            b=h.read(4*min(2**18,length-start))
            v=np.frombuffer(b,dtype='>f4').astype(float)
            ok=np.flatnonzero(v>1.e-14)
            ids.extend((ok+start).tolist());weights.extend(v[ok].tolist())
    same(ids,sparse.pixel,0,'Pixel index')
    same(weights,sparse.probability,1.e-10,'Localization probability')
    print('Published IPN localization verified')
def reproject(f,q,t):
    from field import epochs
    raw=f.reshape(len(f),-1).astype(float)
    series=sector()
    k=series.k.to_numpy()
    center=meta['main']['trigger_index']
    same(q,series.quality,0,'Quality')
    same(t[center],series.dt.iloc[center]+.7427739478,.001,'Time at burst')
    good=series.valid.to_numpy()==1
    ops=load('operators.csv')
    x=ops.x.to_numpy();y=ops.y.to_numpy()
    expected=load('centroids.csv').iloc[0]
    p=PRF(g,expected.ax,expected.ay)(x,y)
    same(p,ops.profile,.000001,'Central PRF')
    # Regenerate the registered linear projection including the static field.
    sky=np.nanmedian(raw,axis=1)
    stable=good&(abs(series.dt.to_numpy())>10800.)&(sky<np.nanpercentile(sky[good],65))
    med=np.nanmedian((raw-sky[:,None])[stable],axis=0)
    err=np.sqrt(np.maximum(med+np.median(sky[stable]),1.)/158.4+.54)
    _,registered=fitting_matrix(med,x,y,err,p,'rich')
    same(registered[0],ops.registered,.00001,'Registered projection')
    for key in ['prf','quadratic','registered','aperture','gaussian','circle']:
        vals=raw@ops[key].to_numpy()
        same(vals[good],series[key].to_numpy()[good],.004,'Sector projection '+key)
    series_image=load('stack-pixels.csv')
    for w0,window in series_image.groupby('k0'):
        v=window.iloc[0]
        for a,b,key in [(v.ref0,v.ref1,'pre'),(v.k0,v.k1,'post')]:
            use=good&(k>=a)&(k<=b)
            same(raw[use].mean(0),window[key],.0001,'Stack means')
    print('Sector projections and stack means verified')
def recover(f,q,t):
    from field import epochs
    # Forward inject the PRF into matched-sky, shifted controls and refit.
    # These positions reuse the same line of sight and simulated response.
    expected=load('centroids.csv').iloc[0]
    anchor=calibrate()
    yy,xx=np.indices(f.shape[1:])
    x=xx.ravel()+meta['main']['x0']-800;y=yy.ravel()+meta['main']['y0']-1660
    z=f.reshape(len(f),-1)
    op=Joint(g,x,y,3)
    pos=[expected.ux,expected.uy]
    k0=meta['main']['trigger_index']
    good=(q==0)&np.isfinite(z).all(1)&(np.min(z,axis=1)>-500.)
    grid=epochs(t,(~good).astype(int));grid=grid[abs(grid-k0)>220]
    sky=np.nanmedian(z,axis=1);s0=sky[k0]
    near=grid[(sky[grid]>.7*s0)&(sky[grid]<1.3*s0)]
    if len(near)<1200:near=grid[np.argsort(abs(sky[grid]-s0))[:1200]]
    rng=np.random.default_rng(230309)
    selected=rng.choice(near,min(1200,len(near)),replace=False)
    checktable=load('injections.csv')
    same(selected,checktable['index'],0,'Injection positions')
    field=anchor[['dx','dy']].to_numpy()
    pred=np.maximum(op.profile(pos),0.)[None,:]*np.r_[expected['first'],[expected['tail']]*4][:,None]*158.4
    truth=SkyCoord(expected.ra,expected.dec,unit='deg')
    results=[]
    for j in selected:
        stamp=z[j-10:j+5].astype(float)
        stamp[10:]+=rng.poisson(pred)/158.4
        dd,var=images(stamp)
        a=op.measure(dd,var,near=pos)
        delta=field[rng.choice(len(field),len(field),replace=True)].mean(0)
        point=np.array([800+a['ux'],1660+a['uy']])-delta
        recovered=SkyCoord(*detector.all_pix2world([point],0)[0],unit='deg')
        results.append(truth.separation(recovered).arcsec)
    same(np.percentile(results,95),np.percentile(checktable.r,95),.08,'Reconstructed injection error')
    print('Reconstructed radial 95th percentile',round(float(np.percentile(results,95)),3),'arcsec')
def sector62():
    f,q,t,clock=mast(meta['main'])
    reproject(f,q,t)
    recover(f,q,t)

def fitting_matrix(ref,x,y,sig,psf,order='rich'):
    cols=[np.ones(x.size),x,y]
    v=np.gradient(ref.reshape(int(np.sqrt(ref.size)),-1))
    if order in ('rich','sky'):cols.extend([x*x,x*y,y*y])
    if order=='rich':cols.extend([ref-ref.mean(),v[1].ravel(),v[0].ravel()])
    B=np.column_stack([psf]+cols);W=1./sig
    op=np.linalg.pinv(B*W[:,None],rcond=1.e-10)*W[None,:]
    return B,op
