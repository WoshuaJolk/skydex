import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, time
sys.path.insert(0, "code/muse_lmchotpixels")
import calio  # range-read L2 arrays from the public bucket (copied from muse_lmcpersistence)

WORK = "work/muse_lmchotpixels"

def load1():
    try:
        return float(open("/proc/loadavg").read().split()[0])
    except OSError:
        return float(os.getloadavg()[0])

def gate_wait(tag=""):
    while True:
        L = load1()
        with open(f"{WORK}/load_log.txt", "a") as fh:
            fh.write(f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} gate {tag} load1={L:.2f}\n")
        if L < 40.0:
            return L
        print(f"[gate] load1={L:.2f} waiting (>=40)", flush=True)
        time.sleep(20)

def fetch_detexp(prog, exp, det, filt="f146"):
    """Range-read SCI/ERR/DQ for one detector-exposure; nothing retained on disk."""
    key = f"roman/public/{prog}/L2/{exp}_wfi{det:02d}_{filt}_cal.asdf"
    arr, meta = calio.read_cal(key, names=("data", "dq", "err"))
    return arr["data"], arr["err"], arr["dq"], meta

def inverted_seed_mask(sci, err):
    """Seed-definition mirror on sign-flipped maps (PR923 detect_both inv arm):
    valid local minima with excN/ERR <= -10. Same neighbour/block maps."""
    import numpy as np
    sys.path.insert(0, "code/muse_lmchotpixels")
    from detect_fast import block_median, _pad
    a = sci.astype(np.float32); e = err.astype(np.float32)
    valid = np.isfinite(a) & np.isfinite(e) & (e > 0)
    bg = block_median(a, 128)
    af = np.where(np.isfinite(a), a, bg).astype(np.float64)
    p = _pad(af)
    neigh = [p[:-2, :-2], p[:-2, 1:-1], p[:-2, 2:], p[1:-1, :-2], p[1:-1, 2:], p[2:, :-2], p[2:, 1:-1], p[2:, 2:]]
    neigh_med = np.median(np.stack(neigh), axis=0)
    neigh_min = np.minimum.reduce(neigh)
    excN = af - neigh_med
    with np.errstate(invalid="ignore", divide="ignore"):
        sigN = excN / e.astype(np.float64)
    localmin = af <= np.minimum(neigh_min, af) + 1e-9
    seed = valid & localmin & (sigN <= -10.0)
    seed[:2, :] = False; seed[-2:, :] = False; seed[:, :2] = False; seed[:, -2:] = False
    return seed
