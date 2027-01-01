"""TESS cutout for the Skydex page: one full-frame image around the asteroid, North up, East left.
usage: cutout.py NUMBER SECTOR OUTPREFIX BTJD1,BTJD2,...  (frames share one sky area, so the asteroid moves)
Same positions and cube reads as s3phot.py. Each epoch is the mean of the good frames within 20 min, minus the star field (each pixel's median over the sector; set DIFF=0 to keep stars) and its smooth sky (9-pixel median filter), resampled from the FFI WCS; nothing else is changed."""
import sys,os,re,json,io,numpy as np,requests,concurrent.futures as cf
import tess_stars2px as tp
from astropy.io import fits
num,sector,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
R_AP=1.5; HALF=7; AWAY=5.0
S3='https://stpubdata.s3.amazonaws.com/tess/public/mast'
ses=requests.Session()
def rng(url,a,b):
    for k in range(5):
        try:
            r=ses.get(url,headers={'Range':f'bytes={a}-{b}'},timeout=120)
            if r.status_code in (200,206): return r.content
        except Exception: pass
    raise RuntimeError('range read failed')
sp=tp.TESS_Spacecraft_Pointing_Data(); j=list(sp.sectors).index(sector); mid=sp.midtimes[j]
# ephemeris from TESS
p={'format':'text','COMMAND':f"'{num};'",'EPHEM_TYPE':'OBSERVER','CENTER':"'500@-95'",
   'START_TIME':f"'JD{mid-15:.4f}'",'STOP_TIME':f"'JD{mid+15:.4f}'",'STEP_SIZE':"'30m'",
   'QUANTITIES':"'1,9'",'CSV_FORMAT':'YES','ANG_FORMAT':'DEG','CAL_FORMAT':'JD','OBJ_DATA':'NO'}
import time
for _k in range(6):
    try:
        txt=requests.get('https://ssd.jpl.nasa.gov/api/horizons.api',params=p,timeout=120).text
        if '$$SOE' in txt: break
    except Exception: pass
    time.sleep(10)
rows=[l.split(',') for l in txt.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()]
ejd=np.array([float(r[0]) for r in rows]); era=np.array([float(r[3]) for r in rows]); ede=np.array([float(r[4]) for r in rows])
eV=np.array([float(r[5]) if r[5].strip() not in ('','n.a.') else np.nan for r in rows])
ids=np.arange(len(ejd))
r=tp.tess_stars2px_function_entry(ids,era,ede,trySector=sector)
oid,cam,ccd,col,row=r[0],r[4],r[5],r[6],r[7]
on=(col>45)&(col<2093)&(row>1)&(row<2049)
if on.sum()<10: print(json.dumps({'error':'not on silicon'})); sys.exit()
cc,cn=np.unique(np.char.add(cam[on].astype(str),ccd[on].astype(str)),return_counts=True)
best=cc[np.argmax(cn)]; c0,d0=int(best[0]),int(best[1])
k=on&(cam==c0)&(ccd==d0)
ejd_k=ejd[oid[k]]; ecol=col[k]; erow=row[k]
url=f'{S3}/tess-s{sector:04d}-{c0}-{d0}-cube.fits'
# cube headers
h=rng(url,0,2880*6-1)
def parse_cards(b,start):
    cards={}; i=start
    while True:
        c=b[i:i+80].decode('ascii','replace'); i+=80
        if c.startswith('END'): break
        if '=' in c[:10]:
            kk=c[:8].strip(); v=c[10:].split('/')[0].strip().strip("'").strip()
            cards[kk]=v
    return cards,((i+2879)//2880)*2880
c1,off=parse_cards(h,0); c2,doff=parse_cards(h,off)
NT=int(c2['NAXIS2']); NC=int(c2['NAXIS3']); NR=int(c2['NAXIS4'])
dsize=NR*NC*NT*2*4; toff=doff+((dsize+2879)//2880)*2880
tb=rng(url,toff,toff+2880*40-1)
c3,tdoff=parse_cards(tb,0)
nrow=int(c3['NAXIS2']); rowlen=int(c3['NAXIS1'])
tdata=rng(url,toff+tdoff,toff+tdoff+nrow*rowlen-1)
hdu=fits.BinTableHDU.fromstring(tb[:tdoff]+tdata+b'\0'*((2880-(len(tdata)%2880))%2880))
T=hdu.data
tstart=np.array(T['TSTART'],float); tstop=np.array(T['TSTOP'],float); tm=(tstart+tstop)/2
q=np.array(T['DQUALITY']) if 'DQUALITY' in T.columns.names else np.zeros(NT,int)
# asteroid position per frame (BTJD = JD-2457000)
good_t=np.isfinite(tm)&(tm>ejd_k.min()-2457000)&(tm<ejd_k.max()-2457000)
# positions from the FFI's own WCS (with distortion), nearest of ~10 reference frames
from astropy.wcs import WCS
ra_t=np.interp(tm,ejd-2457000,era); de_t=np.interp(tm,ejd-2457000,ede)
X=np.full(NT,np.nan); Y=np.full(NT,np.nan)
cand_ref=[i for i in np.where(good_t&(q==0))[0]]
refs=cand_ref[::max(1,len(cand_ref)//10)] if cand_ref else []
wkeys=[c for c in T.columns.names if c.startswith(('CTYPE','CRVAL','CRPIX','CD1_','CD2_','A_','B_','AP_','BP_','WCSAXES','RADESYS','EQUINOX'))]
wcss=[]
for i in refs:
    hh=fits.Header()
    for c in wkeys:
        v=T[c][i]
        if isinstance(v,(bytes,np.bytes_)): v=v.decode()
        if isinstance(v,str) and v.strip()=='' : continue
        try: hh[c]=v
        except Exception: pass
    hh['NAXIS']=2; hh['NAXIS1']=NC; hh['NAXIS2']=NR
    try: wcss.append((tm[i],WCS(hh)))
    except Exception: pass
if not wcss: print(json.dumps({'error':'no wcs'})); sys.exit()
wt=np.array([w[0] for w in wcss])
sel=np.where(good_t)[0]
near=np.argmin(np.abs(tm[sel][:,None]-wt[None,:]),axis=1)
for g in np.unique(near):
    ii=sel[near==g]
    x,y=wcss[g][1].all_world2pix(ra_t[ii],de_t[ii],0)
    X[ii]=x; Y[ii]=y
V=np.interp(tm,ejd-2457000,eV)
X[~good_t]=np.nan; Y[~good_t]=np.nan
from scipy.ndimage import map_coordinates
from PIL import Image
DIFF=os.environ.get('DIFF','1')=='1'
times=[float(v) for v in sys.argv[4].split(',')]
ii=[int(np.nanargmin(np.abs(np.where(good_t&(q==0),tm,np.inf)-tp_))) for tp_ in times]
xm,ym=np.mean([X[i] for i in ii]),np.mean([Y[i] for i in ii])
span=max(abs(X[ii[-1]]-X[ii[0]]),abs(Y[ii[-1]]-Y[ii[0]]))
H=int(os.environ.get('HALF_PX',span/2+14))
c_lo=int(round(xm))-H; c_hi=int(round(xm))+H+1; r_lo=int(round(ym))-H; r_hi=int(round(ym))+H+1
imgs=np.zeros((len(ii),r_hi-r_lo,c_hi-c_lo))
for rr in range(r_lo,r_hi):
    a=doff+((rr*NC+c_lo)*NT*2)*4; b=a+(c_hi-c_lo)*NT*2*4-1
    blk=np.frombuffer(rng(url,a,b),dtype='>f4').reshape(c_hi-c_lo,NT,2)
    tmpl_row=np.nanmedian(blk[:,np.where(q==0)[0][::5],0],axis=1) if DIFF else 0   # star field: median of this pixel over the sector (the asteroid has moved on)
    for k,i in enumerate(ii):
        sel_=np.where((np.abs(tm-tm[i])<20/1440)&(q==0))[0]   # frames within 20 min: average them to beat noise
        imgs[k,rr-r_lo]=np.nanmean(blk[:,sel_,0],axis=1)-(tmpl_row if DIFF else 0)
w=wcss[int(np.argmin(np.abs(wt-tm[ii[len(ii)//2]])))][1]
ra0,de0=w.all_pix2world([[xm,ym]],0)[0]
n=512; fov=round(2*(H-3)*21.0)
u=(np.arange(n)-(n-1)/2)/n*fov
E,Nn=np.meshgrid(-u,-u)
ra=ra0+E/3600/np.cos(np.radians(de0)); de=de0+Nn/3600
px,py=w.all_world2pix(ra.ravel(),de.ravel(),0)
from scipy.ndimage import median_filter
imgs=np.array([im-median_filter(np.nan_to_num(im),size=9,mode='nearest') for im in imgs])   # remove each epoch's smooth sky (scattered light)
outs=[map_coordinates(im,[py.reshape(n,n)-r_lo,px.reshape(n,n)-c_lo],order=1,mode='nearest') for im in imgs]
lo,hi=np.percentile(np.array(outs),[50,99.9])
from astropy.time import Time
res=[]
for k,(i,o) in enumerate(zip(ii,outs)):
    v=np.arcsinh(np.clip((o-lo)/(hi-lo),0,None)*10)/np.arcsinh(10)
    fn=f'{out}_{k+1}.webp'
    Image.fromarray((np.clip(v,0,1)*255).astype(np.uint8)).convert('RGB').save(fn,'WEBP',quality=82,method=6)
    res.append({'file':fn,'btjd':float(tm[i]),'utc':Time(tm[i]+2457000,format='jd').utc.iso[:16],'ra_deg':round(float(ra_t[i]),5),'dec_deg':round(float(de_t[i]),5)})
print(json.dumps({'cube':url.split('/')[-1],'centre':[float(ra0),float(de0)],'fov_arcsec':fov,'frames':res}))
