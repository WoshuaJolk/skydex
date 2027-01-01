import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# Step-zero audit for muse_lmcebsat. AGGREGATES ONLY, before RULES freeze:
# match counts, saturation/n tiers, catalogue P/depth/subtype distributions,
# predicted (OGLE-ephemeris frozen eclipse-model) delta terms, exposure-time
# lists, FIELD-star D21 noise scale. NO observed EB-matched magE1/magE2/D21
# value is printed or used here.
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
ROOT="the project root"; W=f"{ROOT}/work/muse_lmcebsat"; os.makedirs(W,exist_ok=True)
L=[]
def p(s=""):
    print(s,flush=True); L.append(str(s))
def unit(ra,dec):
    ra=np.radians(np.asarray(ra,float)); dec=np.radians(np.asarray(dec,float))
    return np.c_[np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)]
def q(x):
    x=np.asarray(x,float); x=x[np.isfinite(x)]
    if len(x)==0: return "n=0"
    qs=np.quantile(x,[0.05,0.5,0.95]); return f"n={len(x)} q05={qs[0]:.3f} med={qs[1]:.3f} q95={qs[2]:.3f} min={x.min():.3f} max={x.max():.3f}"
def sex2dec(hms,dms):
    h,m,s=[float(v) for v in hms.split(":")]; ra=15*(h+m/60+s/3600)
    sign=-1 if dms.strip().startswith("-") else 1
    d,mm,ss=[float(v) for v in dms.replace("-","+").split(":")]; dec=sign*(d+mm/60+ss/3600)
    return ra,dec
EXT=f"{ROOT}/work/lmcvar/ext/ogle4"
# ident: ID subtype(2nd token) RA Dec ... (ecl_README format)
ident={}
for line in open(f"{EXT}/ecl_ident.dat"):
    t=line.split()
    if len(t)>=5 and ":" in t[2] and ":" in t[3]:
        try: ident[t[0]]=(t[1],)+sex2dec(t[2],t[3])
        except Exception: pass
p(f"ecl_ident parsed={len(ident)} subtypes={pd.Series([v[0] for v in ident.values()]).value_counts().to_dict()}")
def load_ecl(fp):
    rows=[]
    for line in open(fp):
        t=line.split()
        if len(t)<7 or t[0] not in ident: continue
        try:
            Imax=float(t[1]); Vmax=float(t[2]); P=float(t[3]); T0=float(t[4]); d1=float(t[5]); d2=float(t[6])
        except Exception: continue
        if not (P>0 and np.isfinite(P)): continue
        sub,ra,dec=ident[t[0]]
        rows.append(dict(name=t[0],subtype=sub,ra=ra,dec=dec,Imax=Imax,Vmax=Vmax,P=P,T0=T0,depth1=d1,depth2=d2))
    return pd.DataFrame(rows)
ecl=load_ecl(f"{EXT}/ecl_ecl.dat"); ell=load_ecl(f"{EXT}/ecl_ell.dat")
p(f"ecl_ecl rows={len(ecl)} subtypes={ecl.subtype.value_counts().to_dict()}")
p(f"ecl_ell rows={len(ell)} (EXCLUDED from this EB measurement; ellipsoidal, not eclipsing in ecl.dat)")
for c in ["P","depth1","depth2","Imax"]:
    p(f" ECL {c}: {q(ecl[c].values)}")
for sub,g in ecl.groupby("subtype"):
    p(f" ECL subtype {sub}: n={len(g)} P {q(g.P.values)} depth1 {q(g.depth1.values)} depth2 {q(g.depth2.values)}")
# exposure times
e=pd.read_csv(f"{ROOT}/data/index/exposures_1018.csv")
tA=e.loc[e.mjd_mid.values<61368,"mjd_mid"].values; tB=e.loc[e.mjd_mid.values>=61368,"mjd_mid"].values
p(f"1018 exposures rows={len(e)} A n={len(tA)} span {tA.min():.5f}-{tA.max():.5f} med {np.median(tA):.5f} span_d={tA.max()-tA.min():.3f}; B n={len(tB)} span {tB.min():.5f}-{tB.max():.5f} med {np.median(tB):.5f} span_d={tB.max()-tB.min():.3f}; dt_med={np.median(tB)-np.median(tA):.5f}")
TME_A=float(np.median(tA)); TME_B=float(np.median(tB))
# frozen eclipse model (a priori, not tuned): Gaussian eclipses in flux,
# depth->flux drop a=1-10^(-0.4 depth); primary at phi=0, secondary at phi=0.5;
# sigma_phase by subtype: C 0.10, NC 0.025, CV 0.025, other 0.05.
SIG={"C":0.10,"NC":0.025,"CV":0.025}
def sigma_of(sub):
    return np.array([SIG.get(s,0.05) for s in sub],float)
def model_flux(phi,P,sub,d1,d2,sigscale=1.0):
    # phi (T x N) or (N,); returns relative flux to max light
    sig=sigma_of(sub)[None,:]*sigscale if np.ndim(phi)==2 else sigma_of(sub)*sigscale
    a1=(1-10**(-0.4*np.asarray(d1,float))); a2=(1-10**(-0.4*np.asarray(d2,float)))
    if np.ndim(phi)==2: a1=a1[None,:]; a2=a2[None,:]
    dp=np.abs(((phi+0.5)%1.0)-0.5)  # distance to 0 (wrapped: frac dist to 0)
    dp=np.minimum(phi%1.0,1-(phi%1.0))
    ds=np.abs(((phi-0.5+0.5)%1.0)-0.5)
    ds=np.minimum((phi-0.5)%1.0,1-((phi-0.5)%1.0))
    f=1-a1*np.exp(-0.5*(dp/sig)**2)-a2*np.exp(-0.5*(ds/sig)**2)
    return np.clip(f,0.01,1.0)
def pred_terms(g,sigscale=1.0):
    P=g.P.values; T0=g.T0.values; sub=g.subtype.values; d1=g.depth1.values; d2=g.depth2.values; Im=g.Imax.values
    def medmag(times):
        jd=np.asarray(times,float)+2400000.5
        phi=((jd[:,None]-T0[None,:])/P[None,:])%1.0
        f=model_flux(phi,P,sub,d1,d2,sigscale)
        return Im-2.5*np.log10(np.median(f,axis=0))
    def at(t):
        phi=(((t+2400000.5)-T0)/P)%1.0
        f=model_flux(phi,P,sub,d1,d2,sigscale)
        return Im-2.5*np.log10(f)
    return medmag(tB)-medmag(tA), at(TME_B)-at(TME_A)
# epochs product (read-only lmcmira positional join)
cols=["det","sid","ra","dec","magE1","magE2","magE1ap","magE2ap","n1","n2","sat1","sat2","mean1018"]
df=pd.read_parquet(f"{ROOT}/work/muse_lmcmira/epochs_all.parquet",columns=cols)
p(f"epochs_all rows={len(df)} cols={cols}")
common_valid=(df.n1.values>=150)&(df.n2.values>=450)
bothunsat=(df.sat1.values<=0.2)&(df.sat2.values<=0.2)
p(f" n1>=150&n2>=450: {int(common_valid.sum())}; both-unsat among them: {int((common_valid&bothunsat).sum())}")
d21=df.magE2.values-df.magE1.values
for lo,hi in [(13,16),(16,17),(17,18),(18,18.5),(18.5,20),(20,22),(22,24)]:
    m=common_valid&bothunsat&(df.mean1018.values>=lo)&(df.mean1018.values<hi)&np.isfinite(d21)
    if m.sum()>50:
        mad=np.median(np.abs(d21[m]-np.median(d21[m])))*1.4826
        p(f" FIELD both-unsat common-valid mean1018 {lo}-{hi}: n={int(m.sum())} medD21={np.median(d21[m]):+.4f} MADsig={mad:.4f} q95|D21|={np.quantile(np.abs(d21[m]),0.95):.3f}")
tree=cKDTree(unit(df.ra.values,df.dec.values)); rad=2*np.sin(np.radians(1.0/3600)/2)
cosd=np.cos(np.radians(-69.5))
headline_ok=common_valid&bothunsat&np.isfinite(df.magE1.values)&np.isfinite(df.magE2.values)
sat_ok=common_valid&np.isfinite(df.magE1.values)&np.isfinite(df.magE2.values)&(~bothunsat)
def match_report(lab,g):
    if len(g)==0: p(f"{lab}: empty"); return
    pe,pm=pred_terms(g)
    p(f"{lab}: ext_n={len(g)} P {q(g.P.values)}")
    p(f"  pred_exp(median-flux eclipse model, ALL ext) {q(pe)} |pred_exp| {q(np.abs(pe))}")
    p(f"  pred_med(median-MJD) {q(pm)} |pred_med| {q(np.abs(pm))}")
    d,j=tree.query(unit(g.ra.values,g.dec.values),distance_upper_bound=rad); ok=np.isfinite(d)
    p(f"  raw1as matched={int(ok.sum())}")
    dra=dde=0.0
    if ok.sum()>10:
        mm=df.mean1018.values[j[ok]]<19
        if mm.sum()>=10:
            jj=j[ok][mm]; dra=float(np.median((g.ra.values[ok][mm]-df.ra.values[jj])*cosd)); dde=float(np.median(g.dec.values[ok][mm]-df.dec.values[jj]))
    d2,j2=tree.query(unit(g.ra.values-dra/cosd,g.dec.values-dde),distance_upper_bound=rad); ok2=np.isfinite(d2)
    if ok2.sum()==0: p("  offset-corrected matched=0"); return
    jj=j2[ok2]; gg=g.iloc[np.where(ok2)[0]]; pe2=pe[ok2]; pm2=pm[ok2]
    sep_as=np.degrees(2*np.arcsin(np.clip(d2[ok2]/2,0,1)))*3600
    p(f"  offset=({dra*3600:.3f},{dde*3600:.3f})as corr1as matched={int(ok2.sum())} sep_med={np.median(sep_as):.3f}as max={sep_as.max():.3f}as")
    ho=headline_ok[jj]; so=sat_ok[jj]; cv=common_valid[jj]
    p(f"  among matched: common_valid={int(cv.sum())} UNSAT(control)={int(ho.sum())} SATURATED={int(so.sum())} partial={int((~cv).sum())}")
    p(f"  matched P {q(gg.P.values)} depths1 {q(gg.depth1.values)}")
    p(f"  matched pred_exp {q(pe2)} |pred_exp| {q(np.abs(pe2))}")
    p(f"  matched pred_med {q(pm2)} |pred_med| {q(np.abs(pm2))}")
    p(f"  matched mean1018 {q(df.mean1018.values[jj])} (position-match aggregate only)")
    for lob,hib in [(0,1),(1,3),(3,10),(10,1e9)]:
        mb=cv&(gg.P.values>=lob)&(gg.P.values<hib)
        if mb.sum(): p(f"  Pbin {lob}-{hib}: common_valid matched={int(mb.sum())} unsat={int((mb&ho).sum())} sat={int((mb&so).sum())} med|pred_exp|={np.median(np.abs(pe2[mb])):.3f}")
    for sub in sorted(gg.subtype.unique()):
        ms=cv&(gg.subtype.values==sub)
        if ms.sum(): p(f"  subtype {sub}: common_valid={int(ms.sum())} unsat={int((ms&ho).sum())} sat={int((ms&so).sum())} med|pred_exp|={np.median(np.abs(pe2[ms])):.3f} medP={np.median(gg.P.values[ms]):.3f}")
match_report("ECL_all",ecl)
for sub in ["C","NC","CV"]:
    match_report(f"ECL_{sub}",ecl[ecl.subtype.values==sub])
open(f"{W}/00_stepzero_audit.txt","w").write("\n".join(L))
p("DONE stepzero")
