import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import io, time, datetime
import numpy as np, pandas as pd, requests
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
RES=os.path.join(ROOT,"work/muse_m13brightflux/results"); RAW=os.path.join(ROOT,"work/muse_m13brightflux/raw")
os.makedirs(RAW,exist_ok=True)
U=pd.read_csv(RES+"/unknowns_all.csv")
unk=U[U.verdict.str.startswith("UNKNOWN")].copy()
unk=unk.sort_values("abslogRstamp",ascending=False).head(20) if "abslogRstamp" in unk else unk.head(20)
print("fresh SIMBAD targets (UNKNOWN verdict, cap20) n=%d"%len(unk),flush=True)
TAP="https://simbad.cfa.harvard.edu/simbad/sim-tap/sync"; HDR={"User-Agent":"sky-m13brightflux/1.0 public-data research read-only TAP"}
def slog(m):
    line="["+datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")+"] "+m; print(line,flush=True)
    open(RAW+"/simbad_query_log.txt","a").write(line+"\n")
def simtap(name,ra,dec,tries=2):
    adql="SELECT main_id, otype, ra, dec, DISTANCE(POINT("+chr(39)+"ICRS"+chr(39)+",ra,dec),POINT("+chr(39)+"ICRS"+chr(39)+","+format(float(ra),".6f")+chr(44)+format(float(dec),".6f")+"))*3600 AS sep FROM basic WHERE 1=CONTAINS(POINT("+chr(39)+"ICRS"+chr(39)+",ra,dec),CIRCLE("+chr(39)+"ICRS"+chr(39)+","+format(float(ra),".6f")+chr(44)+format(float(dec),".6f")+","+format(2.0/3600,".6f")+")) ORDER BY sep"
    open(os.path.join(RAW,name+".adql.txt"),"w").write(adql+"\n")
    for a in range(tries):
        try:
            r=requests.post(TAP,data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",QUERY=adql),headers=HDR,timeout=90)
            if r.status_code!=200 or r.text.lstrip().startswith("<"):
                slog(name+" FAILED HTTP %d head=%r"%(r.status_code,r.text[:160])); time.sleep(2); continue
            df=pd.read_csv(io.StringIO(r.text)); df.to_csv(os.path.join(RAW,name+".csv"),index=False); slog(name+" OK n=%d"%len(df)); return df
        except Exception as e:
            slog(name+" FAILED %s %s"%(type(e).__name__,e)); time.sleep(2)
    return None
simb=pd.read_csv(os.path.join(ROOT,"work/m13/ext/simbad_field_0p75deg.csv"))
canrow=simb.iloc[0]; can=simtap("simbad_canary_field",float(canrow.ra),float(canrow.dec))
canok=can is not None and len(can)>=1
slog("SIMBAD CANARY on-disk-field-row %s %s n=%s"%("PASS" if canok else "FAIL",canrow.main_id,None if can is None else len(can)))
rows=[]
if canok:
    for _,r in unk.iterrows():
        sid=str(int(r.dr4_source_id)) if np.isfinite(r.dr4_source_id) else "unk%d"%int(r.unk_rank)
        df=simtap("simbad_"+sid,float(r.ra),float(r.dec))
        verdict="NOT_CHECKED" if df is None else ("HIT: "+" ; ".join("%s (%s, %.2fas)"%(a,b,c) for a,b,c in zip(df.main_id,df.otype,df.sep)) if len(df) else "no SIMBAD hit within 2as")
        rows.append(dict(unk_rank=int(r.unk_rank),dr4_source_id=sid,simbad_fresh=verdict))
else:
    slog("SIMBAD canary failed: cones NOT attempted (NOT_CHECKED)")
SR=pd.DataFrame(rows); SR.to_csv(RES+"/simbad_fresh.csv",index=False)
print("simbad done rows=%d"%len(SR),flush=True)
