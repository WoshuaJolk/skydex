import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import warnings
warnings.filterwarnings("ignore")
import sys, time
sys.path.insert(0, "code/muse_kepcrosstalk")
import numpy as np
import xtlib

def main():
    os.makedirs("work/muse_kepcrosstalk/chunks", exist_ok=True)
    for exp in xtlib.EXPS:
        out = "work/muse_kepcrosstalk/chunks/inter_%s.npz" % exp
        if os.path.exists(out):
            print("skip", out, flush=True)
            continue
        aggs = {}
        for det in range(1, 19):
            z = np.load("work/muse_kepcrosstalk/aggressors/%s_wfi%02d.npz" % (exp, det))
            aggs[det] = (z["x"], z["y"], z["a"])
        agg = np.zeros((18, 18, 4, 3, xtlib.NSTAT))
        for vdet in range(1, 19):
            xtlib.gate_or_exit("passB %s victim wfi%02d" % (exp, vdet))
            t0 = time.time()
            sci, err, dq, exptime, mode = xtlib.fetch_frame(exp, vdet)
            bg = xtlib.block_median(sci)
            satdil = xtlib.sat_dilated(dq)
            for adet in range(1, 19):
                if adet == vdet:
                    continue
                ax, ay, aa = aggs[adet]
                agg[adet - 1, vdet - 1] = xtlib.inter_aggregates_vsci(
                    sci, err, dq, bg, satdil, ax, ay, aa)
            print("victim %s wfi%02d done %.0fs load=%.1f" % (exp, vdet, time.time() - t0, xtlib.load1()), flush=True)
            del sci, err, dq, bg, satdil
        np.savez_compressed(out, agg=agg, exp=exp)
    print("PASSB COMPLETE", flush=True)


if __name__ == "__main__":
    main()
