import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# muse_lmcebsat measurement: observed epoch-B-minus-A F146 delta vs OGLE-ephemeris
# predicted delta (frozen Gaussian eclipse model) for KNOWN OGLE eclipsing
# binaries (ecl.dat) matched in program 1018. SATURATED tier is primary (brief);
# UNSATURATED tier is the control. Rules frozen in work/muse_lmcebsat/RULES.md
# BEFORE this script was run. Read-only inputs: muse_lmcmira epochs_all.parquet,
# OGLE4 ecl files in work/lmcvar/ext/ogle4/, data/index/exposures_1018.csv.
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
from scipy.stats import pearsonr, spearmanr
ROOT="the project root"; W=f"{ROOT}/work/muse_lmcebsat"; os.makedirs(W,exist_ok=True)
rng=np.random.default_rng(12345)
L=[]
def p(s=""):
    print(s,flush=True); L.append(str(s))
def unit(ra,dec):
    ra=np.radians(np.asarray(ra,float)); dec=np.radians(np.asarray(dec,float))
    return np.c_[np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)]
def sex2dec(hms,dms):
    h,m,s=[float(v) for v in hms.split(":")]; ra=15*(h+m/60+s/3600)
    sign=-1 if dms.strip().startswith("-") else 1
    d,mm,ss=[float(v) for v in dms.replace("-","+").split(":")]; dec=sign*(d+mm/60+ss/3600)
    return ra,dec
EXT=f"{ROOT}/work/lmcvar/ext/ogle4"
ident={}
for line in open(f"{EXT}/ecl_ident.dat"):
    t=line.split()
    if len(t)>=5 and ":" in t[2] and ":" in t[3]:
        try: ident[t[0]]=(t[1],)+sex2dec(t[2],t[3])
        except Exception: pass
rows=[]
for line in open(f"{EXT}/ecl_ecl.dat"):
    t=line.split()
    if len(t)<7 or t[0] not in ident: continue
    try: Imax=float(t[1]); Vmax=float(t[2]); P=float(t[3]); T0=float(t[4]); d1=float(t[5]); d2=float(t[6])
    except Exception: continue
    if not (P>0 and np.isfinite(P)): continue
    sub,ra,dec=ident[t[0]]
    rows.append(dict(name=t[0],subtype=sub,ra=ra,dec=dec,Imax=Imax,Vmax=Vmax,P=P,T0=T0,depth1=d1,depth2=d2))
ecl=pd.DataFrame(rows)
p(f"ECL catalogue parsed rows={len(ecl)} subtypes={ecl.subtype.value_counts().to_dict()}")
SIG={"C":0.10,"NC":0.025,"CV":0.025}
def sigma_of(sub):
    return np.array([SIG.get(s,0.05) for s in sub],float)
def model_flux(phi,sub,d1,d2,sigscale=1.0):
    sig=sigma_of(sub)[None,:]*sigscale if np.ndim(phi)==2 else sigma_of(sub)*sigscale
    a1=(1-10**(-0.4*np.asarray(d1,float))); a2=(1-10**(-0.4*np.asarray(d2,float)))
    if np.ndim(phi)==2: a1=a1[None,:]; a2=a2[None,:]
    dp=np.minimum(phi%1.0,1-(phi%1.0)); ds=np.minimum((phi-0.5)%1.0,1-((phi-0.5)%1.0))
    return np.clip(1-a1*np.exp(-0.5*(dp/sig)**2)-a2*np.exp(-0.5*(ds/sig)**2),0.01,1.0)
def predict(g,tA,tB,TME_A,TME_B,sigscale=1.0):
    P=g.P.values; T0=g.T0.values; sub=g.subtype.values; d1=g.depth1.values; d2=g.depth2.values; Im=g.Imax.values
    def medmag(times):
        jd=np.asarray(times,float)+2400000.5
        phi=((jd[:,None]-T0[None,:])/P[None,:])%1.0
        f=model_flux(phi,sub,d1,d2,sigscale)
        return Im-2.5*np.log10(np.median(f,axis=0))
    def at(t):
        phi=(((t+2400000.5)-T0)/P)%1.0
        f=model_flux(phi,sub,d1,d2,sigscale)
        return Im-2.5*np.log10(f)
    return medmag(tB)-medmag(tA), at(TME_B)-at(TME_A)
# epochs + exposures
cols=["det","sid","ra","dec","magE1","magE2","magE1ap","magE2ap","n1","n2","sat1","sat2","mean1018","c106_158","c129_158","nn","sharp"]
try:
    df=pd.read_parquet(f"{ROOT}/work/muse_lmcmira/epochs_all.parquet",columns=cols)
except Exception as ex:
    p(f"optional colour cols unavailable ({ex}); dropping c106_158/c129_158/nn/sharp")
    df=pd.read_parquet(f"{ROOT}/work/muse_lmcmira/epochs_all.parquet",columns=[c for c in cols if c not in ("c106_158","c129_158","nn","sharp")])
    for c in ("c106_158","c129_158","nn","sharp"): df[c]=np.nan
exp=pd.read_csv(f"{ROOT}/data/index/exposures_1018.csv")
tA_all=exp.loc[exp.mjd_mid.values<61368,"mjd_mid"].values; tB_all=exp.loc[exp.mjd_mid.values>=61368,"mjd_mid"].values
TME_A=float(np.median(tA_all)); TME_B=float(np.median(tB_all)); DT=TME_B-TME_A
p(f"exposure mjd_mid: A n={len(tA_all)} med {TME_A:.5f} span {tA_all.min():.5f}-{tA_all.max():.5f}; B n={len(tB_all)} med {TME_B:.5f} span {tB_all.min():.5f}-{tB_all.max():.5f}; dt={DT:.5f}")
common_valid=(df.n1.values>=150)&(df.n2.values>=450)
bothunsat=(df.sat1.values<=0.2)&(df.sat2.values<=0.2)
finite=np.isfinite(df.magE1.values)&np.isfinite(df.magE2.values)
edges=np.array([13,16,17,18,18.5,20,22,24.0])
D21f=df.magE2.values-df.magE1.values; D21apf=df.magE2ap.values-df.magE1ap.values
fieldmask=common_valid&bothunsat&np.isfinite(D21f)
binidx=np.clip(np.digitize(df.mean1018.values,edges)-1,0,len(edges)-2)
off=np.full(len(edges)-1,np.nan); offap=np.full(len(edges)-1,np.nan); fmad=np.full(len(edges)-1,np.nan); fn=np.zeros(len(edges)-1,int)
glob=np.nanmedian(D21f[fieldmask]); globap=np.nanmedian(D21apf[fieldmask&np.isfinite(D21apf)])
for b in range(len(edges)-1):
    m=fieldmask&(binidx==b); fn[b]=int(m.sum())
    if m.sum()>=50:
        off[b]=np.median(D21f[m]); fmad[b]=1.4826*np.median(np.abs(D21f[m]-off[b]))
        ma=m&np.isfinite(D21apf); offap[b]=np.median(D21apf[ma]) if ma.sum()>=50 else globap
    else:
        off[b]=glob; offap[b]=globap
    p(f"FIELD bin {edges[b]}-{edges[b+1]}: n={fn[b]} medD21={off[b]:+.4f} MADsig={fmad[b]:.4f} medD21ap={offap[b]:+.4f}")
pd.DataFrame(dict(bin_lo=edges[:-1],bin_hi=edges[1:],n=fn,medD21=off,madsig=fmad,medD21ap=offap)).to_csv(f"{W}/field_noise.csv",index=False)
def slope_origin(x,y):
    x=np.asarray(x,float); y=np.asarray(y,float); m=np.isfinite(x)&np.isfinite(y)
    if m.sum()<3 or np.sum(x[m]**2)==0: return np.nan
    return float(np.sum(x[m]*y[m])/np.sum(x[m]**2))
def stats_block(x,y):
    x=np.asarray(x,float); y=np.asarray(y,float); m=np.isfinite(x)&np.isfinite(y); x,y=x[m],y[m]; n=len(x)
    if n<3: return dict(n=n)
    k=slope_origin(x,y); A=np.polyfit(x,y,1); r,_=pearsonr(x,y); rho,_=spearmanr(x,y); resid=y-k*x
    sel=np.abs(x)>0.10; sign=float(np.mean(np.sign(y[sel])==np.sign(x[sel]))) if sel.sum()>=3 else np.nan
    bse=np.nan
    if n>=10:
        ks=[]
        for _i in range(2000):
            ii=rng.integers(0,n,n); ks.append(slope_origin(x[ii],y[ii]))
        bse=float(np.nanstd(ks))
    return dict(n=n,k_origin=k,k_bootse=bse,ols_slope=float(A[0]),ols_intercept=float(A[1]),
                pearson_r=float(r),spearman_rho=float(rho),rms_resid=float(np.sqrt(np.mean(resid**2))),
                rms_obs=float(np.sqrt(np.mean(y**2))),rms_pred=float(np.sqrt(np.mean(x**2))),
                sign_agree_abspred_gt0p10=sign,n_sign=int(sel.sum()))
# match (ECL_all union)
tree=cKDTree(unit(df.ra.values,df.dec.values)); rad=2*np.sin(np.radians(1.0/3600)/2); cosd=np.cos(np.radians(-69.5))
g=ecl
d,j=tree.query(unit(g.ra.values,g.dec.values),distance_upper_bound=rad); ok=np.isfinite(d)
dra=dde=0.0
if ok.sum()>10:
    mm=df.mean1018.values[j[ok]]<19
    if mm.sum()>=10:
        jj=j[ok][mm]; dra=float(np.median((g.ra.values[ok][mm]-df.ra.values[jj])*cosd)); dde=float(np.median(g.dec.values[ok][mm]-df.dec.values[jj]))
d2,j2=tree.query(unit(g.ra.values-dra/cosd,g.dec.values-dde),distance_upper_bound=rad); ok2=np.isfinite(d2)
idx=np.where(ok2)[0]; jj=j2[idx]; sep=np.degrees(2*np.arcsin(np.clip(d2[idx]/2,0,1)))*3600
keep=np.ones(len(idx),bool); seen={}
for oi in np.argsort(sep):
    r=int(jj[oi])
    if r in seen: keep[oi]=False
    else: seen[r]=oi
idx,jj,sep=idx[keep],jj[keep],sep[keep]; ndup=int((~keep).sum())
gg=g.iloc[idx].reset_index(drop=True)
pe,pm=predict(gg,tA_all,tB_all,TME_A,TME_B,1.0)
pe05,_=predict(gg,tA_all,tB_all,TME_A,TME_B,0.5)
pe20,_=predict(gg,tA_all,tB_all,TME_A,TME_B,2.0)
cv=common_valid[jj]; bu=bothunsat[jj]; fin=finite[jj]
tier=np.where(cv&fin&bu,"UNSAT",np.where(cv&fin,"SAT","PARTIAL"))
D21=df.magE2.values[jj]-df.magE1.values[jj]; D21ap=df.magE2ap.values[jj]-df.magE1ap.values[jj]; b=binidx[jj]
phiA=(((TME_A+2400000.5)-gg.T0.values)/gg.P.values)%1.0; phiB=(((TME_B+2400000.5)-gg.T0.values)/gg.P.values)%1.0
out=pd.DataFrame(dict(group="ECL_all",name=gg.name.values,subtype=gg.subtype.values,ra_ogle=gg.ra.values,dec_ogle=gg.dec.values,
    ra=df.ra.values[jj],dec=df.dec.values[jj],det=df.det.values[jj],sid=df.sid.values[jj],sep_as=sep,
    P=gg.P.values,Imax=gg.Imax.values,Vmax=gg.Vmax.values,T0=gg.T0.values,depth1=gg.depth1.values,depth2=gg.depth2.values,
    pred_exp=pe,pred_med=pm,pred_exp_x05=pe05,pred_exp_x2=pe20,phiA_med=phiA,phiB_med=phiB,
    magE1=df.magE1.values[jj],magE2=df.magE2.values[jj],D21=D21,dD21=D21-off[b],D21ap=D21ap,dD21ap=D21ap-offap[b],
    mean1018=df.mean1018.values[jj],sat1=df.sat1.values[jj],sat2=df.sat2.values[jj],n1=df.n1.values[jj],n2=df.n2.values[jj],
    c106_158=df.c106_158.values[jj],c129_158=df.c129_158.values[jj],tier=tier))
out.to_csv(f"{W}/matched_ECL_all.csv",index=False)
p(f"ECL_all: ext={len(g)} matched={len(out)} (dup dropped {ndup}) offset=({dra*3600:.3f},{dde*3600:.3f})as sep_med={np.median(sep):.3f}as tiers SAT={int((tier=='SAT').sum())} UNSAT={int((tier=='UNSAT').sum())} PARTIAL={int((tier=='PARTIAL').sum())}")
# ---- planted tests C3 (frozen thresholds in RULES.md) ----
plant=[]
JDB=TME_B+2400000.5
def synth_pred(P,T0,sub,d1,d2):
    gs=pd.DataFrame(dict(P=[P],T0=[T0],subtype=[sub],depth1=[d1],depth2=[d2],Imax=[18.0]))
    a,_b=predict(gs,tA_all,tB_all,TME_A,TME_B,1.0); return float(a[0]),float(_b[0])
c1,_=synth_pred(20.0,JDB,"NC",1.0,0.0); plant.append(dict(test="C3a_i_P20_NC_eclipse_in_B",pred_exp=c1,require="> +0.30",pas="PASS" if c1>0.30 else "FAIL"))
c2,_=synth_pred(0.6,JDB-0.25*0.6,"NC",1.0,0.0); plant.append(dict(test="C3a_ii_P0.6_NC_phiB0.25",pred_exp=c2,require="|.|<0.05",pas="PASS" if abs(c2)<0.05 else "FAIL"))
c3,_=synth_pred(0.6,JDB-0.25*0.6,"C",0.5,0.5); plant.append(dict(test="C3a_iii_P0.6_C_phiB0.25",pred_exp=c3,require="|.|<0.15",pas="PASS" if abs(c3)<0.15 else "FAIL"))
for r in plant: p(f"PLANT {r}")
# injection (b): field stars, deterministic first 20000 finite both-unsat common-valid
frng=np.random.default_rng(777)
fidx=np.where(fieldmask)[0][:20000]
unsat_preds=out.loc[out.tier.values=="UNSAT","pred_exp"].values
assigned=frng.choice(unsat_preds,size=len(fidx),replace=True) if len(unsat_preds) else np.zeros(len(fidx))
fD=D21f[fidx]-off[binidx[fidx]]
for scale,lab,lo,hi in [(0.70,"C3b_inject_k0.70",0.55,0.85),(0.0,"C3b_inject_k0.00",-0.05,0.05)]:
    synth=fD+scale*assigned; kk=slope_origin(assigned,synth)
    pas="PASS" if (lo<=kk<=hi) else "FAIL"
    plant.append(dict(test=lab,pred_exp=kk,require=f"slope in [{lo},{hi}]",pas=pas))
    p(f"PLANT {lab}: recovered slope={kk:.4f} require [{lo},{hi}] {pas} (n={len(fidx)})")
pd.DataFrame(plant).to_csv(f"{W}/planted_tests.csv",index=False)
# ---- tier stats ----
statrows=[]; permrows=[]
def run_stats(src_tier,label):
    s=out[out.tier.values==src_tier]
    for predname in ["pred_exp","pred_med","pred_exp_x05","pred_exp_x2"]:
        st=stats_block(s[predname].values,s.dD21.values); st.update(sample="ECL_all",tier=label,pred=predname,obs="dD21_psf"); statrows.append(st); p(f"ECL_all {label} {predname} vs dD21_psf: {st}")
    st=stats_block(s.pred_exp.values,s.dD21ap.values); st.update(sample="ECL_all",tier=label,pred="pred_exp",obs="dD21ap"); statrows.append(st); p(f"ECL_all {label} pred_exp vs dD21ap: {st}")
    if len(s)>=10:
        prng=np.random.default_rng(999); ks=[]; rs=[]; x=s.pred_exp.values; y=s.dD21.values
        for _i in range(1000):
            xp=prng.permutation(x); ks.append(slope_origin(xp,y)); rs.append(pearsonr(xp,y)[0])
        ks=np.array(ks); rs=np.array(rs); realk=slope_origin(x,y); realr=pearsonr(x,y)[0]
        permrows.append(dict(sample="ECL_all",tier=label,n=len(s),real_k=realk,perm_k_med=float(np.median(ks)),perm_k_q05=float(np.quantile(ks,0.05)),perm_k_q95=float(np.quantile(ks,0.95)),real_r=float(realr),perm_r_med=float(np.median(rs)),perm_r_q95=float(np.quantile(rs,0.95)),k_percentile=float(np.mean(ks<=realk)*100),r_percentile=float(np.mean(rs<=realr)*100)))
        p(f"PERM {label}: real_k={realk:.3f} perm_med={np.median(ks):.3f} q05/q95=({np.quantile(ks,0.05):.3f},{np.quantile(ks,0.95):.3f}) k_pct={np.mean(ks<=realk)*100:.1f} real_r={realr:.3f} perm_r_q95={np.quantile(rs,0.95):.3f}")
run_stats("SAT","SAT"); run_stats("UNSAT","UNSAT")
for sub in ["NC","C"]:
    ss=out[out.subtype.values==sub]
    for tlab in ["SAT","UNSAT"]:
        s=ss[ss.tier.values==tlab]
        if len(s)>=3:
            st=stats_block(s.pred_exp.values,s.dD21.values); st.update(sample=f"ECL_{sub}",tier=tlab,pred="pred_exp",obs="dD21_psf"); statrows.append(st); p(f"ECL_{sub} {tlab}: {st}")
pd.DataFrame(statrows).to_csv(f"{W}/tier_stats.csv",index=False); pd.DataFrame(permrows).to_csv(f"{W}/perm_control.csv",index=False)
# binned
binrows=[]
for tlab in ["SAT","UNSAT"]:
    s=out[out.tier.values==tlab]
    for lo,hi in [(0,0.05),(0.05,0.15),(0.15,0.30),(0.30,0.50),(0.50,np.inf)]:
        m=(np.abs(s.pred_exp.values)>=lo)&(np.abs(s.pred_exp.values)<hi)
        if m.sum(): binrows.append(dict(sample="ECL_all",tier=tlab,kind="abs_pred_exp",bin=f"{lo}-{hi}",n=int(m.sum()),med_abs_dD21=float(np.median(np.abs(s.dD21.values[m]))),rms_dD21=float(np.sqrt(np.mean(s.dD21.values[m]**2))),med_abs_pred=float(np.median(np.abs(s.pred_exp.values[m])))))
    for lo,hi in [(0,1),(1,3),(3,10),(10,np.inf)]:
        m=(s.P.values>=lo)&(s.P.values<hi)
        if m.sum():
            binrows.append(dict(sample="ECL_all",tier=tlab,kind="period",bin=f"{lo}-{hi}",n=int(m.sum()),med_abs_dD21=float(np.median(np.abs(s.dD21.values[m]))),rms_dD21=float(np.sqrt(np.mean(s.dD21.values[m]**2))),med_abs_pred=float(np.median(np.abs(s.pred_exp.values[m])))))
pd.DataFrame(binrows).to_csv(f"{W}/binned.csv",index=False)
for r in binrows: p(f"BIN {r}")
# outliers (frozen gate) + large-pred table
def tierk(tlab):
    s=statrows
    for r in s:
        if r.get("sample")=="ECL_all" and r.get("tier")==tlab and r.get("pred")=="pred_exp" and r.get("obs")=="dD21_psf": return float(r["k_origin"])
    return np.nan
out_rows=[]
for tlab in ["SAT","UNSAT"]:
    s=out[out.tier.values==tlab].copy(); kk=tierk(tlab); s["k_tier"]=kk; s["resid"]=s.dD21.values-kk*s.pred_exp.values
    o=s[(np.abs(s.resid.values)>0.30)&(np.abs(s.dD21.values)>0.30)]
    p(f"OUTLIERS {tlab} (k={kk:.3f}): n={len(o)}")
    out_rows.append(o)
pd.concat(out_rows,ignore_index=True).to_csv(f"{W}/outliers_frozen_gate.csv",index=False) if out_rows else None
large=out[(np.abs(out.pred_exp.values)>=0.20)&(out.tier.values!="PARTIAL")].sort_values("pred_exp")
large.to_csv(f"{W}/large_pred_table.csv",index=False)
p(f"LARGE-PRED |pred_exp|>=0.20 (SAT+UNSAT): n={len(large)}")
for tlab in ["SAT","UNSAT"]:
    s=out[out.tier.values==tlab]
    p(f"{tlab} n={len(s)} subtypes={s.subtype.value_counts().to_dict()} Pmed={np.median(s.P.values) if len(s) else np.nan} |pred_exp|>0.1: {int((np.abs(s.pred_exp.values)>0.10).sum())} |pred_exp|>=0.2: {int((np.abs(s.pred_exp.values)>=0.20).sum())}")
open(f"{W}/01_measure_audit.txt","w").write("\n".join(L))
p("DONE measure")
