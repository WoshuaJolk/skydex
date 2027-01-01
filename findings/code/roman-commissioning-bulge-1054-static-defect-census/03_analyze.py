import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, glob, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_bulgehotpixels")+os.sep
H=Wd=4088
def countmap(ylist,xlist):
    m=np.zeros((H,H),dtype=np.uint8)
    if len(ylist): m[np.asarray(ylist),np.asarray(xlist)]+=1
    return m
def main():
    files=sorted(glob.glob(W+"chunks/*.npz"))
    print("chunks",len(files),flush=True)
    if len(files)!=108:
        print("WARNING expected 108 chunks, got",len(files),flush=True)
    bydet={}
    for f in files:
        z=np.load(f); d=int(z["det"]); bydet.setdefault(d,[]).append((f,z))
    per_detexp=[]; det_rows=[]; sub_rows={}
    static_by_det={}
    for d in range(1,19):
        lst=sorted(bydet.get(d,[]),key=lambda t:str(t[1]["exp"]))
        if len(lst)!=6:
            print("det",d,"n_exp",len(lst),flush=True)
        ss=np.zeros((H,H),dtype=np.uint8); seed=np.zeros((H,H),dtype=np.uint8); iss=np.zeros((H,H),dtype=np.uint8)
        hw=np.zeros((H,H),dtype=np.uint8); dn=np.zeros((H,H),dtype=np.uint8); jm=np.zeros((H,H),dtype=np.uint8)
        for f,z in lst:
            ss+=countmap(z["sharpseed_y"],z["sharpseed_x"]); seed+=countmap(z["seed_y"],z["seed_x"]); iss+=countmap(z["invsharpseed_y"],z["invsharpseed_x"])
            hw+=countmap(z["hw_y"],z["hw_x"]); dn+=countmap(z["dn_y"],z["dn_x"]); jm+=countmap(z["jm_y"],z["jm_x"])
        static=(ss>=3); static_by_det[d]=static
        np.savez_compressed(W+f"static_det{d:02d}.npz",ss=ss,seed=seed,iss=iss,hw=hw,dn=dn,jm=jm)
        hw_any=(hw>=1); dn_static=(dn>=3); excl=static|hw_any|dn_static
        def frac(mask_num,den):
            return float(mask_num.sum()/den) if den else float("nan")
        n_static=int(static.sum()); n_hwany=int(hw_any.sum()); n_dnstat=int(dn_static.sum())
        det_rows.append(dict(det=d,n_exp=len(lst),
            static_ge2=int((ss>=2).sum()),static_ge3=n_static,static_ge4=int((ss>=4).sum()),static_6=int((ss>=6).sum()),
            classic_ge3=int((seed>=3).sum()),invstatic_ge3=int((iss>=3).sum()),
            hw_any=n_hwany,hw_ge3=int((hw>=3).sum()),dn_any=int((dn>=1).sum()),dn_ge3=n_dnstat,
            static_and_hwany=int((static&hw_any).sum()),static_and_hwge3=int((static&(hw>=3)).sum()),
            static_and_dnany=int((static&(dn>=1)).sum()),static_and_dnstat=int((static&dn_static).sum()),
            static_and_jumpany=int((static&(jm>=1)).sum()),excl_union=int(excl.sum()),
            frac_hwany_given_static=frac(static&hw_any,n_static),frac_static_given_hwany=frac(static&hw_any,n_hwany),
            frac_dnstat_given_static=frac(static&dn_static,n_static),frac_static_given_dnstat=frac(static&dn_static,n_dnstat)))
        # shifted coincidence control: roll sharp-seed count map? Roll each exposure seed map by (+137,-89) then >=3.
        # Equivalent: roll the summed ss map is wrong (counts move together). Recompute from per-exp lists with roll.
        ss_shift=np.zeros((H,H),dtype=np.uint8)
        for kk,(f,z) in enumerate(lst):
            # Amendment A1 (2026-12-13, kurn rerun): roll exposure kk by
            # (kk+1)*(+137,-89) px, a DIFFERENT roll per exposure. Rolling
            # every exposure by the same vector merely translates the
            # static set (first implementation; shifted==headline counts,
            # detected before staging, no headline used it).
            yy=(np.asarray(z["sharpseed_y"])+(kk+1)*137)%H; xx=(np.asarray(z["sharpseed_x"])-(kk+1)*89)%H
            ss_shift[yy,xx]+=1
        det_rows[-1]["shifted_static_ge3"]=int((ss_shift>=3).sum())
        # per detector-exposure rows + cluster classifications
        for f,z in lst:
            sf=int(z["sf"]); exp=str(z["exp"])
            def clean_count(pre):
                starts=z[pre+"_pix_start"]; py=z[pre+"_pix_y"]; px=z[pre+"_pix_x"]; ny=z[pre+"_y"]; nx=z[pre+"_x"]
                n=len(ny); keep=np.ones(n,bool); at_static=np.zeros(n,bool); at_hw=np.zeros(n,bool)
                for i in range(n):
                    a,b=int(starts[i]),int(starts[i+1])
                    if b>a:
                        if excl[py[a:b],px[a:b]].any(): keep[i]=False
                        if static[py[a:b],px[a:b]].any(): at_static[i]=True
                        if hw_any[py[a:b],px[a:b]].any(): at_hw[i]=True
                return keep,at_static,at_hw
            kr,atst_r,athw_r=clean_count("r"); ki,_,_=clean_count("i")
            jump_any_r=z["r_dq_any_jump"][np.arange(len(z["r_y"]))] if len(z["r_y"]) else np.array([],int)
            row=dict(exp=exp,sf=sf,det=d,n_real_raw=int(z["n_real"]),n_inv_raw=int(z["n_inv"]),
                n_sharpseed=int(len(z["sharpseed_y"])),n_seed=int(len(z["seed_y"])),n_invsharpseed=int(len(z["invsharpseed_y"])),
                hw_thisexp=int(len(z["hw_y"])),dn_thisexp=int(len(z["dn_y"])),
                n_real_at_static=int(atst_r.sum()),n_real_at_hwany=int(athw_r.sum()),
                n_real_clean=int(kr.sum()),n_inv_clean=int(ki.sum()),
                n_real_jumpany=int(jump_any_r.sum()) if len(jump_any_r) else 0,
                valid_count=int(z["valid_count"]),excl_union=int(excl.sum()),exptime=float(z["exptime"]))
            per_detexp.append(row)
            s=sub_rows.setdefault(sf,dict(sf=sf,exps=[]))
            if exp not in s["exps"]: s["exps"].append(exp)
            for k in ["n_real_raw","n_inv_raw","n_sharpseed","n_seed","n_invsharpseed","n_real_at_static","n_real_at_hwany","n_real_clean","n_inv_clean","n_real_jumpany"]:
                s[k]=s.get(k,0)+int(row[k])
    D=pd.DataFrame(det_rows); D.to_csv(W+"per_detector.csv",index=False)
    E=pd.DataFrame(per_detexp); E.to_csv(W+"per_detexp.csv",index=False)
    S=pd.DataFrame([v for k,v in sorted(sub_rows.items())]).copy()
    S["exps"]=[";".join(v) for v in S["exps"]]
    S.to_csv(W+"per_subfield.csv",index=False)
    # pooled summaries
    pooled={c:int(D[c].sum()) for c in ["static_ge2","static_ge3","static_ge4","static_6","classic_ge3","invstatic_ge3","shifted_static_ge3","hw_any","hw_ge3","dn_ge3","static_and_hwany","static_and_hwge3","static_and_dnstat","excl_union"]}
    pooled["frac_hwany_given_static"]=pooled["static_and_hwany"]/max(pooled["static_ge3"],1)
    pooled["frac_static_given_hwany"]=pooled["static_and_hwany"]/max(pooled["hw_any"],1)
    pooled["frac_hwge3_given_static"]=pooled["static_and_hwge3"]/max(pooled["static_ge3"],1)
    pooled["frac_dnstat_given_static"]=pooled["static_and_dnstat"]/max(pooled["static_ge3"],1)
    pooled["frac_static_given_dnstat"]=pooled["static_and_dnstat"]/max(pooled["dn_ge3"],1)
    # clean rate pooled
    area_pix=float((E.valid_count-E.excl_union).sum()); pixsec=area_pix*float(E.exptime.iloc[0]) if len(E) else 0.0
    net_clean=int(E.n_real_clean.sum()-E.n_inv_clean.sum()); err_clean=float(np.sqrt(E.n_real_clean.sum()+E.n_inv_clean.sum()))
    pooled.update(dict(n_detexp=len(E),area_pix=area_pix,pixsec=pixsec,n_real_clean=int(E.n_real_clean.sum()),n_inv_clean=int(E.n_inv_clean.sum()),
                       net_clean=net_clean,clean_rate_per_1e6pixs=net_clean/pixsec*1e6 if pixsec else float("nan"),clean_rate_err=err_clean/pixsec*1e6 if pixsec else float("nan"),
                       n_real_raw=int(E.n_real_raw.sum()),n_inv_raw=int(E.n_inv_raw.sum()),n_real_at_static=int(E.n_real_at_static.sum()),
                       n_real_jumpany=int(E.n_real_jumpany.sum()),n_sharpseed_total=int(E.n_sharpseed.sum()),n_seed_total=int(E.n_seed.sum())))
    lines=["POOLED (bulge 1054 only)"]
    for k,v in pooled.items(): lines.append(f"{k}={v}")
    lines.append("PER DETECTOR (det static_ge3 per1e6 classic_ge3 shifted_ge3 hw_any overlap frac_hw_given_static frac_static_given_hw)")
    for _,r in D.iterrows(): lines.append(f"det{int(r.det):02d} static={int(r.static_ge3)} per1e6={int(r.static_ge3)/4088**2*1e6:.2f} ge2={int(r.static_ge2)} ge4={int(r.static_ge4)} all6={int(r.static_6)} classic={int(r.classic_ge3)} invstatic={int(r.invstatic_ge3)} shifted={int(r.shifted_static_ge3)} hw_any={int(r.hw_any)} dn_ge3={int(r.dn_ge3)} ov_hw={int(r.static_and_hwany)} f_hw|st={r.frac_hwany_given_static:.3f} f_st|hw={r.frac_static_given_hwany:.3f} f_dnstat|st={r.frac_dnstat_given_static:.3f}")
    lines.append("PER SUBFIELD (sf exp n_real_raw n_at_static n_at_hwany n_jumpany n_clean n_inv_clean sharpseed seed)")
    for _,r in S.iterrows(): lines.append(f"sf{int(r.sf)} {r.exps} raw={int(r.n_real_raw)} at_static={int(r.n_real_at_static)} at_hw={int(r.n_real_at_hwany)} jumpany={int(r.n_real_jumpany)} clean={int(r.n_real_clean)} invclean={int(r.n_inv_clean)} sharpseed={int(r.n_sharpseed)} seed={int(r.n_seed)} invsharpseed={int(r.n_invsharpseed)}")
    open(W+"summary_numbers.txt","w").write("\n".join(lines)+"\n")
    print("\n".join(lines),flush=True)
    D.to_csv(W+"per_detector.csv",index=False)
    print("ANALYZE DONE",flush=True)
if __name__=="__main__": main()
