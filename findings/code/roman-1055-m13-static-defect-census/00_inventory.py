import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import warnings; warnings.filterwarnings('ignore')
import sys, csv
sys.path.insert(0, 'code')
from s3util import get, ls
import asdf

# Frozen sample (RULES.md, 2026-12-14): 6 + 6 F146 staring exposures.
MAIN = [
    ("r0105501001001009001_0001", 0), ("r0105501001001009001_0002", 0),
    ("r0105501001001009001_0003", 0), ("r0105501001001009001_0004", 0),
    ("r0105501001001009001_0005", 0), ("r0105501001001009001_0006", 0),
    ("r0105502001001011001_0088", 1), ("r0105502001001011001_0089", 1),
    ("r0105502001001011001_0090", 1), ("r0105502001001011001_0091", 1),
    ("r0105502001001012001_0001", 1), ("r0105502001001012001_0002", 1),
]

def main():
    _, keys = ls("roman/public/1055/L2/")
    cal = [k for k, _, _ in keys if k.endswith("_cal.asdf")]
    exps = sorted(set(k.split('/')[-1].split('_wfi')[0] for k in cal))
    f146 = sorted(set(k.split('/')[-1].split('_wfi')[0] for k in cal if '_f146_' in k))
    print("1055 L2 cal files", len(cal), "exposures", len(exps), "F146 exposures", len(f146), flush=True)
    os.makedirs("work/muse_m13hotpixels/cal", exist_ok=True)
    rows = []
    for exp, date in MAIN:
        dest = f"work/muse_m13hotpixels/cal/{exp}_wfi01_f146_wcs.asdf"
        if not os.path.exists(dest):
            get(f"roman/public/1055/L2/{exp}_wfi01_f146_wcs.asdf", dest)
        with asdf.open(dest) as af:
            m = af["roman"]["meta"]
            r = dict(exp=exp, date=date,
                     start=str(m["exposure"]["start_time"]),
                     exptime=float(m["exposure"]["effective_exposure_time"]),
                     filt=str(m["instrument"]["optical_element"]),
                     target_ra=float(m["pointing"]["target_ra"]),
                     target_dec=float(m["pointing"]["target_dec"]))
            wi = m.get("wcsinfo") or {}
            r["ra_ref"] = float(wi.get("reference_ra", float('nan'))) if wi else float('nan')
            r["dec_ref"] = float(wi.get("reference_dec", float('nan'))) if wi else float('nan')
            r["roll_ref"] = float(wi.get("roll_angle", float('nan'))) if wi else float('nan')
        rows.append(r); print("MAIN", r, flush=True)
        os.remove(dest)  # header read; do not retain
    os.makedirs("work/muse_m13hotpixels", exist_ok=True)
    with open("work/muse_m13hotpixels/main_sample.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open("work/muse_m13hotpixels/inventory.txt", "w") as f:
        f.write(f"1055 L2 cal files {len(cal)} exposures {len(exps)} F146 exposures {len(f146)}\n")
        for r in rows: f.write(str(r) + "\n")
    print("n_main_exp", len(rows), "detexp", len(rows) * 18)

if __name__ == "__main__":
    main()
