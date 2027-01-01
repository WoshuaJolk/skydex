import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import io,time,datetime,requests,pandas as pd, numpy as np
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); RAW=os.path.join(ROOT,"work/muse_kepvar4/raw"); os.makedirs(RAW,exist_ok=True)
LOG=os.path.join(RAW,"query_log_tiles.txt"); TAP="https://gea.esac.esa.int/tap-server/tap/sync"; HDR={"User-Agent":"sky-kepvar4/1.0 public-data research read-only TAP"}; Q=chr(39)
def log(m):
    line="["+datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")+"] "+m; print(line,flush=True); open(LOG,"a").write(line+"\n")
def tap(name,adql,tries=3,timeout=300):
    out=os.path.join(RAW,name+".csv")
    if os.path.exists(out):
        n=sum(1 for _ in open(out))-1; log(f"{name} EXISTS reuse n={n}"); return pd.read_csv(out,dtype={"source_id":str})
    open(os.path.join(RAW,name+".adql.txt"),"w").write(adql+"\n")
    for a in range(tries):
        try:
            r=requests.post(TAP,data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",MAXREC="500000",QUERY=adql),headers=HDR,timeout=timeout)
            if r.status_code!=200 or r.text.lstrip().startswith("<"): log(f"{name} FAIL HTTP {r.status_code} {r.text[:120]!r}"); time.sleep(5*(a+1)); continue
            df=pd.read_csv(io.StringIO(r.text),dtype={"source_id":str})
            if len(df)>=500000: log(f"{name} WARNING MAXREC hit n={len(df)} TRUNCATED?")
            df.to_csv(out,index=False); log(f"{name} OK n={len(df)}"); return df
        except Exception as e: log(f"{name} FAIL {type(e).__name__} {e}"); time.sleep(5*(a+1))
    log(f"{name} NOT_CHECKED"); return None
INFLAGS=["in_vari_agn","in_vari_cepheid","in_vari_classifier_feature","in_vari_classifier_result","in_vari_compact_companion","in_vari_eclipsing_binary","in_vari_flaring_star","in_vari_gvd_classifier_feature","in_vari_long_period_variable","in_vari_microlensing","in_vari_planetary_transit","in_vari_pms_oscillator","in_vari_rotation_modulation","in_vari_rrlyrae","in_vari_short_timescale","in_vari_unsupervised","in_vari_yso"]
SRC="g.source_id,g.ra,g.dec,g.pmra,g.pmdec,g.parallax,g.phot_g_mean_mag,g.phot_bp_mean_mag,g.phot_rp_mean_mag,g.ref_epoch,g.ruwe"
SUMCOLS=SRC+",s.range_mag_g_fov,s.trimmed_range_mag_g_fov,s.std_dev_mag_g_fov,s.iqr_mag_g_fov,s.num_selected_g_fov,s.median_mag_g_fov,s.time_duration_g_fov,"+",".join("s."+c for c in INFLAGS)
tiles=[]
dec=36.5; row=0
while dec<=53.01:
    step=2.6/np.cos(np.radians(dec)); ra=279.0; col=0
    while ra<=303.01:
        tiles.append((f"tile_r{row:02d}_c{col:02d}",round(ra,4),round(dec,4),2.0)); ra+=step; col+=1
    dec+=2.6; row+=1
log(f"tiles n={len(tiles)}")
parts=[]; fails=[]
for tag,cra,cdec,rad in tiles:
    adql=(f"SELECT {SUMCOLS} FROM gaiadr4.gaia_source AS g JOIN gaiadr4.vari_summary AS s ON g.source_id=s.source_id "
          f"WHERE 1=CONTAINS(POINT({Q}ICRS{Q},g.ra,g.dec),CIRCLE({Q}ICRS{Q},{cra},{cdec},{rad}))")
    df=tap(tag,adql)
    if df is None: fails.append(tag)
    elif len(df): parts.append(df)
log(f"tiles done fails={fails}")
if parts:
    G=pd.concat(parts,ignore_index=True).drop_duplicates("source_id"); G.to_csv(os.path.join(RAW,"summary_all.csv"),index=False); log(f"summary TOTAL unique={len(G)}")
