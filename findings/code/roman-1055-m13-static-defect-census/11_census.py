import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import sys, time, csv, warnings; warnings.filterwarnings('ignore')
import numpy as np
sys.path.insert(0, 'code'); sys.path.insert(0, 'code/muse_m13hotpixels')
import seedlib
from gate import gate_wait, load1
from calio import read_cal

def main():
    rows = list(csv.DictReader(open("work/muse_m13hotpixels/main_sample.csv")))
    todo = []
    for r in rows:
        for d in range(1, 19):
            todo.append((r["exp"], d, int(r["date"]), r["start"][:10], float(r["exptime"])))
    os.makedirs("work/muse_m13hotpixels/chunks", exist_ok=True)
    logf = open("work/muse_m13hotpixels/census_log.csv", "a", newline="")
    w = csv.writer(logf)
    if logf.tell() == 0:
        w.writerow(["exp","det","date","nloose","nseed10","ninvloose","ninv10","nvalid","date_str","gate_waits","load_at_launch","seconds"])
    for (exp, d, date, datestr, exptime_csv) in todo:
        out = f"work/muse_m13hotpixels/chunks/{exp}_wfi{d:02d}.npz"
        if os.path.exists(out):
            print("skip", out, flush=True); continue
        waits, L = gate_wait(f"{exp} wfi{d:02d}")
        t0 = time.time()
        key = f"roman/public/1055/L2/{exp}_wfi{d:02d}_f146_cal.asdf"
        a, meta = read_cal(key, names=("data", "dq", "err"), nchunk=3)
        sci = np.asarray(a["data"], dtype=np.float32)
        err = np.asarray(a["err"], dtype=np.float32)
        dq = np.asarray(a["dq"])
        exptime = float(meta.get("exptime") or exptime_csv)
        y, x, sg, ex, nvalid = seedlib.seed_list(sci, err, sigmin=5.0)
        yi, xi, sgi, exi, _ = seedlib.seed_list(-sci, err, sigmin=5.0)
        finite = np.isfinite(sci) & np.isfinite(err)
        dq64 = dq.astype(np.uint64)
        def coords(bit):
            yy, xx = np.nonzero((dq64 & np.uint64(bit)) != 0)
            m = finite[yy, xx]
            return yy[m].astype(np.int32), xx[m].astype(np.int32)
        hy, hx = coords(2048); wy, wx = coords(4096); ny, nx = coords(1)
        np.savez_compressed(out,
            exp=exp, det=d, date=date, date_str=datestr, filt="F146", exptime=exptime,
            valid_count=nvalid,
            y=y, x=x, sig=sg, exc=ex,
            yi=yi, xi=xi, sigi=sgi, exci=exi,
            hy=hy, hx=hx, wy=wy, wx=wx, ny=ny, nx=nx)
        n10 = int((sg >= 10).sum()); ni10 = int((sgi >= 10).sum())
        w.writerow([exp, d, date, len(y), n10, len(yi), ni10, nvalid, datestr, waits, round(L,2), round(time.time()-t0,1)])
        logf.flush()
        print(f"done {exp} wfi{d:02d} loose={len(y)} seed10={n10} inv10={ni10} HOT={len(hy)} WARM={len(wy)} load={L:.1f} waits={waits} s={time.time()-t0:.0f}", flush=True)
        del a, sci, err, dq, dq64
    logf.close()
    print("CENSUS COMPLETE", flush=True)

if __name__ == "__main__":
    main()
