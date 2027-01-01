import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import warnings; warnings.filterwarnings('ignore')
import sys, csv
sys.path.insert(0, 'code')
from s3util import get, ls
import asdf

MAIN = [
    ("r0108701001001001001_0001", "A"),
    ("r0108701001001001001_0002", "A"),
    ("r0108702029001001012_0001", "B"),
    ("r0108702029001001012_0002", "B"),
]

def main():
    _, keys = ls("roman/public/1087/L2/")
    cal = [k for k, _, _ in keys if k.endswith("_cal.asdf")]
    exps = sorted(set(k.split('/')[-1].split('_wfi')[0] for k in cal))
    print("1087 L2 cal files", len(cal), "exposures", len(exps), flush=True)
    rows = []
    for exp, epoch in MAIN:
        dest = f"work/muse_kephotpix/cal/{exp}_wfi01_f146_wcs.asdf"
        get(f"roman/public/1087/L2/{exp}_wfi01_f146_wcs.asdf", dest)
        with asdf.open(dest) as af:
            m = af["roman"]["meta"]
            r = dict(exp=exp, epoch=epoch,
                     start=str(m["exposure"]["start_time"]),
                     exptime=float(m["exposure"]["effective_exposure_time"]),
                     filt=str(m["instrument"]["optical_element"]),
                     target_ra=float(m["pointing"]["target_ra"]),
                     target_dec=float(m["pointing"]["target_dec"]))
        rows.append(r); print("MAIN", r, flush=True)
    os.makedirs("work/muse_kephotpix", exist_ok=True)
    with open("work/muse_kephotpix/main_sample.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open("work/muse_kephotpix/inventory.txt", "w") as f:
        f.write(f"1087 L2 cal files {len(cal)} exposures {len(exps)}\n")
        for r in rows: f.write(str(r) + "\n")
    print("n_main_exp", len(rows), "detexp", len(rows) * 18)

if __name__ == "__main__":
    main()
