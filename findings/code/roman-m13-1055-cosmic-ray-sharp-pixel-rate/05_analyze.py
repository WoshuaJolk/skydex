#!/usr/bin/env python3
"""Analysis (RULES.md): per-(date,detector) static unions (HOT/WARM union,
static-DNU >=3 of 6, persistent-seed >=3 of 6), clean counts, net rates per
date / per (date,detector) / per exposure, DQ recovery, sig bins.
Mirrors PR923 12_analyze.py with the frozen per-date stare-repeat window."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob

import numpy as np
import pandas as pd
from scipy import stats

WORK = "work/muse_m13cosmic"
files = sorted(glob.glob(f"{WORK}/chunks/*.npz"))
print("chunk files", len(files), flush=True)
assert len(files) == 216, f"expected 216 chunk files, found {len(files)}"

H = W = 4088
keys = [(d, det) for d in (0, 1) for det in range(1, 19)]
seedcnt = {k: np.zeros((H, W), dtype=np.uint8) for k in keys}
dnucnt = {k: np.zeros((H, W), dtype=np.uint8) for k in keys}
hwa = {k: set() for k in keys}
nexp = {k: 0 for k in keys}
data = {}
for f in files:
    z = np.load(f)
    k = (int(z["date"]), int(z["det"]))
    data[f] = z
    nexp[k] += 1
    s = np.zeros((H, W), bool); s[z["seed_y"], z["seed_x"]] = True
    seedcnt[k] += s.astype(np.uint8)
    t = np.zeros((H, W), bool); t[z["dn_y"], z["dn_x"]] = True
    dnucnt[k] += t.astype(np.uint8)
    hwa[k].update(zip(z["hw_y"].tolist(), z["hw_x"].tolist()))
print("exposures per (date,det):", set(nexp.values()), flush=True)
union = {}
union_stats = []
for k in keys:
    pers = seedcnt[k] >= 3
    sdnu = dnucnt[k] >= 3
    m = pers.copy(); m |= sdnu
    if hwa[k]:
        yy = np.array([p[0] for p in hwa[k]]); xx = np.array([p[1] for p in hwa[k]])
        m[yy, xx] = True
    union[k] = m
    union_stats.append(dict(date=k[0], det=k[1], union=int(m.sum()), persistent=int(pers.sum()),
                            staticdnu=int(sdnu.sum()), hotwarm_union=len(hwa[k])))
pd.DataFrame(union_stats).to_csv(f"{WORK}/static_unions.csv", index=False)
print(pd.DataFrame(union_stats).groupby("date")[["union", "persistent", "staticdnu", "hotwarm_union"]].median(), flush=True)


def clean_mask(z, prefix, key):
    hu = union[key]
    starts = z[prefix + "_pix_start"]; py = z[prefix + "_pix_y"]; px = z[prefix + "_pix_x"]
    keep = np.ones(len(z[prefix + "_y"]), bool)
    for i in range(len(keep)):
        a, b = int(starts[i]), int(starts[i + 1])
        if hu[py[a:b], px[a:b]].any():
            keep[i] = False
    return keep


rows = []
clean_rows = []
for f, z in data.items():
    date = int(z["date"]); d = int(z["det"]); key = (date, d)
    area = int(z["valid_count"] - union[key].sum())
    kr = clean_mask(z, "r", key); ki = clean_mask(z, "i", key)
    dqpk = z["r_dq_peak"][kr].astype(np.uint64)
    rows.append(dict(file=os.path.basename(f), date=date, exp=str(z["exp"]), det=d,
                     filt=str(z["filt"]), exptime=float(z["exptime"]), area_pix=area,
                     n_real_clean=int(kr.sum()), n_inv_clean=int(ki.sum()),
                     n_real_raw=int(z["n_real"]), n_inv_raw=int(z["n_inv"]),
                     jump_any=int(z["r_dq_any_jump"][kr].sum()),
                     jump_peak=int(((dqpk & 4) != 0).sum()), dnu_peak=int(((dqpk & 1) != 0).sum()),
                     outlier_peak=int(((dqpk & 128) != 0).sum()),
                     persistence_peak=int(((dqpk & 32) != 0).sum()),
                     inv_jump_any=int(z["i_dq_any_jump"][ki].sum()),
                     inv_jump_peak=int(((z["i_dq_peak"][ki].astype(np.uint64) & 4) != 0).sum()),
                     sig_bins=";".join(str(int(((z["r_sigN"][kr] >= lo) & (z["r_sigN"][kr] < hi)).sum()))
                                      for lo, hi in [(12, 20), (20, 40), (40, 100), (100, 1e18)]),
                     inv_sig_bins=";".join(str(int(((z["i_sigN"][ki] >= lo) & (z["i_sigN"][ki] < hi)).sum()))
                                           for lo, hi in [(12, 20), (20, 40), (40, 100), (100, 1e18)]),
                     npix_dist=";".join(str(int((z["r_npix"][kr] == kk).sum())) for kk in [1, 2, 3, 4, 5, 6]),
                     fetch_mode=str(z["mode"])))
    idx = np.nonzero(kr)[0]
    for i in idx:
        clean_rows.append(dict(date=date, exp=str(z["exp"]), det=d, y=int(z["r_y"][i]),
                               x=int(z["r_x"][i]), sigN=float(z["r_sigN"][i]),
                               sigB=float(z["r_sigB"][i]), npix=int(z["r_npix"][i])))
df = pd.DataFrame(rows)
df.to_csv(f"{WORK}/per_detexp.csv", index=False)
pd.DataFrame(clean_rows).to_csv(f"{WORK}/clean_clusters.csv", index=False)
print(df.groupby("date")[["n_real_clean", "n_inv_clean", "n_real_raw", "n_inv_raw"]].sum(), flush=True)


def rate(g):
    N = int(g.n_real_clean.sum()); I = int(g.n_inv_clean.sum())
    A = float((g.area_pix * g.exptime).sum())
    net = N - I; err = np.sqrt(N + I)
    return dict(n_detexp=len(g), N=N, I=I, net=net, net_rate=net / A * 1e6,
                err_rate=err / A * 1e6, raw_rate=N / A * 1e6, A_pixs=A)


summ = []
for date, g in df.groupby("date"):
    r = rate(g); r["date"] = int(date); summ.append(r)
    print(f"date {date}: detexp={r['n_detexp']} N={r['N']} Inv={r['I']} net={r['net']} "
          f"net/1e6pixs={r['net_rate']:.4f} +- {r['err_rate']:.4f} raw={r['raw_rate']:.4f} "
          f"jump_any={g.jump_any.sum()/max(r['N'],1):.3f} exptime_med={g.exptime.median():.5f}", flush=True)
for (date, det), g in df.groupby(["date", "det"]):
    r = rate(g); r["date"] = int(date); r["det"] = int(det); summ.append(r)
pd.DataFrame(summ).to_csv(f"{WORK}/rates.csv", index=False)
print("per (date,detector) net rates:", flush=True)
for (date, det), g in df.groupby(["date", "det"]):
    r = rate(g)
    print(f" d{date} det{det:02d} N={r['N']} I={r['I']} net={r['net']} "
          f"rate={r['net_rate']:.4f} +- {r['err_rate']:.4f} jump_any={g.jump_any.sum()/max(r['N'],1):.3f}", flush=True)
print("per exposure:", flush=True)
for (date, exp), g in df.groupby(["date", "exp"]):
    r = rate(g)
    print(f" d{date} {exp} ndets={len(g)} N={r['N']} I={r['I']} rate={r['net_rate']:.4f} +- {r['err_rate']:.4f}", flush=True)
for date, g in df.groupby("date"):
    tot = g.jump_any.sum(); N = g.n_real_clean.sum()
    print(f"DQ date {date}: jump_any {tot}/{N}={tot/max(N,1):.3f} jump_peak={g.jump_peak.sum()/max(N,1):.3f} "
          f"dnu_peak={g.dnu_peak.sum()/max(N,1):.3f} outlier={g.outlier_peak.sum()} persistence={g.persistence_peak.sum()} "
          f"inv_jump_any={g.inv_jump_any.sum()/max(g.n_inv_clean.sum(),1):.3f}", flush=True)
    sb = np.array([list(map(int, s.split(";"))) for s in g.sig_bins]).sum(axis=0)
    ib = np.array([list(map(int, s.split(";"))) for s in g.inv_sig_bins]).sum(axis=0)
    print(f" sigbins date {date}: real {sb.tolist()} inv {ib.tolist()} net {(sb-ib).tolist()}", flush=True)
    nb = np.array([list(map(int, s.split(";"))) for s in g.npix_dist]).sum(axis=0)
    print(f" npix date {date}: {nb.tolist()}", flush=True)
    # constancy within date, paired by detector: chi2 of per-exp real counts vs detector-mean rate
    chi2 = 0.0; dof = 0
    for det, gd in g.groupby("det"):
        lam = gd.n_real_clean.mean()
        if lam > 0:
            chi2 += float(((gd.n_real_clean - lam) ** 2 / lam).sum()); dof += len(gd) - 1
    print(f" constancy(real,det-paired) date {date}: chi2={chi2:.1f} dof={dof} p={stats.chi2.sf(chi2, dof):.3g}", flush=True)
print("ANALYZE_DONE", flush=True)
