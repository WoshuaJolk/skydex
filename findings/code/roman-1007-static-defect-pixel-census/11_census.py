import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import sys, time, csv, warnings; warnings.filterwarnings('ignore')
import numpy as np, asdf
sys.path.insert(0, 'code'); sys.path.insert(0, 'code/muse_1007hotpixels')
from s3util import get
import seedlib

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception:
        import subprocess
        return float(subprocess.check_output(["sysctl", "-n", "vm.loadavg"]).decode().split()[1])

def fetch(exp, d, filt):
    key = f"roman/public/1007/L2/{exp}_wfi{d:02d}_{filt}_cal.asdf"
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
        dest = "work/muse_1007hotpixels/cal_tmp.asdf"
        os.makedirs("work/muse_1007hotpixels", exist_ok=True)
        if os.path.exists(dest): os.remove(dest)
        get(key, dest)
        with asdf.open(dest, memmap=True) as af:
            r = af.tree["roman"]
            sci = np.asarray(r["data"], dtype=np.float32).copy()
            err = np.asarray(r["err"], dtype=np.float32).copy()
            dq = np.asarray(r["dq"]).copy()
            exptime = float(r["meta"]["exposure"]["effective_exposure_time"])
        os.remove(dest)
        return sci, err, dq, exptime, "full"

def main():
    rows = list(csv.DictReader(open("work/muse_1007hotpixels/main_sample.csv")))
    todo = []
    for r in rows:
        for d in range(1, 19):
            todo.append((r["exp"], d, int(r["pointing"]), r["filt"], int(r["repeat"]), float(r["exptime"])))
    assert len(todo) == 288
    os.makedirs("work/muse_1007hotpixels/chunks", exist_ok=True)
    for (exp, d, pointing, filt, repeat, exptime_csv) in todo:
        out = f"work/muse_1007hotpixels/chunks/{exp}_wfi{d:02d}.npz"
        if os.path.exists(out):
            print("skip", out, flush=True); continue
        L = load1()
        if L >= 48:
            print("GATE load>=48 never-start", L, flush=True); sys.exit(4)
        if L >= 40:
            print("GATE load>=40 wait", L, "exit3 (rerun resumes)", flush=True); sys.exit(3)
        t0 = time.time()
        sci, err, dq, exptime, mode = fetch(exp, d, filt)
        tdl = time.time() - t0
        t1 = time.time()
        s = seedlib.seeds(sci, err)
        dq64 = dq.astype(np.uint64)
        finite = np.isfinite(sci) & np.isfinite(err)
        hy, hx = np.nonzero((dq64 & 2048) != 0)
        wy, wx = np.nonzero((dq64 & 4096) != 0)
        ny, nx = np.nonzero((dq64 & 1) != 0)
        def filt2(yy, xx):
            m = finite[yy, xx]; return yy[m].astype(np.int32), xx[m].astype(np.int32)
        hy, hx = filt2(hy, hx); wy, wx = filt2(wy, wx); ny, nx = filt2(ny, nx)
        tp = time.time() - t1
        del sci, err, dq, dq64
        np.savez_compressed(out,
            exp=exp, det=d, pointing=pointing, filt=filt, repeat=repeat, exptime=exptime,
            valid_count=s["valid_count"], mode=mode,
            ry=s["ry"], rx=s["rx"], rsig=s["rsig"],
            iy=s["iy"], ix=s["ix"], isig=s["isig"],
            hy=hy, hx=hx, wy=wy, wx=wx, ny=ny, nx=nx,
            dl_sec=tdl, parse_sec=tp)
        print(f"done {exp} wfi{d:02d} seeds={len(s['ry'])} invseeds={len(s['iy'])} "
              f"HOT={len(hy)} WARM={len(wy)} fetch={tdl:.0f}s({mode}) seeds={tp:.0f}s load={load1():.1f}", flush=True)
    print("CENSUS COMPLETE", flush=True)

if __name__ == "__main__":
    main()
