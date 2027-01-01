import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import glob, json, itertools
import numpy as np, pandas as pd

CH = "work/muse_1043hotpixels/chunks"
H, W = 4088, 4088
EPOCHS = ["E0", "E1", "E2"]

def main():
    files = sorted(glob.glob(f"{CH}/*.npz"))
    print("chunks", len(files), flush=True)
    assert len(files) == 162, f"expected 162 chunks, got {len(files)}"
    main_rows = pd.read_csv("work/muse_1043hotpixels/main_sample.csv")
    epoch_of = dict(zip(main_rows.exp, main_rows.epoch))
    order = list(main_rows.exp)
    by_det = {}
    for f in files:
        z = np.load(f)
        by_det.setdefault(int(z["det"]), []).append((str(z["exp"]), epoch_of[str(z["exp"])], f, z))
    rows = []; static_rows = []; rtn_rows = []; pat_rows = []
    for d in range(1, 19):
        items = sorted(by_det[d], key=lambda t: order.index(t[0]))
        assert len(items) == 9
        seedcnt = np.zeros((H, W), np.uint8); invcnt = np.zeros((H, W), np.uint8)
        hotcnt = np.zeros((H, W), np.uint8); warmcnt = np.zeros((H, W), np.uint8); dnucnt = np.zeros((H, W), np.uint8)
        seedE = [np.zeros((H, W), np.uint8) for _ in range(3)]
        valids = []; seedtot = []
        for exp, epoch, f, z in items:
            seedtot.append(int(len(z["ry"]))); valids.append(int(z["valid_count"]))
            m = np.zeros((H, W), bool); m[z["ry"], z["rx"]] = True
            seedcnt += m; seedE[EPOCHS.index(epoch)] += m
            m = np.zeros((H, W), bool); m[z["iy"], z["ix"]] = True; invcnt += m
            for arr, ky, kx in [(hotcnt, "hy", "hx"), (warmcnt, "wy", "wx"), (dnucnt, "ny", "nx")]:
                m = np.zeros((H, W), bool)
                if len(z[ky]): m[z[ky], z[kx]] = True
                arr += m
        static = seedcnt >= 7
        n_static = int(static.sum())
        sy, sx = np.nonzero(static)
        sigmap = {(int(y), int(x)): [] for y, x in zip(sy, sx)}
        static_set = set(sigmap.keys())
        for exp, epoch, f, z in items:
            for y, x, s in zip(z["ry"].tolist(), z["rx"].tolist(), z["rsig"].tolist()):
                if (y, x) in static_set:
                    sigmap[(y, x)].append(float(s))
        medsig = np.array([np.median(sigmap[(int(y), int(x))]) for y, x in zip(sy, sx)]) if n_static else np.array([])
        strong = medsig >= 20 if n_static else np.array([], bool)
        weak = (medsig < 20) if n_static else np.array([], bool)
        hot_s = hotcnt[sy, sx] if n_static else np.array([]); warm_s = warmcnt[sy, sx] if n_static else np.array([])
        dnu_s = dnucnt[sy, sx] if n_static else np.array([])
        def cnt(mask): return int(mask.sum()) if n_static else 0
        hw_any = (hot_s >= 1) | (warm_s >= 1); hw_maj5 = (hot_s >= 5) | (warm_s >= 5)
        hot_union = hotcnt >= 1; warm_union = warmcnt >= 1; hw_union = hot_union | warm_union
        # epoch patterns for k>=2
        mask2 = seedcnt >= 2
        e0, e1, e2 = seedE
        code = (e0.astype(np.int32) * 16 + e1.astype(np.int32) * 4 + e2.astype(np.int32))
        bc = np.bincount(code[mask2].ravel(), minlength=64)
        pat = {}
        prow = dict(det=d)
        for a, b, c in itertools.product(range(4), repeat=3):
            v = int(bc[a * 16 + b * 4 + c]); pat[(a, b, c)] = v; prow[f"pat_{a}{b}{c}"] = v
        pat_rows.append(prow)
        rtn_pats = [(2,0,0),(0,2,0),(0,0,2),(3,0,0),(0,3,0),(0,0,3)]
        rtn_mask = np.zeros((H, W), bool)
        for p in rtn_pats:
            rtn_mask |= (e0 == p[0]) & (e1 == p[1]) & (e2 == p[2])
        ry_, rx_ = np.nonzero(rtn_mask)
        for y, x in zip(ry_.tolist(), rx_.tolist()):
            rtn_rows.append(dict(det=d, y=int(y), x=int(x),
                                 pattern=f"{int(e0[y,x])}{int(e1[y,x])}{int(e2[y,x])}",
                                 hotcnt=int(hotcnt[y, x]), warmcnt=int(warmcnt[y, x])))
        split2 = pat[(1,1,0)] + pat[(1,0,1)] + pat[(0,1,1)]
        all3_2of3 = int(((e0 >= 2) & (e1 >= 2) & (e2 >= 2)).sum())
        union_2of3 = int(((e0 >= 2) | (e1 >= 2) | (e2 >= 2)).sum())
        row = dict(
            det=d, valid_median=int(np.median(valids)), seeds_per_exp=";".join(map(str, seedtot)),
            n_static=n_static, n9=int((seedcnt == 9).sum()), n8=int((seedcnt == 8).sum()),
            n7=int((seedcnt == 7).sum()), n_ge6=int((seedcnt >= 6).sum()), n_ge8=int((seedcnt >= 8).sum()),
            n_strong=int(strong.sum()), n_weak=int(weak.sum()),
            static_hot_any=cnt(hot_s >= 1), static_warm_any=cnt(warm_s >= 1),
            static_hw_any=cnt(hw_any), static_neither=cnt(~hw_any),
            static_hot_maj5=cnt(hot_s >= 5), static_warm_maj5=cnt(warm_s >= 5),
            static_hw_maj5=cnt(hw_maj5),
            static_hot_maj7=cnt(hot_s >= 7), static_warm_maj7=cnt(warm_s >= 7),
            static_dnu_any=cnt(dnu_s >= 1), static_dnu_maj5=cnt(dnu_s >= 5),
            strong_hw_any=int(hw_any[strong].sum()) if n_static else 0,
            weak_hw_any=int(hw_any[weak].sum()) if n_static else 0,
            hot_union=int(hot_union.sum()), warm_union=int(warm_union.sum()), hw_union=int(hw_union.sum()),
            hot_union_static=int((hot_union & static).sum()),
            warm_union_static=int((warm_union & static).sum()),
            hw_union_static=int((hw_union & static).sum()),
            inv_static=int((invcnt >= 7).sum()), inv_n9=int((invcnt == 9).sum()),
            epochE0_2of3=int((e0 >= 2).sum()), epochE1_2of3=int((e1 >= 2).sum()), epochE2_2of3=int((e2 >= 2).sum()),
            all3_2of3=all3_2of3, union_2of3=union_2of3,
            rtn_candidates=int(rtn_mask.sum()), pat_split2=split2,
            static_per1e6=n_static / max(np.median(valids), 1) * 1e6,
        )
        rows.append(row)
        tier = np.where(strong, "strong", "weak") if n_static else []
        for i, (y, x) in enumerate(zip(sy.tolist(), sx.tolist())):
            static_rows.append(dict(det=d, y=int(y), x=int(x), k=int(seedcnt[y, x]),
                                    n0=int(e0[y, x]), n1=int(e1[y, x]), n2=int(e2[y, x]),
                                    median_sig=float(medsig[i]), tier=str(tier[i]),
                                    hotcnt=int(hotcnt[y, x]), warmcnt=int(warmcnt[y, x]),
                                    dnucnt=int(dnucnt[y, x])))
        print(row, flush=True)
    perdet = pd.DataFrame(rows).sort_values("det")
    perdet.to_csv("work/muse_1043hotpixels/per_detector.csv", index=False)
    pd.DataFrame(pat_rows).sort_values("det").to_csv("work/muse_1043hotpixels/epoch_patterns.csv", index=False)
    pd.DataFrame(static_rows).to_csv("work/muse_1043hotpixels/static_pixels.csv", index=False)
    pd.DataFrame(rtn_rows).to_csv("work/muse_1043hotpixels/rtn_candidates.csv", index=False)
    pats = pd.DataFrame(pat_rows)
    pat_tot = {c: int(pats[c].sum()) for c in pats.columns if c.startswith("pat_")}
    headline = dict(
        n_static=int(perdet.n_static.sum()), n9=int(perdet.n9.sum()), n8=int(perdet.n8.sum()),
        n7=int(perdet.n7.sum()), n_ge6=int(perdet.n_ge6.sum()), n_ge8=int(perdet.n_ge8.sum()),
        n_strong=int(perdet.n_strong.sum()), n_weak=int(perdet.n_weak.sum()),
        static_hot_any=int(perdet.static_hot_any.sum()), static_warm_any=int(perdet.static_warm_any.sum()),
        static_hw_any=int(perdet.static_hw_any.sum()), static_neither=int(perdet.static_neither.sum()),
        static_hot_maj5=int(perdet.static_hot_maj5.sum()), static_warm_maj5=int(perdet.static_warm_maj5.sum()),
        static_hw_maj5=int(perdet.static_hw_maj5.sum()),
        static_hot_maj7=int(perdet.static_hot_maj7.sum()), static_warm_maj7=int(perdet.static_warm_maj7.sum()),
        hot_union=int(perdet.hot_union.sum()), warm_union=int(perdet.warm_union.sum()), hw_union=int(perdet.hw_union.sum()),
        hot_union_static=int(perdet.hot_union_static.sum()), warm_union_static=int(perdet.warm_union_static.sum()),
        hw_union_static=int(perdet.hw_union_static.sum()),
        inv_static=int(perdet.inv_static.sum()), inv_n9=int(perdet.inv_n9.sum()),
        rtn_candidates=int(perdet.rtn_candidates.sum()), pat_split2=int(perdet.pat_split2.sum()),
        epochE0_2of3=int(perdet.epochE0_2of3.sum()), epochE1_2of3=int(perdet.epochE1_2of3.sum()),
        epochE2_2of3=int(perdet.epochE2_2of3.sum()),
        all3_2of3=int(perdet.all3_2of3.sum()), union_2of3=int(perdet.union_2of3.sum()),
        strong_hw_any=int(perdet.strong_hw_any.sum()), weak_hw_any=int(perdet.weak_hw_any.sum()),
        perdet_min_static=int(perdet.n_static.min()), perdet_max_static=int(perdet.n_static.max()),
        perdet_median_static=float(perdet.n_static.median()),
        worst_det=int(perdet.loc[perdet.n_static.idxmax(), "det"]),
        best_det=int(perdet.loc[perdet.n_static.idxmin(), "det"]),
        patterns=pat_tot,
    )
    headline["frac_static_hw_any"] = headline["static_hw_any"] / max(headline["n_static"], 1)
    headline["frac_hotunion_static"] = headline["hot_union_static"] / max(headline["hot_union"], 1)
    headline["frac_warmunion_static"] = headline["warm_union_static"] / max(headline["warm_union"], 1)
    headline["frac_hwunion_static"] = headline["hw_union_static"] / max(headline["hw_union"], 1)
    headline["jaccard_2of3_all"] = headline["all3_2of3"] / max(headline["union_2of3"], 1)
    with open("work/muse_1043hotpixels/headline.json", "w") as f:
        json.dump(headline, f, indent=2)
    print("HEADLINE", headline, flush=True)

if __name__ == "__main__":
    main()
