#!/usr/bin/env python3
"""Analysis (RULES.md frozen): per-(date,filter,det) static unions over 4
within-epoch repeats (HOT/WARM union, static-DNU >=3/4, persistent-seed
>=3/4), clean counts, net rates, DQ, sig bins, frozen pooling decision."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, itertools
import numpy as np, pandas as pd
from scipy import stats
WORK = "work/muse_1043cosmic"
files = sorted(glob.glob(f"{WORK}/chunks/*.npz")); print("chunks", len(files), flush=True)
assert len(files) == 216, f"expected 216, found {len(files)}"
H = W = 4088; data = {}; cells = {}
for f in files:
    z = np.load(f); data[f] = z
    k = (int(z["epoch"]), str(z["date"]), str(z["filt"]), int(z["det"])); cells.setdefault(k, []).append(f)
print("cells", len(cells), "reps", {len(v) for v in cells.values()}, flush=True)
assert len(cells) == 54 and all(len(v) == 4 for v in cells.values())
union = {}; ustats = []
for k, fs in sorted(cells.items()):
    seedcnt = np.zeros((H, W), np.uint8); dnucnt = np.zeros((H, W), np.uint8); hw = set()
    for f in fs:
        z = data[f]
        s = np.zeros((H, W), bool); s[z["seed_y"], z["seed_x"]] = True; seedcnt += s.astype(np.uint8)
        t = np.zeros((H, W), bool); t[z["dn_y"], z["dn_x"]] = True; dnucnt += t.astype(np.uint8)
        hw.update(zip(z["hw_y"].tolist(), z["hw_x"].tolist()))
    pers = seedcnt >= 3; sdnu = dnucnt >= 3; m = pers.copy(); m |= sdnu
    if hw:
        yy = np.array([p[0] for p in hw]); xx = np.array([p[1] for p in hw]); m[yy, xx] = True
    union[k] = m
    ustats.append(dict(epoch=k[0], date=k[1], filt=k[2], det=k[3], nrep=len(fs), union=int(m.sum()), persistent=int(pers.sum()), staticdnu=int(sdnu.sum()), hotwarm_union=len(hw)))
pd.DataFrame(ustats).to_csv(f"{WORK}/static_unions.csv", index=False)

def clean_mask(z, prefix, key):
    hu = union[key]; starts = z[prefix + "_pix_start"]; py = z[prefix + "_pix_y"]; px = z[prefix + "_pix_x"]
    keep = np.ones(len(z[prefix + "_y"]), bool)
    for i in range(len(keep)):
        a, b = int(starts[i]), int(starts[i + 1])
        if hu[py[a:b], px[a:b]].any(): keep[i] = False
    return keep

rows = []; clean_rows = []
for f, z in data.items():
    epoch = int(z["epoch"]); date = str(z["date"]); filt = str(z["filt"]); d = int(z["det"]); key = (epoch, date, filt, d)
    area = int(z["valid_count"] - union[key].sum())
    kr = clean_mask(z, "r", key); ki = clean_mask(z, "i", key); dqpk = z["r_dq_peak"][kr].astype(np.uint64)
    rows.append(dict(file=os.path.basename(f), epoch=epoch, date=date, filt=filt, exp=str(z["exp"]), repeat=str(z["exp"]).rsplit("_", 1)[1], det=d, exptime=float(z["exptime"]), area_pix=area, n_real_clean=int(kr.sum()), n_inv_clean=int(ki.sum()), n_real_raw=int(z["n_real"]), n_inv_raw=int(z["n_inv"]), jump_any=int(z["r_dq_any_jump"][kr].sum()), jump_peak=int(((dqpk & 4) != 0).sum()), dnu_peak=int(((dqpk & 1) != 0).sum()), outlier_peak=int(((dqpk & 128) != 0).sum()), persistence_peak=int(((dqpk & 32) != 0).sum()), inv_jump_any=int(z["i_dq_any_jump"][ki].sum()), sig_bins=";".join(str(int(((z["r_sigN"][kr] >= lo) & (z["r_sigN"][kr] < hi)).sum())) for lo, hi in [(12, 20), (20, 40), (40, 100), (100, 1e18)]), inv_sig_bins=";".join(str(int(((z["i_sigN"][ki] >= lo) & (z["i_sigN"][ki] < hi)).sum())) for lo, hi in [(12, 20), (20, 40), (40, 100), (100, 1e18)]), npix_dist=";".join(str(int((z["r_npix"][kr] == kk).sum())) for kk in [1, 2, 3, 4, 5, 6]), fetch_mode=str(z["mode"])))
    for i in np.nonzero(kr)[0]:
        clean_rows.append(dict(epoch=epoch, date=date, filt=filt, exp=str(z["exp"]), det=d, y=int(z["r_y"][i]), x=int(z["r_x"][i]), sigN=float(z["r_sigN"][i]), sigB=float(z["r_sigB"][i]), npix=int(z["r_npix"][i])))
df = pd.DataFrame(rows).sort_values(["epoch", "filt", "exp", "det"]).reset_index(drop=True)
df.to_csv(f"{WORK}/per_detexp.csv", index=False); pd.DataFrame(clean_rows).to_csv(f"{WORK}/clean_clusters.csv", index=False)
print(df.groupby(["date", "filt"])[["n_real_clean", "n_inv_clean"]].sum(), flush=True)

def rate(g):
    N = int(g.n_real_clean.sum()); I = int(g.n_inv_clean.sum()); A = float((g.area_pix * g.exptime).sum()); net = N - I; err = np.sqrt(N + I)
    return dict(n_detexp=len(g), N=N, I=I, net=net, net_rate=net / A * 1e6, err_rate=err / A * 1e6, raw_rate=N / A * 1e6, A_pixs=A)

summ = []
def add(group, g, **kw):
    r = rate(g); r["group"] = group; r.update(kw); summ.append(r); return r

for (e, dt, f), g in df.groupby(["epoch", "date", "filt"]):
    r = add("cell", g, epoch=int(e), date=dt, filt=f)
    print(f"CELL e{e} {dt} {f}: N={r['N']} I={r['I']} net={r['net']} rate={r['net_rate']:.4f}+-{r['err_rate']:.4f} raw={r['raw_rate']:.4f} jump={g.jump_any.sum()/max(r['N'],1):.3f} expt={g.exptime.median():.5f}", flush=True)
for (e, dt), g in df.groupby(["epoch", "date"]): add("date", g, epoch=int(e), date=dt)
for f, g in df.groupby("filt"): add("filter", g, filt=f)
for d, g in df.groupby("det"):
    r = add("detector", g, det=int(d)); print(f"DET wfi{d:02d}: N={r['N']} I={r['I']} net={r['net']} rate={r['net_rate']:.4f}", flush=True)
for (e, dt, f, d), g in df.groupby(["epoch", "date", "filt", "det"]): add("celldet", g, epoch=int(e), date=dt, filt=f, det=int(d))
add("pooled", df)
S = pd.DataFrame(summ); S.to_csv(f"{WORK}/rates.csv", index=False)

cellsS = S[S.group == "cell"]; lines = []
for f, g in cellsS.groupby("filt"):
    zs = []
    for a, b in itertools.combinations(sorted(g.itertuples(), key=lambda r: r.epoch), 2):
        z = abs(a.net_rate - b.net_rate) / np.sqrt(a.err_rate**2 + b.err_rate**2); zs.append(z)
        lines.append(f"{f} {a.date} vs {b.date}: z={z:.2f}")
    mx = max(zs); dec = "DO_NOT_POOL_dates_headline_per_date" if mx >= 3.0 else "POOL_dates_allowed"
    lines.append(f"{f} max_pairwise_z={mx:.2f} decision={dec}"); print(lines[-1], flush=True)
open(f"{WORK}/pooling_decision.txt", "w").write("\n".join(lines) + "\n")

for (e, dt, f), g in df.groupby(["epoch", "date", "filt"]):
    N = g.n_real_clean.sum(); sb = np.array([list(map(int, s.split(";"))) for s in g.sig_bins]).sum(axis=0); ib = np.array([list(map(int, s.split(";"))) for s in g.inv_sig_bins]).sum(axis=0)
    chi2 = 0.0; dof = 0
    for det, gd in g.groupby("det"):
        lam = gd.n_real_clean.mean()
        if lam > 0: chi2 += float(((gd.n_real_clean - lam) ** 2 / lam).sum()); dof += len(gd) - 1
    print(f"DQ/SIG e{e} {dt} {f}: jump_any={g.jump_any.sum()}/{N}={g.jump_any.sum()/max(N,1):.3f} jump_peak={g.jump_peak.sum()/max(N,1):.3f} dnu={g.dnu_peak.sum()} out={g.outlier_peak.sum()} pers={g.persistence_peak.sum()} inv_jump={g.inv_jump_any.sum()/max(g.n_inv_clean.sum(),1):.3f} sig_real={sb.tolist()} sig_inv={ib.tolist()} constancy_chi2={chi2:.1f} dof={dof} p={stats.chi2.sf(chi2, dof):.3g}", flush=True)

lines2 = []
for _, r in S.iterrows():
    if r.group == "cell": lab = f"cell e{int(r.epoch)} {r.date} {r.filt}"
    elif r.group == "date": lab = f"date e{int(r.epoch)} {r.date} (filters pooled, reference)"
    elif r.group == "filter": lab = f"filter {r.filt} (dates pooled, see pooling_decision.txt)"
    elif r.group == "detector": lab = f"detector wfi{int(r.det):02d}"
    elif r.group == "pooled": lab = "pooled(reference)"
    else: continue
    lines2.append(f"{lab}: detexp={int(r.n_detexp)} N={int(r.N)} I={int(r.I)} net={int(r.net)} net_rate={r.net_rate:.4f} err={r.err_rate:.4f} raw_rate={r.raw_rate:.4f} per 1e6 pix-s")
open(f"{WORK}/summary_numbers.txt", "w").write("\n".join(lines2) + "\n")
print("ANALYZE_DONE", flush=True)
