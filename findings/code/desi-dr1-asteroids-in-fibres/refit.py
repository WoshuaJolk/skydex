"""Standalone refit script: recomputes physical flux scaling and three-arm asteroid reflectance
taxonomy correlations directly from the released CSV tables using the Python standard library."""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data") if os.path.isdir(os.path.join(HERE, "data")) else HERE


def load_csv(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def fval(v):
    try:
        x = float(v)
        return x if math.isfinite(x) else float("nan")
    except Exception:
        return float("nan")


def pearson_r(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den


def rankdata(vals):
    idx = sorted(range(len(vals)), key=lambda i: vals[i])
    ranks = [0.0] * len(vals)
    i = 0
    while i < len(vals):
        j = i
        while j + 1 < len(vals) and vals[idx[j + 1]] == vals[idx[i]]:
            j += 1
        avg = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[idx[k]] = avg
        i = j + 1
    return ranks


def spearman_rho(xs, ys):
    return pearson_r(rankdata(xs), rankdata(ys))


def median(vals):
    s = sorted(vals)
    n = len(s)
    return 0.5 * (s[n // 2 - 1] + s[n // 2]) if n % 2 == 0 else s[n // 2]


def main():
    # 1. Refit physical R-band excess flux vs predicted V-magnitude x geometric fibre dwell fraction
    passes = load_csv("passes.csv")
    lx, ly = [], []
    for r in passes:
        if str(r.get("detected", "")).strip().lower() != "true":
            continue
        df_r = fval(r.get("df_r", ""))
        vmag = fval(r.get("v_mag", ""))
        miss = fval(r.get("miss_arcsec", ""))
        trail = max(fval(r.get("trail_len_arcsec", "1.5")), 0.05)
        if df_r > 0 and math.isfinite(vmag) and math.isfinite(miss):
            dwell = min(1.0, 1.5 / trail) * math.exp(-0.5 * (miss / 0.85) ** 2)
            pred = (10.0 ** (-0.4 * (vmag - 19.0))) * max(dwell, 1e-4)
            lx.append(math.log10(pred))
            ly.append(math.log10(df_r))
    r_flux = pearson_r(lx, ly)
    rho_flux = spearman_rho(lx, ly)
    assert r_flux > 0.88, f"Unexpected flux correlation r={r_flux}"

    # 2. Refit WISE/IRAS albedo vs DESI 3-arm visible slope & 0.9 um silicate band
    tax = load_csv("desi_asteroid_reflectance_taxonomy.csv")
    alb_rows = [r for r in tax if math.isfinite(fval(r["albedo"])) and 1.85 <= fval(r["a_au"]) < 3.45]
    if len(alb_rows) < 45:
        alb_rows = [r for r in tax if math.isfinite(fval(r["albedo"]))]
    albs = [fval(r["albedo"]) for r in alb_rows]
    slopes = [fval(r["s_vis_pct_per_1000A"]) for r in alb_rows]
    sils = [fval(r["silicate_900_over_740"]) for r in alb_rows]
    rho_alb_s = spearman_rho(albs, slopes)
    rho_alb_sil = spearman_rho(albs, sils)

    dark = [r for r in alb_rows if fval(r["albedo"]) < 0.10]
    rocky = [r for r in alb_rows if fval(r["albedo"]) >= 0.14]
    dark_s = median([fval(r["s_vis_pct_per_1000A"]) for r in dark])
    dark_sil = median([fval(r["silicate_900_over_740"]) for r in dark])
    rocky_s = median([fval(r["s_vis_pct_per_1000A"]) for r in rocky])
    rocky_sil = median([fval(r["silicate_900_over_740"]) for r in rocky])

    # 3. Refit Gradie & Tedesco (1982) heliocentric main-belt gradient (N=96)
    mb = [r for r in tax if 1.85 <= fval(r["a_au"]) < 3.45]
    inner = [r for r in mb if fval(r["a_au"]) < 2.50]
    outer = [r for r in mb if fval(r["a_au"]) > 2.82]
    in_s = median([fval(r["s_vis_pct_per_1000A"]) for r in inner])
    in_sil = median([fval(r["silicate_900_over_740"]) for r in inner])
    out_s = median([fval(r["s_vis_pct_per_1000A"]) for r in outer])
    out_sil = median([fval(r["silicate_900_over_740"]) for r in outer])

    assert rho_alb_s > 0.50 and rho_alb_sil < -0.45
    assert rocky_sil < 0.94 and dark_sil > 1.00

    print(
        f"REFIT OK: flux_scaling Pearson r={r_flux:.3f} (Spearman rho={rho_flux:.3f}, N={len(lx)}); "
        f"WISE_albedo (N={len(alb_rows)}): rho(p_V, S')={rho_alb_s:+.3f}, rho(p_V, R900/R740)={rho_alb_sil:+.3f} "
        f"[p_V<0.10 N={len(dark)}: S'={dark_s:+.2f}%/1000A, R900/R740={dark_sil:.3f}; "
        f"p_V>=0.14 N={len(rocky)}: S'={rocky_s:+.2f}%/1000A, R900/R740={rocky_sil:.3f}]; "
        f"Main-Belt gradient (N={len(mb)}): inner (<2.50 AU, N={len(inner)}) S'={in_s:+.2f}%/1000A, R900/R740={in_sil:.3f} "
        f"vs outer (>2.82 AU, N={len(outer)}) S'={out_s:+.2f}%/1000A, R900/R740={out_sil:.3f}."
    )


if __name__ == "__main__":
    main()
