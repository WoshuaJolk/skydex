"""Neighbouring K2 campaign 12 stars, EVEREST and K2SFF light curves, as controls (Kp 15.5-18, within 2.5 deg)."""
import requests,json,re,os,sys
from concurrent.futures import ThreadPoolExecutor
os.makedirs('k2/ctl',exist_ok=True)
S=requests.Session(); H={'User-Agent':'python'}
def ls(u): return re.findall(r'href="(\d{5})/"',S.get(u,timeout=25).text)
n=[]
for top in('246400000',):
    d=ls(f'https://archive.stsci.edu/hlsps/everest/v2/c12/{top}/'); print(len(d)); n+=[top[:4]+x for x in d]
n=[x for x in n if x!='246429212']; n.sort(key=lambda x:abs(int(x)-246429212)); n=n[:70]
def get(i):
    i=str(i); o=0
    for p,f in(('everest/v2',f'hlsp_everest_k2_llc_{i}-c12_kepler_v2.0_lc.fits'),('k2sff',f'hlsp_k2sff_k2_lightcurve_{i}-c12_kepler_v1_llc.fits')):
        q=f'k2/ctl/{i}_{p[:3]}.fits'
        if os.path.exists(q): o+=1; continue
        try:
            r=S.get(f'https://archive.stsci.edu/hlsps/{p}/c12/{i[:4]}00000/{i[4:]}/{f}',timeout=60)
            if r.ok:
                import io,numpy as np; from astropy.io import fits
                h=fits.open(io.BytesIO(r.content)); 
                if p[0]=='e': a=h[1].data; g=(a['QUALITY']&(1|2|4|8|16|32|64|128|256|32768|1048576))==0; T,Y=a['TIME'][g],a['FLUX'][g]
                else: a=h['BESTAPER'].data; T,Y=a['T'],a['FCOR']
                np.savez(q[:-5]+'.npz',t=T.astype(float),y=Y.astype(float),kp=h[0].header.get('KEPMAG') or 0,ra=h[0].header.get('RA_OBJ') or 0,dec=h[0].header.get('DEC_OBJ') or 0,ch=h[0].header.get('CHANNEL') or 0); o+=1
        except Exception as x: pass
    return o
with ThreadPoolExecutor(5) as ex: r=list(ex.map(get,n))
print(sum(r),'files for',len(n))
