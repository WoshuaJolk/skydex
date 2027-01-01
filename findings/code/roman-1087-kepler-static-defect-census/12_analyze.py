import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import glob, json
import numpy as np, pandas as pd

CH = "work/muse_kephotpix/chunks"
H, W = 4088, 4088

def main():
    files = sorted(glob.glob(f"{CH}/*.npz"))
    print("chunks", len(files), flush=True)
    assert len(files) == 72, f"expected 72 chunks, got {len(files)}"
    main_rows = pd.read_csv("work/muse_kephotpix/main_sample.csv")
    epoch_of = dict(zip(main_rows.exp, main_rows.epoch))
    by_det = {}
    for f in files:
        z = np.load(f)
        by_det.setdefault(int(z["det"]), []).append((str(z["exp"]), epoch_of[str(z["exp"])], f, z))
    rows = []
    static_rows = []
    rtn_rows = []
    for d in range(1, 19):
        items = sorted(by_det[d], key=lambda t: t[0])
        # order A1 A2 B1 B2 by sampling csv order
        order = list(main_rows.exp)
        items = sorted(items, key=lambda t: order.index(t[0]))
        assert len(items) == 4
        seedcnt = np.zeros((H, W), np.uint8)
        invcnt = np.zeros((H, W), np.uint8)
        hotcnt = np.zeros((H, W), np.uint8)
        warmcnt = np.zeros((H, W), np.uint8)
        dnucnt = np.zeros((H, W), np.uint8)
        seedA = np.zeros((H, W), np.uint8); seedB = np.zeros((H, W), np.uint8)
        valids = []
        seedtot = []
        for exp, epoch, f, z in items:
            seedtot.append(int(len(z["ry"])))
            valids.append(int(z["valid_count"]))
            m = np.zeros((H, W), bool); m[z["ry"], z["rx"]] = True
            seedcnt += m
            if epoch == "A": seedA += m
            else: seedB += m
            m = np.zeros((H, W), bool); m[z["iy"], z["ix"]] = True; invcnt += m
            for arr, ky, kx in [(hotcnt, "hy", "hx"), (warmcnt, "wy", "wx"), (dnucnt, "ny", "nx")]:
                m = np.zeros((H, W), bool)
                if len(z[ky]): m[z[ky], z[kx]] = True
                arr += m
        static = seedcnt >= 3
        n_static = int(static.sum()); n4 = int((seedcnt == 4).sum()); n3 = int((seedcnt == 3).sum())
        # median sigN over seeded exposures, for static pixels (second pass)
        sy, sx = np.nonzero(static)
        sigmap = { (int(y), int(x)): [] for y, x in zip(sy, sx) }
        static_set = set(sigmap.keys())
        for exp, epoch, f, z in items:
            for y, x, s in zip(z["ry"].tolist(), z["rx"].tolist(), z["rsig"].tolist()):
                if (y, x) in static_set:
                    sigmap[(y, x)].append(float(s))
        medsig = np.array([np.median(sigmap[(int(y), int(x))]) for y, x in zip(sy, sx)]) if n_static else np.array([])
        strong = medsig >= 20 if n_static else np.array([], bool)
        weak = (medsig < 20) if n_static else np.array([], bool)
        def frac(mask_arr, sel):
            return int(mask_arr[sy[sel], sx[sel]].sum()) if n_static else 0
        hot_any_p = (hotcnt[sy, sx] >= 1) if n_static else np.array([], bool)
        warm_any_p = (warmcnt[sy, sx] >= 1) if n_static else np.array([], bool)
        # epoch patterns for k>=2
        pat = {}
        for na in range(3):
            for nb in range(3):
                pat[(na, nb)] = int(((seedA == na) & (seedB == nb)).sum())
        rtn_mask = ((seedA == 2) & (seedB == 0)) | ((seedA == 0) & (seedB == 2))
        ry_, rx_ = np.nonzero(rtn_mask)
        for y, x in zip(ry_.tolist(), rx_.tolist()):
            rtn_rows.append(dict(det=d, y=int(y), x=int(x),
                                 pattern="A2B0" if seedA[y, x] == 2 else "A0B2",
                                 hotcnt=int(hotcnt[y, x]), warmcnt=int(warmcnt[y, x])))
        hot_union = hotcnt >= 1; warm_union = warmcnt >= 1; hw_union = hot_union | warm_union
        row = dict(
            det=d, valid_median=int(np.median(valids)), seeds_per_exp=";".join(map(str, seedtot)),
            n_static=n_static, n4=n4, n3=n3,
            n_strong=int(strong.sum()), n_weak=int(weak.sum()),
            static_hot_any=int(hot_any_p.sum()), static_warm_any=int(warm_any_p.sum()),
            static_hw_any=int((hot_any_p | warm_any_p).sum()),
            static_neither=int((~(hot_any_p | warm_any_p)).sum()),
            static_hot_maj=int((hotcnt[sy, sx] >= 3).sum()) if n_static else 0,
            static_warm_maj=int((warmcnt[sy, sx] >= 3).sum()) if n_static else 0,
            static_dnu_any=int((dnucnt[sy, sx] >= 1).sum()) if n_static else 0,
            static_dnu_maj=int((dnucnt[sy, sx] >= 3).sum()) if n_static else 0,
            strong_hw_any=int((hot_any_p[strong] | warm_any_p[strong]).sum()) if n_static else 0,
            weak_hw_any=int((hot_any_p[weak] | warm_any_p[weak]).sum()) if n_static else 0,
            hot_union=int(hot_union.sum()), warm_union=int(warm_union.sum()),
            hw_union=int(hw_union.sum()),
            hot_union_static=int((hot_union & static).sum()),
            warm_union_static=int((warm_union & static).sum()),
            hw_union_static=int((hw_union & static).sum()),
            dnu_static_maj=int((dnucnt >= 3).sum()),
            dnu_maj_static=int(((dnucnt >= 3) & static).sum()),
            inv_static=int((invcnt >= 3).sum()), inv_n4=int((invcnt == 4).sum()),
            epochA_2of2=int((seedA == 2).sum()), epochB_2of2=int((seedB == 2).sum()),
            epoch_both_2of2=n4,
            pat_20=pat[(2, 0)], pat_02=pat[(0, 2)], pat_11=pat[(1, 1)],
            pat_21=pat[(2, 1)], pat_12=pat[(1, 2)], pat_22=pat[(2, 2)],
            rtn_candidates=int(rtn_mask.sum()),
            static_per1e6=n_static / max(np.median(valids), 1) * 1e6,
        )
        rows.append(row)
        tier = np.where(strong, "strong", "weak") if n_static else []
        for i, (y, x) in enumerate(zip(sy.tolist(), sx.tolist())):
            static_rows.append(dict(det=d, y=int(y), x=int(x), k=int(seedcnt[y, x]),
                                    nA=int(seedA[y, x]), nB=int(seedB[y, x]),
                                    median_sig=float(medsig[i]), tier=str(tier[i]),
                                    hotcnt=int(hotcnt[y, x]), warmcnt=int(warmcnt[y, x]),
                                    dnucnt=int(dnucnt[y, x])))
        print(row, flush=True)
    perdet = pd.DataFrame(rows).sort_values("det")
    perdet.to_csv("work/muse_kephotpix/per_detector.csv", index=False)
    pd.DataFrame(static_rows).to_csv("work/muse_kephotpix/static_pixels.csv", index=False)
    pd.DataFrame(rtn_rows).to_csv("work/muse_kephotpix/rtn_candidates.csv", index=False)
    tot = perdet.select_dtypes(include=[np.integer]).sum(numeric_only=True).to_dict()
    headline = dict(
        n_static=int(perdet.n_static.sum()), n4=int(perdet.n4.sum()), n3=int(perdet.n3.sum()),
        n_strong=int(perdet.n_strong.sum()), n_weak=int(perdet.n_weak.sum()),
        static_hot_any=int(perdet.static_hot_any.sum()),
        static_warm_any=int(perdet.static_warm_any.sum()),
        static_hw_any=int(perdet.static_hw_any.sum()),
        static_neither=int(perdet.static_neither.sum()),
        static_hot_maj=int(perdet.static_hot_maj.sum()),
        static_warm_maj=int(perdet.static_warm_maj.sum()),
        hot_union=int(perdet.hot_union.sum()), warm_union=int(perdet.warm_union.sum()),
        hw_union=int(perdet.hw_union.sum()),
        hot_union_static=int(perdet.hot_union_static.sum()),
        warm_union_static=int(perdet.warm_union_static.sum()),
        hw_union_static=int(perdet.hw_union_static.sum()),
        inv_static=int(perdet.inv_static.sum()), inv_n4=int(perdet.inv_n4.sum()),
        rtn_candidates=int(perdet.rtn_candidates.sum()),
        pat_11=int(perdet.pat_11.sum()),
        epochA_2of2=int(perdet.epochA_2of2.sum()), epochB_2of2=int(perdet.epochB_2of2.sum()),
        strong_hw_any=int(perdet.strong_hw_any.sum()), weak_hw_any=int(perdet.weak_hw_any.sum()),
        perdet_min_static=int(perdet.n_static.min()), perdet_max_static=int(perdet.n_static.max()),
        perdet_median_static=float(perdet.n_static.median()),
        worst_det=int(perdet.loc[perdet.n_static.idxmax(), "det"]),
        best_det=int(perdet.loc[perdet.n_static.idxmin(), "det"]),
    )
    headline["frac_static_hw_any"] = headline["static_hw_any"] / max(headline["n_static"], 1)
    headline["frac_hotunion_static"] = headline["hot_union_static"] / max(headline["hot_union"], 1)
    headline["frac_warmunion_static"] = headline["warm_union_static"] / max(headline["warm_union"], 1)
    headline["frac_hwunion_static"] = headline["hw_union_static"] / max(headline["hw_union"], 1)
    headline["jaccard_epoch2"] = headline["n4"] / max(headline["epochA_2of2"] + headline["epochB_2of2"] - headline["n4"], 1)
    with open("work/muse_kephotpix/headline.json", "w") as f:
        json.dump(headline, f, indent=2)
    print("HEADLINE", headline, flush=True)

if __name__ == "__main__":
    main()
