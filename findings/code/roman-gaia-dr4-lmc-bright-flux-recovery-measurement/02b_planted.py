import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[k]="1"
import sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from est2 import totals
ROOT="the project root"; W=ROOT+"/work/muse_gaiadr4lmcbright/"
rng=np.random.default_rng(20261213)
yy,xx=np.mgrid[0:521,0:521]; rr=np.hypot(xx-260,yy-260)
rows=[]
for fn in sorted(os.listdir(W+"planted_bases")):
    if not fn.endswith(".npy"): continue
    base=np.load(W+"planted_bases/"+fn).astype(float)
    # replace central r<=25 (original control star) with annulus noise pixels
    ann=base[(rr>=100)&(rr<200)]
    ann=ann[np.isfinite(ann)]
    _med=float(np.median(ann)); _mad=float(1.4826*np.median(np.abs(ann-_med)))
    ann=ann[np.abs(ann-_med)<=3*max(_mad,1e-9)]
    clean=base.copy()
    sel=rr<=25
    clean[sel]=rng.choice(ann,size=int(sel.sum()))
    # planted Gaussian sigma1.6 total 1e7
    g=np.exp(-((xx-260.5)**2+(yy-260.5)**2)/(2*1.6**2)); g=g/g.sum()*1e7
    mask=np.zeros((521,521),bool)
    for variant in ("a_unsat","b_clipped_lost","c_clipped_redistributed"):
        st=clean+g.copy()
        if variant=="a_unsat":
            pass
        else:
            excess=np.clip(st-2e5,0,None); tot_ex=float(excess.sum())
            st=np.minimum(st,2e5)
            if variant=="c_clipped_redistributed":
                # redistribute half +x, half -x strips dy -2..2, offsets 9..200
                ncell=2*192*5
                for sgn in (1,-1):
                    for off in range(9,201):
                        for dy in range(-2,3):
                            x=260+sgn*off; y=260+dy
                            if 0<=x<521 and 0<=y<521: st[y,x]+=tot_ex/ ncell *1.0
                # note: each sign loop adds tot_ex/ncell per cell -> total added = tot_ex (2*192*5 cells * tot_ex/ncell)
        t=totals(st,mask)
        rows.append(dict(base=fn,variant=variant,injected=1e7,F_tot=t["F_tot"],F100=t["F100"],frac=t["F_tot"]/1e7,
                         frac100=t["F100"]/1e7,F_rec=t["F_rec"],frac_rec=t["F_rec"]/1e7,
                         frac20=t["F20_l"]/1e7,nanfrac_core11=t["nanfrac_core11"]))
        print(fn,variant,"F_tot=%.4g frac=%.4f F_rec=%.4g frac_rec=%.4f"%(t["F_tot"],t["F_tot"]/1e7,t["F_rec"],t["F_rec"]/1e7),flush=True)
R=pd.DataFrame(rows); R.to_csv(W+"planted.csv",index=False)
lines=[]
for v,gp in R.groupby("variant"):
    lines.append(f"{v}: n={len(gp)} median frac(F_tot)={gp.frac.median():.4f} within10pct={int(((gp.frac>0.9)&(gp.frac<1.1)).sum())}/{len(gp)} median frac_rec={gp.frac_rec.median():.4f} min={gp.frac_rec.min():.4f} max={gp.frac_rec.max():.4f} within10pct_rec={int(((gp.frac_rec>0.9)&(gp.frac_rec<1.1)).sum())}/{len(gp)}")
open(W+"planted_summary.txt","w").write("\n".join(lines)+"\n")
print("\n".join(lines))
print("DONE02b")
