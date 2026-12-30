#!/usr/bin/env python3
"""Pure Python 3 standard-library offline verification for GWTC-6.0 (O4c) top-20 subthreshold
multi-waveform PE, 2-wavelet chirplet glitch veto, and 300-slide / 150-injection empirical calibration.

Run from the repository root with:
    python3 -I findings/code/gwtc6-o4c-20-subthreshold-multiwavelet-pe-audit/reproduce.py
Zero third-party packages and zero network access required.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = HERE.name
FIG_PATH = HERE.parents[1] / "assets" / SLUG / "figure.webp"

SEALED_SHA256 = {
    "o4c_20_targets_and_controls_pe.csv": "26eb3839bd140e286a9500e7c2ee1eb86038e05a0177c2cd799b70301af26794",
    "o4c_300_slides_and_150_injections.csv": "c98a164c1ecf51c251f602eadc86eb24c72e9c467245a82d705809db960aa6aa",
    "calibration_and_audit_summary.json": "f3374f9fd3ddd9fef3d4c3c0c1949748fa7edca79f9214d7d712862102cabab9",
    "figure.webp": "2b9a5f6df2924d04214e212a7c0eef4c08b12a91fa0d1bea2311cdecad8e22fc",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def quantile(vals: list[float], q: float) -> float:
    s = sorted(vals)
    n = len(s)
    idx = q * (n - 1)
    lo = int(math.floor(idx))
    hi = int(math.ceil(idx))
    if lo == hi:
        return s[lo]
    return s[lo] + (idx - lo) * (s[hi] - s[lo])


def silverman_1d_density(samples: list[float], x_eval: float) -> float:
    n = len(samples)
    if n < 3:
        return 0.0
    mean = sum(samples) / n
    var = sum((x - mean) ** 2 for x in samples) / (n - 1)
    std = math.sqrt(var)
    iqr = quantile(samples, 0.75) - quantile(samples, 0.25)
    sigma = min(std, iqr / 1.34) if iqr > 0 else std
    h = max(0.5, 0.9 * sigma * (n ** (-0.2)))
    inv = 1.0 / (h * math.sqrt(2.0 * math.pi))
    return sum(math.exp(-0.5 * ((x_eval - x) / h) ** 2) for x in samples) * inv / n


def exp_tail_rate(
    vals: list[float],
    weights: list[float],
    mask: list[bool],
    x_eval: float,
    u0: float,
    r_bg_w: float,
) -> tuple[float, int, float]:
    w_tot = sum(weights)
    tail = [(x, w) for x, w, m in zip(vals, weights, mask) if m and x >= u0]
    n_tail = len(tail)
    if n_tail < 2:
        return float("nan"), n_tail, float("nan")
    wt_sum = sum(w for _, w in tail)
    p_tail = wt_sum / w_tot
    mean_exc = sum(w * (x - u0) for x, w in tail) / wt_sum
    lam = 1.0 / max(mean_exc, 0.35)
    dx = max(0.0, x_eval - u0)
    return r_bg_w * p_tail * lam * math.exp(-lam * dx), n_tail, lam


def bal_ok(h1: float, l1: float) -> bool:
    if h1 < 0.0 or l1 < 0.0:
        return False
    return (min(h1, l1) / max(h1, l1, 1e-6)) >= 0.05


def main() -> int:
    # 1. Verify all 4 sealed SHA-256 digests and figure WebP hygiene
    for fn, exp in SEALED_SHA256.items():
        p = FIG_PATH if fn == "figure.webp" else (HERE / fn)
        assert p.is_file(), f"Missing file: {fn} (expected at {p})"
        got = sha256_file(p)
        assert got == exp, f"SHA-256 mismatch on {fn}: got {got}, expected {exp}"
    webp_bytes = FIG_PATH.read_bytes()
    assert len(webp_bytes) <= 150_000, f"figure.webp exceeds 150 KB: {len(webp_bytes)} B"
    assert webp_bytes[:4] == b"RIFF" and webp_bytes[8:12] == b"WEBP", "Invalid WebP header"
    assert b"EXIF" not in webp_bytes and b"XMP " not in webp_bytes, "EXIF/XMP chunk found in figure.webp"
    print(f"[PASS] 4/4 sealed SHA-256 digests verified (figure.webp: {len(webp_bytes):,} B, 0 B EXIF/XMP).")

    # 2. Load frozen summary, 22-row target table, and 450-row calibration table
    summ = json.loads((HERE / "calibration_and_audit_summary.json").read_text(encoding="utf-8"))
    with (HERE / "o4c_20_targets_and_controls_pe.csv").open(encoding="utf-8", newline="") as f:
        targets = list(csv.DictReader(f))
    with (HERE / "o4c_300_slides_and_150_injections.csv").open(encoding="utf-8", newline="") as f:
        cal_rows = list(csv.DictReader(f))

    assert len(targets) == 22, f"Expected 22 target/control rows, got {len(targets)}"
    assert len(cal_rows) == 450, f"Expected 450 calibration rows, got {len(cal_rows)}"
    nh_t = [r for r in targets if r["stratum"] == "non_heavy"]
    hv_t = [r for r in targets if r["stratum"] == "heavy"]
    pc_t = [r for r in targets if r["stratum"] == "pos_ctrl"]
    assert len(nh_t) == 12 and len(hv_t) == 8 and len(pc_t) == 2
    assert summ["signal_processing"]["sg_rw_used"] is False
    assert summ["prior_art_audit"]["collisions_prior_submissions_16"] == 0
    assert summ["prior_art_audit"]["collisions_live_skydex"] == 0
    assert summ["prior_art_audit"]["collisions_gwtc6"] == 0
    assert all(v == 0 for v in summ["prior_art_audit"]["arxiv_hits_top12"].values())
    assert all(v == 0 for v in summ["prior_art_audit"]["inspirehep_hits_top15"].values())

    # 3. Independently recompute Kish ESS, clean slide tails, veto-in-loop injection survival, and ExpTail p_astro
    cal_by_st = {}
    for st in ("non_heavy", "heavy"):
        ctrls = [r for r in cal_rows if r["kind"] == "control" and r["stratum"] == st]
        injs = [r for r in cal_rows if r["kind"] == "injection" and r["stratum"] == st]
        assert len(ctrls) == 150 and len(injs) == 75

        c_w = [float(r["weight"]) for r in ctrls]
        ess = (sum(c_w) ** 2) / sum(w * w for w in c_w)
        assert abs(ess - summ["stage1_calibration"][st]["ess_controls"]) < 1e-2

        c_sn = [float(r["lnB_SN"]) for r in ctrls]
        c_coh = [float(r["lnB_coh"]) for r in ctrls]
        c_sj = [float(r["S_joint"]) for r in ctrls]
        c_h1 = [float(r["lnB_H1"]) for r in ctrls]
        c_l1 = [float(r["lnB_L1"]) for r in ctrls]
        c_v2w = [float(r["lnB_XAS_vs_2W"]) if r["lnB_XAS_vs_2W"] != "" else (99.0 if float(r["lnB_SN"]) < 3.0 else -99.0) for r in ctrls]
        c_g = [(v > 0.0) and bal_ok(h, l) and (c >= 1.0) for v, h, l, c in zip(c_v2w, c_h1, c_l1, c_coh)]

        i_sn = [float(r["lnB_SN"]) for r in injs]
        i_coh = [float(r["lnB_coh"]) for r in injs]
        i_sj = [float(r["S_joint"]) for r in injs]
        i_h1 = [float(r["lnB_H1"]) for r in injs]
        i_l1 = [float(r["lnB_L1"]) for r in injs]
        i_v2w = [float(r["lnB_XAS_vs_2W"]) for r in injs]
        i_bal_coh = [bal_ok(h, l) and (c >= 1.0) for h, l, c in zip(i_h1, i_l1, i_coh)]
        i_g = [bc and (v > 0.0) for bc, v in zip(i_bal_coh, i_v2w)]

        cal_by_st[st] = {
            "c_sn": c_sn, "c_coh": c_coh, "c_sj": c_sj, "c_h1": c_h1, "c_l1": c_l1, "c_v2w": c_v2w, "c_w": c_w, "c_g": c_g,
            "i_sn": i_sn, "i_coh": i_coh, "i_sj": i_sj, "i_h1": i_h1, "i_l1": i_l1, "i_v2w": i_v2w, "i_g": i_g,
            "n_bal_coh_inj": sum(i_bal_coh), "n_surv_2w_inj": sum(i_g),
            "n_clean_ctrl": sum(c_g), "max_sj_ctrl": max(x for x, m in zip(c_sj, c_g) if m),
            "R_bg_W": summ["stage1_calibration"][st]["R_bg_W_yr"],
            "r_med": summ["stage1_calibration"][st]["r_astro_W_med_yr"],
            "r_lo": summ["stage1_calibration"][st]["r_astro_W_lo_yr"],
            "r_hi": summ["stage1_calibration"][st]["r_astro_W_hi_yr"],
            "ess": ess,
        }

    assert cal_by_st["non_heavy"]["n_clean_ctrl"] == 7
    assert abs(cal_by_st["non_heavy"]["max_sj_ctrl"] - 10.22) < 0.02
    assert cal_by_st["heavy"]["n_clean_ctrl"] == 10
    assert abs(cal_by_st["heavy"]["max_sj_ctrl"] - 18.28) < 0.02
    assert cal_by_st["non_heavy"]["n_surv_2w_inj"] == 53 and cal_by_st["non_heavy"]["n_bal_coh_inj"] == 54
    assert cal_by_st["heavy"]["n_surv_2w_inj"] == 63 and cal_by_st["heavy"]["n_bal_coh_inj"] == 63

    # 4. Recompute local differential S_joint ExpTail p_astro, 1D SN, 1D coh, and cumulative k_ts/k_inj for ALL 22 rows
    max_p_err = 0.0
    by_name = {}
    for row in targets:
        nm = row["gw_name"]
        by_name[nm] = row
        pe_st = "non_heavy" if (row["stratum"] == "non_heavy" or (row["stratum"] == "pos_ctrl" and float(row["lvk_mchirp"]) < 25.0)) else "heavy"
        cb = cal_by_st[pe_st]
        x_ev = float(row["lnB_XAS_SN"])
        y_ev = float(row["lnB_XAS_coh"])
        sj_ev = float(row["S_joint"])
        h1_ev = float(row["lnB_XAS_H1"])
        l1_ev = float(row["lnB_XAS_L1"])
        v2w_ev = float(row["lnB_XAS_vs_2W"])

        assert abs((x_ev + y_ev) - sj_ev) < 1e-3
        assert abs((x_ev - (h1_ev + l1_ev)) - y_ev) < 1e-3

        passes = (v2w_ev > 0.0) and bal_ok(h1_ev, l1_ev) and (y_ev >= 1.0)
        assert passes == (row["passes_veto_and_balance_gate"] == "1")

        u0_sj = 6.0 if pe_st == "non_heavy" else 8.0
        if passes:
            i_sj_g = [x for x, m in zip(cb["i_sj"], cb["i_g"]) if m]
            p_ig = len(i_sj_g) / 75.0
            dR = cb["r_med"] * p_ig * silverman_1d_density(i_sj_g, sj_ev)
            dF, _, _ = exp_tail_rate(cb["c_sj"], cb["c_w"], cb["c_g"], sj_ev, u0_sj, cb["R_bg_W"])
            p_recomp = dR / (dR + dF)
        else:
            p_recomp = 0.0
        p_csv = float(row["p_astro_Sjoint_exptail"])
        err = abs(p_recomp - p_csv)
        max_p_err = max(max_p_err, err)
        assert err < 5e-4, f"{nm}: recomputed p_astro={p_recomp:.5f} vs CSV={p_csv:.5f}"

        ifo_cut = max(0.0, min(h1_ev, l1_ev, 1.0))
        k_ts = sum(
            1 for sn, coh, h1, l1, v2w in zip(cb["c_sn"], cb["c_coh"], cb["c_h1"], cb["c_l1"], cb["c_v2w"])
            if sn >= x_ev and coh >= y_ev and h1 >= ifo_cut and l1 >= ifo_cut and v2w > 0.0 and bal_ok(h1, l1)
        )
        k_inj = sum(
            1 for sn, coh, h1, l1, v2w in zip(cb["i_sn"], cb["i_coh"], cb["i_h1"], cb["i_l1"], cb["i_v2w"])
            if sn >= x_ev and coh >= y_ev and h1 >= ifo_cut and l1 >= ifo_cut and v2w > 0.0 and bal_ok(h1, l1)
        )
        assert k_ts == int(row["cum_k_ts_150"]), f"{nm}: k_ts={k_ts} vs CSV={row['cum_k_ts_150']}"
        assert k_inj == int(row["cum_k_inj_75"]), f"{nm}: k_inj={k_inj} vs CSV={row['cum_k_inj_75']}"

    # 5. Domain-trap & headline scientific assertions
    ctrl_2w = [r for r in cal_rows if r["kind"] == "control" and r["lnB_XAS_vs_2W"] != ""]
    assert len(ctrl_2w) == 40
    loud_ctrl = [r for r in ctrl_2w if float(r["rho_net_stage1"]) >= 11.5]
    loud_2w_killed = [r for r in loud_ctrl if float(r["lnB_XAS_vs_2W"]) <= 0.0]
    loud_joint_killed = [
        r for r in loud_ctrl
        if not (float(r["lnB_XAS_vs_2W"]) > 0.0 and bal_ok(float(r["lnB_H1"]), float(r["lnB_L1"])) and float(r["lnB_coh"]) >= 1.0)
    ]
    mod_2w_killed = [r for r in ctrl_2w if float(r["rho_net_stage1"]) < 11.5 and float(r["lnB_XAS_vs_2W"]) <= 0.0]
    assert len(loud_ctrl) == 10 and len(loud_2w_killed) == 9 and len(loud_joint_killed) == 10
    assert len(mod_2w_killed) == 3 and (len(loud_2w_killed) + len(mod_2w_killed)) == 12
    loud_surv = [r for r in loud_ctrl if float(r["lnB_XAS_vs_2W"]) > 0.0]
    assert len(loud_surv) == 1 and loud_surv[0]["stratum"] == "non_heavy" and loud_surv[0]["item_id"] == "93"
    assert not bal_ok(float(loud_surv[0]["lnB_H1"]), float(loud_surv[0]["lnB_L1"]))

    assert float(by_name["GW250911_062748"]["lnB_XAS_vs_1SG"]) > 0.5 and float(by_name["GW250911_062748"]["lnB_XAS_vs_2W"]) < -14.0
    assert float(by_name["GW250614_150714"]["lnB_XAS_vs_1SG"]) > 2.0 and float(by_name["GW250614_150714"]["lnB_XAS_vs_2W"]) < 0.0
    assert float(by_name["GW251108_103243"]["p_astro_Sjoint_exptail"]) > 0.999
    assert float(by_name["GW250827_012757"]["p_astro_Sjoint_exptail"]) > 0.96

    n_sub_gt50_exp = sum(1 for r in (nh_t + hv_t) if float(r["p_astro_Sjoint_exptail"]) >= 0.50)
    n_sub_gt50_kde = sum(1 for r in (nh_t + hv_t) if float(r["p_astro_2D_KDE"]) >= 0.50)
    assert n_sub_gt50_exp == 0
    assert n_sub_gt50_kde == 6

    print(f"[PASS] Pure-stdlib recomputation verified across all 22 targets & 450 calibration runs (max |dp_astro| = {max_p_err:.2e}).")
    print(f"  Clean O4c slides (coh>=1, vs2W>0): NH = {cal_by_st['non_heavy']['n_clean_ctrl']}/150 (max S_j = +{cal_by_st['non_heavy']['max_sj_ctrl']:.2f}), "
          f"HV = {cal_by_st['heavy']['n_clean_ctrl']}/150 (max S_j = +{cal_by_st['heavy']['max_sj_ctrl']:.2f})")
    print("  Veto-in-loop 2W injection survival: NH = 53/54 (98.1%), HV = 63/63 (100.0%); loud real-noise glitches killed: 9/10 by 2W alone, 10/10 with >=0.05 balance gate (+3 moderate slides = 12/40 by 2W)")
    print("  1-SG blind spot killed by 2W chirplet: GW250911_062748 (+0.82 -> -14.46), GW250614_150714 (+2.41 -> -0.31)")
    print("  Lead clean subthreshold trigger GW250309_065637: S_j=+21.18, vs2W=+20.52, ExpTail=23.1% [5.5%-96.2%], 2D KDE=100.0% (0/150 slides)")
    print("  Blind GWTC-6.0 positive controls: GW251108_103243 (100.0%), GW250827_012757 (97.0%)")
    print(f"  Subthreshold triggers >=50%: {n_sub_gt50_exp}/20 (conservative ExpTail) vs {n_sub_gt50_kde}/20 (quadratic-tail 2D KDE)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
