import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import io,time,datetime,requests,pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); RAW=os.path.join(ROOT,"work/muse_kepvar4/raw"); os.makedirs(RAW,exist_ok=True)
TAP="https://gea.esac.esa.int/tap-server/tap/sync"; HDR={"User-Agent":"sky-kepvar4/1.0 public-data research read-only TAP"}; Q=chr(39)
def qc(name,adql):
    t0=time.time()
    r=requests.post(TAP,data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",MAXREC="500000",QUERY=adql),headers=HDR,timeout=240)
    dt=time.time()-t0
    open(os.path.join(RAW,name+".adql.txt"),"w").write(adql+"\n")
    print(name,"HTTP",r.status_code,f"{dt:.1f}s",flush=True)
    if r.status_code!=200 or r.text.lstrip().startswith("<"): print(r.text[:300]); return None
    df=pd.read_csv(io.StringIO(r.text),dtype={"source_id":str}); df.to_csv(os.path.join(RAW,name+".csv"),index=False)
    print(name,"n=",len(df)); print(df.head(3).to_string()); return df
# K1 Sirius field gaia_source
qc("canary_K1_sirius",f"SELECT TOP 5 g.source_id,g.ra,g.dec,g.phot_g_mean_mag FROM gaiadr4.gaia_source AS g WHERE 1=CONTAINS(POINT({Q}ICRS{Q},g.ra,g.dec),CIRCLE({Q}ICRS{Q},101.287, -16.717,0.1))")
# K2 Kepler cone centre vari_summary join (cone 14: 290.97855,37.8199)
qc("canary_K2_kepcone",f"SELECT TOP 5 g.source_id,g.ra,g.dec,s.range_mag_g_fov FROM gaiadr4.gaia_source AS g JOIN gaiadr4.vari_summary AS s ON g.source_id=s.source_id WHERE 1=CONTAINS(POINT({Q}ICRS{Q},g.ra,g.dec),CIRCLE({Q}ICRS{Q},290.97855,37.8199,0.5))")
# known-pair unit check for angular metric is in 03_match (log)
print("CANARY DONE",datetime.datetime.now(datetime.timezone.utc).isoformat())
