#!/usr/bin/env python3
"""Conditional three-body fit of TIC 190885165: eclipse times and resolved velocities, with Gaia DR4 summary constraints.

Units: days, AU, solar masses. Needs numpy, rebound==4.4.10 and emcee==3.1.6, nothing else.
Reads two tables, events.csv and rv.csv, with or without the prefix tic190885165_, from its own folder or from --inputs.

  python3 tic190885165_run.py --smoke      two steps of 30 walkers, a test of the software only
  python3 tic190885165_run.py              48 walkers, 3000 steps (the run behind the package)

Data, model, priors, start values, random seeds and sampler are those of that run. Only the reading of files and the options
were changed. Look at the two node modes and at the autocorrelation time before using any interval: 3000 steps are not enough."""
import argparse, csv, multiprocessing as mp, os, sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PREFIX = "tic190885165_"
T = 1712.9762  # reference eclipse, BTJD
OMEGA_OUT = 248.50  # argument of periastron of the outer orbit, fixed at Gaia's value (deg)
TP_GAIA = 953.443  # Gaia's periastron, BTJD
RV_ERR = 1.25  # assumed error of every velocity (km/s)
MAX_SEP = 0.78  # assumed sum of the two radii (solar radii): every eclipse must come closer than this
names = "ma mb mc pin t_offset_min iin node po ecc iout mean_long_deg beta_G gamma jitter_min".split()
start = np.array([0.348, 0.335, 0.091, 3.2984188, 0.5, 87.0, 0.0, 227.33, 0.103, 94.22, 248.50, 0.003, -17.45, 1.3])
scale = np.array([0.002, 0.002, 0.002, 0.000002, 0.2, 0.2, 0.7, 0.08, 0.006, 0.2, 1, 0.001, 0.2, 0.1])
times = cycles = err = tr = bobs = aobs = None


def read(folder, file, cols):
    path = next((p for p in (Path(folder) / f"{PREFIX}{file}", Path(folder) / file) if p.exists()), None)
    if path is None:
        raise SystemExit(f"{file} not found in {folder} (with or without the prefix {PREFIX})")
    with open(path) as f:
        return np.array([[float(row[k]) for k in cols.split()] for row in csv.DictReader(f) if row.get("product", "SPOC") == "SPOC"]).T


def use(folder):
    """Load the two input tables. Only the eclipse times measured on SPOC light curves are used."""
    global times, cycles, err, tr, bobs, aobs
    times, cycles, err = read(folder, "events.csv", "btjd halfcycle err_min")
    tr, bobs, aobs = read(folder, "rv.csv", "btjd v1 v2")


def system(p, accurate=False):
    """REBOUND simulation with stars A, B and C, starting at the reference eclipse. The z axis points away from us."""
    import rebound

    ma, mb, mc, pin, dt, inc, node, po, e, io, lon, beta, gam, jit = p
    s = rebound.Simulation()
    s.units = ("day", "AU", "Msun")
    s.integrator = "ias15" if accurate else "whfast"
    s.dt = pin / 40
    if not accurate:
        s.ri_whfast.corrector = 11
        s.ri_whfast.safe_mode = 0
    s.add(m=ma)
    s.add(m=mb, P=pin, inc=np.deg2rad(inc), Omega=np.deg2rad(node), f=-np.pi / 2)
    epoch = T + dt / 1440
    s.add(m=mc, P=po, e=e, inc=np.deg2rad(io), omega=np.deg2rad(OMEGA_OUT), M=2 * np.pi * (epoch - TP_GAIA) / po + np.deg2rad(lon - OMEGA_OUT))
    s.move_to_com()
    return s, epoch


def velocities(s, epoch, t, gam):
    """Line-of-sight velocities of stars B and A at the times t (km/s)"""
    r = s.copy()
    pred = np.empty((2, len(t)))
    for i in np.argsort(-np.asarray(t)):
        r.integrate(t[i] - epoch)
        r.synchronize()
        pred[:, i] = np.array([r.particles[j].vz for j in (1, 0)]) * 1731.45684 + gam
    return pred


def eclipses(s, epoch, p, halfcycles):
    """Mid-times (BTJD, with the light-travel time of the pair) and smallest projected separations (solar radii)"""
    ma, mb, pin = p[0], p[1], p[3]
    mid = []
    sep = []
    for n in halfcycles:
        t = n * pin / 2
        for _ in range(4):
            s.integrate(t)
            s.synchronize()
            a, b = s.particles[0], s.particles[1]
            dx, dy = b.x - a.x, b.y - a.y
            vx, vy = b.vx - a.vx, b.vy - a.vy
            step = (dx * vx + dy * vy) / (vx * vx + vy * vy)
            if abs(step) < 1e-8:
                break
            t -= step
        if abs(step) > 1e-5 or abs(t - n * pin / 2) > 0.5:
            raise ValueError
        mid.append(epoch + t + (ma * a.z + mb * b.z) / (ma + mb) * 499.005 / 86400)
        sep.append(np.hypot(dx, dy) * 215.032)
    return np.array(mid), np.array(sep)


def model(p, accurate=False):
    ma, mb, mc, pin, dt, inc, node, po, e, io, lon, beta, gam, jit = p
    s, epoch = system(p, accurate)
    pred = velocities(s, epoch, tr, gam)
    mid, sep = eclipses(s, epoch, p, cycles)
    # Orbit of the light centre (mas) at Gaia's parallax of 11.5468 mas; beta is star C's share of the G light
    alpha = ((ma + mb + mc) * (po / 365.25) ** 2) ** (1 / 3) * (mc / (ma + mb + mc) - beta) * 11.5468
    return mid, sep, pred, alpha


def lp(p):
    """ln of the posterior, up to a constant"""
    ma, mb, mc, pin, dt, inc, node, po, e, io, lon, beta, gam, jit = p
    if not (0.26 < ma < 0.45 and 0.26 < mb < 0.45 and 0.05 < mc < 0.22 and abs(pin - 3.29842) < 0.001 and abs(dt) < 20 and 84 < inc < 96 and -90 < node < 270
            and 225 < po < 230 and 0 < e < 0.35 and 86 < io < 102 and 210 < lon < 290 and 0 <= beta < 0.07 and -25 < gam < -10 and 0.2 < jit < 6):  # fmt: skip
        return -np.inf
    try:
        mid, sep, pred, alpha = model(p)
    except ValueError:
        return -np.inf
    if np.max(sep) > MAX_SEP:
        return -np.inf
    var = err**2 + jit**2
    chisq = np.sum(((mid - times) * 1440) ** 2 / var + np.log(var)) + np.sum(((pred - [bobs, aobs]) / RV_ERR) ** 2)
    chisq += sum(x * x for x in [(po - 227.33) / 0.34, (e - 0.103) / 0.046, (io - 94.22) / 1.25, (lon - 248.50) / 8, (alpha - 0.87636) / 0.020, beta / 0.02])
    return -0.5 * chisq - np.log(jit)


def main(smoke, folder, steps=3000, pool=None):
    import emcee

    rng = np.random.default_rng(190885165)
    np.random.seed(190885165)
    base = start.copy()
    # Recentre the osculating period on the observed mean period.
    for _ in range(2):
        mid, sep, pred, alpha = model(base)
        slope, offset = np.polyfit(cycles / 2, mid - times, 1)
        base[3] -= slope
        base[4] -= offset * 1440
    mid, sep, pred, alpha = model(base)
    ref = model(base, True)
    diff = max(abs(mid - ref[0])) * 86400
    print("IAS15 comparison s", diff, "initial", base, "logp", lp(base), "sep", sep.min(), sep.max(), flush=True)
    assert np.isfinite(lp(base)) and diff < 5
    n = 30 if smoke else 48
    walkers = []
    for j in range(500):
        p = base + scale * rng.normal(size=len(base))
        if j % 2:
            p[6] += 180  # half of the walkers start with the pair turning the other way
        if np.isfinite(lp(p)):
            walkers.append(p)
        if len(walkers) == n:
            break
    assert len(walkers) == n
    sampler = emcee.EnsembleSampler(n, len(base), lp, pool=pool)
    state = np.array(walkers)
    dest = Path(folder) / "chain.npz"
    previous = None
    if not smoke and dest.exists():  # carry on with an unfinished run
        with np.load(dest) as old:
            assert list(old["names"]) == names
            previous = old["chain"], old["logp"]
            state = previous[0][-1]
    for block in range(1 if smoke else steps // 100 - (0 if previous is None else len(previous[0]) // 100)):
        state = sampler.run_mcmc(state, 2 if smoke else 100)
        print("acceptance {:.1%}".format(sampler.acceptance_fraction.mean()), flush=True)
        if not smoke:
            chain, logp = sampler.get_chain(), sampler.get_log_prob()
            if previous is not None:
                chain = np.concatenate([previous[0], chain])
                logp = np.concatenate([previous[1], logp])
            part = Path(folder) / "partial.npz"
            np.savez_compressed(part, chain=chain, logp=logp, names=names)
            part.replace(dest)
    if not smoke:
        with np.load(dest) as result:
            print("tau (check chain length and modes before inference)", emcee.autocorr.integrated_time(result["chain"], tol=0))
            best = result["chain"].reshape(-1, len(base))[np.argmax(result["logp"])]
        print(dict(zip(names, best)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--smoke", action="store_true", help="two steps with 30 walkers, writes nothing")
    ap.add_argument("--inputs", default=str(HERE), help="folder with the two input tables (default: folder of this script)")
    ap.add_argument("--outputs", default="fit_output", help="folder for chain.npz; an unfinished chain there is continued")
    ap.add_argument("--steps", type=int, default=3000, help="total steps, in blocks of 100 (default 3000)")
    ap.add_argument("--workers", type=int, default=min(8, os.cpu_count() or 1), help="processes (default up to 8)")
    a = ap.parse_args()
    use(a.inputs)
    if a.smoke:
        main(True, a.outputs)
    else:
        Path(a.outputs).mkdir(parents=True, exist_ok=True)
        with mp.Pool(a.workers, initializer=use, initargs=(a.inputs,)) as pool:
            main(False, a.outputs, a.steps, pool)
