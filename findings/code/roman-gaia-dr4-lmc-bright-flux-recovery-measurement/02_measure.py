import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[k]="1"
import sys, time, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
from estimator import profiles, corridor, all_lengths, C
from est2 import totals
from lmccommon import read_remote_parquet_columns
ROOT="the project root"; W=ROOT+"/work/muse_gaiadr4lmcbright/"
TARG=pd.read_csv(W+"targets.csv", dtype={"prog":str,"exp":str,"filt":str,"epoch":str})
OUT=W+"measurements.csv"
STAMPDIR=W+"stamps"; os.makedirs(STAMPDIR,exist_ok=True)
BASEDIR=W+"planted_bases"; os.makedirs(BASEDIR,exist_ok=True)
# montage + planted base selection from targets only (before pixels)
mont=set()
for (prog,filt),q in TARG.groupby(["prog","filt"]):
    b=q[q.kind=="bright"].sort_values("G").head(3)
    c=q[q.kind=="control"].sort_values("G").head(1)
    mont.update([int(x) for x in b.target_id]+[int(x) for x in c.target_id])
print("montage targets",sorted(mont),flush=True)
base_sel={}
for (prog,filt),q in TARG.groupby(["prog","filt"]):
    c=q[q.kind=="control"].sort_values("G")
    if len(c): base_sel[(prog,filt)]=int(c.iloc[len(c)//2].target_id)
print("planted bases",base_sel,flush=True)
COLS=["x_psf","y_psf"]
def neighbour_xy(catkey):
    # size unknown: look up in keys.tsv is expensive per call; cache file sizes
    return None
sizes={}
for line in open(ROOT+"/data/index/keys.tsv"):
    if "/L4/" in line and "_cat.parquet" in line:
        p=line.rstrip("\n").split("\t")
        if len(p)>=3:
            try: sizes[p[0]]=int(p[2])
            except Exception: pass
def build_mask(cx,cy,nxy,target_xy):
    mask=np.zeros((521,521),bool)
    x0=cx-260; y0=cy-260
    for (x,y) in nxy:
        if abs(x-target_xy[0])<1.5 and abs(y-target_xy[1])<1.5: continue
        nx=int(round(x))-x0; ny=int(round(y))-y0
        if -5<=nx<526 and -5<=ny<526:
            for dy in range(-4,5):
                for dx in range(-4,5):
                    if dx*dx+dy*dy<=16 and 0<=ny+dy<521 and 0<=nx+dx<521:
                        mask[ny+dy,nx+dx]=True
    yy,xx=np.mgrid[0:521,0:521]
    mask[np.hypot(xx-C,yy-C)<8]=False
    return mask
# Gaia PM/ref_epoch dict for Gaia-centred stamps (amendment 2026-12-13, pre-pixel)
PM={}
for _fn in ["gaia/gaia_DR4_LMC_bright_Glt13.csv","gaia/gaia_DR4_LMC_Glt20p5_bbox.csv"]:
    try:
        _d=pd.read_csv(W+_fn,usecols=["source_id","pmra","pmdec","ref_epoch"])
        for _r in _d.itertuples(): PM[int(_r.source_id)]=(float(_r.pmra),float(_r.pmdec),float(_r.ref_epoch))
        print("PM dict +",len(_d),_fn,flush=True)
    except Exception as _e: print("PM read fail",_fn,_e,flush=True)
jobs={}
for r in TARG.itertuples():
    jobs.setdefault((str(r.l2key),str(r.catkey),str(r.prog),str(r.exp),str(r.filt),str(r.epoch),int(r.det)),[]).append(r)
done=set()
if os.path.exists(OUT):
    d=pd.read_csv(OUT,usecols=["target_id"])
    done=set(int(x) for x in d.target_id)
    print("resume target_ids done",len(done),flush=True)
keys=sorted([k for k in jobs if any(int(r.target_id) not in done for r in jobs[k])])
print("images todo",len(keys),"targets todo",sum(len(jobs[k]) for k in keys),flush=True)
for ik,key in enumerate(keys):
    l2key,catkey,prog,exp,filt,epoch,det=key
    todo=[r for r in jobs[key] if int(r.target_id) not in done]
    t0=time.time()
    try:
        arr,meta=read_cal(l2key,names=("data","dq"),nchunk=3)
    except Exception as e:
        print("FAILEDIMG",key,repr(e)[:160],flush=True); continue
    data=arr["data"].astype(float); dq=arr["dq"]; njy=float(meta["njy_per_pix"])
    fin=data[np.isfinite(data)]
    sky=float(np.median(fin)); sig=float(1.4826*np.median(np.abs(fin-sky)))
    sky_njy=sky*njy; sig_njy=sig*njy
    try:
        sz=sizes.get(catkey)
        if sz is None: raise ValueError("cat size unknown")
        cc,_,_=read_remote_parquet_columns(catkey,sz,COLS+["ra","dec"])
        nxy=np.c_[cc["x_psf"].astype(float),cc["y_psf"].astype(float)]
        nxy=nxy[np.isfinite(nxy).all(axis=1)]
    except Exception as e:
        print("CATFAIL",key,repr(e)[:160],flush=True); nxy=np.empty((0,2)); cc=None
    # catalogue arrays for LOCAL per-target astrometry (v3 amendment)
    cat_ra=np.empty(0); cat_dec=np.empty(0); cat_x=np.empty(0); cat_y=np.empty(0)
    if cc is not None:
        try:
            _ra=cc["ra"].astype(float); _dec=cc["dec"].astype(float); _x=cc["x_psf"].astype(float); _y=cc["y_psf"].astype(float)
            _ok=np.isfinite(_ra)&np.isfinite(_dec)&np.isfinite(_x)&np.isfinite(_y)
            cat_ra,cat_dec,cat_x,cat_y=_ra[_ok],_dec[_ok],_x[_ok],_y[_ok]
        except Exception as e:
            print("CATARRFAIL",key,repr(e)[:120],flush=True)
    rows=[]
    for r in todo:
        # Gaia-propagated centre via LOCAL astro fit (v3 amendment); fallback catalogue x/y
        centre_fallback=1; cx_f=float(r.x); cy_f=float(r.y); astro_rms=np.nan
        _pm=PM.get(int(r.source_id))
        if _pm is not None and len(cat_x)>50:
            try:
                _refmjd=57754.0+(_pm[2]-2017.0)*365.25; _dt=(float(r.mjd)-_refmjd)/365.25
                _ra=r.gaia_ra+(_pm[0] if np.isfinite(_pm[0]) else 0.0)*_dt/(3.6e6*np.cos(np.radians(r.gaia_dec)))
                _dec=r.gaia_dec+(_pm[1] if np.isfinite(_pm[1]) else 0.0)*_dt/3.6e6
                _d2=(cat_x-float(r.x))**2+(cat_y-float(r.y))**2
                _sel=np.where(_d2<=300**2)[0]
                if len(_sel)<50: _sel=np.where(_d2<=600**2)[0]
                if len(_sel)>=20:
                    ra0=float(np.median(cat_ra[_sel])); dec0=float(np.median(cat_dec[_sel]))
                    X=(cat_ra[_sel]-ra0)*np.cos(np.radians(dec0))*3600.0; Y=(cat_dec[_sel]-dec0)*3600.0
                    A=np.c_[X,Y,np.ones(len(X))]
                    cx_coef,_,_,_=np.linalg.lstsq(A,cat_x[_sel],rcond=None); cy_coef,_,_,_=np.linalg.lstsq(A,cat_y[_sel],rcond=None)
                    _rx=cat_x[_sel]-(A@cx_coef); _ry=cat_y[_sel]-(A@cy_coef)
                    rms=float(np.sqrt(np.mean(_rx**2+_ry**2))); astro_rms=rms
                    _X=(_ra-ra0)*np.cos(np.radians(dec0))*3600.0; _Y=(_dec-dec0)*3600.0
                    _cx=float(cx_coef[0]*_X+cx_coef[1]*_Y+cx_coef[2]); _cy=float(cy_coef[0]*_X+cy_coef[1]*_Y+cy_coef[2])
                    if np.isfinite(_cx) and np.isfinite(_cy) and rms<=2.0:
                        cx_f,cy_f=_cx,_cy; centre_fallback=0
            except Exception:
                cx_f=float(r.x); cy_f=float(r.y); centre_fallback=1
        cx=int(round(cx_f)); cy=int(round(cy_f))
        base=dict(target_id=int(r.target_id),prog=prog,exp=exp,filt=filt,epoch=epoch,det=det,kind=str(r.kind),
            source_id=int(r.source_id),G=float(r.G),bp_rp=float(r.bp_rp),x=float(r.x),y=float(r.y),
            ra=float(r.ra),dec=float(r.dec),sep_arcsec=float(r.sep_arcsec),multi_match=bool(r.multi_match),
            psf_flux=float(r.psf_flux),kron_flux=float(r.kron_flux),aper02=float(r.aper02),aper04=float(r.aper04),
            sat_flag=bool(r.sat_flag),image_flags=int(r.image_flags),exptime_meta=str(meta.get("exptime","")),
            njy_per_pix=njy,sky_njy=sky_njy,sigma_pix_njy=sig_njy,edge_fail=0,
            centre_x=cx_f,centre_y=cy_f,centre_offset_px=float(np.hypot(cx_f-float(r.x),cy_f-float(r.y))),
            centre_fallback=int(centre_fallback),astro_rms_px=float(astro_rms))
        if not (260<=cx<3828 and 260<=cy<3828):
            base["edge_fail"]=1; rows.append(base); continue
        stamp_raw=data[cy-260:cy+261,cx-260:cx+261]
        if stamp_raw.shape!=(521,521):
            base["edge_fail"]=1; rows.append(base); continue
        stamp=(stamp_raw-sky)*njy
        # exclude nearest catalogue row to centre (likely the target counterpart, centroid-biased)
        if len(nxy):
            _dd=(nxy[:,0]-cx_f)**2+(nxy[:,1]-cy_f)**2; _ni=int(np.argmin(_dd)); _near=(float(nxy[_ni,0]),float(nxy[_ni,1]))
        else: _near=(float(r.x),float(r.y))
        mask=build_mask(cx,cy,nxy,_near)
        tot=totals(stamp,mask); base.update(tot)
        profs=profiles(stamp,mask); base.update(all_lengths(profs,sig_njy))
        for dname in ("yp","ym","xp","xm"):
            s,mf=corridor(stamp,mask,dname); base[f"sum_{dname}"]=s; base[f"maskfrac_{dname}"]=mf
        base["dqfrac_core5"]=float((dq[cy-2:cy+3,cx-2:cx+3]!=0).mean())
        rows.append(base)
        if int(r.target_id) in mont:
            crop=stamp[:,220:301].astype(np.float32)
            np.save(f"{STAMPDIR}/stamp_{int(r.target_id):05d}.npy",crop)
        for (bp,bf),btid in base_sel.items():
            if int(r.target_id)==btid:
                np.save(f"{BASEDIR}/base_{bp}_{bf}.npy",stamp.astype(np.float32))
    df=pd.DataFrame(rows)
    df.to_csv(OUT,mode="a",header=not os.path.exists(OUT),index=False)
    print("%d/%d %s %s %s det%02d n=%d %.1fs load=%s"%(ik+1,len(keys),exp,filt,epoch,det,len(rows),time.time()-t0,open("/proc/loadavg").read().split()[0]),flush=True)
    del data,dq,arr
print("DONE02")
