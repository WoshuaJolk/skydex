import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, pathlib, json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT=pathlib.Path("work/muse_kepxp4")
U=pd.read_parquet(OUT/"classified_unique_dedupe.parquet")
C=pd.read_csv(OUT/"controls_class_counts.csv") if (OUT/"controls_class_counts.csv").exists() else pd.DataFrame()
P=pd.read_csv(OUT/"pixel_verdicts.csv",dtype={"gaia_source_id":str}) if (OUT/"pixel_verdicts.csv").exists() else pd.DataFrame()
# summary tables bundled as text
lines=[]
def w(s=""): lines.append(str(s))
w("# muse_kepxp4 tables bundle")
w("\n### class counts (unique-Gaia, real)")
w(U.xp_class.value_counts().to_string())
w("\n### claimed unusual by class (unique, pre-dedupe)")
w(U.loc[U.claimed_unusual,"xp_class"].value_counts().to_string())
w("\n### claimed non-overlap by class")
w(U.loc[U.claimed_unusual&~U.overlap_any_prior,"xp_class"].value_counts().to_string())
w("\n### controls")
w(C.to_string() if len(C) else "none")
w("\n### HR diagnostics")
w(f"hr_wd_candidate={int(U.hr_wd_candidate.sum())} hr_strong_wd={int(U.hr_strong_wd.sum())} hr_subdwarf_candidate={int(U.hr_subdwarf_candidate.sum())}")
w(f"hr_wd non-overlap={int((U.hr_wd_candidate&~U.overlap_any_prior).sum())} hr_strong non-overlap={int((U.hr_strong_wd&~U.overlap_any_prior).sum())}")
w("\n### pixel verdicts")
w(P.verdict.value_counts().to_string() if len(P) and "verdict" in P else "none")
latf=OUT/"latent_predecessor_check.csv"
if latf.exists():
    L=pd.read_csv(latf); w("\n### latent predecessor (catalogue-level, same det/pixel, preceding 2 exposures)")
    w(L.latent_verdict.value_counts().to_string())
for sf in ["skydex_claimed_matches.csv","skydex_pixel_matches.csv"]:
    f=OUT/sf
    if f.exists():
        S=pd.read_csv(f); w(f"\n### {sf} rows={len(S)}")
        w(S.to_string() if len(S) else "none")
w("\n### G coverage of ap_xp (matched unique)")
mm=U
for lo,hi in [(0,15),(15,17),(17,18),(18,19),(19,20),(20,21),(21,23)]:
    q=mm[(mm.gaia_phot_g_mean_mag>=lo)&(mm.gaia_phot_g_mean_mag<hi)]
    if len(q): w(f"G {lo}-{hi}: n={len(q)} apxp_frac={q.xp_has_apxp.mean():.3f}")
(OUT/"tables_bundle.txt").write_text("\n".join(lines)+"\n")
# HR diagram figure: MG vs bp_rp coloured by class, P3 only
fig,ax=plt.subplots(figsize=(7,5))
sub=U[np.isfinite(U.MG_plx)&np.isfinite(U.gaia_bp_rp)]
cols={"WD-like":"red","giant-like":"orange","subdwarf-like":"purple","dwarf-like":"steelblue","unclassified":"0.7"}
for k,g in sub.groupby("xp_class"):
    ax.scatter(g.gaia_bp_rp,g.MG_plx,s=4,alpha=0.5,label=f"{k} ({len(g)})",color=cols.get(k,"k"))
ax.set_xlabel("Gaia BP-RP (mag)"); ax.set_ylabel("Absolute G from parallax (mag, P3 only)")
ax.invert_yaxis(); ax.legend(fontsize=8,markerscale=3); ax.set_title("Kepler tile 1087 XP classes (unique Gaia, P3 HR diagram)")
ax.axhline(7,color="r",lw=0.8); ax.axhline(5.5,color="0.5",lw=0.8); ax.axhline(-0.5,color="0.5",lw=0.8)
fig.tight_layout(); fig.savefig(OUT/"hr_diagram.png",dpi=110); plt.close(fig)
# Teff-logg + MG histogram small figure
fig,axes=plt.subplots(1,2,figsize=(9,4))
q=U[np.isfinite(U.xp_teff)&np.isfinite(U.xp_logg)]
axes[0].scatter(q.xp_teff,q.xp_logg,s=3,alpha=0.4,color="steelblue"); axes[0].set_xlabel("Teff GSP-Phot (K)"); axes[0].set_ylabel("logg GSP-Phot"); axes[0].set_title(f"AP-XP matched (n={len(q)})")
axes[1].hist(U.loc[np.isfinite(U.MG_plx),"MG_plx"],bins=40,color="steelblue"); axes[1].set_xlabel("MG parallax (P3)"); axes[1].set_title("MG distribution")
fig.tight_layout(); fig.savefig(OUT/"xp_params.png",dpi=110); plt.close(fig)
# pixel examples montage (up to 6 PASS first, else first 6 in set)
if len(P) and "cutout" in P.columns:
    P2=P.copy(); P2["pass_first"]=(P2.verdict=="PASS").astype(int)
    P2=P2.sort_values("pass_first",ascending=False).head(6)
    fig,axes=plt.subplots(2,3,figsize=(10,6.5)); axes=np.array(axes).ravel()
    for ax,(_,r) in zip(axes,P2.iterrows()):
        try:
            im=plt.imread(str(r.cutout)); ax.imshow(im)
        except Exception as e: ax.text(0.5,0.5,str(e))
        ax.set_xticks([]); ax.set_yticks([])
    for ax in axes[len(P2):]: ax.axis("off")
    fig.suptitle("L2 F146 pixel stamps for the pixel-checked subset (red cross = catalogue position)")
    fig.tight_layout(); fig.savefig(OUT/"pixel_examples.png",dpi=110); plt.close(fig)
    from PIL import Image
    im=Image.open(OUT/"pixel_examples.png").convert("RGB")
    if im.width>550: im=im.resize((550,int(im.height*550/im.width)))
    im.save(OUT/"pixel_examples.png",optimize=True)
# pixel verdict table for entry
if len(P):
    cols=[c for c in ["ra","dec","gaia_source_id","xp_class","verdict","growth","growth_star","centroid_off","nospike","noneighbour_1p2as","present_in_best_cat"] if c in P.columns]
    P[cols].to_csv(OUT/"pixel_table_for_entry.csv",index=False)
print("\n".join(lines)); print("DONE10")
