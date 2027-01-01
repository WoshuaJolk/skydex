import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_k]="1"
# Pixel verification (RULES sec.6): cap 48 deduped COSMOS passers round-robin
# EXT/PT by colour significance; L2 cal ranged cutouts F062+F158 (needed
# stamps only, calcut caches nothing permanently here); adapted latent check
# on own cat1049 predecessor catalogues. Kepler: no stamps (sec.4/5).
import sys, glob, numpy as np, pandas as pd
sys.path.insert(0,"code/lmc")
import calcut
ROOT="the project root"; W=f"{ROOT}/work/muse_pndeep"; CAP=48
P=pd.read_parquet(f"{W}/passers_allcols.parquet")
print("deduped passers",len(P),P.tier.value_counts().to_dict() if len(P) else {},flush=True)
sel_idx=[]; pools={t:g.sort_values("sig",ascending=False) for t,g in P.groupby("tier")}
ptr={t:0 for t in pools}
while len(sel_idx)<CAP:
    prog=False
    for t in ("EXT","PT"):
        if t in pools and ptr[t]<len(pools[t]):
            sel_idx.append(pools[t].index[ptr[t]]); ptr[t]+=1; prog=True
            if len(sel_idx)>=CAP: break
    if not prog: break
SEL=P.loc[sel_idx].copy(); SEL.to_csv(f"{W}/pixel_selection.csv",index=False)
print("pixel-selected",len(SEL),SEL.tier.value_counts().to_dict() if len(SEL) else {},flush=True)
# predecessor timeline from own cat1049 (same-detector previous exposure by start)
expo=pd.read_csv(f"{ROOT}/data/index/exposures_1049.csv")
tstart={str(r.exp):str(r.start) for _,r in expo.iterrows()}
timeline={}
for p in glob.glob(f"{W}/cat1049/*.parquet"):
    b=p.split("/")[-1][:-8]  # exp_wfiDD_filt
    import re; m=re.match(r"(.*)_(wfi\d\d)_(f\d+)$",b)
    if m: timeline.setdefault(m.group(2),[]).append((tstart.get(m.group(1),""),m.group(1),m.group(3),p))
for d in timeline: timeline[d].sort()
cache={}
def pred_flux(det,t_now,ra,dec):
    lst=[x for x in timeline.get(det,[]) if x[0]<t_now]
    if not lst: return np.nan,"none"
    _,e0,f0,p0=lst[-1]
    if p0 not in cache:
        d=pd.read_parquet(p0,columns=["ra_psf","dec_psf","psf_flux"])
        cache[p0]=(d.ra_psf.values,d.dec_psf.values,d.psf_flux.values)
    ras,decs,fl=cache[p0]; c0=np.cos(np.radians(dec))
    dd=np.hypot((ras-ra)*c0,decs-dec)*3600; s=dd<0.66
    return (float(np.max(fl[s])) if s.any() else 0.0), f"{e0}_{f0}"
def calkey(exp,det,filt): return f"roman/public/1049/L2/{exp}_{det}_{filt}_cal.asdf"
rows=[]; cuts={}
fetched=[]
for n,r in SEL.iterrows():
    det=str(r.det158)
    filts=[("f062",str(r.exp062),str(r.det062),float(r.x062),float(r.y062),float(r.f062)),
           ("f158",str(r.exp158),det,float(r.x158),float(r.y158),float(r.f158))]
    row=dict(ra=float(r.ra),dec=float(r.dec),tier=str(r.tier),det=det,sig=float(r.sig),c=float(r.c),m158=float(r.m158))
    okall=True; lat_ok=True
    for filt,expfull,dj,xc,yc,fluxpass in filts:
        try:
            co=calcut.fetch_cutout(expfull,dj,int(round(xc)),int(round(yc)),half=15,want_dq=False,key=calkey(expfull,dj,filt))
            fetched.append(co.get("path",""))
            data=co["data"]; cen=data[12:19,12:19]
            yy,xx=np.mgrid[0:data.shape[0],0:data.shape[1]]
            ann=(np.hypot(xx-15,yy-15)>=10)&np.isfinite(data)
            bg=np.nanmedian(data[ann]); sd=np.nanstd(data[ann])
            pk=np.unravel_index(np.nanargmax(cen),cen.shape); peak=float(cen[pk])
            off=float(np.hypot(pk[1]+12-15,pk[0]+12-15)); snr=float((peak-bg)/sd) if sd>0 else np.nan
            row[f"snr_{filt}"]=snr; row[f"off_{filt}"]=off; row[f"peak_{filt}"]=peak
            good=(snr>=5)&(off<=3.0); okall=okall and bool(good)
            if filt=="f158": cuts[(n,filt)]=data
            print(f"pix {r.tier} {r.ra:.4f} {filt} snr={snr:.1f} off={off:.1f}",flush=True)
        except Exception as ex:
            row[f"snr_{filt}"]=np.nan; okall=False; print(f"pix FAIL {r.ra:.4f} {filt} {type(ex).__name__} {ex}",flush=True)
        try:
            bf,pf=pred_flux(dj,tstart.get(expfull,""),float(r.ra),float(r.dec))
            lat=1.2e-4*bf if np.isfinite(bf) else np.nan
            lp=bool(np.isfinite(lat) and lat<0.2*fluxpass)
            row[f"latent_pass_{filt}"]=lp; row[f"latent_flux_{filt}"]=float(lat); row[f"pred_file_{filt}"]=pf
            lat_ok=lat_ok and lp
        except Exception as ex:
            row[f"latent_pass_{filt}"]=False; lat_ok=False; print("latent fail",ex,flush=True)
    row["pixel_pass"]=bool(okall); row["latent_pass"]=bool(lat_ok); rows.append(row)
R=pd.DataFrame(rows); R.to_csv(f"{W}/pixel_checks.csv",index=False)
print("pixel pass",int(R.pixel_pass.sum()) if len(R) else 0,"of",len(R),"latent pass",int(R.latent_pass.sum()) if len(R) else 0,flush=True)
# delete fetched L2 cutouts after use (needed stamps only; montage below uses in-memory data)
import os as _os
for p in fetched:
    try:
        if p and _os.path.exists(p): _os.remove(p)
    except Exception: pass
print(f"deleted {len([p for p in fetched if p])} fetched cutout paths (best effort)",flush=True)
import matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
items=list(cuts.keys())[:12]
fig,axes=plt.subplots(3,4,figsize=(10,7.5)); axes=axes.ravel()
for j,(n,filt) in enumerate(items):
    ax=axes[j]; ax.axis("off"); data=cuts[(n,filt)]
    v=np.nanpercentile(data,[1,99.5]); ax.imshow(data,vmin=v[0],vmax=v[1],cmap="viridis",origin="lower")
    ax.plot(15,15,"r+",ms=8); rr=SEL.loc[n]
    ax.set_title(f"{rr.tier} {rr.ra:.4f} {rr.dec:+.4f}\n{rr.sig:.1f}sig {filt}",fontsize=7)
for ax in axes[len(items):]: ax.axis("off")
fig.tight_layout(); fig.savefig(f"{W}/pixel_montage.png",dpi=110)
print("DONE04",flush=True)
