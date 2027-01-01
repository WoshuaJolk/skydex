import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys
import time
import warnings

warnings.filterwarnings("ignore")

import numpy as np

sys.path.insert(0, "code")
sys.path.insert(0, "code/muse_1026cosmic")
from s3util import get  # noqa: E402

WORK = "work/muse_1026cosmic"


def load1():
    try:
        return float(open("/proc/loadavg").read().split()[0])
    except OSError:
        return float(os.getloadavg()[0])


def gate_wait(tag=""):
    # Brief gate: wait while 1-min load >= 40; never start at >= 48.
    while True:
        L = load1()
        with open(f"{WORK}/load_log.txt", "a") as fh:
            fh.write(f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} gate {tag} load1={L:.2f}\n")
        if L < 40.0:
            assert L < 48.0
            return L
        print(f"[gate] load1={L:.2f} waiting (>=40)", flush=True)
        time.sleep(15)


def fetch_detexp(exp, det, filt):
    """Fetch one L2 detector-exposure (remote ASDF read; full-file fallback
    parsed then deleted). Returns sci, err, dq, exptime, mode."""
    import asdf

    key = f"roman/public/1026/L2/{exp}_wfi{det:02d}_{filt}_cal.asdf"
    url = "https://stpubdata.s3.amazonaws.com/" + key
    try:
        with asdf.open(url) as af:
            r = af.tree["roman"]
            sci = np.asarray(r["data"], dtype=np.float32)
            err = np.asarray(r["err"], dtype=np.float32)
            dq = np.asarray(r["dq"])
            exptime = float(r["meta"]["exposure"]["effective_exposure_time"])
        return sci, err, dq, exptime, "remote"
    except Exception as e:
        print("remote failed", key, type(e).__name__, str(e)[:200], "fallback full download", flush=True)
        dest = f"{WORK}/cal_tmp.asdf"
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if os.path.exists(dest):
            os.remove(dest)
        get(key, dest)
        with asdf.open(dest, memmap=True) as af:
            r = af.tree["roman"]
            sci = np.asarray(r["data"], dtype=np.float32)
            err = np.asarray(r["err"], dtype=np.float32)
            dq = np.asarray(r["dq"])
            exptime = float(r["meta"]["exposure"]["effective_exposure_time"])
        os.remove(dest)
        return sci, err, dq, exptime, "full"
