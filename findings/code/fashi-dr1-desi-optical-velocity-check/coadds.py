"""Read just selected rows of the DESI DR1 iron coadds with HTTP ranges."""
import http.client, time, io, sys
from astropy.io import fits
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pandas as pd

def fetch(x):
    file=Path('spec')/f'{x.targetid}.npz'
    if file.is_file():return
    folder=f'{x.survey}/{x.program}/{x.healpix//100}/{x.healpix}'
    url=f'/public/dr1/spectro/redux/iron/healpix/{folder}/coadd-{x.survey}-{x.program}-{x.healpix}.fits'
    conn=http.client.HTTPSConnection('data.desi.lbl.gov',timeout=35)
    def read(off,size):
        for j in range(3):
            try:
                conn.request('GET',url,headers={'Range':f'bytes={off}-{off+size-1}'})
                r=conn.getresponse()
                if r.status!=206 or not r.getheader('Content-Range','').startswith('bytes '+str(off)+'-'):raise ValueError(r.status)
                return r.read()
            except Exception:
                conn.close()
                if j==2:raise
                time.sleep(2)
    off=0
    out={}
    for _ in range(20):
        b=read(off,2880*8 if off>0 else 2880*4)
        while b'END     '+b' '*72 not in b:
            b+=read(off+len(b),2880*8)
            if len(b)>288000:raise ValueError("invalid header")
        fi=io.BytesIO(b)
        h=fits.Header.fromfile(fi)
        name=h.get('EXTNAME','')
        off+=fi.tell()
        dims=[h[f'NAXIS{i+1}'] for i in range(h['NAXIS'])]
        size=(int(np.prod(dims)) if dims else 0)*abs(h['BITPIX'])//8+h.get('PCOUNT',0)
        if 'probe' in sys.argv:print(name,dims,h['BITPIX'],h.get('TTYPE1'),h.get('TFORM1'),flush=True)
        if name=='FIBERMAP':
            assert h['TTYPE1']=='TARGETID' and h['TFORM1'] in ('K','1K')
            data=read(off,size)
            ids=np.ndarray((dims[1],),dtype='>i8',buffer=data,strides=(dims[0],))
            row,=np.flatnonzero(ids==x.targetid)
        if name in [camera+'_'+col for camera in ['B','R'] for col in ['FLUX','IVAR','MASK','WAVELENGTH']]:
            dt={-64:'>f8',-32:'>f4',32:'>i4',16:'>i2',64:'>i8'}[h['BITPIX']]
            n=dims[0]*np.dtype(dt).itemsize
            data=read(off+(row*n if len(dims)>1 else 0),n)
            out[name]=np.frombuffer(data,dtype=dt).astype(float)
        off+=2880*((size+2879)//2880)
        if len(out)==8:break
    conn.close()
    assert len(out)==8
    np.savez_compressed(file,**out)
    if len(list(Path("spec").glob("*.npz")))%50==0:print("cached",len(list(Path("spec").glob("*.npz"))),flush=True)
def run(x):
    try:fetch(x)
    except Exception as e:raise RuntimeError(f"Could not get {x.targetid}. Re-run to resume.") from e
if __name__=='__main__':
    Path('spec').mkdir(exist_ok=True)
    data=pd.read_csv('targets.csv').query('zwarn==0').sort_values('deltachi2',ascending=False).drop_duplicates('targetid')
    if 'probe' in sys.argv:fetch(next(data.itertuples()))
    else:
        with ThreadPoolExecutor(2) as pool:list(pool.map(run,data.itertuples()))
