"""Moving-asteroid photometry read straight from the TESS FFI cubes on Amazon S3 (stpubdata).
usage: s3phot.py NUMBER SECTOR OUT.npz
Positions: JPL Horizons as seen from TESS (500@-95), 30-min steps; pixels via tess-point.
Each needed cube row is fetched with one HTTP range read (all frames for a run of columns).
Star field removed per pixel: median of that pixel over frames when the asteroid is far away."""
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
def run_chunk(t0,t1):
    global flux,tmpl,tmad,Ball
    inchunk=np.zeros(NT,bool); inchunk[t0:t1]=True
    # rows and column runs to fetch
    need={}
    fr=np.where(good_t&inchunk)[0]
    for i in fr[::max(1,len(fr)//3000)]:
        for rr in range(int(Y[i])-HALF,int(Y[i])+HALF+2):
            if 0<=rr<NR:
                a=max(0,int(X[i])-HALF); b=min(NC-1,int(X[i])+HALF+1)
                lo,hi=need.get(rr,(a,b)); need[rr]=(min(lo,a),max(hi,b))
    npx=sum(b-a+1 for a,b in need.values())
    def fetch(rr):
        a,b=need[rr]; start=doff+((rr*NC+a)*NT*2)*4; end=doff+((rr*NC+b+1)*NT*2)*4-1
        buf=rng(url,start,end)
        arr=np.frombuffer(buf,dtype='>f4').reshape(b-a+1,NT,2)[:,t0:t1,0].astype(np.float32)
        return rr,a,arr
    pix={}
    with cf.ThreadPoolExecutor(16) as ex:
        for rr,a,arr in ex.map(fetch,sorted(need)):
            for ci in range(arr.shape[0]): pix[(rr,a+ci)]=arr[ci]
    keys=list(pix); P=np.array([pix[kk] for kk in keys])   # (npix, NT)
    pr=np.array([kk[0] for kk in keys]); pc=np.array([kk[1] for kk in keys])
    del pix
    okq=(good_t&((q & (1|2|4|8|32|128))==0))[t0:t1]
    Xc=X[t0:t1]; Yc=Y[t0:t1]; n=t1-t0
    # distance of each pixel from the asteroid at each frame
    D=np.hypot((pc[:,None]-Xc[None,:]).astype(np.float32),(pr[:,None]-Yc[None,:]).astype(np.float32))      # (npix, NT)
    # per-frame background from pixels 5-7 px away, each pixel's own median removed first
    far=(D>AWAY)&okq[None,:]
    Pm=np.where(far,P,np.float32(np.nan))
    med_pix=np.nanmedian(Pm,axis=1); del Pm                      # star field (asteroid far away)
    dev=P-med_pix[:,None].astype(np.float32)
    ann=(D>4.5)&(D<=HALF)
    B=np.array([np.nanmedian(dev[ann[:,i],i]) if ann[:,i].sum()>5 else np.nan for i in range(n)])
    # slow background shape changes: remove per-frame bg before taking the star-field median again
    del dev
    P2=P-B[None,:].astype(np.float32); del P
    tmp=np.where(far,P2,np.float32(np.nan)); med_pix=np.nanmedian(tmp,axis=1)
    mad_pix=1.4826*np.nanmedian(np.abs(tmp-med_pix[:,None].astype(np.float32)),axis=1); del tmp
    mad_pix=mad_pix/np.sqrt(np.maximum(1,far.sum(1)))  # error of the star-field median
    # frames with strong scattered light: drop
    Ball[t0:t1]=B
    bad_bg=~np.isfinite(B)|(np.abs(B-np.nanmedian(B))>max(50.0,10*1.4826*np.nanmedian(np.abs(B-np.nanmedian(B)))))
    okq=okq&~bad_bg
    # aperture flux (sub-pixel weights)
    s=np.linspace(-0.4,0.4,5); sx,sy=np.meshgrid(s,s); sx=sx.ravel(); sy=sy.ravel()
    for i in np.where(okq&np.isfinite(B))[0]:
        near=D[:,i]<R_AP+1
        if near.sum()<4: continue
        w=np.array([(np.hypot(pc[m]+sx-Xc[i],pr[m]+sy-Yc[i])<=R_AP).mean() for m in np.where(near)[0]])
        if w.sum()<0.8*np.pi*R_AP**2: continue   # aperture runs off the fetched band
        idx=np.where(near)[0]
        flux[t0+i]=np.nansum(w*(P2[idx,i]-med_pix[idx]))
        sky=np.nanmedian(med_pix[D[:,i]<=HALF])
        tmpl[t0+i]=np.nansum(w*(med_pix[idx]-sky))
        tmad[t0+i]=np.sqrt(np.nansum((w*mad_pix[idx])**2))
    return len(keys),npx
flux=np.full(NT,np.nan); tmpl=np.full(NT,np.nan); tmad=np.full(NT,np.nan); Ball=np.full(NT,np.nan)
s=np.linspace(-0.4,0.4,5); sx,sy=np.meshgrid(s,s); sx=sx.ravel(); sy=sy.ravel()
# estimate pixel-frames to size the chunks (keep each under ~1.5e8 pixel-frames, about 3 GB of work arrays)
fr0=np.where(good_t)[0]; band=set()
for i in fr0[::max(1,len(fr0)//3000)]:
    for rr in range(int(Y[i])-HALF,int(Y[i])+HALF+2):
        for cc in range(int(X[i])-HALF,int(X[i])+HALF+2): band.add((rr,cc))
nch=int(np.ceil(len(band)*NT/1.5e8)); nch=max(1,nch)
edges=np.linspace(0,NT,nch+1).astype(int)
tot_px=0; tot_npx=0
for c in range(nch):
    k1,k2=run_chunk(edges[c],edges[c+1]); tot_px+=k1; tot_npx+=k2
B=Ball; keys=range(tot_px); npx=tot_npx; okq=good_t&np.isfinite(flux)
cx=np.full(NT,np.nan); cy=np.full(NT,np.nan)
np.savez(out,cx=cx,cy=cy,t=tm,flux=flux,flux_all=flux,tmpl=tmpl,tmad=tmad,bg=B,q=q,ax=X,ay=Y,V=V)
g=np.isfinite(flux)
def rs(x): return 1.4826*np.nanmedian(np.abs(np.diff(x)))/np.sqrt(2)
print(json.dumps({'cube':url.split('/')[-1],'frames':int(NT),'good':int(g.sum()),'pixels':int(len(keys)),'GB':round(npx*NT*8/1e9,2),'chunks':int(nch),
  'median_flux':float(np.nanmedian(flux)),'pt2pt_%':float(100*rs(flux[g])/np.nanmedian(flux[g])) if g.sum()>10 else None}))
