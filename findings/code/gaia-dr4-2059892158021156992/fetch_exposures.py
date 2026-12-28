"""Fetches the part of each WISE exposure around the star from the public Amazon copy of IRSA's archive (3 connections, about 1,000 small pieces).
usage: python fetch_exposures.py CUTOUT_FOLDER      (numpy, pandas, requests, astropy). List of exposures: exposures.csv"""
import numpy as np,pandas as pd,requests,sys,os,time
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits; from astropy.wcs import WCS
import warnings; warnings.simplefilter("ignore")
B="https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/"; H=47
S=requests.Session(); S.headers["User-Agent"]="generic-astro-client/1.0"
def rg(u,a,b):
    for k in range(5):
        try:
            r=S.get(u,headers={"Range":f"bytes={a}-{b-1}"},timeout=60)
            if r.status_code==206 and len(r.content)==b-a: return r.content
            if r.status_code==404: return None
        except Exception: pass
        time.sleep(2*2**k)
    return None
def one(a):
    key,b=a; out=f"{sys.argv[1]}/{key.split('/')[-1]}{b}.npz"
    if os.path.exists(out): return 0
    u=B+key+f"{b}-int-1b.fits"; h=rg(u,0,2880*16)
    if h is None: return 1
    e=0
    while True:   # end of header
        blk=h[e:e+2880]; e+=2880
        if any(blk[i:i+80].rstrip()==b"END" for i in range(0,2880,80)): break
        if e>=len(h): return 2
    hd=fits.Header.fromstring(h[:e].decode("ascii")); w=WCS(hd); x,y=w.all_world2pix(300.98256,36.39419,0); n1,n2=hd["NAXIS1"],hd["NAXIS2"]
    if not(8<x<n1-8 and 8<y<n2-8): return 3
    xi,yi=int(round(float(x))),int(round(float(y))); y0,y1=max(0,yi-H),min(n2,yi+H+1); bp=abs(hd["BITPIX"])//8
    d=rg(u,e+y0*n1*bp,e+y1*n1*bp)
    if d is None: return 4
    A=np.frombuffer(d,dtype=">f4").reshape(y1-y0,n1).astype(np.float32); x0,x1=max(0,xi-H),min(n1,xi+H+1)
    np.savez(out,img=A[:,x0:x1],x0=x0,y0=y0,hdr=hd.tostring()); return 0
if __name__=="__main__":
    os.makedirs(sys.argv[1],exist_ok=True); f=pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),"exposures.csv")); j=[(k,b) for k in f.key for b in(1,2)]
    with ThreadPoolExecutor(3) as ex: r=list(ex.map(one,j))
    print({c:r.count(c) for c in set(r)}); print([j[i] for i,c in enumerate(r) if c][:20])
