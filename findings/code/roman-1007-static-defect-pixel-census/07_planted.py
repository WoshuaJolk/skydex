import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import warnings; warnings.filterwarnings('ignore')
import sys, csv
import numpy as np, asdf
sys.path.insert(0, 'code'); sys.path.insert(0, 'code/muse_1007hotpixels')
from s3util import get
import seedlib

# Cell p00 F062 (4 repeats), wfi01. Exposure IDs from inventory main_sample.csv rows 0-3.
EXPS = ["r0100701001001003001_0001", "r0100701001001003001_0002",
        "r0100701001001003001_0003", "r0100701001001003001_0004"]
DET = 1
NCELL_POS = 40

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception:
        import subprocess
        return float(subprocess.check_output(["sysctl", "-n", "vm.loadavg"]).decode().split()[1])

def fetch(exp, d):
    key = f"roman/public/1007/L2/{exp}_wfi{d:02d}_f062_cal.asdf"
    url = "https://stpubdata.s3.amazonaws.com/" + key
    try:
        with asdf.open(url) as af:
            r = af.tree["roman"]
            return (np.asarray(r["data"], dtype=np.float32),
                    np.asarray(r["err"], dtype=np.float32),
                    np.asarray(r["dq"]).copy())
    except Exception as e:
        print("remote failed", key, e, "full download", flush=True)
        dest = "work/muse_1007hotpixels/cal_tmp_planted.asdf"
        os.makedirs("work/muse_1007hotpixels", exist_ok=True)
        if os.path.exists(dest): os.remove(dest)
        get(key, dest)
        with asdf.open(dest, memmap=True) as af:
            r = af.tree["roman"]
            out = (np.asarray(r["data"], dtype=np.float32).copy(),
                   np.asarray(r["err"], dtype=np.float32).copy(),
                   np.asarray(r["dq"]).copy())
        os.remove(dest); return out

def moffat_stamp(amp):
    yy, xx = np.mgrid[-3:4, -3:4]; fwhm = 1.7
    alpha = fwhm / 2.3548 / np.sqrt(2 ** (1 / 2.5) - 1)
    s = (1 + (yy ** 2 + xx ** 2) / alpha ** 2) ** (-2.5)
    return amp * s / s.max()

def main():
    L = load1()
    if L >= 48: print("GATE load>=48", L); sys.exit(4)
    if L >= 40: print("GATE load>=40", L, "exit3"); sys.exit(3)
    rows = list(csv.DictReader(open("work/muse_1007hotpixels/main_sample.csv")))
    exps = [r["exp"] for r in rows[:4]]
    assert exps == EXPS, (exps, EXPS)
    frames = [fetch(e, DET) for e in EXPS]
    print("fetched 4 wfi01 frames (cell p00 f062)", flush=True)
    base_masks = []
    for sci, err, dq in frames:
        s = seedlib.seeds(sci, err)
        m = np.zeros(sci.shape, bool); m[s["ry"], s["rx"]] = True
        base_masks.append(m)
        del s
    rng = np.random.default_rng(20261214)
    med = [float(np.nanmedian(f[0])) for f in frames]
    pos = []; tries = 0
    while len(pos) < NCELL_POS and tries < 500000:
        tries += 1
        y = int(rng.integers(12, 4076)); x = int(rng.integers(12, 4076))
        ok = True
        for k, (sci, err, dq) in enumerate(frames):
            if not (np.isfinite(sci[y, x]) and sci[y, x] < med[k] + 4 * err[y, x]): ok = False; break
            if int(dq[y, x]) & (2048 | 4096): ok = False; break
            if base_masks[k][y, x]: ok = False; break
            if not np.all(np.isfinite(sci[y-3:y+4, x-3:x+4])): ok = False; break
        if ok and all(abs(y-y2) + abs(x-x2) > 14 for y2, x2 in pos):
            pos.append((y, x))
    print("positions", len(pos), flush=True)
    del base_masks
    assert len(pos) == 40

    cells = ["static_strong", "static_weak", "firsthalf_only", "moving", "psf_static", "negative_static"]
    rows_out = []
    for cell in cells:
        hits = np.zeros((len(pos), 4), bool)
        invhits = np.zeros((len(pos), 4), bool)
        unshifted_hits = np.zeros((len(pos), 4), bool)
        for k, (sci0, err, dq) in enumerate(frames):
            sci = sci0.copy()
            for (y, x) in pos:
                a = float(err[y, x])
                if cell == "static_strong":
                    sci[y, x] += 30 * a
                elif cell == "static_weak":
                    sci[y, x] += 12 * a
                elif cell == "firsthalf_only":
                    if k < 2: sci[y, x] += 30 * a
                elif cell == "moving":
                    sci[y + 5 * k, x + 5 * k] += 30 * a
                elif cell == "psf_static":
                    sci[y-3:y+4, x-3:x+4] += moffat_stamp(30 * a)
                elif cell == "negative_static":
                    sci[y, x] -= 30 * a
            s = seedlib.seeds(sci, err)
            rmask = np.zeros(sci.shape, bool); rmask[s["ry"], s["rx"]] = True
            imask = np.zeros(sci.shape, bool); imask[s["iy"], s["ix"]] = True
            del s, sci
            for i, (y, x) in enumerate(pos):
                py, px = (y + 5 * k, x + 5 * k) if cell == "moving" else (y, x)
                hits[i, k] = rmask[py, px]
                unshifted_hits[i, k] = rmask[y, x]
                invhits[i, k] = imask[y, x]
            del rmask, imask
            print(cell, "repeat", k, "done", flush=True)
        per_exp = [int(hits[:, k].sum()) for k in range(4)]
        inv_per_exp = [int(invhits[:, k].sum()) for k in range(4)]
        kk = hits.sum(axis=1)
        half = ((hits[:, 0] & hits[:, 1] & ~hits[:, 2] & ~hits[:, 3]) |
                (hits[:, 2] & hits[:, 3] & ~hits[:, 0] & ~hits[:, 1]))
        if cell == "moving":
            n_static = int((unshifted_hits.sum(axis=1) >= 3).sum()); n_half = 0
        elif cell == "negative_static":
            n_static = int((invhits.sum(axis=1) >= 3).sum()); n_half = 0
        else:
            n_static = int((kk >= 3).sum()); n_half = int(half.sum())
        rows_out.append(dict(cell=cell, n=len(pos), rec_e0=per_exp[0], rec_e1=per_exp[1],
                             rec_e2=per_exp[2], rec_e3=per_exp[3],
                             n_static_or_invstatic=n_static, n_halfpattern=n_half,
                             inv_e0=inv_per_exp[0], inv_e1=inv_per_exp[1],
                             inv_e2=inv_per_exp[2], inv_e3=inv_per_exp[3]))
        print(rows_out[-1], flush=True)
    os.makedirs("work/muse_1007hotpixels", exist_ok=True)
    with open("work/muse_1007hotpixels/planted.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_out[0])); w.writeheader(); w.writerows(rows_out)
    print("PLANTED DONE", flush=True)

if __name__ == "__main__":
    main()
