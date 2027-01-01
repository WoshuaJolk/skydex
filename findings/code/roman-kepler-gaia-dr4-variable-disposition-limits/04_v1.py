import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd,glob
from scipy.spatial import cKDTree
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); OUT=os.path.join(ROOT,"work/muse_kepvar4/results")
def unit(ra,dec):
    ra=np.radians(np.asarray(ra,float)); dec=np.radians(np.asarray(dec,float)); return np.c_[np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)]
G=pd.read_csv(os.path.join(OUT,"matched_summary.csv"),dtype={"source_id":str},usecols=["source_id","tier","ra_prop","dec_prop","match_idx"])
prim=G[G.tier=="primary_pm"]; sec=G[G.tier=="secondary_nopm_cat"]
targets=pd.concat([prim,sec],ignore_index=True)
print(f"targets primary={len(prim)} secondary={len(sec)}",flush=True)
M=pd.read_parquet(os.path.join(ROOT,"work/pm/kepler1087/obj.parquet"),columns=["idx","rra","rdec"])
tree=cKDTree(unit(M.rra.values,M.rdec.values))
# shifted neighbour +10" RA via 3D query on targets (779k queries, ~minutes)
q=unit(targets.ra_prop.values+10/3600/np.cos(np.radians(targets.dec_prop.values)),targets.dec_prop.values)
d,i=tree.query(q); s=np.degrees(2*np.arcsin(np.clip(d/2,0,1)))*3600
targets["shift_idx"]=np.where(s<=0.3,M.idx.values[i],np.nan); targets["shift_sep"]=s
want=set(targets.match_idx.dropna().astype(int).tolist())|set(targets.shift_idx.dropna().astype(int).tolist())
print(f"want idx union={len(want)} shift_hit={int(np.isfinite(targets.shift_idx).sum())}",flush=True)
cols=["idx","ie","det","mag","snr","sharp","ext","tR","x","y"]
parts=[]
for f in sorted(glob.glob(os.path.join(ROOT,"work/pm/kepler1087/match/m_*.parquet"))):
    d=pd.read_parquet(f,columns=cols); d=d[d.idx.isin(want)]
    if len(d): parts.append(d)
    print(f,len(d),flush=True)
P=pd.concat(parts,ignore_index=True) if parts else pd.DataFrame(columns=cols)
print(f"points total={len(P)}",flush=True)
P.to_csv(os.path.join(OUT,"v1_points.csv"),index=False)
# group once into dict of arrays
groups={}
if len(P):
    P=P.sort_values("idx",kind="stable")
    keys=P.idx.values
    starts=np.r_[0,np.where(np.diff(keys)!=0)[0]+1,len(P)]
    magA=P.mag.values.astype(float); snrA=P.snr.values.astype(float); sharpA=P.sharp.values.astype(float); tRA=P.tR.values.astype(float)
    for a,b in zip(starts[:-1],starts[1:]): groups[int(keys[a])]=(magA[a:b],snrA[a:b],sharpA[a:b],tRA[a:b])
print(f"groups={len(groups)}",flush=True)
def stats_for(idxval):
    if not np.isfinite(idxval) or int(idxval) not in groups: return dict(n_good=0,n_block=0,chi2dof=np.nan,range_mag=np.nan,mag_med=np.nan,blockdiff_mag=np.nan,blockdiff_sig=np.nan,block0_mag=np.nan,block1_mag=np.nan,extpair_mag=np.nan,extpair_sig=np.nan)
    mag,snr,sharp,tR=groups[int(idxval)]
    good=np.isfinite(mag)&(snr>=5)&(sharp>=0.3)&(sharp<=1.3)&(mag>10)&(mag<27); mag,snr,tR=mag[good],snr[good],tR[good]
    if not len(mag): return dict(n_good=0,n_block=0,chi2dof=np.nan,range_mag=np.nan,mag_med=np.nan,blockdiff_mag=np.nan,blockdiff_sig=np.nan,block0_mag=np.nan,block1_mag=np.nan,extpair_mag=np.nan,extpair_sig=np.nan)
    sig=np.sqrt((1.0857/np.maximum(snr,1e-6))**2+0.02**2); w=1/sig**2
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
rows=[]
for n,(_,r) in enumerate(targets.iterrows()):
    st=stats_for(r.match_idx); sh=stats_for(r.shift_idx)
    tier="V2_VERIFIED" if (isV2(st) and not isV2(sh)) else ("V1_SUGGESTIVE" if isV1(st) else "V0_UNCONFIRMED")
    if int(st.get("n_good",0))==0: tier="V0_NOPOINTS"
    rows.append(dict(source_id=r.source_id,tier_match=r.tier,idx=r.match_idx,shift_idx=r.shift_idx,shift_sep=r.shift_sep,roman_tier=tier,shift_V2=bool(isV2(sh)),**{f"v1_{k}":v for k,v in st.items()}))
    if n%100000==0: print(f"row {n}",flush=True)
R=pd.DataFrame(rows); R.to_csv(os.path.join(OUT,"v1_results.csv"),index=False)
print(R.roman_tier.value_counts().to_string(),flush=True)
both=R[np.isfinite(R.v1_block0_mag)&np.isfinite(R.v1_block1_mag)]
if len(both): print(f"ensemble block1-block0 median mag = {np.median(both.v1_block1_mag-both.v1_block0_mag):.4f} n={len(both)}",flush=True)
print("V1 DONE",flush=True)
