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
    os.makedirs("work/muse_kepcrosstalk/aggressors", exist_ok=True)
    for exp in xtlib.EXPS:
        for det in range(1, 19):
            out = "work/muse_kepcrosstalk/chunks/passA_%s_wfi%02d.npz" % (exp, det)
            aout = "work/muse_kepcrosstalk/aggressors/%s_wfi%02d.npz" % (exp, det)
            if os.path.exists(out) and os.path.exists(aout):
                print("skip", out, flush=True)
                continue
            xtlib.gate_or_exit("passA %s wfi%02d" % (exp, det))
            t0 = time.time()
            sci, err, dq, exptime, mode = xtlib.fetch_frame(exp, det)
            tdl = time.time() - t0
            t1 = time.time()
            bg = xtlib.block_median(sci)
            aggdata = xtlib.extract_aggressors(sci, err, dq, bg)
            satdil = xtlib.sat_dilated(dq)
            med_err = float(np.nanmedian(err))
            parity = (aggdata["clus"] % 2).astype(int)
            agg = xtlib.intra_aggregates(sci, err, dq, bg, satdil,
                                         aggdata["x"], aggdata["y"], aggdata["a"], parity)
            tmeas = time.time() - t1
            med_a = float(np.median(aggdata["a"])) if len(aggdata["a"]) else np.nan
            np.savez_compressed(out, agg=agg, exp=exp, det=det, exptime=exptime, mode=mode,
                                n_sat_total=aggdata["n_sat_total"], n_agg=len(aggdata["x"]),
                                n_lab=aggdata["n_lab"], med_err=med_err, med_a=med_a,
                                dl_sec=tdl, meas_sec=tmeas)
            np.savez_compressed(aout, x=aggdata["x"], y=aggdata["y"], a=aggdata["a"],
                                clus=aggdata["clus"], exp=exp, det=det)
            del sci, err, dq, bg, satdil, agg
            print("done %s wfi%02d n_agg=%d nsat=%d med_err=%.4g med_a=%.4g fetch=%.0fs meas=%.0fs load=%.1f"
                  % (exp, det, len(aggdata["x"]), aggdata["n_sat_total"], med_err, med_a, tdl, tmeas, xtlib.load1()), flush=True)
    print("PASSA COMPLETE", flush=True)


if __name__ == "__main__":
    main()
