import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_k]="1"
# Concatenate minor tables into one bundle text (staging file-count limit).
import pandas as pd
W="work/muse_pndeep"
parts=[]
def add(name,path,raw=False):
    parts.append(f"### {name}\n")
    if raw:
        parts.append(open(path).read()+"\n")
    else:
        try:
            d=pd.read_csv(path); parts.append(d.to_csv(index=False))
        except Exception as e:
            parts.append(f"(missing/unreadable: {e})\n")
    parts.append("\n")
add("stepzero_audit.txt",f"{W}/stepzero_audit.txt",raw=True)
add("control_counts_cosmos.csv",f"{W}/control_counts_cosmos.csv")
add("locus_percentiles_cosmos.csv",f"{W}/locus_percentiles_cosmos.csv")
add("simbad_matched_staged_cosmos.csv",f"{W}/simbad_matched_staged_cosmos.csv")
add("kepler_tier_counts.csv",f"{W}/kepler_tier_counts.csv")
add("kepler_splithalf.csv",f"{W}/kepler_splithalf.csv")
add("kepler_recovery.csv",f"{W}/kepler_recovery.csv")
add("simbad_matched_staged_kepler_PNonly",f"{W}/simbad_matched_staged_kepler.csv")  # filtered below if huge
add("pixel_checks.csv",f"{W}/pixel_checks.csv")
add("disposition.csv",f"{W}/disposition.csv")
add("simbad_cones_finalists.csv",f"{W}/simbad_cones_finalists.csv")
add("skydex_matches.txt",f"{W}/skydex_matches.txt",raw=True)
add("select_summary.json",f"{W}/select_summary.json",raw=True)
txt="".join(parts)
# slim the staged-kepler full table to PN+HII rows to keep bundle <480KB (full CSV retained in work/)
try:
    d=pd.read_csv(f"{W}/simbad_matched_staged_kepler.csv")
    slim=d[d.otype.isin(["PN","HII"])].to_csv(index=False)
    if len(txt)>470000:
        # replace the full staged section with slim version
        i0=txt.index("### simbad_matched_staged_kepler_PNonly\n"); i1=txt.index("\n### pixel_checks.csv")
        txt=txt[:i0]+"### simbad_matched_staged_kepler_PNonly\n"+slim+"\n"+txt[i1+1:]
        print("slimmed staged-kepler section",len(slim),flush=True)
except Exception as e:
    print("slim fail",e,flush=True)
open(f"{W}/tables_bundle.txt","w").write(txt)
print("bundle bytes",len(txt.encode()),flush=True)
assert len(txt.encode())<480000, "bundle too large"
print("DONE08",flush=True)
