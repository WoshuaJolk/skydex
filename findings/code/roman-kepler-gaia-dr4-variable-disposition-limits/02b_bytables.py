import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
# By-id fetches for ALL vari_summary flag-positive ids (full cone-union universe, 2.79M rows).
# Chunk 10000 ids (timing-tested). Cached per chunk, resumable.
import io,time,datetime,requests,pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); RAW=os.path.join(ROOT,"work/muse_kepvar4/raw"); OUT=os.path.join(ROOT,"work/muse_kepvar4/results")
LOG=os.path.join(RAW,"query_log_bytables.txt"); TAP="https://gea.esac.esa.int/tap-server/tap/sync"; HDR={"User-Agent":"sky-kepvar4/1.0 public-data research read-only TAP"}
def log(m):
    line="["+datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")+"] "+m; print(line,flush=True); open(LOG,"a").write(line+"\n")
def tap(name,adql,tries=3):
    out=os.path.join(RAW,name+".csv")
    if os.path.exists(out):
        n=sum(1 for _ in open(out))-1; return pd.read_csv(out,dtype={"source_id":str})
    open(os.path.join(RAW,name+".adql.txt"),"w").write(adql+"\n")
    for a in range(tries):
        try:
            r=requests.post(TAP,data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",MAXREC="500000",QUERY=adql),headers=HDR,timeout=300)
            if r.status_code!=200 or r.text.lstrip().startswith("<"): log(f"{name} FAIL {r.status_code} {r.text[:100]!r}"); time.sleep(5*(a+1)); continue
            df=pd.read_csv(io.StringIO(r.text),dtype={"source_id":str}); df.to_csv(out,index=False); return df
        except Exception as e: log(f"{name} FAIL {type(e).__name__} {e}"); time.sleep(5*(a+1))
    log(f"{name} NOT_CHECKED"); return None
TABLES={ # name:(table,cols,flag,scope) scope=all|matched
 "classifier":("vari_classifier_result","s.classifier_best_class_name,s.classifier_best_class_prob,s.classifier_name","in_vari_classifier_result","matched"),
 "rrlyrae":("vari_rrlyrae","s.pf,s.p1_o,s.best_classification,s.peak_to_peak_g","in_vari_rrlyrae","all"),
 "cepheid":("vari_cepheid","s.pf,s.p1_o,s.type_best_classification,s.mode_best_classification,s.peak_to_peak_g","in_vari_cepheid","all"),
 "eclipsing":("vari_eclipsing_binary","s.frequency,s.sample_classification,s.derived_primary_ecl_depth,s.global_ranking","in_vari_eclipsing_binary","all"),
 "long_period":("vari_long_period_variable","s.model_phot_frequency,s.model_g_amplitude,s.chemical_type,s.score_lpv","in_vari_long_period_variable","all"),
 "short_timescale":("vari_short_timescale","s.frequency,s.amplitude_estimate","in_vari_short_timescale","all"),
 "rotation":("vari_rotation_modulation","s.best_rotation_period,s.best_rotation_period_error,s.max_fit_amplitude","in_vari_rotation_modulation","all"),
 "flaring":("vari_flaring_star","s.num_flares,s.flares_g_amplitude","in_vari_flaring_star","all"),
 "yso":("vari_yso","s.timescale_g,s.amplitude_g,s.periodicity_index_g","in_vari_yso","all"),
 "agn":("vari_agn","s.fractional_variability_g,s.half_range_g,s.qso_variability","in_vari_agn","all"),
 "pms_oscillator":("vari_pms_oscillator","s.membership_pms_osc,s.num_frequencies","in_vari_pms_oscillator","all"),
}
G=pd.read_csv(os.path.join(OUT,"matched_summary.csv"),dtype={"source_id":str})
def truthy(s): return s.astype(str).str.lower().isin(["true","1"])
matched=set(G.loc[G.tier.isin(["primary_pm","secondary_nopm_cat","near_0p3_2"]),"source_id"].astype(str))
CH=10000
for tname,(tab,cols,flag,scope) in TABLES.items():
    ids=G.loc[truthy(G[flag]),"source_id"].astype(str).tolist()
    if scope=="matched": ids=[i for i in ids if i in matched]
    log(f"{tname} scope={scope} ids={len(ids)} chunks={max(1,(len(ids)+CH-1)//CH) if ids else 0}")
    parts=[]; fails=0
    for k in range(0,len(ids),CH):
        chunk=ids[k:k+CH]
        adql=f"SELECT s.source_id,{cols} FROM gaiadr4.{tab} AS s WHERE s.source_id IN ({','.join(chunk)})"
        df=tap(f"{tname}flag_{k//CH:03d}",adql)
        if df is None: fails+=1
        elif len(df): parts.append(df)
    if parts:
        T=pd.concat(parts,ignore_index=True).drop_duplicates("source_id"); T.to_csv(os.path.join(RAW,f"{tname}.csv"),index=False); log(f"{tname} TOTAL={len(T)} fails={fails} (ids={len(ids)})")
    else:
        pd.DataFrame(columns=["source_id"]).to_csv(os.path.join(RAW,f"{tname}.csv"),index=False); log(f"{tname} TOTAL=0 fails={fails} (ids={len(ids)})")
log("BYTABLES DONE")
