import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import glob, json, itertools
import numpy as np, pandas as pd

CH = "work/muse_m13hotpixels/chunks"
H = W = 4088
NPIX_INT = 4084 * 4084

def keys_counts(per_exp_keys):
    """per_exp_keys: list of int64 key arrays (one per exposure). Returns dict key->count."""
    d = {}
    for ks in per_exp_keys:
        for k in np.unique(ks).tolist():
            d[k] = d.get(k, 0) + 1
    return d

def poisson_binom_ge(ps, kmin):
    # P(X>=kmin) for independent Bernoulli(ps)
    n = len(ps); tot = 0.0
    for r in range(kmin, n + 1):
        for comb in itertools.combinations(range(n), r):
            p = 1.0
            s = set(comb)
            for i in range(n):
                p *= ps[i] if i in s else (1 - ps[i])
            tot += p
    return tot

def main():
    files = sorted(glob.glob(f"{CH}/*.npz"))
    print("chunks", len(files), flush=True)
    assert len(files) == 216, f"expected 216 chunks, got {len(files)}"
    main_rows = pd.read_csv("work/muse_m13hotpixels/main_sample.csv")
    order = list(main_rows.exp); date_of = dict(zip(main_rows.exp, main_rows.date.astype(int)))
    by_det = {}
    for f in files:
        z = np.load(f)
        by_det.setdefault(int(z["det"]), []).append((str(z["exp"]), int(z["date"]), f))
    rows = []; static_rows = []; rtn_rows = []
    for d in range(1, 19):
        items = sorted(by_det[d], key=lambda t: order.index(t[0]))
        assert len(items) == 12
        # seed10 / loose / inverted key lists per exposure
        exp_data = []
        for exp, date, f in items:
            z = np.load(f)
            m10 = z["sig"] >= 10
            k10 = z["y"][m10].astype(np.int64) * W + z["x"][m10].astype(np.int64)
            kall = z["y"].astype(np.int64) * W + z["x"].astype(np.int64)
            mi10 = z["sigi"] >= 10
            ki10 = z["yi"][mi10].astype(np.int64) * W + z["xi"][mi10].astype(np.int64)
            exp_data.append(dict(exp=exp, date=date, k10=k10, kall=kall, sig=z["sig"],
                                 ki10=ki10, valid=int(z["valid_count"]),
                                 hy=z["hy"], hx=z["hx"], wy=z["wy"], wx=z["wx"], ny=z["ny"], nx=z["nx"]))
        c0d = keys_counts([e["k10"] for e in exp_data if e["date"] == 0])
        c1d = keys_counts([e["k10"] for e in exp_data if e["date"] == 1])
        ic0d = keys_counts([e["ki10"] for e in exp_data if e["date"] == 0])
        ic1d = keys_counts([e["ki10"] for e in exp_data if e["date"] == 1])
        allk = set(c0d) | set(c1d)
        def kk(k, cd): return cd.get(k, 0)
        tierX = sorted([k for k in allk if kk(k, c0d) >= 3 and kk(k, c1d) >= 3])
        tierX5 = [k for k in tierX if kk(k, c0d) >= 5 and kk(k, c1d) >= 5]
        full = [k for k in tierX if kk(k, c0d) == 6 and kk(k, c1d) == 6]
        rtn_pat = sorted([k for k in allk if (kk(k, c0d) >= 3 and kk(k, c1d) == 0) or
                          (kk(k, c1d) >= 3 and kk(k, c0d) == 0)])
        invX = int(sum(1 for k in (set(ic0d) | set(ic1d)) if kk(k, ic0d) >= 3 and kk(k, ic1d) >= 3))
        d0ge3 = {k for k in c0d if c0d[k] >= 3}; d1ge3 = {k for k in c1d if c1d[k] >= 3}
        pooled_ge = {}
        totc = {}
        for k in allk: totc[k] = kk(k, c0d) + kk(k, c1d)
        for thr in (6, 9, 10, 12):
            pooled_ge[thr] = int(sum(1 for k in allk if totc[k] >= thr))
        # median sig10 for Tier X pixels
        sig_by = {k: [] for k in tierX}
        tset = set(tierX)
        for e in exp_data:
            m10 = e["sig"] >= 10
            ks = e["k10"]; ss = e["sig"][m10]
            for k, s in zip(ks.tolist(), ss.tolist()):
                if k in tset: sig_by[k].append(float(s))
        medsig = {k: float(np.median(sig_by[k])) for k in tierX}
        strong = {k for k in tierX if medsig[k] >= 20}
        # RTN amplitude subset: loose sig max/min >=3 within active date
        rtn_amp = set()
        if rtn_pat:
            rset = set(rtn_pat)
            loose_by = {}
            for e in exp_data:
                ks = e["kall"]; ss = e["sig"]
                for k, s in zip(ks.tolist(), ss.tolist()):
                    if k in rset:
                        dd = loose_by.setdefault(k, {0: [], 1: []})
                        dd[e["date"]].append(float(s))
            for k in rtn_pat:
                act = 0 if kk(k, c0d) >= 3 else 1
                v = loose_by.get(k, {}).get(act, [])
                if len(v) >= 2 and max(v) / max(min(v), 1e-9) >= 3:
                    rtn_amp.add(k)
        # DQ count maps (per date)
        def cntmap(ky, kx):
            m = np.zeros((H, W), np.uint8)
            if len(ky): m[ky, kx] = 1
            return m
        hot = [np.zeros((H, W), np.uint8), np.zeros((H, W), np.uint8)]
        warm = [np.zeros((H, W), np.uint8), np.zeros((H, W), np.uint8)]
        dnu = [np.zeros((H, W), np.uint8), np.zeros((H, W), np.uint8)]
        for e in exp_data:
            dt = e["date"]
            hot[dt] += cntmap(e["hy"], e["hx"]); warm[dt] += cntmap(e["wy"], e["wx"]); dnu[dt] += cntmap(e["ny"], e["nx"])
        def at(arr_list, ks):
            if not ks: return np.zeros(0, dtype=np.int64)
            yy = np.array([k // W for k in ks]); xx = np.array([k % W for k in ks])
            return arr_list[yy, xx].astype(np.int64)
        def dq_stats(ks):
            if not ks: return dict(hot_any=0, warm_any=0, hw_any=0, neither=0, hw_xdate=0, hw_static12=0, hw_perdate_static=0)
            h0 = at(hot[0], ks); h1 = at(hot[1], ks); w0 = at(warm[0], ks); w1 = at(warm[1], ks)
            hw_any = ((h0 + h1) >= 1) | ((w0 + w1) >= 1)
            hw_x = (((h0 >= 1) | (w0 >= 1)) & ((h1 >= 1) | (w1 >= 1)))
            hw12 = ((h0 + h1 + w0 + w1) >= 10) & (((h0 + w0) >= 0))
            # static12 per bit properly:
            hw12 = (((h0 + h1) >= 10) | ((w0 + w1) >= 10))
            hw_pd = (((h0 >= 5) | (w0 >= 5)) & ((h1 >= 5) | (w1 >= 5)))
            return dict(hot_any=int(((h0 + h1) >= 1).sum()), warm_any=int(((w0 + w1) >= 1).sum()),
                        hw_any=int(hw_any.sum()), neither=int((~hw_any).sum()),
                        hw_xdate=int(hw_x.sum()), hw_static12=int(hw12.sum()),
                        hw_perdate_static=int(hw_pd.sum()))
        dqX = dq_stats(tierX); dqS = dq_stats(sorted(strong))
        # unions over 12
        hot_u = (hot[0] + hot[1]) >= 1; warm_u = (warm[0] + warm[1]) >= 1; hw_u = hot_u | warm_u
        hot_s12 = (hot[0] + hot[1]) >= 10; warm_s12 = (warm[0] + warm[1]) >= 10; hw_s12 = hot_s12 | warm_s12
        txmask = np.zeros((H, W), bool)
        if tierX:
            yy = np.array([k // W for k in tierX]); xx = np.array([k % W for k in tierX]); txmask[yy, xx] = True
        # random expectation
        p0 = [len(e["k10"]) / max(e["valid"], 1) for e in exp_data if e["date"] == 0]
        p1 = [len(e["k10"]) / max(e["valid"], 1) for e in exp_data if e["date"] == 1]
        rand_exp = poisson_binom_ge(p0, 3) * poisson_binom_ge(p1, 3) * NPIX_INT
        valid_med = int(np.median([e["valid"] for e in exp_data]))
        # (k0,k1) grade split pooled over Tier X is in static_rows; per-detector X5/full here
        row = dict(
            det=d, valid_median=valid_med,
            seeds10_per_exp=";".join(str(len(e["k10"])) for e in exp_data),
            n_tierX=len(tierX), n_tierX5=len(tierX5), n_full=len(full),
            n_strong=len(strong), n_weak=len(tierX) - len(strong),
            n_d0ge3=len(d0ge3), n_d1ge3=len(d1ge3),
            jaccard_d0d1=(len(d0ge3 & d1ge3) / max(len(d0ge3 | d1ge3), 1)),
            n_pooled_ge6=pooled_ge[6], n_pooled_ge9=pooled_ge[9],
            n_pooled_ge10=pooled_ge[10], n_pooled_12=pooled_ge[12],
            n_rtn_pattern=len(rtn_pat), n_rtn_amp=len(rtn_amp),
            n_inv_tierX=invX,
            rand_expected_tierX=float(rand_exp),
            dqX_hot_any=dqX["hot_any"], dqX_warm_any=dqX["warm_any"], dqX_hw_any=dqX["hw_any"],
            dqX_neither=dqX["neither"], dqX_hw_xdate=dqX["hw_xdate"],
            dqX_hw_static12=dqX["hw_static12"], dqX_hw_perdate_static=dqX["hw_perdate_static"],
            dqStrong_hw_any=dqS["hw_any"],
            dq_weak_hw_any=dqX["hw_any"] - dqS["hw_any"],
            hot_union12=int(hot_u.sum()), warm_union12=int(warm_u.sum()), hw_union12=int(hw_u.sum()),
            hw_union12_tierX=int((hw_u & txmask).sum()),
            hw_static12=int(hw_s12.sum()), hw_static12_tierX=int((hw_s12 & txmask).sum()),
            tierX_per1e6=len(tierX) / max(valid_med, 1) * 1e6,
        )
        rows.append(row)
        for k in tierX:
            y, x = divmod(k, W)
            static_rows.append(dict(det=d, y=int(y), x=int(x), k0=int(kk(k, c0d)), k1=int(kk(k, c1d)),
                                    median_sig=float(medsig[k]), tier=("strong" if k in strong else "weak"),
                                    hot0=int(hot[0][y, x]), hot1=int(hot[1][y, x]),
                                    warm0=int(warm[0][y, x]), warm1=int(warm[1][y, x]),
                                    dnu0=int(dnu[0][y, x]), dnu1=int(dnu[1][y, x])))
        for k in rtn_pat:
            y, x = divmod(k, W)
            rtn_rows.append(dict(det=d, y=int(y), x=int(x), k0=int(kk(k, c0d)), k1=int(kk(k, c1d)),
                                 amp_subset=bool(k in rtn_amp),
                                 hot0=int(hot[0][y, x]), hot1=int(hot[1][y, x]),
                                 warm0=int(warm[0][y, x]), warm1=int(warm[1][y, x])))
        print(row, flush=True)
        del hot, warm, dnu, hot_u, warm_u, hw_u, txmask
    perdet = pd.DataFrame(rows).sort_values("det")
    perdet.to_csv("work/muse_m13hotpixels/per_detector.csv", index=False)
    pd.DataFrame(static_rows).to_csv("work/muse_m13hotpixels/static_pixels.csv", index=False)
    pd.DataFrame(rtn_rows).to_csv("work/muse_m13hotpixels/rtn_candidates.csv", index=False)
    def s(col): return int(perdet[col].sum())
    headline = dict(
        n_tierX=s("n_tierX"), n_tierX5=s("n_tierX5"), n_full=s("n_full"),
        n_strong=s("n_strong"), n_weak=s("n_weak"),
        n_d0ge3=s("n_d0ge3"), n_d1ge3=s("n_d1ge3"),
        n_pooled_ge6=s("n_pooled_ge6"), n_pooled_ge9=s("n_pooled_ge9"),
        n_pooled_ge10=s("n_pooled_ge10"), n_pooled_12=s("n_pooled_12"),
        n_rtn_pattern=s("n_rtn_pattern"), n_rtn_amp=s("n_rtn_amp"),
        n_inv_tierX=s("n_inv_tierX"), rand_expected_tierX=float(perdet.rand_expected_tierX.sum()),
        dqX_hot_any=s("dqX_hot_any"), dqX_warm_any=s("dqX_warm_any"), dqX_hw_any=s("dqX_hw_any"),
        dqX_neither=s("dqX_neither"), dqX_hw_xdate=s("dqX_hw_xdate"),
        dqX_hw_static12=s("dqX_hw_static12"), dqX_hw_perdate_static=s("dqX_hw_perdate_static"),
        dqStrong_hw_any=s("dqStrong_hw_any"), dq_weak_hw_any=s("dq_weak_hw_any"),
        hot_union12=s("hot_union12"), warm_union12=s("warm_union12"), hw_union12=s("hw_union12"),
        hw_union12_tierX=s("hw_union12_tierX"), hw_static12=s("hw_static12"), hw_static12_tierX=s("hw_static12_tierX"),
        perdet_min_tierX=int(perdet.n_tierX.min()), perdet_max_tierX=int(perdet.n_tierX.max()),
        perdet_median_tierX=float(perdet.n_tierX.median()),
        worst_det=int(perdet.loc[perdet.n_tierX.idxmax(), "det"]),
        best_det=int(perdet.loc[perdet.n_tierX.idxmin(), "det"]),
    )
    headline["frac_dqX_hw_any"] = headline["dqX_hw_any"] / max(headline["n_tierX"], 1)
    headline["frac_dqX_hw_xdate"] = headline["dqX_hw_xdate"] / max(headline["n_tierX"], 1)
    headline["frac_dqX_hw_static12"] = headline["dqX_hw_static12"] / max(headline["n_tierX"], 1)
    headline["frac_hwunion_tierX"] = headline["hw_union12_tierX"] / max(headline["hw_union12"], 1)
    headline["frac_hwstatic12_tierX"] = headline["hw_static12_tierX"] / max(headline["hw_static12"], 1)
    headline["jaccard_d0d1_pooledSets"] = headline["n_tierX"] / max(headline["n_d0ge3"] + headline["n_d1ge3"] - headline["n_tierX"], 1)
    with open("work/muse_m13hotpixels/headline.json", "w") as f:
        json.dump(headline, f, indent=2)
    print("HEADLINE", headline, flush=True)

if __name__ == "__main__":
    main()
