"""02 pixel measurement: empirical per-(exp,det) radial profiles from
unsaturated controls, wing-annulus fits for bright Gaia stars (primary),
unsaturated controls (C1), planted-saturation controls (C2) and
displaced-centre scrambles (C3). Estimator frozen in RULES.md.
Cutouts are fetched by HTTP range requests and kept only in memory."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, re, json, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
from common import http_range, ab_mag
import calcut
from calcut import _block_header, _read_chunks, _read_block_all, NX, CHUNK

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticbrightflux")
SLIM = os.path.join(W, "slim")
HALF = 20
EDGES = np.arange(0, 21, 1.0)          # annuli [0,1)...[19,20)
NB = len(EDGES) - 1

# ---- cached cutout fetcher (one DQ block cached at a time) ------------------
_cache = {}
def _header(key):
    if key in _cache.get("hdr", {}):
        return _cache["hdr"][key]
    head = http_range(key, 0, 120000)
    i = head.find(b"\xd3BLK"); tail = None
    if i < 0:
        tail = http_range(key, suffix=4096)
        j0 = tail.find(b"#ASDF BLOCK INDEX"); first = int(re.findall(rb"\n- (\d+)", tail[j0:])[0])
        head = http_range(key, 0, first + 3); i = first
    yaml = head[:i].decode("utf8", "replace")
    src = {}
    for m in re.finditer(r"\n  (\w+): !core/ndarray-[\d.]+\s*\n?\s*\{?([^\n]*(?:\n    [^\n]*){0,6})", yaml):
        s = re.search(r"source: (\d+)", m.group(2))
        if s: src[m.group(1)] = int(s.group(1))
    conv = float(re.search(r"conversion_megajanskys: ([-\d.eE+]+)", yaml).group(1))
    parea = float(re.search(r"pixel_area: ([-\d.eE+]+)", yaml).group(1))
    if tail is None: tail = http_range(key, suffix=4096)
    j = tail.find(b"#ASDF BLOCK INDEX")
    offs = [int(v) for v in re.findall(rb"\n- (\d+)", tail[j:])]
    info = dict(src=src, njy_per_dn=conv * parea * 1e15, offs=offs)
    _cache.setdefault("hdr", {})[key] = info
    return info

def fetch(key, xc, yc):
    info = _header(key)
    if _cache.get("dq_key") != key:
        _cache["dq"] = np.frombuffer(_read_block_all(key, info["offs"][info["src"]["dq"]]), "<u4").reshape(NX, NX)
        _cache["dq_key"] = key
    dq_full = _cache["dq"]
    xc, yc = int(round(xc)), int(round(yc))
    y0, y1 = max(0, yc - HALF), min(NX - 1, yc + HALF)
    x0, x1 = max(0, xc - HALF), min(NX - 1, xc + HALF)
    cut = np.full((2 * HALF + 1, 2 * HALF + 1), np.nan, "f4")
    dcut = np.zeros((2 * HALF + 1, 2 * HALF + 1), "u4")
    start, comp, used, datasz = _block_header(key, info["offs"][info["src"]["data"]])
    b0, b1 = y0 * NX * 4, (y1 + 1) * NX * 4
    if comp[:3] == b"lz4":
        k0, k1 = b0 // CHUNK, (b1 - 1) // CHUNK
        raw = _read_chunks(key, start, used, datasz, k0, k1)
        arr = np.frombuffer(raw, "<f4", count=(b1 - b0) // 4, offset=b0 - k0 * CHUNK).reshape(y1 - y0 + 1, NX)
    else:
        arr = np.frombuffer(http_range(key, start + b0, start + b1 - 1), "<f4").reshape(y1 - y0 + 1, NX)
    oy, ox = y0 - (yc - HALF), x0 - (xc - HALF)
    cut[oy:oy + (y1 - y0 + 1), ox:ox + (x1 - x0 + 1)] = arr[:, x0:x1 + 1]
    dcut[oy:oy + (y1 - y0 + 1), ox:ox + (x1 - x0 + 1)] = dq_full[y0:y1 + 1, x0:x1 + 1]
    return dict(data=cut, dq=dcut, x0=xc - HALF, y0=yc - HALF, xc=xc, yc=yc, njy_per_dn=info["njy_per_dn"])

def grid(cut, fx, fy):
    """Pixel detector coords and radius about fractional centre."""
    yy, xx = np.mgrid[cut["y0"]:cut["y0"] + 2 * HALF + 1, cut["x0"]:cut["x0"] + 2 * HALF + 1]
    return xx.astype(float), yy.astype(float), np.hypot(xx - fx, yy - fy)

def annulus_medians(cut, fx, fy, neighbour_xy=(), extra_mask_r=None):
    """Per-annulus median (per-pixel), usable counts, all counts.
    Usable: finite data, DQ&1==0, DQ&2==0, not within 3px of a neighbour centre."""
    X, Y, R = grid(cut, fx, fy)
    use = np.isfinite(cut["data"]) & ((cut["dq"] & 1) == 0) & ((cut["dq"] & 2) == 0)
    for nx_, ny_ in neighbour_xy:
        use &= np.hypot(X - nx_, Y - ny_) > 3.0
    if extra_mask_r is not None:
        use &= R > extra_mask_r
    med = np.full(NB, np.nan); nuse = np.zeros(NB); nall = np.zeros(NB)
    idx = np.clip(np.digitize(R, EDGES) - 1, -1, NB)
    for b in range(NB):
        m_all = idx == b
        nall[b] = m_all.sum()
        m = m_all & use
        nuse[b] = m.sum()
        if m.sum() >= 3:
            med[b] = np.median(cut["data"][m])
    return med, nuse, nall

def profile_from_controls(cuts):
    """cuts: list of (cut, fx, fy, cat_flux_njy, neighbours). Returns unit-total
    per-pixel profile P (len NB) or None."""
    profs = []; counts = []
    for cut, fx, fy, flux, neigh in cuts:
        X, Y, R = grid(cut, fx, fy)
        bgm = (R >= 15) & (R <= 20) & np.isfinite(cut["data"]) & ((cut["dq"] & 3) == 0)
        if bgm.sum() < 50:
            continue
        bg = np.median(cut["data"][bgm])
        scale = flux / cut["njy_per_dn"]
        if not np.isfinite(scale) or scale <= 0:
            continue
        c2 = dict(cut); c2["data"] = (cut["data"] - bg) / scale
        med, nuse, nall = annulus_medians(c2, fx, fy, neigh)
        profs.append(med); counts.append(nall)
    if len(profs) < 3:
        return None, len(profs)
    P = np.nanmedian(np.array(profs), axis=0)
    avg_counts = np.mean(np.array(counts), axis=0)
    tot = np.nansum(P * avg_counts)
    if not np.isfinite(tot) or tot <= 0:
        return None, len(profs)
    return P / tot, len(profs)

def wing_fit(cut, fx, fy, P, neighbours=(), rlo=3, rhi=14, extra_mask_r=None, min_ann=6):
    med, nuse, nall = annulus_medians(cut, fx, fy, neighbours, extra_mask_r=extra_mask_r)
    bins = [b for b in range(rlo, rhi + 1)
            if np.isfinite(med[b]) and nall[b] > 0 and nuse[b] >= 0.5 * nall[b] and np.isfinite(P[b])]
    if len(bins) < min_ann:
        return dict(status=f"FAIL n_annuli={len(bins)}", A=np.nan, B=np.nan, err=np.nan, nbins=len(bins))
    def ols(bs):
        A_ = np.column_stack([P[bs], np.ones(len(bs))])
        coef, *_ = np.linalg.lstsq(A_, med[bs], rcond=None)
        return coef, A_
    coef, A_ = ols(bins)
    resid = med[bins] - A_ @ coef
    mad = np.median(np.abs(resid - np.median(resid)))
    if mad > 0:
        keep = [b for b, r in zip(bins, resid) if abs(r) <= 4 * 1.4826 * mad]
        if len(keep) >= min_ann and len(keep) < len(bins):
            bins = keep; coef, A_ = ols(bins); resid = med[bins] - A_ @ coef
    dof = max(len(bins) - 2, 1)
    s2 = float(np.sum(resid ** 2) / dof)
    try:
        cov = s2 * np.linalg.inv(A_.T @ A_)
        err = float(np.sqrt(cov[0, 0])) if cov[0, 0] >= 0 else np.nan
    except Exception:
        err = np.nan
    return dict(status="OK", A=float(coef[0]), B=float(coef[1]), err=err, nbins=len(bins))

def neighbours_in(slim, fx, fy, self_xy):
    m = (np.abs(slim.x_psf.values - fx) <= HALF + 4) & (np.abs(slim.y_psf.values - fy) <= HALF + 4)
    out = []
    for x, y in zip(slim.x_psf.values[m], slim.y_psf.values[m]):
        if np.hypot(x - self_xy[0], y - self_xy[1]) > 0.6:
            out.append((float(x), float(y)))
    return out

def main():
    """Capped pixel vet (Amendment A1.8): wing fits for pixel_subjects.csv
    (outliers + deterministic subsample), controls C1 / planted C2 /
    displaced C3 inside those cells only. Estimator = frozen radial wing fit."""
    subj = pd.read_csv(os.path.join(W, "pixel_subjects.csv"), dtype={"prog": str})
    print(f"subjects {len(subj)}", flush=True)
    pixel_rows, ctrl_rows, planted_rows, scr_rows = [], [], [], []
    fail_log = []
    for (exp_id, filt, det), cell in subj.groupby(["exp", "filt", "det"], sort=True):
        prog = str(cell.prog.iloc[0]); sub = int(cell.subfield.iloc[0])
        key = f"roman/public/{prog}/L2/{exp_id}_{det}_{filt}_cal.asdf"
        slim_path = os.path.join(SLIM, f"{exp_id}_{det}_{filt}.parquet")
        if not os.path.exists(slim_path):
            fail_log.append((key, "no slim extract")); continue
        slim = pd.read_parquet(slim_path)
        ab = ab_mag(slim.psf_flux.values) if "psf_flux" in slim else np.full(len(slim), np.nan)
        cand = slim[(ab >= 16.5) & (ab <= 19.0)
                    & (slim.psf_flux.values / np.where(slim.psf_flux_err.values > 0, slim.psf_flux_err.values, np.nan) > 50)
                    & (slim.nn_distance.values > 3.0) & (slim.x_psf.values >= 25) & (slim.x_psf.values <= 4063)
                    & (slim.y_psf.values >= 25) & (slim.y_psf.values <= 4063)].copy()
        cand = cand.sort_values("psf_flux", ascending=False).reset_index(drop=True)
        picked = []
        if len(cand):
            ranks = np.unique(np.round(np.linspace(0, len(cand) - 1, min(6, len(cand)))).astype(int))
            picked = [cand.iloc[i] for i in ranks]
            rest = [i for i in range(len(cand)) if i not in set(ranks.tolist())]
        else:
            rest = []
        ctrl_cuts = []; nfetch = 0; queue = list(picked); qi = 0
        while len(ctrl_cuts) < 6 and nfetch < 12 and (qi < len(queue) or rest):
            crow = queue[qi] if qi < len(queue) else cand.iloc[rest.pop(0)]
            qi += 1 if qi < len(queue) else 0
            nfetch += 1
            try:
                cut = fetch(key, crow.x_psf, crow.y_psf)
            except Exception as e:  # noqa
                fail_log.append((key, f"control fetch {e}")); continue
            X, Y, R = grid(cut, float(crow.x_psf), float(crow.y_psf))
            if int((((cut["dq"] & 2) != 0) & (R <= 3)).sum()) > 0:
                continue
            neigh = neighbours_in(slim, float(crow.x_psf), float(crow.y_psf), (float(crow.x_psf), float(crow.y_psf)))
            ctrl_cuts.append((cut, float(crow.x_psf), float(crow.y_psf), float(crow.psf_flux), neigh, crow))
        P, nused = profile_from_controls([(c[0], c[1], c[2], c[3], c[4]) for c in ctrl_cuts])
        base = dict(prog=prog, subfield=sub, exp=exp_id, filt=filt, det=det, n_ctrl_used=int(nused))
        if P is None:
            for r in cell.itertuples():
                pixel_rows.append({**base, "kind": r.kind, "source_id": int(r.source_id),
                                   "phot_g_mean_mag": float(r.phot_g_mean_mag), "resid_mag": float(r.resid),
                                   "x_psf": float(r.x_psf), "y_psf": float(r.y_psf), "cat_flux": float(r.cat_flux),
                                   "fit_status": "NOT_MEASURED n_ctrl<3", "wing_flux": np.nan,
                                   "log10_wing_cat": np.nan, "n_sat_r3": np.nan, "n_sat_r10": np.nan, "nbins": 0})
            print(f"{exp_id} {filt} {det}: NOT_MEASURED n_ctrl={nused}", flush=True)
            _cache.pop("dq", None); _cache["dq_key"] = None
            continue
        for cut, fx, fy, flux, neigh, crow in ctrl_cuts:
            f1 = wing_fit(cut, fx, fy, P, neigh, rlo=3, rhi=14, min_ann=6)
            wf1 = f1["A"] * cut["njy_per_dn"] if np.isfinite(f1["A"]) else np.nan
            ctrl_rows.append({**base, "x_psf": fx, "y_psf": fy, "cat_flux": flux, "wing_flux": wf1,
                              "log10_wing_cat": float(np.log10(wf1 / flux)) if wf1 and wf1 > 0 else np.nan,
                              "fit_status": f1["status"], "nbins": f1["nbins"]})
            f2 = wing_fit(cut, fx, fy, P, neigh, rlo=6, rhi=14, extra_mask_r=6.0, min_ann=5)
            wf2 = f2["A"] * cut["njy_per_dn"] if np.isfinite(f2["A"]) else np.nan
            planted_rows.append({**base, "x_psf": fx, "y_psf": fy, "cat_flux": flux, "wing_flux": wf2,
                                 "log10_wing_cat": float(np.log10(wf2 / flux)) if wf2 and wf2 > 0 else np.nan,
                                 "fit_status": f2["status"], "nbins": f2["nbins"]})
            disp = None
            for dx, dy in [(25, -25), (-25, 25), (25, 25), (-25, -25)]:
                if 30 <= fx + dx <= 4058 and 30 <= fy + dy <= 4058:
                    disp = (dx, dy); break
            if disp is not None:
                try:
                    scut = fetch(key, fx + disp[0], fy + disp[1])
                    sneigh = neighbours_in(slim, fx + disp[0], fy + disp[1], (fx + disp[0], fy + disp[1]))
                    f3 = wing_fit(scut, fx + disp[0], fy + disp[1], P, sneigh, rlo=3, rhi=14, min_ann=6)
                    wf3 = f3["A"] * scut["njy_per_dn"] if np.isfinite(f3["A"]) else np.nan
                    scr_rows.append({**base, "x_psf": fx, "y_psf": fy, "dx": disp[0], "dy": disp[1],
                                     "cat_flux_ref": flux, "wing_flux": wf3,
                                     "log10_wing_catref": float(np.log10(wf3 / flux)) if wf3 and wf3 > 0 else np.nan,
                                     "fit_status": f3["status"], "nbins": f3["nbins"]})
                except Exception as e:  # noqa
                    fail_log.append((key, f"scramble fetch {e}"))
        for r in cell.itertuples():
            fx, fy = float(r.x_psf), float(r.y_psf)
            try:
                cut = fetch(key, fx, fy)
            except Exception as e:  # noqa
                fail_log.append((key, f"subject fetch {e}"))
                pixel_rows.append({**base, "kind": r.kind, "source_id": int(r.source_id),
                                   "phot_g_mean_mag": float(r.phot_g_mean_mag), "resid_mag": float(r.resid),
                                   "x_psf": fx, "y_psf": fy, "cat_flux": float(r.cat_flux),
                                   "fit_status": f"FETCH_FAIL {e}", "wing_flux": np.nan,
                                   "log10_wing_cat": np.nan, "n_sat_r3": np.nan, "n_sat_r10": np.nan, "nbins": 0})
                continue
            X, Y, R = grid(cut, fx, fy)
            nsat3 = int((((cut["dq"] & 2) != 0) & (R <= 3)).sum())
            nsat10 = int((((cut["dq"] & 2) != 0) & (R <= 10)).sum())
            neigh = neighbours_in(slim, fx, fy, (fx, fy))
            f1 = wing_fit(cut, fx, fy, P, neigh, rlo=3, rhi=14, min_ann=6)
            wf = f1["A"] * cut["njy_per_dn"] if np.isfinite(f1["A"]) else np.nan
            pixel_rows.append({**base, "kind": r.kind, "source_id": int(r.source_id),
                               "phot_g_mean_mag": float(r.phot_g_mean_mag), "resid_mag": float(r.resid),
                               "x_psf": fx, "y_psf": fy, "cat_flux": float(r.cat_flux),
                               "fit_status": f1["status"], "wing_flux": wf,
                               "log10_wing_cat": float(np.log10(wf / r.cat_flux)) if wf and wf > 0 else np.nan,
                               "n_sat_r3": nsat3, "n_sat_r10": nsat10, "nbins": f1["nbins"]})
        print(f"{exp_id} {filt} {det}: done n_ctrl={nused} subjects={len(cell)}", flush=True)
        _cache.pop("dq", None); _cache["dq_key"] = None
    pd.DataFrame(pixel_rows).to_csv(os.path.join(W, "pixel_rows.csv"), index=False)
    pd.DataFrame(ctrl_rows).to_csv(os.path.join(W, "pixel_control_rows.csv"), index=False)
    pd.DataFrame(planted_rows).to_csv(os.path.join(W, "pixel_planted_rows.csv"), index=False)
    pd.DataFrame(scr_rows).to_csv(os.path.join(W, "pixel_scramble_rows.csv"), index=False)
    json.dump(dict(n_fail=len(fail_log), sample=fail_log[:20]),
              open(os.path.join(W, "pixel_fetch_failures.json"), "w"), indent=1)
    print("pixel subjects", len(pixel_rows), "controls", len(ctrl_rows), "planted", len(planted_rows), "scramble", len(scr_rows))
    print("DONE 04_pixel")

if __name__ == "__main__":
    main()

