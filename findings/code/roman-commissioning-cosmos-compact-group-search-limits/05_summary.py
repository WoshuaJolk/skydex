import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, json
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
res=json.load(open("work/muse_cosmcompact/group_summary.json")); e=res["E21"]; e22=res["E22"]; dg=res["DIAG_angular_E21"]
lines=[]
for tier,r in [("E21",e),("E22",e22)]:
    ex=r["primary"]-r["C1r_mean"]; sig=ex/r["C1r_sd"] if r["C1r_sd"] else 0
    ul=max(0,ex)+1.645*np.sqrt(max(r["primary"],1)+r["C1r_sd"]**2)
    lines.append(f"{tier} Ntier={r['Ntier']} pairs<40={r['spatial_pairs_lt40']} comps_ge4={r['comps_ge4']} Nge10={r['N_ge10']} Dmax>40={r['Dmax_gt40']} Dmin<1.5={r['Dmin_lt15']} mag>3={r['mag_gt3']} sigma<20={r['sigma_lt20']} colour>0.5={r['colour_gt05']} primary={r['primary']} iso={r['primary_iso']}")
    lines.append(f"{tier} C1r_randomised_colour_x200 mean={r['C1r_mean']:.2f} sd={r['C1r_sd']:.2f} max={r['C1r_max']} excess={ex:.2f} sigma={sig:.2f} iso_mean={r['C1r_iso_mean']:.2f} approx95ULexcess={ul:.2f}")
    lines.append(f"{tier} C2_displaced300as_x20 mean={r['C2_mean']:.2f} max={r['C2_max']} values={r['C2_values']}")
    lines.append(f"{tier} C3_colour_scatter0.10 mean={r['C3_mean']:.2f} sd={r['C3_sd']:.2f}")
lines.append(f"DIAG_angular_E21 primary={dg['primary']} iso={dg['primary_iso']} magshuffle_mean={dg['magshuffle_mean']:.2f} sd={dg['magshuffle_sd']:.2f} max={dg['magshuffle_max']}")
lines.append("Frozen excess test: significant only if real > C1r_mean+3*C1r_sd AND real > max(C2). E21 threshold=%.2f -> %s" % (e["C1r_mean"]+3*e["C1r_sd"], "PASS" if (e["primary"]>e["C1r_mean"]+3*e["C1r_sd"] and e["primary"]>e["C2_max"]) else "FAIL"))
lines.append("Interpretation: C1r permutes C1 (colour) among fixed positions (positions/clustering/mags/geometry preserved); destroys only position-colour correlation. NO redshift exists for COSMOS in this release subset (only F062+F158), so this is randomised-colour, NOT randomised-z. C2 also destroys clustering.")
open("work/muse_cosmcompact/summary.txt","w").write("\n".join(lines)+"\n")
print("\n".join(lines))
# grid vs C1r for E21
G=pd.read_csv("work/muse_cosmcompact/grid_real_E21.csv")
z=np.load("work/muse_cosmcompact/C1r_E21.npz"); grid=z["grid"]
rows=[]
for i,r in G.iterrows():
    cell=((["4","5","6-9"].index(r.Nbin)*2+["<20","20-40"].index(r.Dmaxbin))*2+(1 if r.isolated else 0))*3+["<0.8","0.8-1.4",">=1.4"].index(r.C1bin)
    col=grid[:,cell]; rows.append(dict(tier="E21",Nbin=r.Nbin,Dmaxbin=r.Dmaxbin,isolated=r.isolated,C1bin=r.C1bin,real=int(r["count"]),C1r_mean=float(col.mean()),C1r_sd=float(col.std(ddof=1)),sigma_C1r=float((r["count"]-col.mean())/col.std(ddof=1)) if col.std(ddof=1)>0 else 0.0,p_emp_ge_real=float((col>=int(r["count"])).mean())))
GV=pd.DataFrame(rows); GV.to_csv("work/muse_cosmcompact/grid_vs_C1r.csv",index=False)
print(GV.sort_values("sigma_C1r",ascending=False).head(8).to_string(index=False))
# figure
os.makedirs("work/muse_cosmcompact/figs",exist_ok=True)
fig,axes=plt.subplots(1,3,figsize=(10,3.4))
def bar(ax,title,vals):
    labels,means,sds,reals=vals
    x=np.arange(len(labels)); ax.bar(x,[m for m in means],yerr=[s for s in sds],capsize=3,color="0.75",label="control mean+-sd")
    ax.plot(x,reals,"ko",ms=7,label="real")
    ax.set_xticks(x); ax.set_xticklabels(labels,rotation=20,fontsize=8); ax.set_title(title,fontsize=9); ax.legend(fontsize=7)
bar(axes[0],"E21 colour-concordant (primary)",(["real vs C1r","real vs C3"],[e["C1r_mean"],e["C3_mean"]],[e["C1r_sd"],e["C3_sd"]],[e["primary"],e["primary"]]))
bar(axes[1],"E22 secondary",(["real vs C1r","real vs C3"],[e22["C1r_mean"],e22["C3_mean"]],[e22["C1r_sd"],e22["C3_sd"]],[e22["primary"],e22["primary"]]))
bar(axes[2],"E21 angular-only diagnostic",(["real vs mag-shuffle"],[dg["magshuffle_mean"]],[dg["magshuffle_sd"]],[dg["primary"]]))
fig.tight_layout(); fig.savefig("work/muse_cosmcompact/figs/fig_real_vs_controls.png",dpi=130); plt.close(fig)
from PIL import Image
im=Image.open("work/muse_cosmcompact/figs/fig_real_vs_controls.png").convert("RGB"); im.save("work/muse_cosmcompact/figs/fig_real_vs_controls.webp",quality=85)
print("fig saved")
