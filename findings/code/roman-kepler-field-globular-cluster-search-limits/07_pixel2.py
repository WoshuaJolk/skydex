import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import warnings, re, numpy as np, pandas as pd, requests
warnings.simplefilter("ignore")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
UA={"User-Agent":"python-requests muse_kepgc"}; B="https://stpubdata.s3.amazonaws.com/"
import sys; sys.path.insert(0,"code/muse_kepgc"); import l3io
# footprint -> visit for a position
F=pd.read_csv("work/pm/kepler1087/footprint_det.csv")
E=pd.read_csv("work/exoplanet/kepler/exposures_1087.csv"); exp2visit=dict(zip(E.exp,E.visit_id.astype(str)))
def visits_covering(ra,dec):
    # point in quad (sign sum, pm38 method) in ra/dec approx locally (fine for 0.3deg quads at dec~45 after cos scaling)
    x=np.array([F[f"ra{i}"].values for i in range(1,5)]).T*np.cos(np.radians(dec)); y=np.array([F[f"dec{i}"].values for i in range(1,5)]).T
    px,py=ra*np.cos(np.radians(dec)),dec; s=np.zeros(len(F),int)
    for a in range(4):
        b=(a+1)%4; s+=np.sign((x[:,b]-x[:,a])*(py-y[:,a])-(y[:,b]-y[:,a])*(px-x[:,a])).astype(int)
    inside=np.abs(s)==4
    vs=sorted(set(exp2visit.get(e,"") for e in F.exp.values[inside]))
    return [v for v in vs if v]
# L3 keys by visit segment
from collections import defaultdict
byvisit=defaultdict(list)
for l in open("data/index/keys.tsv"):
    k=l.split("\t")[0]
    if "/1087/L3/" in k and k.endswith("_f146_coadd.asdf"):
        m=re.search(r"_p_v(\d+)_\w+_f146_coadd",k)
        if m: byvisit[m.group(1)[-14:]].append(k)
print("visits with L3 cells:",len(byvisit),flush=True)
def find_cell(ra,dec):
    vs=visits_covering(ra,dec)
    print(f" visits covering ({ra:.3f},{dec:.3f}): {vs[:4]}",flush=True)
    for v in vs[:3]:
        seg=v[-14:]; keys=byvisit.get(seg,[])
        for key in keys:
            try:
                ytxt,offs,fb,size=l3io.header(key)
            except Exception: continue
            m=re.search(r"centered at ra:\s*([\d.]+)\s+dec\s*([\d.]+)",ytxt)
            if not m: continue
            cra,cdec=float(m.group(1)),float(m.group(2))
            if abs(cra-ra)<0.06 and abs(cdec-dec)<0.06:
                return key,cra,cdec,seg
    return None,None,None,None
def sky_to_pix(wcs,ra,dec):
    # try several gwcs/astropy APIs; verify by round trip with pixel->sky call
    tries=[]
    for name,fn in [("world_to_pixel_values",lambda: wcs.world_to_pixel_values(ra,dec)),
                    ("sky_to_pixel",lambda: wcs.sky_to_pixel(ra,dec)),
                    ("invert_call",lambda: wcs.invert()(ra,dec))]:
        try:
            out=fn(); px,py=float(out[0]),float(out[1]); tries.append((name,px,py))
        except Exception as e:
            tries.append((name,None,repr(e)[:80]))
    for name,px,py in tries:
        if px is None: continue
        try:
            back=wcs(px,py); bra,bdec=float(back[0]),float(back[1])
            if abs(bra-ra)<0.001 and abs(bdec-dec)<0.001: return px,py,name
        except Exception: pass
    return None,None,str(tries)[:200]
Cand=pd.read_csv("work/muse_kepgc/results/candidates_exact.csv")
S=pd.read_parquet("work/muse_kepgc/sample/point.parquet")
from scipy.spatial import cKDTree
tree=cKDTree(np.c_[S.x.values,S.y.values])
targets=["KEPGC-01","KEPGC-02","KEPGC-03","KEPGC-04"]
rows=[]; os.makedirs("work/muse_kepgc/pixel",exist_ok=True); tmp="work/muse_kepgc/pixel/_tmp_cell.asdf"
for cid in targets:
    r=Cand[Cand.cand_id==cid].iloc[0]; rec=dict(cand_id=cid,ra=float(r.ra),dec=float(r.dec))
    key,cra,cdec,seg=find_cell(float(r.ra),float(r.dec))
    rec.update(cell_key=key,cell_centre_ra=cra,cell_centre_dec=cdec,visit_seg=seg)
    if key is None:
        rec["status"]="no L3 cell found by header scan"; rows.append(rec); print(rec,flush=True); continue
    try:
        resp=requests.get(B+key,headers=UA,timeout=600); resp.raise_for_status()
        open(tmp,"wb").write(resp.content); rec["downloaded_MB"]=round(len(resp.content)/1e6,1)
        import asdf
        with asdf.open(tmp) as af:
            rom=af["roman"]; wcs=rom.meta.wcs; data=np.asarray(rom.data)
            px,py,how=sky_to_pix(wcs,float(r.ra),float(r.dec))
            if px is None:
                rec["status"]=f"sky->pix failed: {how}"; rows.append(rec); print(rec,flush=True); continue
            xi,yi=int(round(px)),int(round(py)); half=150
            st=data[max(yi-half,0):yi+half+1, max(xi-half,0):xi+half+1]
            rec.update(status="ok",pix_method=how,pix_x=xi,pix_y=yi,img_shape=list(data.shape),stamp_shape=list(st.shape))
            idx=np.array(tree.query_ball_point([r.x,r.y],180.0),int)
            if len(idx):
                bidx=idx[np.argmin(S.mag.values[idx])]
                bx,by,bhow=sky_to_pix(wcs,float(S.ra.values[bidx]),float(S.dec.values[bidx]))
                if bx is not None:
                    bxi,byi=int(round(bx)),int(round(by)); bst=data[max(byi-15,0):byi+16, max(bxi-15,0):bxi+16]
                    if bst.size:
                        pk=np.unravel_index(np.nanargmax(bst),bst.shape)
                        rec.update(brightest_member_mag=float(S.mag.values[bidx]),brightest_peak_dx=int(pk[1]-15),brightest_peak_dy=int(pk[0]-15))
            fig,ax=plt.subplots(figsize=(3.4,3.4)); lo,hi=np.nanpercentile(st,[5,99.5])
            ax.imshow(st,vmin=lo,vmax=hi,cmap="inferno",origin="lower")
            ax.plot(st.shape[1]//2,st.shape[0]//2,"+",color="cyan",ms=10,mew=1.5); ax.axis("off"); ax.set_title(f"{cid} centre stamp",fontsize=8)
            fn=f"work/muse_kepgc/pixel/{cid}_centre.png"; fig.savefig(fn,dpi=110,bbox_inches="tight"); plt.close(fig); rec["figure"]=fn
    except Exception as e:
        rec["status"]="FAILED "+repr(e)[:200]
    finally:
        if os.path.exists(tmp): os.remove(tmp)
    rows.append(rec); print(rec,flush=True)
R=pd.DataFrame(rows); R.to_csv("work/muse_kepgc/results/pixel_checks.csv",index=False)
print(R.to_string(index=False)); print("done")
