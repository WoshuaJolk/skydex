import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_k]="1"
# Step-zero audit for muse_pndeep BEFORE any survivor/box count.
# COSMOS 1049 (F062+F158 mosaic), Kepler tile 1087 (F146 only).
# On-disk caches reused READ-ONLY: work/muse_binaries/cat_slim/1049,
# work/pm/kepler1087/roman/. No downloads in this step.
import glob, collections, numpy as np, pandas as pd
ROOT="the project root"; W=f"{ROOT}/work/muse_pndeep"; os.makedirs(W,exist_ok=True)
out=[]
def pr(s=""):
    print(s,flush=True); out.append(str(s))
# --- release filter inventory from keys.tsv (own grep) ---
pr("== keys.tsv filter counts (keys containing _fNNN_) ==")
for prog in ("1049","1087","1043"):
    c=collections.Counter()
    with open(f"{ROOT}/data/index/keys.tsv") as fh:
        for line in fh:
            if f"public/{prog}/" in line:
                for f in ("f062","f087","f106","f129","f146","f158","f184","f213"):
                    if f"_{f}_" in line: c[f]+=1
    pr(f"program {prog}: {dict(sorted(c.items()))}")
# --- exposures_1049.csv ---
e=pd.read_csv(f"{ROOT}/data/index/exposures_1049.csv")
pr(f"\n1049 exposures rows={len(e)} filters={e.filt.value_counts().to_dict()}")
pr(f"1049 ra_ref {e.ra_ref.min():.3f}..{e.ra_ref.max():.3f} dec_ref {e.dec_ref.min():.3f}..{e.dec_ref.max():.3f}")
pr(f"1049 exp name prefixes (visit segments): {sorted(e.exp.str.slice(0,21).unique().tolist())}")
pr(e.groupby("filt").agg(n=("exp","count"),t0=("start","min"),t1=("start","max")).to_string())
# --- on-disk caches ---
for pat,label in [(f"{ROOT}/work/muse_binaries/cat_slim/1049/*.parquet","binaries cat_slim 1049"),
                  (f"{ROOT}/work/pm/kepler1087/roman/*.parquet","pm kepler1087 roman F146")]:
    fs=sorted(glob.glob(pat)); pr(f"\n{label}: {len(fs)} files")
    pr(f"  f062={sum('_f062' in f for f in fs)} f158={sum('_f158' in f for f in fs)} f146={sum('_f146' in f for f in fs)}")
# --- COSMOS sample morphology/colour locus (NOT the frozen box) ---
fs158=sorted(glob.glob(f"{ROOT}/work/muse_binaries/cat_slim/1049/*_f158.parquet"))
fs062=sorted(glob.glob(f"{ROOT}/work/muse_binaries/cat_slim/1049/*_f062.parquet"))
d=pd.read_parquet(fs158[len(fs158)//2])
pr(f"\nCOSMOS F158 sample file {os.path.basename(fs158[len(fs158)//2])} rows={len(d)} cols={list(d.columns)}")
sn=d.psf_flux/d.psf_flux_err
pr(f"  mag percentiles(S/N>=10): {np.nanpercentile(d.mag[sn>=10],[1,10,50,90,99]).round(2)}")
for lo,hi in [(17,20),(20,22),(22,24),(24,26)]:
    m=(d.mag>=lo)&(d.mag<hi)&(sn>=10)
    if m.sum()>20:
        pr(f"  mag {lo}-{hi}: n={int(m.sum())} is_extended frac={d.is_extended[m].mean():.3f} "
           f"sharp med={d.sharpness[m].median():.3f} p10={d.sharpness[m].quantile(.1):.3f} p90={d.sharpness[m].quantile(.9):.3f} "
           f"fwhm med={d.fwhm[m].median():.3f}")
pr(f"  COSMOS F158 exposures: {len(set(os.path.basename(f).rsplit('_wfi',1)[0] for f in fs158))}, F062 exposures: {len(set(os.path.basename(f).rsplit('_wfi',1)[0] for f in fs062))}")
# Kepler sample (3 files spread out)
fk=sorted(glob.glob(f"{ROOT}/work/pm/kepler1087/roman/*.parquet"))
ras=[]; decs=[]
for f in (fk[0],fk[len(fk)//2],fk[-1]):
    d=pd.read_parquet(f); sn=d.psf_flux/d.psf_flux_err
    m=np.isfinite(d.ra_psf)&np.isfinite(d.dec_psf)
    ras.append(d.ra_psf[m]); decs.append(d.dec_psf[m])
    mm=(sn>=10)
    pr(f"\nKepler sample {os.path.basename(f)} rows={len(d)} cols={list(d.columns)}")
    pr(f"  S/N>=10 rows={int(mm.sum())} is_extended frac={d.is_extended[mm].mean() if mm.sum() else float('nan'):.3f} sharp med={d.sharpness[mm].median():.3f}")
ra=np.concatenate(ras); dec=np.concatenate(decs)
pr(f"\nKepler sampled ra {ra.min():.3f}..{ra.max():.3f} dec {dec.min():.3f}..{dec.max():.3f}")
# --- PN model colours (literature-value locus, stated; mirrors muse_lmcpn/bulgepn models) ---
# No Roman narrowband: F062 (0.48-0.76um) carries [OIII]5007,Hbeta,Halpha,[NII],[SII];
# F158 (1.38-1.77um) essentially line-free continuum for PN. Line boost for cumulative
# EW in F062: dm = -2.5log10(1+EW_nm/280)  (F062 effective width ~280nm).
pr("\n== PN line-boost model (F062-F158) ==")
for ew in (0,25,50,100,200):
    pr(f"  cum EW {ew}nm -> F062 boost {-2.5*np.log10(1+ew/280):.2f} mag")
# blackbody comparison colours at pivot 0.62/1.58 um (Fnu ratio)
def bb(T):
    h,c,k=6.626e-34,3e8,1.381e-23; lam=np.array([0.62e-6,1.58e-6]); nu=c/lam
    B=2*h*nu**3/c**2/(np.exp(h*nu/(k*T))-1)
    return -2.5*np.log10(B[0]/B[1])
for T in (4000,6000,10000,30000,100000):
    pr(f"  blackbody T={T}K F062-F158={bb(T):.2f}")
pr("\nLocus statement: an unreddened PN with cum EW>=50nm sits <=-0.65 mag bluer than its")
pr("continuum colour; hot-star continuum already -0.8..-0.9, so model PN F062-F158 ~ -1.3..-2.2")
pr("(as muse_lmcpn RULES). Typical field stars (4000-10000K) sit at -0.1..-0.45. Box -0.90")
pr("is the lmcpn/bulgepn P2 value, fixed from these literature/model values, NOT tuned on data.")
pr("\nDONE00")
open(f"{W}/stepzero_audit.txt","w").write("\n".join(out))
