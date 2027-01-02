"""Parallel range-read of selected columns from a remote uncompressed FITS bintable."""
import sys,io,numpy as np,requests,concurrent.futures as cf,time
from astropy.io import fits
S3="https://desidata.s3.amazonaws.com/"
ses=requests.Session(); ses.mount("https://",requests.adapters.HTTPAdapter(pool_maxsize=64,max_retries=5))
def rng(key,a,b):
    for k in range(6):
        try:
            r=ses.get(S3+key,headers={"Range":f"bytes={a}-{b-1}"},timeout=90)
            if r.status_code==206 and len(r.content)==b-a: return r.content
        except requests.RequestException: pass
        time.sleep(1+k)
    raise IOError((key,a,b))
def hdus(key,size,want=None,maxh=60):
    """walk headers; return list of (name,hdr,dataoffset)"""
    out=[];off=0
    while off<size and len(out)<maxh:
        n=8*2880; buf=rng(key,off,min(size,off+n))
        while True:
            i=next((k for k in range(0,len(buf),2880) if any(buf[k+j:k+j+80]==b'END'.ljust(80) for j in range(0,2880,80))),None)
            if i is not None: break
            buf+=rng(key,off+len(buf),min(size,off+len(buf)+n))
        h=fits.Header.fromstring(buf[:i+2880].decode('ascii'))
        d=off+i+2880
        nb=abs(h['BITPIX'])//8*h.get('GCOUNT',1)*(h.get('PCOUNT',0)+int(np.prod([h[f'NAXIS{k+1}'] for k in range(h['NAXIS'])]))) if h['NAXIS'] else 0
        out.append((h.get('EXTNAME','PRIMARY').strip(),h,d))
        off=d+(nb+2879)//2880*2880
        if want and out[-1][0]==want: break
    return out
def size(key): return int(ses.head(S3+key,timeout=60).headers['Content-Length'])
def table(key,ext,cols,rowf=None,workers=24,chunk=24_000_000):
    h=hdus(key,size(key),ext)[-1]; assert h[0]==ext,(h[0],ext)
    hd,d0=h[1],h[2]; w=hd['NAXIS1'];n=hd['NAXIS2']
    dt=fits.BinTableHDU(header=hd,data=np.zeros(0,dtype=fits.ColDefs(fits.BinTableHDU.from_columns([fits.Column(name=hd[f'TTYPE{i+1}'],format=hd[f'TFORM{i+1}']) for i in range(hd['TFIELDS'])]).columns).dtype)).columns.dtype.newbyteorder('>')
    assert dt.itemsize==w,(dt.itemsize,w)
    cs=[c for c in cols if c in dt.names]
    step=max(1,chunk//w)
    def one(a):
        b=min(n,a+step); r=np.frombuffer(rng(key,d0+a*w,d0+b*w),dtype=dt)
        m=rowf(r) if rowf else slice(None)
        return np.rec.fromarrays([np.ascontiguousarray(r[c][m]).astype(dt[c].newbyteorder('=') if dt[c].subdtype is None else r[c].dtype.newbyteorder('=')) for c in cs],names=cs)
    with cf.ThreadPoolExecutor(workers) as ex: parts=list(ex.map(one,range(0,n,step)))
    return np.concatenate(parts)
