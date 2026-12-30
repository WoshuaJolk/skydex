"""Bounded public MAST retrieval for a targeted pilot of the MINERVA blind track search."""
from plan import *
import hashlib,shutil,json,os,sys,time,io,requests
from astropy.io import fits
from astropy.wcs import WCS
import warnings
warnings.simplefilter('ignore')
tmp=Path('prefixes');tmp.mkdir(exist_ok=True)
def fname(obs):return tmp/(obs+'.fits')
def fetch(r,s,style=0):
    assert r.obs_release_date<'2026-12-27'
    name=r.obs_id+'_cal.fits'
    uri="https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/"+name
    if style:uri=uri.replace("mast:JWST/product/","mast%3AJWST%2Fproduct%2F")
    dest=fname(r.obs_id)
    if dest.exists():return True
    n=17280000
    if shutil.disk_usage(tmp).free<1.55e9:
        print('space',flush=True);return False
    t=time.monotonic()
    with s.get(uri,stream=True,headers={'Range':'bytes=0-17279999'},timeout=100) as a:
        if not a.ok:print(r.obs_id,a.status_code,flush=True);return False
        if a.status_code==206:assert a.headers.get('Content-Range','').startswith('bytes 0-')
        b=bytearray()
        for c in a.iter_content(262144):
            b.extend(c)
            if len(b)>=n:break
        data=bytes(b[:n])
    assert len(data)==n and data[:6]==b'SIMPLE'
    with fits.open(io.BytesIO(data),lazy_load_hdus=True) as h:
        assert h[1].name=='SCI' and h[1].header['BUNIT']=='MJy/sr'
        assert h[1].data.shape==(2048,2048)
        assert abs(h[0].header['EXPMID']-r.mjd)<1.2/86400
        assert h[0].header['PROGRAM']=='07814'
        b1=h[0].header['FILTER'];b2=h[0].header['PUPIL']
    dest.write_bytes(data)
    ll=dict(obs_id=r.obs_id,uri=uri,release=r.obs_release_date,mjd=r.mjd,filt=b1,pupil=b2,start=0,length=n,sha=hashlib.sha256(data).hexdigest(),utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
    with open('data_receipts.jsonl','a') as f:print(json.dumps(ll),file=f)
    print('new',r.obs_id,b1,b2,round(time.monotonic()-t,1),flush=True)
    return True
def request(names,maxtries=12):
    d=meta()
    order={name:i for i,name in enumerate(names)}
    d['tag']=d.v+'-'+d.d
    d=d[d.tag.isin(names)].copy();d['order']=d.tag.map(order)
    d=d.sort_values(['order','mjd'])
    assert len(d)==len(names)*12
    s=requests.Session()
    for i in range(maxtries):
        left=d[~d.obs_id.map(lambda a:fname(a).exists())]
        if not len(left):break
        print(time.strftime('%H:%M:%S',time.gmtime()),'cycle',i,len(left),flush=True)
        err=0
        for r in left.itertuples():
            try:ok=fetch(r,s)
            except Exception as e:print(r.obs_id,str(e)[:115],flush=True);ok=False
            if ok:err=0
            else:err+=1
            if err>=3:break
        if all(fname(obs).exists() for obs in d.obs_id):break
        if i<maxtries-1:time.sleep(min(150,25+13*i))
    return d
if __name__=='__main__':request(sys.argv[1:])
