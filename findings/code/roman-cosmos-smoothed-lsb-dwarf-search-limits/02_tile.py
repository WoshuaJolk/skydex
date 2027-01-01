import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
# muse_cosmodwarf tile-by-tile pipeline (wave-11), adapted from
# code/muse_smoothpfsc/02_tile.py (wave-6 muse_smoothdwarfs core, provenance in sd_lib.py).
# Statistic and pixel classes identical to muse_smoothpfsc (frozen RULES.md);
# only program is 1049 and footprint comes from results/footprint.csv.
# Declared execution optimisation (RULES.md): native diagnostics (all r<=12 arcsec)
# are computed on a 13.5-arcsec-radius subset of the same 60-arcsec crop with the
# identical background median and formulas; 60-arcsec stamps/ASCII only for
# C1-or-D survivors. Native frames are never retained.
# Usage: 02_tile.py <start_idx> <end_idx>   (slice of footprint.csv order)
import sys, time, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
sys.path.insert(0, "code/muse_cosmodwarf")
from sd_lib import (key_for, fetch_native, catalogue_mask, bin_native, background,
                    detect, dedup, ring_means, pix2world, world2pix, mask_radius,
                    PS, SPX, SB_FACTOR, SIGMAS)
from scipy.spatial import cKDTree
from scipy import ndimage

TH = [4, 5, 6, 7, 8, 10]
CH = " .:-=+*#%@"
OUT = "work/muse_cosmodwarf"
os.makedirs(f"{OUT}/binned", exist_ok=True)
os.makedirs(f"{OUT}/results/parts", exist_ok=True)
os.makedirs(f"{OUT}/figs/stamps", exist_ok=True)

def unit(ra, dec):
    r = np.radians(np.asarray(ra, float)); d = np.radians(np.asarray(dec, float))
    return np.c_[np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)]

foot = pd.read_csv(f"{OUT}/results/footprint.csv", dtype={"cell": str, "visit_chosen": str})
i0, i1 = int(sys.argv[1]), int(sys.argv[2])
foot = foot.iloc[i0:i1]
print(f"tile slice {i0}:{i1} n={len(foot)}", flush=True)

_s2 = pd.read_parquet("work/muse_clusters/cat/sample2_1049.parquet", columns=["ra", "dec", "fl158", "m158"])
_mg = pd.read_parquet("work/muse_clusters/cat/merged_1049.parquet", columns=["ra", "dec", "fl158", "m158"])
maskcat = pd.concat([_s2, _mg[_mg.m158 < 17]], ignore_index=True)
merged = _mg[_mg.fl158 > 0].reset_index(drop=True)
tree = cKDTree(unit(merged.ra.values, merged.dec.values))
mmag = merged.m158.values; mra = merged.ra.values; mdec = merged.dec.values
print("maskcat rows", len(maskcat), "merged fl158>0 rows", len(merged), flush=True)

def near_sources(ra, dec, rad_as=30.0):
    idx = tree.query_ball_point(unit([ra], [dec])[0], 2 * np.sin(np.radians(rad_as / 3600) / 2))
    near = []
    for j in idx:
        sep = float(np.hypot((mra[j] - ra) * np.cos(np.radians(dec)), mdec[j] - dec) * 3600)
        near.append((sep, float(mmag[j]), float(mra[j]), float(mdec[j])))
    near.sort()
    return near

def pixel_diag(r, sb_nat, w, fin, W, snz_resid_unused):
    """muse_smoothpfsc 05_pixel diagnostics/classification (Amendment-4 operational),
    computed on the <=12-arcsec subset of the identical 60-arcsec crop (same bg median,
    same pixels for every diagnostic). Returns (rec, ascii_lines, png_needed, aux)."""
    cx = r["x_sp"] * 10 + 4.5; cy = r["y_sp"] * 10 + 4.5; half = int(30 / PS)
    x0, x1 = max(0, int(cx - half)), min(5000, int(cx + half))
    y0, y1 = max(0, int(cy - half)), min(5000, int(cy + half))
    crop = sb_nat[y0:y1, x0:x1]
    spx0, spy0 = x0 // 10, y0 // 10
    wsub = w[spy0:spy0 + (crop.shape[0] + 9) // 10 + 1, spx0:spx0 + (crop.shape[1] + 9) // 10 + 1]
    wmap = np.repeat(np.repeat(wsub, 10, axis=0), 10, axis=1)[:crop.shape[0], :crop.shape[1]]
    usable = np.isfinite(crop) & (wmap >= 0.3)
    bgc = float(np.median(crop[usable])) if usable.sum() > 100 else 0.0
    ex = crop - bgc
    # diagnostics subset: |dx|,|dy| <= 13.5 arcsec (superset of every ring/sector/spike radius)
    half_d = int(13.5 / PS)
    xd0g, xd1g = max(0, int(cx - half_d)), min(5000, int(cx + half_d))
    yd0g, yd1g = max(0, int(cy - half_d)), min(5000, int(cy + half_d))
    sx0, sx1 = xd0g - x0, xd1g - x0; sy0, sy1 = yd0g - y0, yd1g - y0
    ex_d = ex[sy0:sy1, sx0:sx1]; us_d = usable[sy0:sy1, sx0:sx1]
    dxs = (np.arange(xd0g, xd1g) - cx); dys = (np.arange(yd0g, yd1g) - cy)
    rr = np.hypot(dys[:, None], dxs[None, :]) * PS
    def ring(lo, hi):
        mm = us_d & (rr >= lo) & (rr < hi)
        return float(np.mean(ex_d[mm])) if mm.sum() > 20 else np.nan
    near = near_sources(r["ra"], r["dec"], 30.0)
    grad_toward = grad_opp = np.nan
    ann36 = us_d & (rr >= 3) & (rr < 6)
    if near and ann36.sum() > 20:
        nx_, ny_ = world2pix([near[0][2]], [near[0][3]], W)
        sang = float(np.arctan2(ny_[0] - cy, nx_[0] - cx))
        ys, xs = np.where(ann36)
        ang = np.arctan2(ys + yd0g - cy, xs + xd0g - cx)
        vals = ex_d[ys, xs]
        dang = np.abs((ang - sang + np.pi) % (2 * np.pi) - np.pi)
        mt = dang < np.pi / 4
        mo = np.abs((ang - sang - np.pi + np.pi) % (2 * np.pi) - np.pi) < np.pi / 4
        grad_toward = float(np.mean(vals[mt])) if mt.sum() > 20 else np.nan
        grad_opp = float(np.mean(vals[mo])) if mo.sum() > 20 else np.nan
    spike = np.nan
    ann26 = us_d & (rr >= 2) & (rr < 6)
    if ann26.sum() > 20:
        ys, xs = np.where(ann26)
        ang = np.arctan2(ys + yd0g - cy, xs + xd0g - cx)
        vals = ex_d[ys, xs]
        rowm = (np.abs(ys + yd0g - cy) < 2) | (np.abs(xs + xd0g - cx) < 2)
        diagm = np.abs(np.abs(ang) - np.pi / 4) < 0.3
        if rowm.sum() > 20 and diagm.sum() > 20 and np.mean(vals[diagm]) > 0:
            spike = float(np.mean(vals[rowm]) / np.mean(vals[diagm]))
    xi, yi = int(round(r["x_sp"])), int(round(r["y_sp"]))
    rad_sp = int(12 / SPX)
    subfin = fin[max(0, yi - rad_sp):yi + rad_sp + 1, max(0, xi - rad_sp):xi + rad_sp + 1]
    hole_frac = float((subfin < 0.5).mean()) if subfin.size else np.nan
    rec = dict(cell=r["cell"], visit=r.get("visit", ""), x_sp=r["x_sp"], y_sp=r["y_sp"],
               ra=r["ra"], dec=r["dec"], sn_dedup=r["sn_dedup"], sn15=r["sn15"], sn3=r["sn3"], sn6=r["sn6"],
               C1_pass=bool(r["C1_pass"]), C3_wing_reject=bool(r["C3_wing_reject"]), edge_ok=bool(r["edge_ok"]),
               w_peak=r["w_peak"], w3=r["w3"], ring0_3=r["r0_3"], ring3_6=r["r3_6"], ring6_12=r["r6_12"],
               ring12_24=r["r12_24"], conn_r=r["conn_r_best"],
               nat_r0_055=ring(0, 0.55), nat_r055_1=ring(0.55, 1), nat_r1_3=ring(1, 3),
               nat_r3_6=ring(3, 6), nat_r6_12=ring(6, 12),
               nearest_sep=near[0][0] if near else np.nan, nearest_mag=near[0][1] if near else np.nan,
               grad_toward=grad_toward, grad_opp=grad_opp, spike_ratio=spike, hole_frac_12as=hole_frac)
    cls = "U"
    if (not r["edge_ok"]) or r["w_peak"] < 0.3 or hole_frac > 0.25 or (np.isfinite(spike) and spike > 2.5):
        cls = "A"
    elif r["C3_wing_reject"] or (np.isfinite(grad_toward) and np.isfinite(grad_opp) and grad_opp > 0 and grad_toward / max(grad_opp, 1e-9) > 2 and any(mg < 22 and sep < 20 for sep, mg, _, _ in near)):
        cls = "H"
    elif np.isfinite(rec["nat_r0_055"]) and np.isfinite(rec["nat_r3_6"]) and rec["nat_r3_6"] > 0 and rec["nat_r0_055"] / rec["nat_r3_6"] > 6 and near and near[0][0] < 2:
        cls = "G"
    elif r["C1_pass"] and r["r0_3"] > r["r6_12"] and r["conn_r_best"] >= 2 and np.isfinite(rec["nat_r1_3"]):
        cls = "D"
    rec["class_op"] = cls
    png_needed = bool(r["C1_pass"] or cls == "D")
    lines = []
    if png_needed:
        lines = [f"=== {r['cell']} x={r['x_sp']:.1f} y={r['y_sp']:.1f} ra={r['ra']:.5f} dec={r['dec']:.5f} sn={r['sn_dedup']:.1f} C1={bool(r['C1_pass'])} C3wing={bool(r['C3_wing_reject'])} nat0={rec['nat_r0_055']:.0f} nat1_3={rec['nat_r1_3']:.0f} nat3_6={rec['nat_r3_6']:.0f} gradT={grad_toward:.0f} gradO={grad_opp:.0f} spike={spike:.2f} hole={hole_frac:.2f} -> {cls}"]
        H, Wd = crop.shape; bh, bw = H // 41, Wd // 41
        if bh > 0 and bw > 0:
            cc = ex[:41 * bh, :41 * bw].reshape(41, bh, 41, bw); uu = usable[:41 * bh, :41 * bw].reshape(41, bh, 41, bw)
            with np.errstate(invalid="ignore"):
                blk = np.where(uu.mean(axis=(1, 3)) > 0.3, np.nanmean(np.where(uu, cc, np.nan), axis=(1, 3)), np.nan)
            lo, hi = np.nanpercentile(blk, [5, 99]) if np.isfinite(blk).sum() > 50 else (0, 1)
            for row in blk[::-1]:
                line = ""
                for v in row:
                    if not np.isfinite(v):
                        line += " "
                    else:
                        t = np.clip(np.arcsinh((v - lo) / max(hi - lo, 1e-9) * 3) / np.arcsinh(3), 0, 1); line += CH[min(9, int(t * 10))]
                lines.append(line)
        aux = (ex, usable, xi, yi)
    else:
        aux = (None, None, xi, yi)
        del ex, usable
    return rec, lines, png_needed, aux

t0 = time.time()
for _, fr in foot.iterrows():
    cell = fr.cell; visit = fr.visit_chosen
    partpix = f"{OUT}/results/parts/pixel_{cell}.csv"
    partcnt = f"{OUT}/results/parts/counts_{cell}.csv"
    partcell = f"{OUT}/results/parts/cellstat_{cell}.csv"
    if os.path.exists(partpix) and os.path.exists(partcnt):
        print("cached", cell, flush=True); continue
    binned_out = f"{OUT}/binned/1049_f158_{cell}.npz"
    try:
        source = "fetched"
        sb_nat = None
        rt = nsrc = np.nan
        if os.path.exists(binned_out):
            z = np.load(binned_out); sb, w, fin, W = z["sb"], z["w"], z["fin"], tuple(z["W"])
            rt, nsrc = float(z["roundtrip"]), int(z["nsrc"]); source = "own_binned_rerun"
            del z
        img, W2, meta = fetch_native(key_for("1049", visit, cell, "f158"))
        assert img.shape == (5000, 5000), img.shape
        sb_nat = (img * SB_FACTOR).astype(np.float32)
        if source == "fetched":
            ra_c = float(pix2world([2499.5], [2499.5], W2)[0][0]); dec_c = float(pix2world([2499.5], [2499.5], W2)[1][0])
            mask, rt, nsrc = catalogue_mask((5000, 5000), W2, maskcat, ra_c, dec_c)
            sb, w, fin = bin_native(img, mask)
            W = W2
            np.savez_compressed(binned_out, sb=sb, w=w, fin=fin, ra_c=ra_c, dec_c=dec_c,
                                W=np.array(W), roundtrip=rt, nsrc=nsrc)
            del mask
        else:
            W = W2
        del img
        bg, resid, resid_nan = background(sb, w)
        finres = resid_nan[np.isfinite(resid_nan)]
        cs = dict(prog="1049", cell=cell, visit=visit, status="ok", source=source,
                  valid_area_deg2=float((((w >= 0.3) & (fin > 0.5)).sum() * SPX ** 2) / 3600 ** 2),
                  fin_frac=float(fin.mean()), usable_frac=float((w >= 0.3).mean()),
                  resid_robust_sigma=float(1.4826 * np.median(np.abs(finres - np.median(finres)))) if finres.size else np.nan,
                  roundtrip_arcsec=float(rt), nsrc=int(nsrc),
                  f062_visit=str(fr.f062_visit_chosen) if pd.notna(fr.f062_visit_chosen) else "")
        counts = []; survivors = []; real_kernels = None
        modes = {"real": (resid, w), "rot180": (np.rot90(resid, 2).copy(), np.rot90(w, 2).copy()), "invert": (-resid, w)}
        for mode, (r_, w_) in modes.items():
            kernels, peaks = detect(r_, w_)
            for sig in SIGMAS:
                for t in TH:
                    counts.append(dict(prog="1049", cell=cell, mode=mode, kernel=sig, thresh=t,
                                       n=int(sum(1 for p in peaks if p["sigma"] == sig and p["sn"] >= t))))
            for t in TH:
                counts.append(dict(prog="1049", cell=cell, mode=mode, kernel="dedup", thresh=t, n=len(dedup(peaks, t))))
            if mode == "real":
                real_kernels = kernels
                for sig in SIGMAS:
                    cs[f"sigmaSN_{sig}"] = kernels[sig]["sigma_sn"]
                sn_by = {sig: kernels[sig]["sn"] for sig in SIGMAS}
                lab_sizes = {}
                for sig in SIGMAS:
                    lab, nlab = ndimage.label(sn_by[sig] >= 3.0)
                    lab_sizes[sig] = (lab, np.bincount(lab.ravel()))
                def conn_r(sig, x, y):
                    lab, bs = lab_sizes[sig]
                    li = lab[int(round(y)), int(round(x))]
                    return float(np.sqrt(bs[li] * SPX ** 2 / np.pi)) if li > 0 else 0.0
                surv = dedup(peaks, 6.0)
                for p in surv:
                    x, y = p["x"], p["y"]; xi, yi = int(round(x)), int(round(y))
                    edge_ok = x >= 27 and y >= 27 and x < 500 - 27 and y < 500 - 27
                    w3 = float(kernels[3.0]["den"][yi, xi])
                    ra, dec = [float(v[0]) for v in pix2world([x * 10 + 4.5], [y * 10 + 4.5], W)]
                    near = near_sources(ra, dec, 30.0)
                    rings = ring_means(resid_nan, x, y)
                    best_sig = max(SIGMAS, key=lambda s: float(sn_by[s][yi, xi]))
                    s15 = float(sn_by[1.5][yi, xi]); s3 = float(sn_by[3.0][yi, xi]); s6 = float(sn_by[6.0][yi, xi])
                    wing = any(mg < 22 and sep < mask_radius(mg) + 5 for sep, mg, _, _ in near) or any(mg < 24 and sep < 3 for sep, mg, _, _ in near)
                    rec = dict(prog="1049", cell=cell, visit=visit, x_sp=x, y_sp=y, ra=ra, dec=dec,
                               sn_dedup=p["sn"], best_kernel=p["sigma"], sn15=s15, sn3=s3, sn6=s6,
                               edge_ok=bool(edge_ok), w3=w3, w_peak=float(w[yi, xi]),
                               conn_r_best=float(conn_r(best_sig, x, y)),
                               nearest_sep=near[0][0] if near else np.nan, nearest_mag=near[0][1] if near else np.nan,
                               n_src_30as=len(near), C3_wing_reject=bool(wing), **rings)
                    rec["C1_pass"] = bool(max(s15, s3, s6) >= 7 and sum(v >= 5 for v in (s15, s3, s6)) >= 2 and edge_ok and w3 >= 0.5 and rec["w_peak"] >= 0.3)
                    survivors.append(rec)
        pixrows = []; ascii_lines = []
        for r in survivors:
            rec, lines, png_needed, aux = pixel_diag(r, sb_nat, w, fin, W, resid_nan)
            pid = f"{r['cell']}__x{int(round(r['x_sp']))}_y{int(round(r['y_sp']))}"
            rec["pid"] = pid
            pixrows.append(rec); ascii_lines.extend(lines)
            if png_needed:
                try:
                    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
                    ex, usable, xi, yi = aux
                    fig, ax = plt.subplots(1, 3, figsize=(9, 3))
                    show = np.where(usable, ex, np.nan)
                    v = np.nanpercentile(show, [2, 99.5]) if np.isfinite(show).sum() > 100 else (-10, 100)
                    ax[0].imshow(show, origin="lower", vmin=v[0], vmax=v[1], cmap="viridis"); ax[0].set_title(f"{pid} native SB-bg")
                    rsub = resid_nan[max(0, yi - 55):yi + 56, max(0, xi - 55):xi + 56]; ax[1].imshow(rsub, origin="lower", cmap="viridis"); ax[1].set_title("binned residual")
                    ssub = real_kernels[3.0]["sn"][max(0, yi - 55):yi + 56, max(0, xi - 55):xi + 56]; ax[2].imshow(ssub, origin="lower", vmin=0, vmax=max(6, float(np.nanmax(ssub))), cmap="viridis"); ax[2].set_title("S/N sigma3")
                    fig.tight_layout(); fig.savefig(f"{OUT}/figs/stamps/{pid}.png", dpi=80); plt.close(fig)
                except Exception as e:
                    print("stamp fail", pid, type(e).__name__, str(e)[:100], flush=True)
        def write_csv(rows_, path):
            pd.DataFrame(rows_).to_csv(path + ".tmp", index=False); os.replace(path + ".tmp", path)
        write_csv(counts, partcnt)
        write_csv(survivors, f"{OUT}/results/parts/survivors_{cell}.csv")
        write_csv(pixrows, partpix)
        write_csv([cs], partcell)
        open(f"{OUT}/results/parts/ascii_{cell}.txt.tmp", "w").write("\n".join(ascii_lines))
        os.replace(f"{OUT}/results/parts/ascii_{cell}.txt.tmp", f"{OUT}/results/parts/ascii_{cell}.txt")
        print(cell, visit, source, "nsurv", len(survivors), "elapsed", round(time.time() - t0, 1), flush=True)
        del sb_nat, sb, w, fin, resid, resid_nan
    except Exception as e:
        import traceback; traceback.print_exc()
        cs = dict(prog="1049", cell=cell, visit=visit, status=f"FAIL {type(e).__name__}: {str(e)[:160]}")
        pd.DataFrame([cs]).to_csv(partcell + ".tmp", index=False); os.replace(partcell + ".tmp", partcell)
        pd.DataFrame(columns=["prog", "cell", "mode", "kernel", "thresh", "n"]).to_csv(partcnt + ".tmp", index=False); os.replace(partcnt + ".tmp", partcnt)
        pd.DataFrame().to_csv(partpix + ".tmp", index=False); os.replace(partpix + ".tmp", partpix)
        print(cell, "FAIL", type(e).__name__, str(e)[:150], flush=True)
print("done slice", i0, i1, round(time.time() - t0, 1), flush=True)
