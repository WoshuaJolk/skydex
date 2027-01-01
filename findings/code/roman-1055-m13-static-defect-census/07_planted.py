import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import sys, csv, warnings; warnings.filterwarnings('ignore')
import numpy as np
sys.path.insert(0, 'code'); sys.path.insert(0, 'code/muse_m13hotpixels')
import seedlib
from gate import gate_wait
from calio import read_cal

EXPS = [  # frozen order: date0 x6, then date1 x6
    ("r0105501001001009001_0001",0),("r0105501001001009001_0002",0),
    ("r0105501001001009001_0003",0),("r0105501001001009001_0004",0),
    ("r0105501001001009001_0005",0),("r0105501001001009001_0006",0),
    ("r0105502001001011001_0088",1),("r0105502001001011001_0089",1),
    ("r0105502001001011001_0090",1),("r0105502001001011001_0091",1),
    ("r0105502001001012001_0001",1),("r0105502001001012001_0002",1),
]
DET = 1
NCELL_POS = 40
CELLS = ["static_strong","static_weak","transient","epoch0_only","moving","psf_static","negative_static"]

def fetch(exp):
    key = f"roman/public/1055/L2/{exp}_wfi{DET:02d}_f146_cal.asdf"
    a, meta = read_cal(key, names=("data", "dq", "err"), nchunk=3)
    return (np.asarray(a["data"], dtype=np.float32),
            np.asarray(a["err"], dtype=np.float32),
            np.asarray(a["dq"]))

def moffat_stamp(amp):
    yy, xx = np.mgrid[-3:4, -3:4]; fwhm = 1.7
    alpha = fwhm / 2.3548 / np.sqrt(2 ** (1 / 2.5) - 1)
    s = (1 + (yy ** 2 + xx ** 2) / alpha ** 2) ** (-2.5)
    return amp * s / s.max()

def main():
    # Pass 1: baseline seed masks + quiet statistics (bool masks only, memory-lean)
    base_masks = []
    medians = []
    frames_meta = []  # (finite, quiet-value) booleans kept compactly below instead
    quiet_vals = []   # per frame: sci < median+4err and finite (bool)
    hw_masks = []
    for exp, date in EXPS:
        gate_wait(f"planted-baseline {exp}")
        sci, err, dq = fetch(exp)
        y, x, sg, ex, nv = seedlib.seed_list(sci, err, sigmin=10.0)
        m = np.zeros(sci.shape, bool); m[y, x] = True
        base_masks.append(m); del y, x, sg, ex
        med = float(np.nanmedian(sci)); medians.append(med)
        quiet_vals.append(np.isfinite(sci) & np.isfinite(err) & (sci < med + 4 * np.where(np.isfinite(err), err, np.inf)))
        hw_masks.append(((dq.astype(np.uint64) & np.uint64(2048 | 4096)) != 0))
        # 7x7 finite test needs sci itself; recompute cheaply from a finite mask pass:
        frames_meta.append(np.isfinite(sci))
        print("baseline", exp, "seeds10", int(m.sum()), flush=True)
        del sci, err, dq, m
    rng = np.random.default_rng(20261214)
    pos = []; tries = 0
    while len(pos) < NCELL_POS and tries < 2000000:
        tries += 1
        y = int(rng.integers(40, 4040)); x = int(rng.integers(40, 4040))
        ok = True
        for k in range(12):
            if not quiet_vals[k][y, x]: ok = False; break
            if hw_masks[k][y, x]: ok = False; break
            if base_masks[k][y, x]: ok = False; break
            if not frames_meta[k][y-3:y+4, x-3:x+4].all(): ok = False; break
        if ok and all(abs(y-y2) + abs(x-x2) > 14 for y2, x2 in pos):
            pos.append((y, x))
    print("positions", len(pos), "tries", tries, flush=True)
    del base_masks, quiet_vals, hw_masks, frames_meta
    assert len(pos) == NCELL_POS, f"only {len(pos)} quiet positions"

    # Pass 2: all cells per exposure (one fetch per exposure)
    hits = {c: np.zeros((len(pos), 12), bool) for c in CELLS}
    invhits = {c: np.zeros((len(pos), 12), bool) for c in CELLS}
    nominal_hits = {c: np.zeros((len(pos), 12), bool) for c in CELLS}
    for k, (exp, date) in enumerate(EXPS):
        gate_wait(f"planted-cell {exp}")
        sci0, err, dq0 = fetch(exp)
        for cell in CELLS:
            sci = sci0.copy()
            for (y, x) in pos:
                a = float(err[y, x]) if np.isfinite(err[y, x]) else 1.0
                if cell == "static_strong":
                    sci[y, x] += 30 * a
                elif cell == "static_weak":
                    sci[y, x] += 12 * a
                elif cell == "transient":
                    if k == 0: sci[y, x] += 30 * a
                elif cell == "epoch0_only":
                    if k < 6: sci[y, x] += 30 * a
                elif cell == "moving":
                    sci[y + 3 * k, x + 3 * k] += 30 * a
                elif cell == "psf_static":
                    sci[y-3:y+4, x-3:x+4] += moffat_stamp(30 * a)
                elif cell == "negative_static":
                    sci[y, x] -= 30 * a
            y2, x2, sg2, ex2, _ = seedlib.seed_list(sci, err, sigmin=10.0)
            rmask = np.zeros(sci.shape, bool); rmask[y2, x2] = True
            del y2, x2, sg2, ex2, sci
            for i, (y, x) in enumerate(pos):
                py, px = (y + 3 * k, x + 3 * k) if cell == "moving" else (y, x)
                hits[cell][i, k] = rmask[py, px]
                nominal_hits[cell][i, k] = rmask[y, x]
            del rmask
            if cell == "negative_static":
                sci = sci0.copy()
                for (y, x) in pos:
                    a = float(err[y, x]) if np.isfinite(err[y, x]) else 1.0
                    sci[y, x] -= 30 * a
                yi, xi, sgi, exi, _ = seedlib.seed_list(-sci, err, sigmin=10.0)
                imask = np.zeros(sci.shape, bool); imask[yi, xi] = True
                del yi, xi, sgi, exi, sci
                for i, (y, x) in enumerate(pos):
                    invhits[cell][i, k] = imask[y, x]
                del imask
            print(cell, "exp", k, "done", flush=True)
        del sci0, err, dq0

    rows = []
    for cell in CELLS:
        h = hits[cell]; ih = invhits[cell]; nh = nominal_hits[cell]
        k0 = h[:, :6].sum(axis=1); k1 = h[:, 6:].sum(axis=1)
        tierX = int(((k0 >= 3) & (k1 >= 3)).sum())
        rtn_pat = int((((k0 >= 3) & (k1 == 0)) | ((k1 >= 3) & (k0 == 0))).sum())
        if cell == "moving":
            tierX_nom = int(((nh[:, :6].sum(axis=1) >= 3) & (nh[:, 6:].sum(axis=1) >= 3)).sum())
        else:
            tierX_nom = tierX
        inv_tierX = int(((ih[:, :6].sum(axis=1) >= 3) & (ih[:, 6:].sum(axis=1) >= 3)).sum())
        rows.append(dict(cell=cell, n=len(pos),
                         hits_per_exp=";".join(str(int(h[:, k].sum())) for k in range(12)),
                         n_tierX=tierX_nom, n_rtn_pattern=rtn_pat,
                         n_inv_tierX=inv_tierX,
                         median_k0=float(np.median(k0)), median_k1=float(np.median(k1))))
        print(rows[-1], flush=True)
    os.makedirs("work/muse_m13hotpixels", exist_ok=True)
    with open("work/muse_m13hotpixels/planted.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("PLANTED DONE", flush=True)

if __name__ == "__main__":
    main()
