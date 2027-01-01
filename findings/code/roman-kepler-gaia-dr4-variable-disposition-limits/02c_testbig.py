import os,sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import io,time,requests,pandas as pd
rad=float(sys.argv[1]); cra=float(sys.argv[2]); cdec=float(sys.argv[3])
TAP="https://gea.esac.esa.int/tap-server/tap/sync"; HDR={"User-Agent":"sky-kepvar4/1.0 public-data research read-only TAP"}; Q=chr(39)
INFLAGS=["in_vari_agn","in_vari_cepheid","in_vari_classifier_feature","in_vari_classifier_result","in_vari_compact_companion","in_vari_eclipsing_binary","in_vari_flaring_star","in_vari_gvd_classifier_feature","in_vari_long_period_variable","in_vari_microlensing","in_vari_planetary_transit","in_vari_pms_oscillator","in_vari_rotation_modulation","in_vari_rrlyrae","in_vari_short_timescale","in_vari_unsupervised","in_vari_yso"]
SRC="g.source_id,g.ra,g.dec,g.pmra,g.pmdec,g.parallax,g.phot_g_mean_mag,g.phot_bp_mean_mag,g.phot_rp_mean_mag,g.ref_epoch,g.ruwe"
SUMCOLS=SRC+",s.range_mag_g_fov,s.trimmed_range_mag_g_fov,s.std_dev_mag_g_fov,s.iqr_mag_g_fov,s.num_selected_g_fov,s.median_mag_g_fov,s.time_duration_g_fov,"+",".join("s."+c for c in INFLAGS)
adql=f"SELECT {SUMCOLS} FROM gaiadr4.gaia_source AS g JOIN gaiadr4.vari_summary AS s ON g.source_id=s.source_id WHERE 1=CONTAINS(POINT({Q}ICRS{Q},g.ra,g.dec),CIRCLE({Q}ICRS{Q},{cra},{cdec},{rad}))"
t0=time.time(); r=requests.post(TAP,data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",MAXREC="500000",QUERY=adql),headers=HDR,timeout=300)
print("rad",rad,"HTTP",r.status_code,f"{time.time()-t0:.1f}s","bytes",len(r.text),flush=True)
if r.status_code==200 and not r.text.lstrip().startswith("<"):
    df=pd.read_csv(io.StringIO(r.text),dtype={"source_id":str}); print("n=",len(df),"MAXREC500k?",len(df)>=500000)
else: print(r.text[:400])
