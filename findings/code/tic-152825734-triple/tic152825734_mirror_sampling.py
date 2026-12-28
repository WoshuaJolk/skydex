#!/usr/bin/env python3
"""Short chains made after the main fit: the mirror solution (node twin), and other eclipse depths. Not part of the main posterior.

  python3 tic152825734_mirror_sampling.py run SIDE DEPTHS BRANCH    one chain, about 20 minutes; writes mirror_chains/*.npz and *.json
      SIDE     sampled or twin (the side of the node twin that the main fit left out)
      DEPTHS   own, or stas (first program of Stasiulis 2026, relative to Sector 28, without Sector 1: its 30-minute exposures
               smear the eclipses and are not corrected there)
      BRANCH   0 to 3: prograde_low, prograde_high, retrograde_low, retrograde_high
  python3 tic152825734_mirror_sampling.py summary                   reads the chains; writes the two tables tic152825734_mirror_*

64 walkers, 1200 stored steps of 50 steps, first third dropped. That is 24 to 37 autocorrelation times, shorter than the 50 we ask of
the main fit. Same model, priors and evidence estimate as tic152825734_fit_triple.py. Needs its packages (not h5py, rebound)."""
import importlib.util, json, math, pathlib, sys, time
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
PRE, OUT = "tic152825734_", pathlib.Path("mirror_chains")
sp = importlib.util.spec_from_file_location("checks", HERE / f"{PRE}package_checks.py")
ck = importlib.util.module_from_spec(sp)
sp.loader.exec_module(ck)
WALKERS, STEPS, THIN = 64, 1200, 50
QUANTITIES = ("period_out_d", "ecc_out", "m_a_msun", "m_b_msun", "m3_msun", "light_fraction_3_g", "mutual_inclination_deg", "impact_rate_per_yr")


def use_stasiulis_depths(D):
    s, rows = pd.read_csv(HERE / f"{PRE}stasiulis_depths.csv"), []
    for sec, name in ((False, "second"), (True, "main")):
        q = s[(s.eclipse == name) & (s.year > 2019)].sort_values("year")
        ref = float(D.depths[(D.depths.sector == 28) & (D.depths.secondary == sec)].depth.iloc[0])
        for y, d, e in zip(q.year, q.depth_pct, q.depth_err_pct):
            rows.append(((y - 2000) * 365.25 + 2451545 - 2457000, sec, ref * d / q.depth_pct.iloc[0], ref * e / q.depth_pct.iloc[0]))
    t, sec, dep, err = (np.array(v) for v in zip(*rows))
    D.args = (*D.args[:12], t, sec, dep, np.diag(err**2))


class OneProcess:
    def map(self, f, items, chunksize=1):
        return [f(i) for i in items]


def run(side, depths, branch):
    import emcee

    F = ck.load(f"fit_{side}", side == "twin")
    D, name = F.DATA, F.BRANCHES[branch]
    if depths == "stas":
        use_stasiulis_depths(D)
    K = json.loads((HERE / f"{PRE}package_checks.json").read_text())
    x0, s = np.array(K["node_twin"]["refitted"][name][side]["parameters"]), F.scales(D)
    lp, rng, start = (lambda x: F.ln_posterior(x, branch)), np.random.default_rng(branch + 7), []
    while len(start) < WALKERS:
        for shrink in 0.3 * 0.7 ** np.arange(30):
            x = x0 + shrink * s * rng.normal(size=F.NDIM)
            if math.isfinite(lp(x)):
                start.append(x)
                break
    np.random.seed(branch)
    sampler, t0 = emcee.EnsembleSampler(WALKERS, F.NDIM, lp, moves=F.moves()), time.time()
    steps = int(sys.argv[5]) if len(sys.argv) > 5 else STEPS  # a smaller number only for trying it out
    sampler.run_mcmc(np.array(start), steps, thin_by=THIN, skip_initial_state_check=True)
    c, l = sampler.get_chain(discard=steps // 3), sampler.get_log_prob(discard=steps // 3)
    tau = float(emcee.autocorr.integrated_time(c, quiet=True).max())
    flat, r = c.reshape(-1, F.NDIM), np.random.default_rng(1)
    z = F.ln_evidence(flat, l.ravel(), OneProcess(), 1, name, len(flat) / max(tau, 1), r)
    dr = pd.DataFrame([F.derive(x, D) for x in flat[r.choice(len(flat), min(len(flat), 3000))]])
    OUT.mkdir(exist_ok=True)
    np.savez(OUT / f"{side}_{depths}_{branch}.npz", c=c, l=l)
    row = {"side": side, "dep": depths, "branch": name, "tau": round(tau, 1), "kept": len(c), "best": round(float(l.max()), 2), "lnZ": [round(v, 3) for v in z],
           "min": round((time.time() - t0) / 60, 1), **{k: [round(float(v), 4) for v in np.percentile(dr[k], [16, 50, 84])] for k in QUANTITIES}}  # fmt: skip
    (OUT / f"{side}_{depths}_{branch}.json").write_text(json.dumps(row))
    print(json.dumps(row))


def summary():
    post = json.loads((HERE / f"{PRE}posterior_summary.json").read_text())
    K = json.loads((HERE / f"{PRE}package_checks.json").read_text())["node_twin"]["refitted"]
    key = pd.read_csv(HERE / f"{PRE}posterior_key_values.csv")
    B, W = list(post["branch_weights"]), ck.load("fit_twin", True)
    rows = {(r["side"], r["dep"], r["branch"]): r for r in (json.loads(p.read_text()) for p in sorted(OUT.glob("*.json")))}
    main = np.array([post["ln_evidence"][b]["value"] for b in B])
    mirror = np.array([rows["twin", "own", b]["lnZ"][0] for b in B])
    w = np.exp(np.r_[main, mirror] - main.max())
    w /= w.sum()
    rng, draws, best = np.random.default_rng(0), [], {}
    for i, b in enumerate(B):
        z = np.load(OUT / f"twin_own_{i}.npz")
        flat, l = z["c"].reshape(-1, W.NDIM), z["l"].ravel()
        top = flat[l.argmax()]
        best[b] = {"ln_posterior": float(l.max()), "worse_than_best_sampled_by": K[b]["sampled"]["ln_posterior"] - float(l.max()), "parameters": top.tolist()}
        d = pd.DataFrame(flat[rng.choice(len(flat), 400, replace=False)], columns=W.NAMES)
        d.insert(0, "branch", b)
        draws.append(d)
    for b, r in best.items():  # the search of the package checks may have found a still better point
        r["smallest_gap"] = min(r["worse_than_best_sampled_by"], K[b]["twin_worse_by_ln_posterior"])
    draws = pd.concat(draws, ignore_index=True)
    draws.to_csv(HERE / f"{PRE}mirror_draws.csv", index=False, float_format="%.8g")
    out = {"note": "Short chains, run after the main fit and not part of its posterior. ln(evidence) of the sampled side: tic152825734_posterior_summary.json.",
           "walkers": WALKERS, "stored_steps": STEPS, "thin": THIN, "chains": [rows[k] for k in sorted(rows)], "mirror_share_of_evidence": float(w[4:].sum()),
           "low_tilt_share_both_sides": float(w[[0, 2, 4, 6]].sum()), "prograde_share_both_sides": float(w[[0, 1, 4, 5]].sum()), "best_points": best,
           "both_sides": both_sides(key, draws, B, w, W), "shortest_chain_in_autocorrelation_times": min(r["kept"] / r["tau"] for r in rows.values())}  # fmt: skip
    z = np.array([rows["sampled", "stas", b]["lnZ"][0] for b in B])
    z = np.exp(z - z.max())
    out["low_tilt_share_stasiulis_depths"] = float((z[0] + z[2]) / z.sum())
    (HERE / f"{PRE}mirror_sampling.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k not in ("chains", "best_points")}, indent=1))


def percentiles(v, w):
    o = np.argsort(v)
    return np.interp([0.16, 0.5, 0.84], (np.cumsum(w[o]) - w[o] / 2) / w.sum(), v[o])


def both_sides(key, draws, B, w, W):
    """Medians of the main posterior and of both sides together, and the shift in units of the main 68% half-width."""
    twin = pd.DataFrame([W.derive(x, W.DATA) for x in draws[list(W.NAMES)].to_numpy()])
    wt = np.r_[np.full(len(key), w[:4].sum() / len(key)), draws.branch.map({b: w[4 + i] / (draws.branch == b).sum() for i, b in enumerate(B)})]
    out = {}
    for q in ("period_out_d", "ecc_out", "m_a_msun", "m_b_msun", "m3_msun", "light_fraction_3_g", "tilt_prograde", "tilt_retrograde"):
        c = "mutual_inclination_deg" if q.startswith("tilt") else q
        a, b = key["d_" + c].to_numpy(), twin[c].to_numpy()
        use = np.r_[a, b]
        keep = np.ones(len(use), bool) if q == c else (use < 90) == (q == "tilt_prograde")
        p, m = percentiles(use[keep], wt[keep]), percentiles(a[keep[: len(a)]], np.ones(keep[: len(a)].sum()))
        out[q] = {"main": m.tolist(), "both": p.tolist(), "mirror": percentiles(b[keep[len(a):]], wt[len(a):][keep[len(a):]]).tolist(), "shift_sigma": float(2 * (p[1] - m[1]) / (m[2] - m[0]))}
    return out


if __name__ == "__main__":
    run(sys.argv[2], sys.argv[3], int(sys.argv[4])) if sys.argv[1] == "run" else summary()
