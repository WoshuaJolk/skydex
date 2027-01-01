import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import glob, json
import numpy as np, pandas as pd

CH = "work/muse_1007hotpixels/chunks"
H, W = 4088, 4088

def main():
    files = sorted(glob.glob(f"{CH}/*.npz"))
    print("chunks", len(files), flush=True)
    assert len(files) == 288, f"expected 288 chunks, got {len(files)}"
    cells = {}
    for f in files:
        z = np.load(f)
        key = (int(z["pointing"]), str(z["filt"]), int(z["det"]))
        cells.setdefault(key, []).append((int(z["repeat"]), str(z["exp"]), f))
    assert len(cells) == 72, f"expected 72 cells, got {len(cells)}"
    cell_rows = []
    static_rows = []
    # per-detector accumulators
    det_static_sets = {}   # det -> list of (pointing, filt, set_of_codes)
    for (p, filt, d) in sorted(cells):
        items = sorted(cells[(p, filt, d)])
        assert [t[0] for t in items] == [1, 2, 3, 4], items
        seedcnt = np.zeros((H, W), np.uint8)
        invcnt = np.zeros((H, W), np.uint8)
        hotcnt = np.zeros((H, W), np.uint8)
        warmcnt = np.zeros((H, W), np.uint8)
        dnucnt = np.zeros((H, W), np.uint8)
        firsthalf = np.zeros((H, W), np.uint8)   # repeats 1-2
        secondhalf = np.zeros((H, W), np.uint8)  # repeats 3-4
        valids = []; seedtot = []
        loaded = []
        for rep, exp, f in items:
            z = np.load(f)
            loaded.append(z)
            seedtot.append(int(len(z["ry"]))); valids.append(int(z["valid_count"]))
            m = np.zeros((H, W), bool)
            if len(z["ry"]): m[z["ry"], z["rx"]] = True
            seedcnt += m
            if rep <= 2: firsthalf += m
            else: secondhalf += m
            m = np.zeros((H, W), bool)
            if len(z["iy"]): m[z["iy"], z["ix"]] = True
            invcnt += m
            for arr, ky, kx in [(hotcnt, "hy", "hx"), (warmcnt, "wy", "wx"), (dnucnt, "ny", "nx")]:
                m = np.zeros((H, W), bool)
                if len(z[ky]): m[z[ky], z[kx]] = True
                arr += m
        static = seedcnt >= 3
        sy, sx = np.nonzero(static)
        static_set = set((sy * W + sx).tolist())
        det_static_sets.setdefault(d, []).append((p, filt, static_set))
        # median sig over seeded repeats for static pixels (vectorised-ish via dict on static set)
        sigsum = {}
        sigcnt = {}
        for z in loaded:
            codes = (z["ry"].astype(np.int64) * W + z["rx"].astype(np.int64)).tolist()
            for c, s in zip(codes, z["rsig"].tolist()):
                if c in static_set:
                    sigsum.setdefault(c, []).append(float(s))
        medsig = np.array([np.median(sigsum[int(c)]) for c in (sy * W + sx).tolist()]) if len(sy) else np.array([])
        strong = medsig >= 20 if len(sy) else np.array([], bool)
        hot_any = (hotcnt[sy, sx] >= 1) if len(sy) else np.array([], bool)
        warm_any = (warmcnt[sy, sx] >= 1) if len(sy) else np.array([], bool)
        halfpat = ((firsthalf == 2) & (secondhalf == 0)) | ((firsthalf == 0) & (secondhalf == 2))
        hot_union = hotcnt >= 1; warm_union = warmcnt >= 1
        row = dict(pointing=p, filt=filt, det=d,
                   valid_median=int(np.median(valids)), seeds_per_exp=";".join(map(str, seedtot)),
                   n_static=int(static.sum()), n4=int((seedcnt == 4).sum()), n3=int((seedcnt == 3).sum()),
                   n_strong=int(strong.sum()), n_weak=int((~strong).sum()) if len(sy) else 0,
                   static_hot_any=int(hot_any.sum()), static_warm_any=int(warm_any.sum()),
                   static_hw_any=int((hot_any | warm_any).sum()),
                   static_neither=int((~(hot_any | warm_any)).sum()),
                   static_hot_maj=int((hotcnt[sy, sx] >= 3).sum()) if len(sy) else 0,
                   static_warm_maj=int((warmcnt[sy, sx] >= 3).sum()) if len(sy) else 0,
                   static_dnu_any=int((dnucnt[sy, sx] >= 1).sum()) if len(sy) else 0,
                   static_dnu_maj=int((dnucnt[sy, sx] >= 3).sum()) if len(sy) else 0,
                   hot_union=int(hot_union.sum()), warm_union=int(warm_union.sum()),
                   hot_union_static=int((hot_union & static).sum()),
                   warm_union_static=int((warm_union & static).sum()),
                   inv_static=int((invcnt >= 3).sum()), inv_n4=int((invcnt == 4).sum()),
                   halfpattern_candidates=int(halfpat.sum()),
                   k2=int((seedcnt == 2).sum()),
                   static_per1e6=float(static.sum()) / max(np.median(valids), 1) * 1e6)
        cell_rows.append(row)
        tier = np.where(strong, "strong", "weak") if len(sy) else []
        for i, (y, x) in enumerate(zip(sy.tolist(), sx.tolist())):
            static_rows.append(dict(pointing=p, filt=filt, det=d, y=int(y), x=int(x),
                                    k=int(seedcnt[y, x]), median_sig=float(medsig[i]), tier=str(tier[i]),
                                    hotcnt=int(hotcnt[y, x]), warmcnt=int(warmcnt[y, x]), dnucnt=int(dnucnt[y, x])))
        print(row, flush=True)
        del loaded, seedcnt, invcnt, hotcnt, warmcnt, dnucnt, firsthalf, secondhalf
    percell = pd.DataFrame(cell_rows).sort_values(["pointing", "filt", "det"])
    percell.to_csv("work/muse_1007hotpixels/per_cell.csv", index=False)
    pd.DataFrame(static_rows).to_csv("work/muse_1007hotpixels/static_pixels.csv", index=False)

    # Per-detector aggregation: cell-instance sums + unique-pixel sets.
    det_rows = []
    for d in range(1, 19):
        sub = percell[percell.det == d]
        sets = det_static_sets[d]
        uniq = set().union(*[s for _, _, s in sets]) if sets else set()
        ge2 = set()
        for c in uniq:
            if sum(1 for _, _, s in sets if c in s) >= 2: ge2.add(c)
        in_p0 = set().union(*[s for p, f, s in sets if p == 0]) if any(p == 0 for p, f, s in sets) else set()
        in_p16 = set().union(*[s for p, f, s in sets if p == 16]) if any(p == 16 for p, f, s in sets) else set()
        in_f062 = set().union(*[s for p, f, s in sets if f == "f062"]) if any(f == "f062" for p, f, s in sets) else set()
        in_f146 = set().union(*[s for p, f, s in sets if f == "f146"]) if any(f == "f146" for p, f, s in sets) else set()
        det_rows.append(dict(
            det=d,
            n_static_instances=int(sub.n_static.sum()), n4=int(sub.n4.sum()), n3=int(sub.n3.sum()),
            n_strong=int(sub.n_strong.sum()), n_weak=int(sub.n_weak.sum()),
            unique_static=len(uniq), static_ge2cells=len(ge2),
            static_both_pointings=len(in_p0 & in_p16), static_both_filters=len(in_f062 & in_f146),
            static_hot_any=int(sub.static_hot_any.sum()), static_warm_any=int(sub.static_warm_any.sum()),
            static_hw_any=int(sub.static_hw_any.sum()), static_neither=int(sub.static_neither.sum()),
            static_hot_maj=int(sub.static_hot_maj.sum()), static_warm_maj=int(sub.static_warm_maj.sum()),
            static_dnu_any=int(sub.static_dnu_any.sum()), static_dnu_maj=int(sub.static_dnu_maj.sum()),
            hot_union_instances=int(sub.hot_union.sum()), warm_union_instances=int(sub.warm_union.sum()),
            hot_union_static=int(sub.hot_union_static.sum()), warm_union_static=int(sub.warm_union_static.sum()),
            inv_static=int(sub.inv_static.sum()), inv_n4=int(sub.inv_n4.sum()),
            halfpattern_candidates=int(sub.halfpattern_candidates.sum()),
            valid_median=int(sub.valid_median.median()),
            unique_per1e6=len(uniq) / max(float(sub.valid_median.median()), 1) * 1e6,
        ))
    perdet = pd.DataFrame(det_rows).sort_values("det")
    perdet.to_csv("work/muse_1007hotpixels/per_detector.csv", index=False)

    def group_table(col):
        rows = []
        for val, sub in percell.groupby(col):
            sets = []
            for dd, lst in det_static_sets.items():
                for (p, f, s) in lst:
                    if (col == "pointing" and p == val) or (col == "filt" and f == val):
                        sets.append((dd, s))
            uniq = set()
            seen = set()
            for d, s in sets:
                for c in s:
                    if (d, c) not in seen:
                        seen.add((d, c)); uniq.add((d, c))
            rows.append(dict(**{col: val}, n_static_instances=int(sub.n_static.sum()),
                             n4=int(sub.n4.sum()), n3=int(sub.n3.sum()),
                             n_strong=int(sub.n_strong.sum()), n_weak=int(sub.n_weak.sum()),
                             unique_static=len(uniq),
                             static_hw_any=int(sub.static_hw_any.sum()), static_neither=int(sub.static_neither.sum()),
                             inv_static=int(sub.inv_static.sum()),
                             halfpattern_candidates=int(sub.halfpattern_candidates.sum())))
        return pd.DataFrame(rows)
    perpoint = group_table("pointing"); perpoint.to_csv("work/muse_1007hotpixels/per_pointing.csv", index=False)
    perfilt = group_table("filt"); perfilt.to_csv("work/muse_1007hotpixels/per_filter.csv", index=False)
    print(perpoint); print(perfilt); print(perdet)

    tot_uniq = int(perdet.unique_static.sum())
    headline = dict(
        n_cells=72, n_detexp=288,
        n_static_instances=int(percell.n_static.sum()), n4=int(percell.n4.sum()), n3=int(percell.n3.sum()),
        n_strong=int(percell.n_strong.sum()), n_weak=int(percell.n_weak.sum()),
        unique_static=tot_uniq,
        unique_ge2cells=int(perdet.static_ge2cells.sum()),
        unique_both_pointings=int(perdet.static_both_pointings.sum()),
        unique_both_filters=int(perdet.static_both_filters.sum()),
        static_hot_any=int(percell.static_hot_any.sum()), static_warm_any=int(percell.static_warm_any.sum()),
        static_hw_any=int(percell.static_hw_any.sum()), static_neither=int(percell.static_neither.sum()),
        static_hot_maj=int(percell.static_hot_maj.sum()), static_warm_maj=int(percell.static_warm_maj.sum()),
        static_dnu_any=int(percell.static_dnu_any.sum()), static_dnu_maj=int(percell.static_dnu_maj.sum()),
        hot_union_instances=int(percell.hot_union.sum()), warm_union_instances=int(percell.warm_union.sum()),
        hot_union_static=int(percell.hot_union_static.sum()), warm_union_static=int(percell.warm_union_static.sum()),
        inv_static=int(percell.inv_static.sum()), inv_n4=int(percell.inv_n4.sum()),
        halfpattern_candidates=int(percell.halfpattern_candidates.sum()), k2=int(percell.k2.sum()),
        perdet_min_instances=int(perdet.n_static_instances.min()), perdet_max_instances=int(perdet.n_static_instances.max()),
        perdet_median_instances=float(perdet.n_static_instances.median()),
        perdet_min_unique=int(perdet.unique_static.min()), perdet_max_unique=int(perdet.unique_static.max()),
        perdet_median_unique=float(perdet.unique_static.median()),
        worst_det=int(perdet.loc[perdet.n_static_instances.idxmax(), "det"]),
        best_det=int(perdet.loc[perdet.n_static_instances.idxmin(), "det"]),
    )
    headline["frac_static_hw_any"] = headline["static_hw_any"] / max(headline["n_static_instances"], 1)
    headline["frac_hotunion_static"] = headline["hot_union_static"] / max(headline["hot_union_instances"], 1)
    headline["frac_warmunion_static"] = headline["warm_union_static"] / max(headline["warm_union_instances"], 1)
    with open("work/muse_1007hotpixels/headline.json", "w") as f:
        json.dump(headline, f, indent=2)
    print("HEADLINE", headline, flush=True)

if __name__ == "__main__":
    main()
