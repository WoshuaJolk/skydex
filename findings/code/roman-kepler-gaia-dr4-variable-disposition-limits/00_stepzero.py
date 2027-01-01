import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import pyarrow.parquet as pq, glob
out=[]
def log(s): print(s,flush=True); out.append(str(s))
for name in ["work/pm/kepler1087/obj.parquet","work/pm/kepler1087/sel_all.parquet","work/pm/kepler1087/gaia_all.parquet","work/pm/kepler1087/first.parquet"]:
    try:
        pf=pq.ParquetFile(name); md=pf.metadata
        log(f"\n== {name} rows={md.num_rows} cols={pf.schema_arrow.names}")
        # row-group stats for ra/dec/mjd-like cols
        for c in pf.schema_arrow.names:
            if c.lower() in ("ra","dec","mjd","epoch","mag","f146","mag_f146") or "mjd" in c.lower():
                vals=[]
                for rg in range(md.num_row_groups):
                    st=md.row_group(rg).column(pf.schema_arrow.names.index(c)).statistics
                    if st and st.has_min_max: vals.append((st.min,st.max))
                if vals: log(f" {c}: min={min(v[0] for v in vals)} max={max(v[1] for v in vals)}")
    except Exception as e: log(f"{name} FAIL {e!r}")
fs=sorted(glob.glob("work/pm/kepler1087/roman/*f146.parquet"))
log(f"\nper-exposure f146 files={len(fs)}")
if fs:
    pf=pq.ParquetFile(fs[0]); log(f"roman0 cols={pf.schema_arrow.names} rows={pf.metadata.num_rows}")
    import pandas as pd
    df=pd.read_parquet(fs[0], columns=[c for c in pf.schema_arrow.names if c in ("ra_psf","dec_psf","psf_flux","psf_flux_err","sharpness","x_psf","y_psf")])
    log(df.describe().to_string())
# cones extent
import pandas as pd
cones=pd.read_csv("work/pm/kepler1087/cones.csv"); log(f"cones n={len(cones)} ra {cones.ra.min()}-{cones.ra.max()} dec {cones.dec.min()}-{cones.dec.max()}")
open("work/muse_kepvar4/stepzero.txt","w").write("\n".join(out))
