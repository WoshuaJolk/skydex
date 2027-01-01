import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import io,time,requests,pandas as pd
TAP="https://gea.esac.esa.int/tap-server/tap/sync"; HDR={"User-Agent":"sky-kepvar4/1.0 public-data research read-only TAP"}; Q=chr(39)
adql=f"SELECT g.source_id,g.ra,g.dec,g.pmra,g.pmdec,g.parallax,g.phot_g_mean_mag,g.phot_bp_mean_mag,g.phot_rp_mean_mag,g.ref_epoch,g.ruwe,s.range_mag_g_fov,s.num_selected_g_fov FROM gaiadr4.gaia_source AS g JOIN gaiadr4.vari_summary AS s ON g.source_id=s.source_id WHERE 1=CONTAINS(POINT({Q}ICRS{Q},g.ra,g.dec),CIRCLE({Q}ICRS{Q},290.97855,37.8199,0.5))"
t0=time.time(); r=requests.post(TAP,data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",MAXREC="500000",QUERY=adql),headers=HDR,timeout=240); print("HTTP",r.status_code,time.time()-t0,"len",len(r.text))
df=pd.read_csv(io.StringIO(r.text),dtype={"source_id":str}); print("n=",len(df)); print(df.head())
