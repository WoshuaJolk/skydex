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
def calibration():
    from astropy.io.fits import Header
    src=load('sources.csv')
    for path in sorted(base.glob('prf-*.csv')):
        a,b=path.stem.split('-')[1:]
        name=next(k for k in src.source if k.endswith('row'+a.zfill(4)+'-col'+b.zfill(4)+'.fits'))
        raw=by_name(name)
        image=fits.getdata(io.BytesIO(raw)).astype(float)
        check(image.shape==(117,117),'Mission response dimensions')
        normal=image.reshape(13,9,13,9).sum((0,2))
        image/=np.tile(normal,(13,13))
        same(image,np.loadtxt(path,delimiter=','),2.e-9,'PRF grid')
    payload=get(meta['header_url'],meta['header_size'],(0,meta['header_size']),meta['header_sha'])
    reader=io.BytesIO(payload)
    primary=Header.fromfile(reader);image=Header.fromfile(reader)
    for key,value in meta['header'].items():
        check(primary.get(key,image.get(key))==value,'Header keyword '+key)
    print('Header and four PRF grids verified')

    cells=pd.concat([load(f'map-{j}.csv') for j in range(1,4)],ignore_index=True)
    with fits.open(io.BytesIO(gzip.decompress(by_name('250118B_moc.fits.gz')))) as h:
        same(h[1].data['UNIQ'],cells.uniq,0,'MOC cells')
        check(np.allclose(h[1].data['PROBDENSITY'],cells.density,rtol=1.e-8,atol=0.),'MOC map')
    print('IPN MOC verified')
def sector88():
    d=get(meta['url'],88000000)
    with zipfile.ZipFile(io.BytesIO(d)) as z:
        b=z.read(next(k for k in z.namelist() if k.endswith('.fits')))
    with fits.open(io.BytesIO(b)) as h:
        a=h[1].data
        f=a['FLUX'].astype('<f4');q=a['QUALITY'].astype(int)
        t=a['TIME'].astype(float)-a['TIMECORR'].astype(float)
        t=(t-(Time(trigger,scale='utc').tdb.jd-2457000.))*86400.
    check(hashlib.sha256(f.tobytes()).hexdigest()==meta['flux_sha'],'Sector flux bytes')
    k,crops=frame_data()
    same(f[meta['k0']+k],crops,0.,'TESS pixels')
    return f,q,t
