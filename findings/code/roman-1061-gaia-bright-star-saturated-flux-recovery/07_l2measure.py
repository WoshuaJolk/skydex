import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import json, sys, time
sys.path.insert(0,"code/muse_1061brightflux")
import numpy as np, pandas as pd
import calcut
from growthlib import measure_stamp
W="work/muse_1061brightflux"; RES=f"{W}/results"; ST=f"{W}/stamps"
os.makedirs(ST,exist_ok=True); t0=time.time()
RADII=[2,4,7.3298,12,20,30,45,65,85]
def key_for(exp,det,filt):
    return f"roman/public/1061/L2/{exp}_wfi{int(det):02d}_{filt.lower()}_cal.asdf"
def measure_one(exp,det,filt,xc,yc,half):
    cu=calcut.fetch_cutout(key_for(exp,det,filt),float(xc),float(yc),half=half)
    data=cu["data"].astype(float)*cu["njy_per_dn"]; dq=cu["dq"]
    px=float(xc)-cu["x0"]; py=float(yc)-cu["y0"]
    ann=(70,85) if half>=90 else ((25,38) if half<=45 else (30,42))
    m=measure_stamp(data,dq,px,py,RADII,ann[0],ann[1])
    return cu,data,dq,px,py,m

def row_from(selrow,exp,det,filt,xc,yc,m,tag,sample):
    r=dict(source_id=str(selrow.source_id),sample=sample,tag=tag,filt=filt,exp=str(exp),det=int(det),
           G=float(selrow.G),bp_rp=float(selrow.bp_rp),ra_p=float(selrow.ra_p),dec_p=float(selrow.dec_p),
           x=float(xc),y=float(yc),magpred=float(selrow.magpred),fluxpred=float(selrow.fluxpred),
           colextrap=bool(selrow.colextrap),isolated=bool(selrow.isolated),nn1_sep=float(selrow.nn1_sep),
           bkg=float(m["bkg"]),ann_n=int(m["ann_n"]),peak20=float(m["peak20"]),
           dq_sat_r366=int(m.get("dq_sat_r366",np.nan)),dq_sat_r733=int(m.get("dq_sat_r733",np.nan)),
           dq_sat_r20=int(m.get("dq_sat_r20",np.nan)),dq_dnu_r20=int(m.get("dq_dnu_r20",np.nan)))
    for rad in RADII:
        r[f"F_r{rad:g}"]=float(m["circ"].get(float(rad),np.nan))
    for L in (10,25,50,85):
        r[f"F_rectY{L}"]=float(m["rectY"].get(float(L),np.nan))
        r[f"F_rectX{L}"]=float(m["rectX"].get(float(L),np.nan))
        r[f"F_unionY{L}"]=float(m.get(f"unionY{L}",np.nan))
    return r

sel=pd.read_csv(f"{RES}/selection.csv",dtype={"source_id":str})
selc=pd.read_csv(f"{RES}/selection_controls.csv",dtype={"source_id":str}) if os.path.exists(f"{RES}/selection_controls.csv") else pd.DataFrame()
print("BM to measure",len(sel),"by",sel.groupby(["sample","filt"]).size().to_dict() if len(sel) else {},flush=True)
print("C to measure",len(selc),flush=True)
rows=[]; fails=[]
_done=set()
if os.path.exists(f"{RES}/l2_growth_partial.csv"):
    _p=pd.read_csv(f"{RES}/l2_growth_partial.csv",dtype={"source_id":str})
    rows=_p.to_dict("records"); _done=set(zip(_p.source_id.astype(str),_p.filt.astype(str),_p.tag.astype(str),_p["sample"].astype(str)))
    print("resume: loaded",len(rows),"partial rows",flush=True)
def do_measure(r,sample,tag,exp,det,xc,yc,half):
    if not (0<=float(xc)<=4087 and 0<=float(yc)<=4087):
        fails.append(dict(source_id=str(r.source_id),sample=sample,tag=tag,filt=str(r.filt),exp=str(exp),err="centre_outside_detector"))
        print("SKIP outside",r.source_id,sample,r.filt,float(xc),float(yc),flush=True); return None
    try:
        cu,data,dq,px,py,m=measure_one(exp,det,xc,yc,half) if False else measure_one(exp,det,r.filt,xc,yc,half)
    except Exception as e:
        fails.append(dict(source_id=str(r.source_id),sample=sample,tag=tag,filt=str(r.filt),exp=str(exp),err=repr(e)[:200]))
        print("FAIL",r.source_id,sample,r.filt,repr(e)[:120],flush=True); return None
    row=row_from(r,exp,det,r.filt,xc,yc,m,tag,sample); row["half"]=half
    # adaptive enlargement for B (frozen shape-only rule): largest complete radius still rising >5%
    if sample=="B" and half<150:
        # largest complete circ radius
        comp=[rad for rad in RADII if np.isfinite(m["circ"].get(float(rad),np.nan))]
        if len(comp)>=2:
            rmax=max(comp); rprev=sorted(comp)[-2]
            if m["circ"][float(rmax)]!=0 and (m["circ"][float(rmax)]-m["circ"][float(rprev)])>0.05*abs(m["circ"][float(rmax)]):
                try:
                    cu2,data2,dq2,px2,py2,m2=measure_one(exp,det,r.filt,xc,yc,150)
                    row=row_from(r,exp,det,r.filt,xc,yc,m2,tag,sample); row["half"]=150; row["enlarged"]=True
                    cu,data,dq,px,py,m=cu2,data2,dq2,px2,py2,m2
                except Exception as e:
                    row["enlarge_fail"]=repr(e)[:120]
    if sample=="B":
        np.savez_compressed(os.path.join(ST,f"{r.source_id}_{r.filt}_{tag}.npz"),
                            data=data.astype("f4"),dq=dq,x0=cu["x0"],y0=cu["y0"],px=px,py=py)
    return row

for i,r in sel.iterrows():
    half=90 if r["sample"]=="B" else 45
    if (str(r.source_id),str(r.filt),"rep",str(r["sample"])) not in _done:
        row=do_measure(r,str(r["sample"]),"rep",r.poly_exp,int(r.poly_det),float(r.poly_x),float(r.poly_y),half)
        if row: rows.append(row)
    if r["sample"]=="B" and str(r.filt)=="F158" and "rep158_exp" in r and pd.notna(r.get("rep158_exp")):
        if (str(r.source_id),str(r.filt),"rep158","B") not in _done:
            row2=do_measure(r,"B","rep158",r.rep158_exp,int(r.rep158_det),float(r.rep158_x),float(r.rep158_y),half)
            if row2: rows.append(row2)
    if len(rows)%10==0 and len(rows)>0:
        print("done rows",len(rows),"elapsed",round(time.time()-t0,1),flush=True)
        pd.DataFrame(rows).to_csv(f"{RES}/l2_growth_partial.csv",index=False)
for i,r in selc.iterrows():
    if (str(r.source_id),str(r.filt),"rep","C") in _done: continue
    row=do_measure(r,"C","rep",r.poly_exp,int(r.poly_det),float(r.poly_x),float(r.poly_y),40)
    if row: rows.append(row)
    if len(rows)%10==0 and len(rows)>0:
        pd.DataFrame(rows).to_csv(f"{RES}/l2_growth_partial.csv",index=False)
R=pd.DataFrame(rows); R.to_csv(f"{RES}/l2_growth.csv",index=False)
pd.DataFrame(fails).to_csv(f"{RES}/l2_growth_fails.csv",index=False)
# shifted-pixel controls for B rep measurements
sh=[]
brows=[x for x in rows if x.get("sample")=="B" and x.get("tag")=="rep"]
for x in brows:
    rsel=sel[(sel.source_id==x["source_id"])&(sel.filt==x["filt"])]
    if not len(rsel): continue
    r=rsel.iloc[0]
    for lab,dx,dy in (("yp182",0,182),("ym182",0,-182)):
        xs,ys=x["x"]+dx,x["y"]+dy
        if not (45<=xs<=4043 and 45<=ys<=4043): continue
        try:
            cu,data,dq,px,py,m=measure_one(x["exp"],x["det"],x["filt"],xs,ys,40)
            sh.append(dict(source_id=x["source_id"],filt=x["filt"],exp=x["exp"],det=x["det"],shift=lab,
                           F_r30=float(m["circ"].get(30.0,np.nan)),bkg=float(m["bkg"]),dq_sat_r733=int(m.get("dq_sat_r733",0))))
        except Exception as e:
            sh.append(dict(source_id=x["source_id"],filt=x["filt"],exp=x["exp"],det=x["det"],shift=lab,F_r30=np.nan,bkg=np.nan,dq_sat_r733=np.nan))
pd.DataFrame(sh).to_csv(f"{RES}/l2_shifted_controls.csv",index=False)
info=dict(n_rows=int(len(R)),n_fails=int(len(fails)),n_shifted=int(len(sh)),
          by_sample_tag={str(k):int(v) for k,v in R.groupby(["sample","tag"]).size().items()} if len(R) else {},
          elapsed_s=float(time.time()-t0))
json.dump(info,open(f"{RES}/l2_growth_counts.json","w"),indent=1)
print(json.dumps(info,indent=1),flush=True)
print("07 DONE",round(time.time()-t0,1),flush=True)
