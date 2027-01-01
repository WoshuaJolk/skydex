import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import sys, glob, numpy as np, pandas as pd
sys.path.insert(0,"code/muse_cosmcompact"); import photlib
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
os.makedirs("work/muse_cosmcompact/stamps",exist_ok=True)
df=pd.read_csv("work/muse_cosmcompact/groups_E21.csv")
prim=df.sort_values(["Dmax","C1range","ra_cen"],kind="mergesort").reset_index(drop=True)
print("primary E21 groups",len(prim),flush=True)
CAP=40
SEL=prim.head(CAP).copy(); SEL["sysidx"]=range(len(SEL))
SEL.to_csv("work/muse_cosmcompact/pixel_ranked_subset.csv",index=False)
meta=pd.read_csv("work/highz/cat/1049/meta_0.csv",dtype={"visit":str})
print("meta cols",list(meta.columns),flush=True)
def l3key(cell,filt):
    m=meta[(meta.cell==cell)&(meta.filt.astype(str).str.lower()==filt)]
    if not len(m): return None,None
    # longest exposure visit for the cell/filter
    col="exptime" if "exptime" in m.columns else None
    row=m.iloc[int(np.argmax(m[col].values))] if col else m.iloc[0]
    key=row.key.replace("/L4/","/L3/").replace("_cat.parquet","_coadd.asdf")
    return key,row.visit
_cellcache={}
def corrected_xy(cell,visit,filt,ra,dec):
    """x/y of the detection in this cell/visit/filter catalogue nearest ra/dec (<=1as), else None."""
    if cell not in _cellcache:
        try: _cellcache[cell]=pd.read_parquet(f"work/highz/cat/1049/{cell}.parquet",columns=["ra","dec","x_centroid","y_centroid","visit","filt"])
        except Exception: _cellcache[cell]=None
    d=_cellcache[cell]
    if d is None: return None
    m=d[(d.visit.astype(str)==str(visit))&(d.filt.astype(str).str.lower()==filt)]
    if not len(m): return None
    th=3600*np.hypot((m.ra.values-ra)*np.cos(np.radians(m.dec.values)),m.dec.values-dec)
    j=int(np.argmin(th))
    if th[j]>1.0: return None
    return float(m.x_centroid.values[j]),float(m.y_centroid.values[j]),float(th[j])
def ap_snr(stamp,cy,cx):
    yy,xx=np.mgrid[0:stamp.shape[0],0:stamp.shape[1]]; rr=np.hypot(yy-cy,xx-cx)
    ann=(rr>10)&(rr<=25)
    if ann.sum()<20 or not np.isfinite(stamp[ann]).any(): return np.nan,np.nan
    bg=float(np.nanmedian(stamp[ann])); noise=float(1.4826*np.nanmedian(np.abs(stamp[ann]-bg)))
    apmask=rr<=5; ap=float(np.nansum(stamp[apmask]))
    snr=(ap-bg*apmask.sum())/(noise*np.sqrt(apmask.sum())) if noise>0 else np.nan
    sub=stamp[max(cy-3,0):cy+4,max(cx-3,0):cx+4]
    if np.isfinite(sub).any():
        iy,ix=np.unravel_index(np.nanargmax(sub),sub.shape); off=float(np.hypot(iy+max(cy-3,0)-cy,ix+max(cx-3,0)-cx))
    else: off=np.nan
    return off,snr
def split(s): return [x for x in str(s).split(";")]
rows=[]; panels=[]
for si,rrow in SEL.iterrows():
    ras=[float(x) for x in split(rrow.member_ra)]; decs=[float(x) for x in split(rrow.member_dec)]
    mags=[float(x) for x in split(rrow.member_mag)]; c1s=[float(x) for x in split(rrow.member_C1)]
    cells=split(rrow.member_cell); xs=[float(x) for x in split(rrow.member_x)]; ys=[float(x) for x in split(rrow.member_y)]
    n158s=split(rrow.member_n158)
    mems=list(range(len(ras)))
    print(si,len(mems),cells,flush=True)
    for j in mems:
        key,visit=l3key(cells[j],"f158")
        rec=dict(sysidx=int(si),mid=j,ra=ras[j],dec=decs[j],cell=cells[j],x=xs[j],y=ys[j],m158=mags[j],C1=c1s[j],n158=int(float(n158s[j])),l3key=key,visit=visit,
                 latent="NOT_APPLICABLE" if int(float(n158s[j]))>=2 else "NOT_CHECKED")
        corr=corrected_xy(cells[j],visit,"f158",ras[j],decs[j]) if key else None
        if corr: rec.update(x_used=corr[0],y_used=corr[1],cat_match_as=corr[2])
        else: rec.update(x_used=xs[j],y_used=ys[j],cat_match_as=np.nan,note="no same-visit catalogue row<1as; used nearest-any-visit x/y")
        if key:
            try:
                cut,x0,y0=photlib.cutout(key,float(rec["x_used"]),float(rec["y_used"]),30)
                cy,cx=cut.shape[0]//2,cut.shape[1]//2
                off,snr=ap_snr(cut,cy,cx); rec.update(peak_offset_px=off,aperture_snr_r5=snr,stamp_finite_frac=float(np.isfinite(cut).mean()))
            except Exception as e: rec.update(note=f"fetch fail {e}")
        rows.append(rec)
    fig,axes=plt.subplots(1,2,figsize=(8,4))
    for ax,filt in zip(axes,["f158","f062"]):
        key,visit=l3key(cells[0],filt)
        if key is None: ax.set_title(f"{filt} no key"); ax.axis("off"); continue
        try:
            same=[j for j in mems if cells[j]==cells[0]]
            pxy={}
            for j in same:
                cxy=corrected_xy(cells[j],visit,filt,ras[j],decs[j]); pxy[j]=(cxy[0],cxy[1]) if cxy else (xs[j],ys[j])
            xsame=np.array([pxy[j][0] for j in same]); ysame=np.array([pxy[j][1] for j in same])
            half=int(np.clip(max(xsame.max()-xsame.min(),ysame.max()-ysame.min())/2+25,45,150))
            cut,x0,y0=photlib.cutout(key,float(xsame.mean()),float(ysame.mean()),half)
            v=np.nanpercentile(cut,[1,99.5]); ax.imshow(cut,vmin=v[0],vmax=v[1],cmap="viridis",origin="lower")
            for j in same: ax.plot([pxy[j][0]-x0],[pxy[j][1]-y0],"r+",ms=11)
            ax.set_title(f"{filt} cell {cells[0]} half{half}px",fontsize=8); ax.set_xticks([]); ax.set_yticks([])
        except Exception as e: ax.set_title(f"{filt} FAIL {e}"); ax.axis("off")
    fig.suptitle(f"grp{int(si)} N={len(mems)} Dmax {float(rrow.Dmax):.2f}as cells {cells}",fontsize=8)
    fig.tight_layout(); fn=f"work/muse_cosmcompact/stamps/grp{int(si):02d}.png"; fig.savefig(fn,dpi=110); plt.close(fig); panels.append(fn)
Q=pd.DataFrame(rows); Q.to_csv("work/muse_cosmcompact/pixel_quant.csv",index=False)
print(Q.to_string(index=False)); print("panels",panels)
if panels:
    n=len(panels); ncols=5; nrows=int(np.ceil(n/ncols))
    fig,axes=plt.subplots(nrows,ncols,figsize=(20,3.2*nrows)); axes=np.array(axes).ravel()
    for ax,fn in zip(axes,panels):
        import matplotlib.image as mpimg; ax.imshow(mpimg.imread(fn)); ax.set_xticks([]); ax.set_title(fn.split("/")[-1],fontsize=8)
    for ax in axes[len(panels):]: ax.axis("off")
    fig.tight_layout(); fig.savefig("work/muse_cosmcompact/pixel_montage.png",dpi=100); plt.close(fig)
print("montage saved")
