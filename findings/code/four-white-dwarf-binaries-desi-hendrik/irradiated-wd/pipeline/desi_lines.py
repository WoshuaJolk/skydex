import numpy as np,sys,time,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits;from astropy_healpix import HEALPix;import astropy.units as u
from concurrent.futures import ThreadPoolExecutor as TP
T={'J0825':(126.32934,74.18603,60),'J0700':(105.0771,60.91041,-130),'J1337':(None,)*3,'J0659':(None,)*3,'J1420':(215.06585,5.98588,276),'J1206':(181.71063,-2.77372,49)}
import json
for k in json.load(open('result.json'))['kandidaten']:
    n=k['id'][:5]
    if n in('J1337','J0659'):T[n]=(k['ra'],k['dec'],0);print(n,json.dumps(k['messung'],ensure_ascii=False)[:500])
def lade(n):
    ra,de,v=T[n];p=int(HEALPix(64,'nested').lonlat_to_healpix(ra*u.deg,de*u.deg));o=[]
    for sv in('main','sv3','sv1','sv2'):
      for pr in('bright','dark','backup','other'):
        url=f'https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/{sv}/{pr}/{p//100}/{p}/coadd-{sv}-{pr}-{p}.fits'
        for _ in range(4):
            try:
                with fits.open(url,use_fsspec=True,fsspec_kwargs={'block_size':4<<20}) as h:
                    F=h['FIBERMAP'].data;r=np.hypot((F['TARGET_RA']-ra)*np.cos(np.radians(de)),F['TARGET_DEC']-de)*3600
                    for i in np.where(r<1.5)[0]:o.append((sv,pr,int(F['TARGETID'][i]),{b:[np.asarray(h[f'{b}_{k}'].data if k=='WAVELENGTH' else h[f'{b}_{k}'].section[int(i),:],float) for k in('WAVELENGTH','FLUX','IVAR')] for b in 'BRZ'}))
                break
            except FileNotFoundError:break
            except Exception as e:time.sleep(2)
    return n,o
def ew(x,f,iv,l,hw,a,b):
    q=(abs(x-l)<hw)&(iv>0);c=(abs(x-l)>a)&(abs(x-l)<b)&(iv>0)
    if q.sum()<3 or c.sum()<10:return None
    P=np.polyfit(x[c]-l,f[c],2);m=np.polyval(P,x-l);y=f-m;s=max(1,np.std((y*np.sqrt(iv))[c]));d=np.gradient(x);return (y/m*d)[q].sum(),np.sqrt((d[q]**2/iv[q]/m[q]**2).sum())*s
for n,o in TP(6).map(lade,T):
    for sv,pr,t,S in o:
        v=T[n][2];z=1+v/299792.458;R=[]
        for nm,l,b,hw,a,c in(('CaK',3933.66,'B',3.,8,25),('CH 4305',4305,'B',9,14,30),('Ha',6562.8,'R',3,8,30),('Ca8498',8498.02,'Z',3,8,20),('Ca8542',8542.09,'Z',3,8,30),('Ca8662',8662.14,'Z',3,8,30)):
            e=ew(*S[b],l*z,hw,a,c)
            if e:R.append(f'{nm} {e[0]:+.2f}+-{e[1]:.2f}')
        np.save(f'{n}_{sv}{pr}.npy',np.array([S['B'][0],S['B'][1],S['B'][2]]));print(n,sv,pr,t,' | '.join(R))
