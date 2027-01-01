import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import warnings
warnings.filterwarnings("ignore")
import sys, csv
sys.path.insert(0, "code")
sys.path.insert(0, "code/muse_kepcrosstalk")
from s3util import get, ls
import asdf
import xtlib

# Aggressor-side scale (saturated counts, median ERR/excess) is recorded by
# 11_passA_intra.py per det-exp chunk; this script does bucket + wcs only.
# No victim-position flux is examined here. See RULES amendment 2026-12-14.

def main():
    xtlib.gate_or_exit("00_inventory")
    _, keys = ls("roman/public/1087/L2/")
    cal = [k for k, _, _ in keys if k.endswith("_cal.asdf")]
    exps = sorted(set(k.split("/")[-1].split("_wfi")[0] for k in cal))
    print("1087 L2 cal files", len(cal), "exposures", len(exps), flush=True)
    rows = []
    for exp in xtlib.EXPS:
        ndet = sum(1 for k in cal if ("/" + exp + "_") in k and "_f146_cal.asdf" in k)
        dest = "work/muse_kepcrosstalk/cal/%s_wfi01_f146_wcs.asdf" % exp
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        get("roman/public/1087/L2/%s_wfi01_f146_wcs.asdf" % exp, dest)
        with asdf.open(dest) as af:
            m = af["roman"]["meta"]
            r = dict(exp=exp, ndet_f146_cal=ndet,
                     start=str(m["exposure"]["start_time"]),
                     exptime=float(m["exposure"]["effective_exposure_time"]),
                     filt=str(m["instrument"]["optical_element"]),
                     target_ra=float(m["pointing"]["target_ra"]),
                     target_dec=float(m["pointing"]["target_dec"]))
        rows.append(r)
        print("MAIN", r, flush=True)
        os.remove(dest)
    os.makedirs("work/muse_kepcrosstalk", exist_ok=True)
    with open("work/muse_kepcrosstalk/main_sample.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    with open("work/muse_kepcrosstalk/inventory.txt", "w") as f:
        f.write("1087 L2 cal files %d exposures %d\n" % (len(cal), len(exps)))
        for r in rows:
            f.write(str(r) + "\n")
    print("n_main_exp", len(rows), "detexp", len(rows) * 18)


if __name__ == "__main__":
    main()
