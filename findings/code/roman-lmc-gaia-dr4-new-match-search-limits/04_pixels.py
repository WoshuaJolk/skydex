import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# Pixel check (C7) for claimed subset only: objects passing C1-C4 + C5(not
# already dispositioned) + C6(no Skydex <2as). Top-20 by plx_snr if more
# (frozen truncation). Method: muse_romanredorphan 05_pixels_lmc adapted:
# 1006 L2 cal cutouts F062/F158/F184/F213, peak S/N>=5 central 7x7, peak
# <=3px, catalogue match <1arcsec; earliest-exposure adapted latent record.
import sys, re, json, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
sys.path.insert(0,"code/muse_lmcdr4new")
from common import read_remote_parquet_columns
import calcut
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W="work/muse_lmcdr4new"
fg=pd.read_csv(W+"/fg_candidates_full.csv",dtype={"dr4_id":np.int64})
# C5/C6 filters (fg_candidates_full carries dedupe cols merged in 03)
sel=fg.copy()
if "implausible" in sel:
    sel=sel[~sel.implausible.astype(bool)]
if "in_lmcpm_finalist" in sel:
    sel=sel[~sel.in_lmcpm_finalist.astype(bool)]
if "in_varlmc_ranked" in sel:
    sel=sel[~sel.in_varlmc_ranked.astype(bool)]
if "skydex_min_sep" in sel:
    sel=sel[~(sel.skydex_min_sep<2.0)]
sel=sel.sort_values(["plx_snr","dr4_id"],ascending=[False,True]).head(20)
print("pixel subset n=",len(sel),flush=True)
if len(sel)==0:
    pd.DataFrame(columns=["sid"]).to_csv(W+"/pixel_log.csv",index=False)
    print("PIXELS DONE (empty subset)"); raise SystemExit
ch={}
for tok in open("work/muse_lmcbe/chosen_pointing.txt").read().split():
    if "=" in tok:
        k,v=tok.split("=",1); ch[k]=v
VIS,IDX=ch["vis"],ch["idx"]; print("pointing",VIS,IDX,flush=True)
catkeys={}; calkeys={}
for line in open("data/index/keys.tsv"):
    if "public/1006/L4/" in line and "_cat.parquet" in line:
        m=re.search(r"r01006(\d{8})(\d{3})(\d{3})_\d{4}_wfi(\d\d)_(f\d+)_cat",line)
        if m and m.group(1)==VIS and m.group(3)==IDX:
            k,_,sz=line.rstrip("\n").split("\t"); catkeys[(m.group(4),m.group(5))]=(k,int(sz))
    if "public/1006/L2/" in line and "_cal.asdf" in line:
        m=re.search(r"r01006(\d{8})(\d{3})(\d{3})_\d{4}_wfi(\d\d)_(f\d+)_cal",line)
        if m and m.group(1)==VIS and m.group(3)==IDX:
            calkeys[(m.group(4),m.group(5))]=line.rstrip("\n").split("\t")[0]
print("catkeys",len(catkeys),"calkeys",len(calkeys),flush=True)
times=json.load(open("work/muse_lmcbe/exposure_times.json"))
FILTS=["f062","f158","f184","f213"]
srcpos={}
def src_xy(det,filt,ra,dec):
    kk=(det,filt)
    if kk not in srcpos:
        k,sz=catkeys[kk]
        c,_,_=read_remote_parquet_columns(k,sz,["ra","dec","x_psf","y_psf"])
        srcpos[kk]=(c["ra"],c["dec"],c["x_psf"],c["y_psf"])
    ras,decs,xs,ys=srcpos[kk]
    xy=np.c_[(ras-ra)*np.cos(np.radians(dec)),decs-dec]*3600
    i=int(np.argmin(np.hypot(xy[:,0],xy[:,1])))
    return xs[i],ys[i],float(np.hypot(xy[i,0],xy[i,1]))
def find_det(ra,dec):
    # 1006 pointing detector by direct search in F158 cats (matched_all det
    # is the 1018 detector; using it gave 100-420 arcsec catalogue seps).
    best=None
    for dd in [f"{i:02d}" for i in range(1,19)]:
        if (dd,"f158") not in catkeys: continue
        try:
            _,_,sep=src_xy(dd,"f158",ra,dec)
        except Exception:
            continue
        if best is None or sep<best[1]: best=(dd,sep)
    return best
rows=[]; cuts={}
for _,r in sel.iterrows():
    fdet=find_det(float(r.ra),float(r.dec))
    det=fdet[0] if fdet else f"{int(str(r.det).replace('wfi','')):02d}"
    print(int(r.sid),"det1006",det,"catsep",fdet[1] if fdet else None,"matched_det",r.det,flush=True)
    row=dict(sid=int(r.sid),dr4_id=int(r.dr4_id),det=det,ra=float(r.ra),dec=float(r.dec))
    okall=True
    for f in FILTS:
        try:
            xc,yc,sep=src_xy(det,f,float(r.ra),float(r.dec))
            co=calcut.fetch_cutout(None,f"wfi{det}",int(round(xc)),int(round(yc)),half=15,key=calkeys[(det,f)])
            data=co["data"]
            cen=data[12:19,12:19]; yy,xx=np.mgrid[0:data.shape[0],0:data.shape[1]]
            ann=(np.hypot(xx-15,yy-15)>=10)&(np.isfinite(data))
            bg=np.nanmedian(data[ann]); sd=np.nanstd(data[ann])
            peak=np.nanmax(cen); pk=np.unravel_index(np.nanargmax(cen),cen.shape)
            off=np.hypot(pk[1]+12-15,pk[0]+12-15)
            snr=(peak-bg)/sd if sd>0 else np.nan
            row[f"snr_{f}"]=float(snr); row[f"off_{f}"]=float(off); row[f"catsep_{f}"]=float(sep)
            cuts[(int(r.sid),f)]=data
            okall=okall and bool((snr>=5)&(off<=3.0)&(sep<1.0))
            print(int(r.sid),f,f"snr={snr:.1f} off={off:.1f}px sep={sep:.2f}",flush=True)
        except Exception as ex:
            row[f"snr_{f}"]=np.nan; okall=False
            print(int(r.sid),f,"FAIL",repr(ex)[:120],flush=True)
    det_times={f2:times.get(f"wfi{det}_{f2}","") for f2 in ["f062","f087","f106","f129","f146","f158","f184","f213"]}
    early=min((v,k) for k,v in det_times.items() if v)
    ef=early[1].replace("wfi"+det+"_","")
    esn=float(r[f"sn_{ef}"]) if f"sn_{ef}" in r else np.nan
    row["earliest_filt"]=ef; row["earliest_sn"]=esn; row["latent_adapted_pass"]=bool(esn>=5)
    row["pixel_pass"]=bool(okall)
    rows.append(row)
R=pd.DataFrame(rows); R.to_csv(W+"/pixel_log.csv",index=False)
print(R.to_string(index=False),flush=True)
os.makedirs(W+"/pixel",exist_ok=True)
for _,r in sel.iterrows():
    fig,axes=plt.subplots(1,len(FILTS),figsize=(2.6*len(FILTS),2.8))
    for ax,f in zip(axes,FILTS):
        ax.axis("off"); ax.set_title(f,fontsize=9)
        if (int(r.sid),f) in cuts:
            data=cuts[(int(r.sid),f)]
            v=np.nanpercentile(data,[1,99.5]); ax.imshow(data,vmin=v[0],vmax=v[1],cmap="gray_r",origin="lower")
            ax.plot(15,15,"r+",ms=8)
    fig.suptitle(f"LMC sid {int(r.sid)} F158={r.m_f158:.2f}",fontsize=10)
    fig.savefig(f"{W}/pixel/sid{int(r.sid)}.png",dpi=100,bbox_inches="tight"); plt.close(fig)
print("PIXELS DONE pass",int(R.pixel_pass.sum()) if len(R) else 0,"of",len(R),flush=True)
