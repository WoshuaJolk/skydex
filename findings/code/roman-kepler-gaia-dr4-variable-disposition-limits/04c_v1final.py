import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); OUT=os.path.join(ROOT,"work/muse_kepvar4/results")
P=pd.read_parquet(os.path.join(OUT,"v1_points_good.parquet"))
off=pd.read_csv(os.path.join(OUT,"ensemble_offsets_ie_bothblock.csv"),index_col=0)["offset_mag"]
print(f"offsets ie={len(off)} std={off.std():.4f} min={off.min():.3f} max={off.max():.3f}",flush=True)
P["mag_corr"]=P.mag-P.ie.map(off).fillna(0.0)
groups={}
P=P.sort_values("idx",kind="stable"); keys=P.idx.values
starts=np.r_[0,np.where(np.diff(keys)!=0)[0]+1,len(P)]
magA=P.mag_corr.values.astype(float); snrA=P.snr.values.astype(float); tRA=P.tR.values.astype(float)
for a,b in zip(starts[:-1],starts[1:]): groups[int(keys[a])]=(magA[a:b],snrA[a:b],tRA[a:b])
print(f"groups={len(groups)}",flush=True)
def stats_for(idxval,floor):
    nan=dict(n_good=0,n_block=0,chi2dof=np.nan,range_mag=np.nan,mag_med=np.nan,blockdiff_mag=np.nan,blockdiff_sig=np.nan,block0_mag=np.nan,block1_mag=np.nan,extpair_mag=np.nan,extpair_sig=np.nan)
    if not np.isfinite(idxval) or int(idxval) not in groups: return nan
    mag,snr,tR=groups[int(idxval)]
    if not len(mag): return nan
    sig=np.sqrt((1.0857/np.maximum(snr,1e-6))**2+floor**2); w=1/sig**2
    wm=np.sum(w*mag)/np.sum(w); chi2=np.sum(((mag-wm)/sig)**2); dof=max(len(mag)-1,1)
    blk=(tR>2026.81).astype(int)
    out=dict(n_good=len(mag),n_block=int(len(set(blk.tolist()))),chi2dof=float(chi2/dof),range_mag=float(mag.max()-mag.min()),mag_med=float(np.median(mag)))
    if out["n_block"]>=2:
        ms=[];es=[]
        for bb in (0,1):
            m=blk==bb
            if m.sum()==0: ms.append(np.nan); es.append(np.nan)
            else: ms.append(float(np.sum(w[m]*mag[m])/np.sum(w[m]))); es.append(float(np.sqrt(1/np.sum(w[m]))))
        out["blockdiff_mag"]=abs(ms[1]-ms[0]); out["blockdiff_sig"]=out["blockdiff_mag"]/np.sqrt(es[0]**2+es[1]**2); out["block0_mag"]=ms[0]; out["block1_mag"]=ms[1]
    else: out["blockdiff_mag"]=np.nan; out["blockdiff_sig"]=np.nan; out["block0_mag"]=np.nan; out["block1_mag"]=np.nan
    ii,jj=int(np.argmin(mag)),int(np.argmax(mag)); out["extpair_mag"]=float(mag[jj]-mag[ii]); out["extpair_sig"]=float((mag[jj]-mag[ii])/np.sqrt(sig[ii]**2+sig[jj]**2))
    return out
def isV2(s): return (s.get("n_good",0)>=4 and s.get("n_block",0)>=2 and np.isfinite(s.get("chi2dof",np.nan)) and s["chi2dof"]>=5 and ((np.isfinite(s.get("blockdiff_mag",np.nan)) and s["blockdiff_mag"]>=0.15 and s["blockdiff_sig"]>=5) or (np.isfinite(s.get("extpair_mag",np.nan)) and s["extpair_mag"]>=0.15 and s["extpair_sig"]>=5)))
def isV1(s): return (s.get("n_good",0)>=2 and np.isfinite(s.get("chi2dof",np.nan)) and s["chi2dof"]>=5 and np.isfinite(s.get("range_mag",np.nan)) and s["range_mag"]>=0.15)
T=pd.read_csv(os.path.join(OUT,"v1_results.csv"),dtype={"source_id":str})  # uncorrected (04 output, intact)
rows=[]
for n,(_,r) in enumerate(T.iterrows()):
    out={}
    for lab,floor in [("emp",0.10),("f002",0.02)]:
        st=stats_for(r.idx,floor); sh=stats_for(r.shift_idx,floor)
        tier="V2_VERIFIED" if (isV2(st) and not isV2(sh)) else ("V1_SUGGESTIVE" if isV1(st) else "V0_UNCONFIRMED")
        if lab=="emp" and int(st.get("n_good",0))==0: tier="V0_NOPOINTS"
        out[lab]=(tier,st,sh)
    st=out["emp"][1]
    rows.append(dict(source_id=r.source_id,tier_match=r.tier_match,idx=r.idx,shift_idx=r.shift_idx,shift_sep=r.shift_sep,
        roman_tier=out["emp"][0],roman_tier_f002=out["f002"][0],roman_tier_uncorr=r.roman_tier,shift_V2=bool(isV2(out["emp"][2])),
        shift_V2_f002=bool(isV2(out["f002"][2])),**{f"v1_{k}":v for k,v in st.items()}))
    if n%200000==0: print(f"row {n}",flush=True)
R=pd.DataFrame(rows)
T.to_csv(os.path.join(OUT,"v1_results_uncorr.csv"),index=False)
R.to_csv(os.path.join(OUT,"v1_results.csv"),index=False)  # headline = corrected emp-floor (05 reads roman_tier)
print("headline emp-floor corrected:"); print(R.roman_tier.value_counts(dropna=False).to_string(),flush=True)
print("corrected 0.02 floor:"); print(R.roman_tier_f002.value_counts(dropna=False).to_string(),flush=True)
print("uncorrected:"); print(R.roman_tier_uncorr.value_counts(dropna=False).to_string(),flush=True)
# crosstab headline vs uncorr
print(pd.crosstab(R.roman_tier_uncorr,R.roman_tier).to_string(),flush=True)
both=R[np.isfinite(R.v1_block0_mag)&np.isfinite(R.v1_block1_mag)]
if len(both): print(f"headline ensemble block diff median={np.median(both.v1_block1_mag-both.v1_block0_mag):.4f} n={len(both)}",flush=True)
print("V1FINAL DONE",flush=True)
