"""Full-sample (23 stars x 165 clusters) measurement sensitivity experiment.

Offline companion to check.py. Uses the same potential (acc), solar motion and
rotation matrix from check.py, and the exact input conventions of the original
23-star exploratory traceback (orbit.csv):
  - distance: 1/parallax for stars with parallax > 3 sigma, GSP-Phot distance otherwise
  - radial velocity: Gaia RV where available, else median LAMOST redshift velocity
Look-back horizons match check.py: 30 Myr for the Galactic Centre and 100 Myr for
star-cluster separations. Nominal distances are cross-checked with DOP853.

Run: python3 findings/code/two-variable-orbit-tests/control.py
Writes control_summary.csv next to this script and prints the summary.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check import acc, CONV, ROT, SUN, VSUN  # noqa: E402

NS, NC = 23, 165
STEP_MYR = -0.1
T_CLUSTER = 100.0
T_GC = 30.0
N_REAL = 200
SCATTER_WIDTHS = (15.0, 30.0, 60.0)
BASE_SEED = 20261230
AU_KMS = 4.74047


def load_inputs():
    text_keys = ("source_id", "name", "selection_group")

    def conv(rows):
        return [{k: (v if k in text_keys or (k.endswith("_corr") and v == "") else float(v)) for k, v in r.items()} for r in rows]

    with (HERE / "sample23.csv").open(encoding="utf-8-sig") as f:
        srows = conv(list(csv.DictReader(f)))
    with (HERE / "clusters165.csv").open(encoding="utf-8-sig") as f:
        crows = conv(list(csv.DictReader(f)))
    assert len(srows) == NS and len(crows) == NC
    return srows, crows


def basis(ra, dec):
    a, b = np.deg2rad([float(ra), float(dec)])
    n = ROT @ np.array([np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)])
    east = ROT @ np.array([-np.sin(a), np.cos(a), 0.0])
    north = np.cross(n, east)
    return n, east, north


def make_state(n, east, north, d, pmra, pmdec, rv):
    d, pmra, pmdec, rv = [np.asarray(v, dtype=float) for v in (d, pmra, pmdec, rv)]
    x = SUN + d[..., None] * n
    v = VSUN + rv[..., None] * n + AU_KMS * d[..., None] * (east * pmra[..., None] + north * pmdec[..., None])
    return x, v


SROWS, CROWS = load_inputs()
i3721 = next(i for i, r in enumerate(SROWS) if r["source_id"].startswith("37210117"))
i4514 = next(i for i, r in enumerate(SROWS) if r["source_id"].startswith("4514116"))
im4 = next(j for j, r in enumerate(CROWS) if r["name"] == "NGC_6121")

SB = [basis(r["ra"], r["dec"]) for r in SROWS]
CB = [basis(c["ra"], c["dec"]) for c in CROWS]
SB_N, SB_E, SB_NN = [np.array([b[k] for b in SB]) for k in range(3)]
CB_N, CB_E, CB_NN = [np.array([b[k] for b in CB]) for k in range(3)]

SP_CHOL, SP_MEAN, SP_RV, SP_DFIX, SP_USE_INV = [], [], [], [], []
for r in SROWS:
    plx, eplx = float(r["parallax"]), float(r["parallax_error"])
    epma, epmd = float(r["pmra_error"]), float(r["pmdec_error"])
    c0 = float(r["parallax_pmra_corr"]) if r["parallax_pmra_corr"] else 0.0
    c1 = float(r["parallax_pmdec_corr"]) if r["parallax_pmdec_corr"] else 0.0
    c2 = float(r["pmra_pmdec_corr"]) if r["pmra_pmdec_corr"] else 0.0
    sig = np.array([eplx, epma, epmd])
    corr = np.array([[1.0, c0, c1], [c0, 1.0, c2], [c1, c2, 1.0]])
    SP_CHOL.append(np.linalg.cholesky(np.outer(sig, sig) * corr))
    SP_MEAN.append(np.array([plx, float(r["pmra"]), float(r["pmdec"])]))
    SP_RV.append(float(r["rv_kms"]))
    SP_DFIX.append(float(r["d_kpc"]))
    SP_USE_INV.append(plx > 3.0 * eplx)
SP_MEAN = np.array(SP_MEAN)
SP_RV = np.array(SP_RV)
SP_DFIX = np.array(SP_DFIX)
SP_USE_INV = np.array(SP_USE_INV)

CD = np.array([float(c["distance"]) for c in CROWS])
CDE = np.array([float(c["distance_error"]) for c in CROWS])
CRV = np.array([float(c["rv"]) for c in CROWS])
CRVE = np.array([float(c["rv_error"]) for c in CROWS])
CPMA = np.array([float(c["pmra"]) for c in CROWS])
CPMAE = np.array([float(c["pmra_error"]) for c in CROWS])
CPMD = np.array([float(c["pmdec"]) for c in CROWS])
CPMDE = np.array([float(c["pmdec_error"]) for c in CROWS])
CCORR = np.clip(np.array([float(c["corr"]) for c in CROWS]), -0.999999, 0.999999)


def states_all(d_s, pma_s, pmd_s, rv_s, d_c, pma_c, pmd_c, rv_c):
    x = np.vstack([SUN + d_s[:, None] * SB_N, SUN + d_c[:, None] * CB_N])
    v = np.vstack([
        VSUN + rv_s[:, None] * SB_N + AU_KMS * d_s[:, None] * (SB_E * pma_s[:, None] + SB_NN * pmd_s[:, None]),
        VSUN + rv_c[:, None] * CB_N + AU_KMS * d_c[:, None] * (CB_E * pma_c[:, None] + CB_NN * pmd_c[:, None]),
    ])
    return x, v


def leapfrog_min(x, v, step_myr=STEP_MYR):
    h = step_myr / CONV
    nsteps = int(round(T_CLUSTER / abs(step_myr)))
    ngc = int(round(T_GC / abs(step_myr)))
    v = v + 0.5 * h * acc(x, 1.0)
    best_pair = np.full((NS, NC), np.inf)
    best_gc = np.full(NS, np.inf)
    r_prev = x[:NS, None, :] - x[NS:][None, :, :]
    rg_prev = x[:NS].copy()
    for k in range(nsteps):
        x = x + h * v
        v = v + h * acc(x, 1.0)
        r_now = x[:NS, None, :] - x[NS:][None, :, :]
        dr = r_now - r_prev
        u = np.clip(-np.sum(r_prev * dr, axis=2) / np.maximum(np.sum(dr * dr, axis=2), 1e-20), 0.0, 1.0)
        d = np.sqrt(np.sum((r_prev + u[:, :, None] * dr) ** 2, axis=2)) * 1000.0
        np.minimum(best_pair, d, out=best_pair)
        r_prev = r_now
        if k < ngc:
            drg = x[:NS] - rg_prev
            ug = np.clip(-np.sum(rg_prev * drg, axis=1) / np.maximum(np.sum(drg * drg, axis=1), 1e-20), 0.0, 1.0)
            dg = np.sqrt(np.sum((rg_prev + ug[:, None] * drg) ** 2, axis=1)) * 1000.0
            np.minimum(best_gc, dg, out=best_gc)
            rg_prev = x[:NS].copy()
    return best_pair, best_gc


def draw_realization(rng, sigma_rv):
    plx = np.empty(NS)
    pma_s = np.empty(NS)
    pmd_s = np.empty(NS)
    for i in range(NS):
        while True:
            v = SP_MEAN[i] + SP_CHOL[i] @ rng.standard_normal(3)
            if v[0] > 0.0:
                plx[i], pma_s[i], pmd_s[i] = v
                break
    d_s = np.where(SP_USE_INV, 1.0 / plx, SP_DFIX)
    rv_s = rng.normal(SP_RV, sigma_rv)
    d_c = CD + CDE * rng.standard_normal(NC)
    rv_c = rng.normal(CRV, CRVE)
    z1 = rng.standard_normal(NC)
    z2 = rng.standard_normal(NC)
    pma_c = CPMA + CPMAE * z1
    pmd_c = CPMD + CPMDE * (CCORR * z1 + np.sqrt(1.0 - CCORR ** 2) * z2)
    return states_all(d_s, pma_s, pmd_s, rv_s, d_c, pma_c, pmd_c, rv_c)


def dop853_min(x_init, v_init, bodies, body_a, body_b, end_myr):
    """Back-in-time DOP853 minimum separation (kpc->pc) between body_a and body_b.
    body_b = -1 denotes the Galactic Centre at the origin (fixed).
    State layout per body: [x(3), v(3)] contiguous (6 floats per body)."""
    n_b = len(bodies)
    x0 = np.array([x_init[b] for b in bodies])
    v0 = np.array([v_init[b] for b in bodies])
    y0 = np.hstack([x0, v0]).ravel()

    def rhs(t, y):
        m = y.reshape(n_b, 6)
        p, v = m[:, :3], m[:, 3:]
        a = acc(p, 1.0)
        return (-np.hstack([v, a]).ravel()) / CONV

    sol = solve_ivp(rhs, (0.0, end_myr), y0, method="DOP853", rtol=1e-10, atol=1e-12, dense_output=True)
    assert sol.success
    idx_a = bodies.index(body_a)
    if body_b == -1:
        f = lambda t: float(np.linalg.norm(sol.sol(t)[idx_a * 6:idx_a * 6 + 3])) * 1000.0
    else:
        idx_b = bodies.index(body_b)
        f = lambda t: float(np.linalg.norm(sol.sol(t)[idx_a * 6:idx_a * 6 + 3] - sol.sol(t)[idx_b * 6:idx_b * 6 + 3])) * 1000.0
    grid = np.linspace(0.0, end_myr, int(10 * end_myr) + 1)
    vals = [f(t) for t in grid]
    j = int(np.argmin(vals))
    opt = minimize_scalar(f, bounds=(grid[max(0, j - 1)], grid[min(len(grid) - 1, j + 1)]), method="bounded")
    return float(opt.fun), float(opt.x)


def self_check_and_nominal():
    # Verify our basis/state formulas equal check.state exactly for all 188 bodies
    for i, r in enumerate(SROWS):
        d, pma, pmd, rv = float(r["d_kpc"]), float(r["pmra"]), float(r["pmdec"]), float(r["rv_kms"])
        n, e, nn = SB[i]
        xb, vb = make_state(n, e, nn, d, pma, pmd, rv)
        assert np.allclose(xb, SUN + d * n, atol=1e-10) and np.allclose(vb, VSUN + rv * n + AU_KMS * d * (e * pma + nn * pmd), atol=1e-10)
    d_s = np.array([1.0 / float(r["parallax"]) if SP_USE_INV[i] else float(r["d_kpc"]) for i, r in enumerate(SROWS)])
    pma_s = np.array([float(r["pmra"]) for r in SROWS])
    pmd_s = np.array([float(r["pmdec"]) for r in SROWS])
    x0, v0 = states_all(d_s, pma_s, pmd_s, SP_RV, CD, CPMA, CPMD, CRV)

    from check import state as check_state
    for i, r in enumerate(SROWS):
        xr, vr = check_state(r, np.array([d_s[i]]), np.array([pma_s[i]]), np.array([pmd_s[i]]), np.array([SP_RV[i]]))
        assert np.allclose(xr[0], x0[i], atol=1e-12) and np.allclose(vr[0], v0[i], atol=1e-12)
    for j, c in enumerate(CROWS):
        xr, vr = check_state(c, np.array([CD[j]]), np.array([CPMA[j]]), np.array([CPMD[j]]), np.array([CRV[j]]))
        assert np.allclose(xr[0], x0[NS + j], atol=1e-12) and np.allclose(vr[0], v0[NS + j], atol=1e-12)

    bp_fine, bg_fine = leapfrog_min(x0.copy(), v0.copy(), step_myr=-0.05)
    bp_c, bg_c = leapfrog_min(x0.copy(), v0.copy(), step_myr=STEP_MYR)

    all_idx = list(range(NS + NC))
    gc_dop, gc_t = dop853_min(x0, v0, all_idx, i3721, -1, T_GC)
    m4_dop, m4_t = dop853_min(x0, v0, all_idx, i4514, NS + im4, T_CLUSTER)
    assert abs(gc_dop - bg_fine[i3721]) < 1.0, (gc_dop, bg_fine[i3721])
    assert abs(m4_dop - bp_fine[i4514, im4]) < 0.2, (m4_dop, bp_fine[i4514, im4])
    assert abs(gc_dop - bg_c[i3721]) < 0.5 and abs(m4_dop - bp_c[i4514, im4]) < 0.5

    pair_rank = 1 + int(np.sum(bp_c < bp_c[i4514, im4]))
    gc_rank = 1 + int(np.sum(bg_c < bg_c[i3721]))
    return {
        "m4_nominal_pc": m4_dop,
        "m4_time_myr": m4_t,
        "m4_pair_rank_of_3795": float(pair_rank),
        "nominal_pairs_lt50_past100": float(np.sum(bp_c < 50.0)),
        "nominal_pairs_lt100_past100": float(np.sum(bp_c < 100.0)),
        "gc_3721_nominal_pc": gc_dop,
        "gc_3721_time_myr": gc_t,
        "gc_3721_rank_among_23_in_30myr": float(gc_rank),
    }


def run_mc(sigma_rv, m4_thresh, gc_thresh):
    rng = np.random.default_rng(np.random.SeedSequence([BASE_SEED, int(sigma_rv)]))
    n50 = np.empty(N_REAL, dtype=int)
    n_le_m4 = np.empty(N_REAL, dtype=int)
    n_gc_beat = np.empty(N_REAL, dtype=int)
    min_pair = np.empty(N_REAL)
    best_gc = np.empty(N_REAL)
    for m in range(N_REAL):
        x0, v0 = draw_realization(rng, sigma_rv)
        bp, bg = leapfrog_min(x0, v0)
        n50[m] = int(np.sum(bp < 50.0))
        n_le_m4[m] = int(np.sum(bp <= m4_thresh))
        n_gc_beat[m] = int(np.sum(bg <= gc_thresh))
        min_pair[m] = float(bp.min())
        best_gc[m] = float(bg.min())
    q = lambda a: np.percentile(a, [5, 50, 95]).tolist()
    return {
        "frac_draws_with_pair_lt50pc": float(np.mean(n50 >= 1)),
        "frac_draws_with_pair_le_44pc": float(np.mean(n_le_m4 >= 1)),
        "frac_draws_with_star_closer_to_gc_than_3721": float(np.mean(n_gc_beat >= 1)),
        "mean_pairs_lt50pc_per_draw": float(np.mean(n50)),
        "mean_pairs_le_44pc_per_draw": float(np.mean(n_le_m4)),
        "min_pair_pc_p5_p50_p95": q(min_pair),
        "best_star_gc_30myr_pc_p5_p50_p95": q(best_gc),
    }


def main():
    nom = self_check_and_nominal()
    print("=== NOMINAL (calibrated against DOP853) ===")
    rows = []
    for k, v in nom.items():
        print(f"  {k}: {v:.4f}")
        rows.append({"scenario": "nominal", "sigma_rv_kms": "0", "n_realizations": "0", "metric": k, "value": f"{v:.4f}"})

    for s in SCATTER_WIDTHS:
        res = run_mc(s, nom["m4_nominal_pc"], nom["gc_3721_nominal_pc"])
        print(f"\n=== FULL-SAMPLE MC sigma_rv = {s:.0f} km/s, {N_REAL} realizations ===")
        for k, v in res.items():
            print(f"  {k}: {v}")
            if isinstance(v, list):
                for qn, qv in zip(("p5", "p50", "p95"), v):
                    rows.append({"scenario": f"mc_sigma_{int(s)}", "sigma_rv_kms": f"{s:.1f}",
                                 "n_realizations": str(N_REAL), "metric": f"{k}_{qn}", "value": f"{qv:.2f}"})
            else:
                rows.append({"scenario": f"mc_sigma_{int(s)}", "sigma_rv_kms": f"{s:.1f}",
                             "n_realizations": str(N_REAL), "metric": k, "value": f"{v:.4f}"})

    out = HERE / "control_summary.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["scenario", "sigma_rv_kms", "n_realizations", "metric", "value"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"\nWrote {out} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
