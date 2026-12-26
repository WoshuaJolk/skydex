"""sx_cut.py [threads]: every SPHEREx Level 2 image (DR1) holding ZTF J0136+6047 -> 29x29 pixel cut-outs with flags, local pixel positions (byte ranges only, public Amazon bucket). Adapted from an earlier script cutouts2.py"""
import sys,os,time,pickle,warnings,threading,numpy as np,pandas as pd,concurrent.futures as cf; T='./'; sys.path.insert(0,T+'measure'); warnings.filterwarnings('ignore'); import s3
from astropy.io import fits; from astropy.wcs import WCS; from astropy.coordinates import SkyCoord,SkyOffsetFrame; import astropy.units as u
from astropy.io.fits.hdu.compressed._codecs import Rice1
D='./data/'; NT=int(sys.argv[1]) if len(sys.argv)>1 else 4; RA,DE=24.1652533,60.7990933; W=14; LOCK=threading.Lock(); t0=time.time(); O=T+'data/sx/'; os.makedirs(O,exist_ok=True)
sl=pd.read_csv(D+'slews.csv',on_bad_lines='skip'); 
for c in ['SPS_ELON','SPS_ELAT','SPS_EPA']: sl[c]=pd.to_numeric(sl[c],errors='coerce')
sl=sl.drop_duplicates('key').dropna(subset=['SPS_ELON']); o=SkyCoord(sl.SPS_ELON.values*u.deg,sl.SPS_ELAT.values*u.deg,frame='barycentricmeanecliptic')
fr=SkyCoord(np.full(len(sl),RA)*u.deg,np.full(len(sl),DE)*u.deg).barycentricmeanecliptic.transform_to(SkyOffsetFrame(origin=o,rotation=sl.SPS_EPA.values*u.deg)); sl['dx']=fr.lon.wrap_at(180*u.deg).deg; sl['dy']=fr.lat.deg; sl['g']=sl.key.str.extract(r'level2_(\w+?_\w+?_\d{4})_')
XC={1:3.825,2:-.037,3:-3.903}; sl=sl[(sl.dx.abs()<5.95)&(sl.dy.abs()<2.7)]; E=pd.read_csv(D+'exposures_d1.csv'); E['g']=E.key.str.extract(r'level2_(\w+?_\w+?_\d{4})_'); E=E.merge(sl[['g','dx','dy']],on='g'); J=[(k,d) for k,x in zip(E.key,E.dx) for d in XC if abs(x-XC[d])<1.86]
print(len(sl),'slews',len(J),'image checks',sl.key.str.split('/').str[2].value_counts().sort_index().to_dict(),flush=True)
def hdr(key,p0):
    b=s3.rng(key,p0,p0+28800)
    if b is None: return None
    for r in range(2):
        for k in range(0,len(b)-79,80):
            if b[k:k+80].rstrip()==b'END': n=(k//2880+1)*2880; return fits.Header.fromstring(b[:n].decode('ascii','replace')),p0+n,b[n:]
        b+=s3.rng(key,p0+28800,p0+57600)
stat=dict(miss=0,off=0,err=0); out=[]
def grab(key,d):
    k=key.replace('/1/level2','/%d/level2'%d).replace('D1_spx','D%d_spx'%d); fn=O+k.split('/')[-1][:-5]+'.pkl'
    if os.path.exists(fn): return True
    x=hdr(k,2880)
    if x is None: stat['miss']+=1; return False
    h,doff,_=x
    with LOCK: w=WCS(h); px,py=[float(q) for q in w.all_world2pix(RA,DE,0,quiet=True)]
    if not (3<px<2036 and 3<py<2036): stat['off']+=1; return False
    xi,yi=int(round(px)),int(round(py)); a,b=max(0,yi-W),min(2040,yi+W+1); im=np.frombuffer(s3.rng(k,doff+a*8160,doff+b*8160),'>f4').reshape(b-a,2040).astype('f4')
    fh,foff,_r=hdr(k,doff+16646400); tb=s3.rng(k,foff+a*8,foff+b*8) if len(_r)<b*8 else _r[a*8:b*8]; tb=np.frombuffer(tb,'>i4').reshape(-1,2); heap=foff+fh.get('THEAP',fh['NAXIS1']*fh['NAXIS2']); lo,hi=tb[:,1].min(),(tb[:,1]+tb[:,0]).max(); rb=s3.rng(k,heap+lo,heap+hi); rc=Rice1(blocksize=32,bytepix=4,tilesize=2040)
    fl=np.array([np.asarray(rc.decode(np.frombuffer(rb[o_-lo:o_-lo+n],'u1').copy())).astype('i4') for n,o_ in tb]); ci=np.full((2*W+1,2*W+1),np.nan,'f4'); cf_=np.full((2*W+1,2*W+1),1<<9,'i4'); x1,x2=max(0,xi-W),min(2040,xi+W+1); ci[a-yi+W:b-yi+W,x1-xi+W:x2-xi+W]=im[:,x1:x2]; cf_[a-yi+W:b-yi+W,x1-xi+W:x2-xi+W]=fl[:,x1:x2]
    pickle.dump(dict(det=d,key=k.split('/')[-1],mjd=h['MJD-AVG'],x=px,y=py,xi=xi,yi=yi,im=ci,fl=cf_,hdr=h.tostring(),fw=h.get('FINAST'),dqa=h.get('L2DQAFLG')),open(fn+'.tmp','wb')); os.rename(fn+'.tmp',fn); out.append(fn); return True
def job(a):
    try:
        if grab(*a): grab(a[0],a[1]+3)
    except Exception as e: stat['err']+=1; print('ERR',a[0][-60:],a[1],repr(e)[:200],flush=True)
with cf.ThreadPoolExecutor(NT) as ex:
    for i,_ in enumerate(ex.map(job,J)):
        if i%100==0: print(i,len(out),stat,round(time.time()-t0),'s',round(s3.BYTES[0]/1e6),'MB',flush=True)
print('DONE',len(out),stat,round(time.time()-t0),'s',round(s3.BYTES[0]/1e6),'MB',flush=True)
