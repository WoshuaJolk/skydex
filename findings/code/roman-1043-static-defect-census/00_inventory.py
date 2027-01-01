import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import warnings; warnings.filterwarnings('ignore')
import sys, csv
sys.path.insert(0, 'code')
from s3util import get, ls
import asdf

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception:
        return 0.0

def main():
    _, keys = ls("roman/public/1043/L2/")
    cal = [k for k, _, _ in keys if k.endswith("_cal.asdf")]
    exp_filt = {}
    for k in cal:
        fn = k.split('/')[-1]
        if '_wfi01_' not in fn:
            continue
        exp = fn.split('_wfi')[0]
        filt = fn.split('_wfi01_')[-1].split('_cal.asdf')[0]
        exp_filt[exp] = filt
    exps = sorted(exp_filt)
    print("1043 L2 cal files", len(cal), "exposures", len(exps), flush=True)
    os.makedirs("work/muse_1043hotpixels/cal", exist_ok=True)
    rows = []
    for exp in exps:
        filt = exp_filt[exp]
        dest = f"work/muse_1043hotpixels/cal/{exp}_wfi01_{filt}_wcs.asdf"
        if not os.path.exists(dest):
            L = load1()
            if L >= 48:
                print("GATE load>=48 never-start", L, flush=True); sys.exit(4)
            if L >= 40:
                print("GATE load>=40 wait", L, "exit3 (rerun resumes)", flush=True); sys.exit(3)
            get(f"roman/public/1043/L2/{exp}_wfi01_{filt}_wcs.asdf", dest)
        with asdf.open(dest) as af:
            m = af["roman"]["meta"]
            ptg = m["pointing"]
            def g(d, k):
                try: return d[k]
                except Exception: return None
            r = dict(exp=exp, filt_key=filt,
                     start=str(m["exposure"]["start_time"]),
                     exptime=float(m["exposure"]["effective_exposure_time"]),
                     filt=str(m["instrument"]["optical_element"]),
                     target_ra=float(ptg["target_ra"]),
                     target_dec=float(ptg["target_dec"]),
                     pos_angle=g(ptg, "position_angle"),
                     roll=g(ptg, "roll_angle"))
        rows.append(r)
        print("WCS", r['exp'], r['filt'], r['start'][:10], f"{r['target_ra']:.5f}", f"{r['target_dec']:.5f}", flush=True)
    with open("work/muse_1043hotpixels/inventory_all.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open("work/muse_1043hotpixels/inventory.txt", "w") as f:
        f.write(f"1043 L2 cal files {len(cal)} exposures {len(exps)}\n")
        for r in rows: f.write(str(r) + "\n")
    print("INVENTORY DONE", len(rows), flush=True)

if __name__ == "__main__":
    main()
