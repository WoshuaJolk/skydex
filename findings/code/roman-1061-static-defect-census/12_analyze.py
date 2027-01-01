import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import glob, json
import numpy as np, pandas as pd

CH = "work/muse_1061hotpixels/chunks"
H, W = 4088, 4088
FILTS = ["F213", "F062", "F106", "F158", "F146"]

def load_chunk(path):
    z = np.load(path)
    d = {k: z[k] for k in ("ry","rx","rsig","iy","ix","isig","hy","hx","wy","wx","ny","nx")}
    d["valid_count"] = int(z["valid_count"]); d["filt"] = str(z["filt"]); d["pointing"] = int(z["pointing"])
    z.close()
    return d

def mask_of(z, yk, xk):
    m = np.zeros((H, W), bool)
    if len(z[yk]): m[z[yk], z[xk]] = True
    return m

def main():
    files = sorted(glob.glob(CH + "/*.npz"))
    print("chunks", len(files), flush=True)
    assert len(files) == 360, "expected 360 chunks, got %d" % len(files)
    sample = pd.read_csv("work/muse_1061hotpixels/main_sample.csv")
    exp_filt = dict(zip(sample.exp, sample.filt)); exp_pt = dict(zip(sample.exp, sample.pointing.astype(int)))
    # index chunk paths by (det, filt, pointing)
    by = {}
    for f in files:
        z = np.load(f); det = int(z["det"]); exp = str(z["exp"]); z.close()
        by[(det, exp_filt[exp], exp_pt[exp])] = f
    cell_rows = []; static_rows = []; pooled_rows = []
    for d in range(1, 19):
        pooled_seed = np.zeros((H, W), np.uint8); pooled_inv = np.zeros((H, W), np.uint8)
        hot20 = np.zeros((H, W), np.uint8); warm20 = np.zeros((H, W), np.uint8); dnu20 = np.zeros((H, W), np.uint8)
        pt_seed = {g: np.zeros((H, W), bool) for g in (0, 3, 5, 8)}
        pt_inv = {g: np.zeros((H, W), bool) for g in (0, 3, 5, 8)}
        filt_any = {}; filt_static = {}; filt_inv_any = {}
        for filt in FILTS:
            seedcnt = np.zeros((H, W), np.uint8); invcnt = np.zeros((H, W), np.uint8)
            hotcnt = np.zeros((H, W), np.uint8); warmcnt = np.zeros((H, W), np.uint8); dnucnt = np.zeros((H, W), np.uint8)
            valids = []; seedtot = []; chunks4 = []
            for g in sorted(exp_pt[k] for k in exp_pt if exp_filt[k] == filt):
                pass
            exps = [e for e in sample.exp if exp_filt[e] == filt]
            exps = sorted(exps, key=lambda e: exp_pt[e])
            assert len(exps) == 4
            for exp in exps:
                g = exp_pt[exp]; z = load_chunk(by[(d, filt, g)]); chunks4.append(z)
                seedtot.append(int(len(z["ry"]))); valids.append(z["valid_count"])
                ms = mask_of(z, "ry", "rx"); seedcnt += ms; pooled_seed += ms; pt_seed[g] |= ms
                mi = mask_of(z, "iy", "ix"); invcnt += mi; pooled_inv += mi; pt_inv[g] |= mi
                for arr, ky, kx, pool in [(hotcnt,"hy","hx",hot20),(warmcnt,"wy","wx",warm20),(dnucnt,"ny","nx",dnu20)]:
                    mm = mask_of(z, ky, kx); arr += mm; pool += mm
            filt_any[filt] = seedcnt >= 1; filt_inv_any[filt] = invcnt >= 1
            static = seedcnt >= 3; filt_static[filt] = static
            n_static = int(static.sum()); n4 = int((seedcnt == 4).sum()); n3 = int((seedcnt == 3).sum())
            sy, sx = np.nonzero(static)
            sigmap = {(int(y), int(x)): [] for y, x in zip(sy, sx)}
            sset = set(sigmap.keys())
            for z in chunks4:
                for y, x, s in zip(z["ry"].tolist(), z["rx"].tolist(), z["rsig"].tolist()):
                    if (y, x) in sset: sigmap[(y, x)].append(float(s))
            medsig = np.array([np.median(sigmap[(int(y), int(x))]) for y, x in zip(sy, sx)]) if n_static else np.array([])
            strong = medsig >= 20 if n_static else np.array([], bool)
            weak = medsig < 20 if n_static else np.array([], bool)
            hot_any_p = (hotcnt[sy, sx] >= 1) if n_static else np.array([], bool)
            warm_any_p = (warmcnt[sy, sx] >= 1) if n_static else np.array([], bool)
            hot_union = hotcnt >= 1; warm_union = warmcnt >= 1; hw_union = hot_union | warm_union
            row = dict(
                filt=filt, det=d, valid_median=int(np.median(valids)), seeds_per_exp=";".join(map(str, seedtot)),
                n_static=n_static, n4=n4, n3=n3, n_strong=int(strong.sum()), n_weak=int(weak.sum()),
                static_hot_any=int(hot_any_p.sum()), static_warm_any=int(warm_any_p.sum()),
                static_hw_any=int((hot_any_p | warm_any_p).sum()), static_neither=int((~(hot_any_p | warm_any_p)).sum()),
                static_hot_maj=int((hotcnt[sy, sx] >= 3).sum()) if n_static else 0,
                static_warm_maj=int((warmcnt[sy, sx] >= 3).sum()) if n_static else 0,
                static_dnu_any=int((dnucnt[sy, sx] >= 1).sum()) if n_static else 0,
                static_dnu_maj=int((dnucnt[sy, sx] >= 3).sum()) if n_static else 0,
                strong_hw_any=int((hot_any_p[strong] | warm_any_p[strong]).sum()) if n_static else 0,
                weak_hw_any=int((hot_any_p[weak] | warm_any_p[weak]).sum()) if n_static else 0,
                hot_union=int(hot_union.sum()), warm_union=int(warm_union.sum()), hw_union=int(hw_union.sum()),
                hot_union_static=int((hot_union & static).sum()), warm_union_static=int((warm_union & static).sum()),
                hw_union_static=int((hw_union & static).sum()),
                inv_static=int((invcnt >= 3).sum()), inv_n4=int((invcnt == 4).sum()),
                static_per1e6=n_static / max(float(np.median(valids)), 1) * 1e6,
            )
            cell_rows.append(row)
            tier = np.where(strong, "strong", "weak") if n_static else []
            for i, (y, x) in enumerate(zip(sy.tolist(), sx.tolist())):
                static_rows.append(dict(filt=filt, det=d, y=int(y), x=int(x), k=int(seedcnt[y, x]),
                                        median_sig=float(medsig[i]), tier=str(tier[i]),
                                        hotcnt=int(hotcnt[y, x]), warmcnt=int(warmcnt[y, x]), dnucnt=int(dnucnt[y, x])))
            print(row, flush=True)
            del seedcnt, invcnt, hotcnt, warmcnt, dnucnt, chunks4
        # pooled secondary for this detector
        distinct_pt = sum(pt_seed[g].astype(np.uint8) for g in pt_seed)
        distinct_filt = sum(filt_any[f].astype(np.uint8) for f in FILTS)
        pooled_repeat = (pooled_seed >= 3) & (distinct_pt >= 3) & (distinct_filt >= 2)
        distinct_pt_i = sum(pt_inv[g].astype(np.uint8) for g in pt_inv)
        distinct_filt_i = sum(filt_inv_any[f].astype(np.uint8) for f in FILTS)
        pooled_inv_repeat = (pooled_inv >= 3) & (distinct_pt_i >= 3) & (distinct_filt_i >= 2)
        any_static = np.zeros((H, W), bool); n_filt_static = np.zeros((H, W), np.uint8)
        for f in FILTS:
            any_static |= filt_static[f]; n_filt_static += filt_static[f]
        py, px = np.nonzero(pooled_repeat)
        prow = dict(
            det=d, pooled_repeat_n=int(pooled_repeat.sum()),
            pooled_repeat_hot_any20=int((hot20[py, px] >= 1).sum()) if len(py) else 0,
            pooled_repeat_warm_any20=int((warm20[py, px] >= 1).sum()) if len(py) else 0,
            pooled_repeat_hw_any20=int(((hot20[py, px] >= 1) | (warm20[py, px] >= 1)).sum()) if len(py) else 0,
            pooled_repeat_neither20=int(((hot20[py, px] < 1) & (warm20[py, px] < 1)).sum()) if len(py) else 0,
            pooled_repeat_in_any_primary=int(any_static[py, px].sum()) if len(py) else 0,
            pooled_repeat_only=int((pooled_repeat & ~any_static).sum()),
            static_in_ge1_filt=int(any_static.sum()), static_in_ge2_filt=int((n_filt_static >= 2).sum()),
            static_in_ge3_filt=int((n_filt_static >= 3).sum()),
            inv_pooled_repeat_n=int(pooled_inv_repeat.sum()),
            hot_union20=int((hot20 >= 1).sum()), warm_union20=int((warm20 >= 1).sum()),
        )
        pooled_rows.append(prow); print("POOLED", prow, flush=True)
    percell = pd.DataFrame(cell_rows)
    percell.to_csv("work/muse_1061hotpixels/per_cell.csv", index=False)
    pd.DataFrame(pooled_rows).sort_values("det").to_csv("work/muse_1061hotpixels/per_detector_pooled.csv", index=False)
    pd.DataFrame(static_rows).to_csv("work/muse_1061hotpixels/static_pixels.csv", index=False)
    headline = {}
    for filt in FILTS:
        sub = percell[percell.filt == filt]
        headline[filt] = dict(
            n_static=int(sub.n_static.sum()), n4=int(sub.n4.sum()), n3=int(sub.n3.sum()),
            n_strong=int(sub.n_strong.sum()), n_weak=int(sub.n_weak.sum()),
            static_hw_any=int(sub.static_hw_any.sum()), static_neither=int(sub.static_neither.sum()),
            static_hot_any=int(sub.static_hot_any.sum()), static_warm_any=int(sub.static_warm_any.sum()),
            static_hot_maj=int(sub.static_hot_maj.sum()), static_warm_maj=int(sub.static_warm_maj.sum()),
            hot_union=int(sub.hot_union.sum()), warm_union=int(sub.warm_union.sum()),
            hot_union_static=int(sub.hot_union_static.sum()), warm_union_static=int(sub.warm_union_static.sum()),
            inv_static=int(sub.inv_static.sum()), inv_n4=int(sub.inv_n4.sum()),
            cell_min_static=int(sub.n_static.min()), cell_max_static=int(sub.n_static.max()),
            cell_median_static=float(sub.n_static.median()),
            worst_det=int(sub.loc[sub.n_static.idxmax(), "det"]), best_det=int(sub.loc[sub.n_static.idxmin(), "det"]),
        )
        headline[filt]["frac_static_hw_any"] = headline[filt]["static_hw_any"] / max(headline[filt]["n_static"], 1)
    pooled_tot = pd.DataFrame(pooled_rows).select_dtypes(include=[np.integer]).sum(numeric_only=True).to_dict()
    headline["pooled_secondary_sums"] = {k: int(v) for k, v in pooled_tot.items()}
    headline["all_filters_sum_n_static"] = int(percell.n_static.sum())
    headline["all_filters_sum_inv_static"] = int(percell.inv_static.sum())
    with open("work/muse_1061hotpixels/headline.json", "w") as f: json.dump(headline, f, indent=2)
    print("HEADLINE", json.dumps(headline, indent=2), flush=True)

if __name__ == "__main__":
    main()
