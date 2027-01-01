import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
import l3io

# Schema-only audit: headers and array inventories. No pixel values are read,
# no noise statistic is computed. Run before RULES freeze evidence (as in muse_readnoise).
d = pd.read_csv("work/transients/followup/CT1_third_roman_visits.csv", dtype={"exp": str})
d = d[d["prog"]==1083].sort_values("start")
print("CT1 prog1083 rows", len(d), "filters", d["filt"].unique().tolist())
print("dates", sorted(d["start"].str[:10].unique()))
print("exptimes", sorted(d["exptime"].unique().tolist())[:5])
r = d.iloc[0]
exp, det, filt = str(r["exp"]), "wfi01", str(r["filt"]).lower()
key = f"roman/public/1083/L2/{exp}_{det}_{filt}_cal.asdf"
y, offs, fb, size = l3io.header(key)
print("KEY", key, "size", size, "nblocks", len(offs) if offs else None)
print(" arrays:", re.findall(r"\n  ([A-Za-z0-9_]+): !core/ndarray", y)[:40])
for nm in ("data","dq","dq2","err","var_poisson","var_rnoise","chisq","dumo","amp33","border_ref_pix_left"):
    print(" ", nm, l3io.find_source(y, nm))
print(" meta", {k: l3io.meta_bits(y).get(k) for k in ("exposure_time","conversion_megajanskys","pixel_area")})
hits = [ln.strip()[:160] for ln in y.splitlines() if "readnoise" in ln.lower() or "roman_wfi_gain" in ln.lower()][:4]
print(" readnoise/gain processing mentions:", len(hits))
print("AUDIT_SCHEMA_ONLY_DONE")
