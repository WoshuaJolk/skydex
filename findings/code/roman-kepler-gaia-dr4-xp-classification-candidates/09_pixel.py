import os, sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, pyarrow.parquet as pq, pathlib
sys.path.insert(0,"code/muse_kepxp4")
import calio
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT=pathlib.Path("work/muse_kepxp4"); (OUT/"cutouts").mkdir(exist_ok=True,parents=True)
C=pd.read_csv(OUT/"pixel_set_kepxp4.csv",dtype={"gaia_source_id":str}).reset_index(drop=True)
print("pixel set",len(C),flush=True)
PX=0.11
def measure(arr,x,y,swap=False):
    xi,yi=int(round(x)),int(round(y)); R=45
    sub=(arr[yi-R:yi+R+1,xi-R:xi+R+1] if not swap else arr[xi-R:xi+R+1,yi-R:yi+R+1]).astype("f8")
    if sub.shape[0]<10 or sub.shape[1]<10: return dict(growth=np.nan,centroid_off_arcsec=np.inf,sky=np.nan,f03=np.nan)
    yy,xx=np.mgrid[0:sub.shape[0],0:sub.shape[1]]; r=np.hypot(xx-R,yy-R)*PX
    sky=np.nanmedian(sub[(r>1.4)&(r<2.2)]); s=sub-sky
    def ap(rr): return float(np.nansum(s[r<=rr]))
    f02,f04=ap(0.2),ap(0.4); f03=ap(0.3)
    m=(r<=0.3)&(s>0)
    off=float(np.hypot(float(np.nansum(xx[m]*s[m])/np.nansum(s[m]))-R,float(np.nansum(yy[m]*s[m])/np.nansum(s[m]))-R)*PX) if m.sum()>3 and np.nansum(s[m])>0 else np.inf
    return dict(growth=(f04/f02 if f02 else np.nan),centroid_off_arcsec=off,sky=sky,f03=f03,f02=f02)
def peak_offset(arr,x,y,swap):
    h=10; xi,yi=int(round(x)),int(round(y))
    sub=arr[yi-h:yi+h+1,xi-h:xi+h+1] if not swap else arr[xi-h:xi+h+1,yi-h:yi+h+1]
    if sub.size==0 or not np.isfinite(sub).any(): return np.inf
    dy,dx=np.unravel_index(np.nanargmax(sub),sub.shape); return float(np.hypot(dx-h,dy-h))
def wedge_toward(arr,x,y,xb,yb,swap=False):
    xi,yi=int(round(x)),int(round(y)); R=20
    sub=(arr[yi-R:yi+R+1,xi-R:xi+R+1] if not swap else arr[xi-R:xi+R+1,yi-R:yi+R+1]).astype("f8")
    yy,xx=np.mgrid[0:sub.shape[0],0:sub.shape[1]]; dx,dy=xx-R,yy-R; r=np.hypot(dx,dy); ang=np.arctan2(dy,dx); ta=np.arctan2(yb-y,xb-x)
    def w(a0):
        d=np.abs((ang-a0+np.pi)%(2*np.pi)-np.pi); m=(r>=3)&(r<=15)&(d<0.35); return float(np.nanmean(sub[m])) if m.any() else np.nan
    return w(ta),w(ta+np.pi)
cache={}
def get_cal(exp,det):
    k=(exp,int(det))
    if k in cache: return cache[k]
    cache.clear()
    key=f"roman/public/1087/L2/{exp}_wfi{int(det):02d}_f146_cal.asdf"
    arr,meta=calio.read_cal(key,names=("data",),nchunk=1)
    a=arr["data"].astype("f8")*meta["njy_per_pix"]
    cache[k]=(a,meta); return a,meta
rows=[]
for i,cand in C.iterrows():
    exp=str(cand.best_exp); det=int(cand.best_det); x,y=float(cand.best_x),float(cand.best_y)
    rec=dict(idx=int(i),ra=cand.ra,dec=cand.dec,gaia_source_id=str(cand.gaia_source_id),xp_class=cand.xp_class,exp=exp,det=det,x=x,y=y,n_dates=int(cand.n_dates) if pd.notna(cand.n_dates) else np.nan,pixel_pass=False,verdict="PIXEL_NOT_CHECKED")
    try:
        cat=pq.read_table(f"work/pm/kepler1087/roman/{exp}_f146.parquet",columns=["ra_psf","dec_psf","x_psf","y_psf","psf_flux","det"]).to_pandas()
    except Exception as e:
        rec["verdict"]=f"FAIL_cat_{e}"; rows.append(rec); print(i,rec["verdict"],flush=True); continue
    catd=cat[cat.det==det]
    near=catd[np.hypot(catd.x_psf-x,catd.y_psf-y)<=4.5]
    rec["present_in_best_cat"]=bool(len(near))
    if not len(near): rec["verdict"]="FAIL_absent_in_best_cat"; rows.append(rec); print(i,"absent",flush=True); continue
    candf=float(near.sort_values("psf_flux",ascending=False).iloc[0].psf_flux)
    try:
        arr,meta=get_cal(exp,det)
    except Exception as e:
        rec["verdict"]=f"PIXEL_NOT_CHECKED_calerr_{type(e).__name__}"; rows.append(rec); print(i,rec["verdict"],e,flush=True); continue
    # orientation + reference star (Amendment A4 fix): brightest UNSATURATED star
    # (catalogue mag 16.5-19.5) >200px away, peak-validated in the chosen orientation.
    # First pixel run used the brightest (saturated) star: growth NaN/anomalous for 29/30.
    gg=catd.copy(); gg["mag"]=31.4-2.5*np.log10(np.where(gg.psf_flux.values>0,gg.psf_flux.values,np.nan))
    gg=gg[(gg.mag>=16.5)&(gg.mag<=19.5)].sort_values("psf_flux",ascending=False)
    ref=None; swap=False; gstar=np.nan; chosen=None
    for _,b in gg.head(40).iterrows():
        if np.hypot(b.x_psf-x,b.y_psf-y)<=200 or not (500<b.x_psf<3600 and 500<b.y_psf<3600): continue
        oyx=peak_offset(arr,b.x_psf,b.y_psf,False); oxy=peak_offset(arr,b.x_psf,b.y_psf,True)
        sw = oxy<oyx; off = oxy if sw else oyx
        if off>4: continue
        mref=measure(arr,float(b.x_psf),float(b.y_psf),sw)
        if np.isfinite(mref["growth"]) and 0.5<=mref["growth"]<=6.0 and mref["centroid_off_arcsec"]<=0.30:
            ref=b; swap=sw; gstar=mref["growth"]; chosen=mref; break
    rec["swap"]=bool(swap); rec["ref_x"]=float(ref.x_psf) if ref is not None else np.nan; rec["ref_y"]=float(ref.y_psf) if ref is not None else np.nan
    rec["ref_mag"]=float(ref.mag) if ref is not None else np.nan
    mm=measure(arr,x,y,swap)
    rec["growth"]=mm["growth"]; rec["growth_star"]=gstar; rec["centroid_off"]=mm["centroid_off_arcsec"]; rec["f03"]=mm["f03"]
    p_growth=np.isfinite(gstar) and np.isfinite(mm["growth"]) and (0.60*gstar<=mm["growth"]<=1.30*gstar)
    p_cent=mm["centroid_off_arcsec"]<=0.30
    # spike wedge toward brightest brighter neighbour within 272 px, >5px away
    br=catd[(np.hypot(catd.x_psf-x,catd.y_psf-y)<272)&(np.hypot(catd.x_psf-x,catd.y_psf-y)>5)&(catd.psf_flux>candf)]
    p_spike=True; wt=wo=np.nan
    if len(br):
        b=br.sort_values("psf_flux",ascending=False).iloc[0]; wt,wo=wedge_toward(arr,x,y,b.x_psf,b.y_psf,swap)
        rec["bright_nb_x"]=float(b.x_psf); rec["bright_nb_y"]=float(b.y_psf); rec["bright_nb_flux"]=float(b.psf_flux)
        if np.isfinite(wt) and np.isfinite(wo) and wt>3*max(abs(wo),1e-12) and wt>0: p_spike=False
    rec["wedge_toward"]=wt; rec["wedge_opp"]=wo; rec["nospike"]=bool(p_spike)
    nb=catd[(np.hypot(catd.x_psf-x,catd.y_psf-y)<=11)&(np.hypot(catd.x_psf-x,catd.y_psf-y)>4.5)&(catd.psf_flux>abs(candf)/6.3)]
    rec["noneighbour_1p2as"]=bool(len(nb)==0); rec["n_neighbour_1p2as"]=int(len(nb))
    ok=bool(rec["present_in_best_cat"] and p_cent and p_growth and p_spike and rec["noneighbour_1p2as"])
    rec["pixel_pass"]=ok; rec["verdict"]="PASS" if ok else "FAIL"
    # stamp figure
    xi,yi=int(round(x)),int(round(y)); R=55
    sub=(arr[yi-R:yi+R+1,xi-R:xi+R+1] if not swap else arr[xi-R:xi+R+1,yi-R:yi+R+1]).astype(float)-mm["sky"]
    fig,ax=plt.subplots(figsize=(3.4,3.4))
    peak=np.nanpercentile(sub,99.9) if np.isfinite(sub).any() else 1.0
    ax.imshow(np.arcsinh(np.clip(sub,None,None)/max(peak*0.05,1e-9)),origin="lower",cmap="viridis")
    ax.plot(R,R,"r+",ms=12); ax.set_title(f"{exp} det{det} g={mm['growth']:.2f}/{gstar:.2f} off={mm['centroid_off_arcsec']:.2f} {'PASS' if ok else 'FAIL'}",fontsize=8); ax.set_xticks([]); ax.set_yticks([])
    fig.suptitle(f"ra={cand.ra:.6f} dec={cand.dec:+.6f} {cand.xp_class} {cand.gaia_source_id}",fontsize=9)
    outp=str(OUT/"cutouts"/f"pix_{i:02d}.png"); fig.savefig(outp,dpi=110); plt.close(fig); rec["cutout"]=outp
    rows.append(rec); print(i,rec["verdict"],f"g={mm['growth']:.2f}/{gstar:.2f} off={mm['centroid_off_arcsec']:.2f} spike={p_spike} nb={len(nb)}",flush=True)
R=pd.DataFrame(rows); R.to_csv(OUT/"pixel_verdicts.csv",index=False)
print(R.verdict.value_counts().to_dict() if len(R) else "none",flush=True)
print("DONE09")
