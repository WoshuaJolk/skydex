"""Smooth-potential existence checks and an optional forward-population stress test."""

import argparse
import ctypes as ct
from pathlib import Path
import time as time_module
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from geometry import read, PAR, Model, fy, norm, unit, T, acceleration, fvel
from counts import local_sample, slices


def smooth(j):
    a = read("release_check")
    r = a[a.j == j].iloc[0]
    m = Model()
    m.pot = r["ad_md ad_bd Mdisk ab Mb rc q vh2".split()].to_numpy(dtype=float)
    m.origin = np.array([-r.R0, 0.0, 0.021])
    m.vs = np.array([11.1, r.Vsun, 7.25])
    return m


def integrate_adaptive(z, m, time, rtol=3e-12):
    def rhs(t, q):
        y = q.reshape(-1, 6)
        s = np.empty_like(y)
        s[:, :3] = y[:, 3:]
        s[:, 3:] = acceleration(y[:, :3], m.pot)
        return T * s.ravel()

    q = solve_ivp(
        rhs, (0.0, time), z.ravel(), method="DOP853", rtol=rtol, atol=rtol * 0.01
    )
    assert q.success
    return q.y[:, -1].reshape(-1, 6), q.nfev


def initial(j, m):
    t = read("stars")
    t = t[t.tag != "control"].copy()
    p = PAR["packet"][str(j)]
    q = p[3:].reshape(5, 4)
    mag = 0.16 * p[0] + 0.09 * p[1] * (t.branch.to_numpy() == 2) + 0.12 * q[:, 0]
    d = t.D.to_numpy() * 10 ** (mag / 5.0)
    L = np.array(
        [
            np.linalg.cholesky(
                np.array(
                    [
                        [r.errx**2, r["cov"], 0],
                        [r["cov"], r.erry**2, 0],
                        [0, 0, r.erv**2],
                    ]
                )
            )
            for _, r in t.iterrows()
        ]
    )
    v = t[["mux", "muy", "rv"]].to_numpy() + np.einsum("ijk,ik->ij", L, q[:, 1:])
    z = m.state(t.x.to_numpy(), t.y.to_numpy(), d, *v.T)
    return z, d, np.abs(np.delete(p, 2)).max()


def angle(z):
    a, b = unit(np.cross(z[:2, :3], z[:2, 3:]))
    return np.degrees(np.arccos(np.clip(a @ b, -1, 1)))


def verify(j):
    m = smooth(j)
    a = read("release_check").set_index("j").loc[j]
    obs = read("release_states")
    obs = obs[obs.j == j]
    z, d, s = initial(j, m)
    supplied = obs[["X", "Y", "Z", "VX", "VY", "VZ"]].to_numpy()
    np.testing.assert_allclose(z, supplied, atol=1.0e-6)
    launch, n = integrate_adaptive(z, m, a.epoch)
    given = obs[["X0", "Y0", "Z0", "VX0", "VY0", "VZ0"]].to_numpy()
    delta = launch - given
    x, v = norm(delta[:, :3]).max(), norm(delta[:, 3:]).max()
    print(
        f"Model {j}, {n} DOP853 evaluations, largest deviations {x:.3g} kpc and {v:.3g} km/s"
    )
    np.testing.assert_allclose(launch, given, atol=0.0002)
    q = launch - launch.mean(axis=0)
    print("Distances (kpc)", d.round(3), "largest standardized adjustment", round(s, 3))
    print(
        "Release radii (kpc)",
        norm(q[:, :3]).round(4),
        "velocity offsets (km/s)",
        norm(q[:, 3:]).round(3),
    )
    print(
        "Pair angle between orbital poles, release to now",
        angle(launch).round(2),
        angle(z).round(2),
    )


def epochs(z, m, time, n=None, step=0.80):
    if n is None:
        n = int(np.ceil(abs(time) / step))
    w = np.ascontiguousarray(np.array(z, dtype=float).copy())
    lh.hd(w, m.pot, w.size // 6, n, time * T / n)
    return w


def launch(z, m, M, n, rng, jitter=0.25, coef=(1.5, 0.5)):
    e = unit(z[:3])
    h = unit(np.cross(z[:3], z[3:]))
    t = np.cross(h, e)
    r = norm(z[:3])
    omega = norm(np.cross(z[:3], z[3:])) / r**2
    shift = 0.001
    slope = acceleration((z[:3] + np.outer([1.0, -1.0], e) * shift), m.pot) @ e
    td = omega**2 + (slope[0] - slope[1]) / (2 * shift)
    assert td > 0
    rt = (4.30091727e-6 * M / td) ** (1 / 3)
    sig = omega * rt
    y = rng.normal(size=(n, 6)) * jitter
    sgn = np.where(np.arange(n) % 2 == 0, 1.0, -1.0)
    y[:, :3] = (y[:, :3] + np.outer(sgn, e) * coef[0]) * rt
    y[:, 3:] = (y[:, 3:] + np.outer(sgn, t) * coef[1]) * sig
    return y + z, rt, sig


def local(d, gu, gv, du, dv):
    a = d.copy()
    u = a.dx - gu
    v = a.dy - gv
    mag = np.hypot(du, dv)
    a["wpar"] = (du * u + dv * v) / mag**2
    a["wperp"] = (du * v - dv * u) / mag
    a["sep_mu"] = mag
    return a


def axes(d, t, p=None):
    if p is None:
        C, A = t.iloc[0], t.iloc[1]
        return local(d, A.dx, A.dy, C.dx - A.dx, C.dy - A.dy)
    au, av = fvel(p[0], d.x, d.y)
    cu, cv = fvel(p[2], d.x, d.y)
    return local(d, au, av, cu - au, cv - av)


def summary(z, m):
    data = pd.DataFrame(m.obs(z), columns=["x", "y", "d", "mux", "muy", "rv"])
    data["dx"] = data.mux - fy.vals(data.x, "mux")
    data["dy"] = data.muy - fy.vals(data.x, "muy")
    data["radius"] = np.hypot(data.x + 7.5845, data.y + 1.488)
    return data


def cloud(j=22, N=30000, seed=84317, step=1.35, shape="gaussian", sr=0.10, sv=4.0):
    rng = np.random.default_rng(seed)
    m = smooth(j)
    a = read("release_states")
    a = a[a.j == j]
    x = a[["X0", "Y0", "Z0", "VX0", "VY0", "VZ0"]].to_numpy()
    mid = x.mean(axis=0)
    r = read("packet_models")
    duration = -r.loc[r.j == j, "epoch"].iloc[0]
    if shape == "gaussian":
        z = mid + rng.normal(size=(N, 6)) * np.repeat([sr, sv], 3)
    elif shape == "tidal":
        z = launch(mid, m, 1.0e6, N, rng, jitter=0.35, coef=(1.0, 0.5))[0]
    else:
        raise ValueError
    start = time_module.monotonic()
    end = epochs(z, m, duration, step=step)
    target = epochs(z[:150], m, duration, step=0.6)
    dr = norm(end[: len(target), :3] - target[:, :3])
    dv = norm(end[: len(target), 3:] - target[:, 3:])
    print(
        j,
        shape,
        N,
        "time",
        round(time_module.monotonic() - start, 1),
        "check 99p",
        np.round([np.quantile(dr, 0.99), np.quantile(dv, 0.99)], 5),
        flush=True,
    )
    t = summary(end, m)
    good = t[(abs(t.x) < 12) & (abs(t.y) < 5.5)].copy()
    d = axes(good, None, p=PAR["axes"])
    d["j"] = j
    d["shape"] = shape
    near = d[(d.radius < 2) & (d.sep_mu > 0.7)]
    vals = slices(near[abs(near.wperp) < 0.22])

    if len(near) > 0:
        b = local_sample()
        ii = rng.choice(len(near), size=60000)
        h = near.iloc[ii].reset_index(drop=True)
        samp = b.iloc[rng.choice(len(b), size=len(h))].reset_index(drop=True)
        f, g = rng.standard_normal((2, len(samp)))
        cu = np.sqrt(samp.c0)
        h["wpar"] += f * cu
        h["wperp"] += f * samp.c2 / cu + g * np.sqrt(samp.c1 - (samp.c2 / cu) ** 2)
        q = np.array(slices(h[abs(h.wperp) < 0.22]))
        probs = q / len(h)
    else:
        probs = np.full(5, np.nan)
    row = dict(
        j=j,
        shape=shape,
        N=N,
        wide=len(d),
        local=len(near),
        verify_r99=np.quantile(dr, 0.99),
        verify_v99=np.quantile(dv, 0.99),
    )
    row.update(dict(zip(["rawLo", "rawA", "rawV", "rawC", "rawHi"], vals)))
    row.update(dict(zip(["fracLo", "fracA", "fracV", "fracC", "fracHi"], probs)))
    print(
        "within 2 deg",
        len(near),
        "raw",
        vals,
        "err fractions",
        probs.round(3),
        flush=True,
    )
    return row, d


def verify_expanded(j, phase, size):
    """Verify an expanded existence example, starting from reported measurements and shifts."""
    m = smooth(j)
    rows = read(size + "_stars")
    models = read(size + "_models")
    t = rows[(rows.j == j) & (rows.phase == phase)]
    fit = models[(models.j == j) & (models.phase == phase)].iloc[0]
    assert len(t) == (6 if size == "six" else 7)
    mag = (
        fit.common_mag
        + fit.rel_mag * t.tag.str.endswith("_C").astype(float)
        + 0.12 * t.sigd
    )
    d = t.D.to_numpy() * 10 ** (mag.to_numpy() / 5.0)
    L = np.array(
        [
            np.linalg.cholesky(
                np.array(
                    [
                        [r.errx**2, r["cov"], 0],
                        [r["cov"], r.erry**2, 0],
                        [0, 0, r.erv**2],
                    ]
                )
            )
            for _, r in t.iterrows()
        ]
    )
    offsets = t[["sigu", "sigv", "sigr"]].to_numpy()
    v = t[["mux", "muy", "rv"]].to_numpy() + np.einsum("ijk,ik->ij", L, offsets)
    np.testing.assert_allclose(
        np.c_[d, v], t[["d_fit", "u_fit", "v_fit", "rv_fit"]].to_numpy(), atol=1.0e-6
    )
    z = m.state(t.x.to_numpy(), t.y.to_numpy(), d, *v.T)
    np.testing.assert_allclose(
        z, t[["X", "Y", "Z", "VX", "VY", "VZ"]].to_numpy(), atol=1.0e-6
    )
    launch, n = integrate_adaptive(z, m, fit.epoch)
    supplied = t[["X0", "Y0", "Z0", "VX0", "VY0", "VZ0"]].to_numpy()
    np.testing.assert_allclose(launch, supplied, atol=0.00025)
    q = launch - launch.mean(axis=0)
    r = max(norm(q[:, :3]))
    v = max(norm(q[:, 3:]))
    np.testing.assert_allclose([r, v], [fit.maxr, fit.maxv], atol=0.00025)
    u = np.r_[
        fit.common_mag / 0.16, fit.rel_mag / 0.09, t.sigd.to_numpy(), offsets.ravel()
    ]
    np.testing.assert_allclose(
        [max(abs(u)), u @ u], [fit.worst, fit.nuisance], atol=1.0e-6
    )
    print(
        f"{size.title()} stars, {phase}, {n} evaluations at {fit.epoch/1000:.3f} Gyr, max {1000*r:.1f} pc, {v:.2f} km/s, largest shift {fit.worst:.2f}"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=int, choices=[22, 0, 42, 47])
    parser.add_argument(
        "--forward", metavar="LIBRARY", help="Path to a local build of integrate.cpp"
    )
    parser.add_argument(
        "--six",
        action="store_true",
        help="Also verify both six-star fits in each potential",
    )
    parser.add_argument(
        "--seven",
        action="store_true",
        help="Include the lower-quality outer star as well",
    )
    opts = parser.parse_args()
    if opts.forward:
        global lh
        lh = ct.CDLL(str(Path(opts.forward).resolve()))
        dbl = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
        lh.hd.argtypes = [dbl, dbl, ct.c_int, ct.c_int, ct.c_double]
        lh.hd.restype = None
    sequence = [22, 0, 42, 47] if opts.model is None else [opts.model]
    for j in sequence:
        verify(j)
        if opts.six:
            for phase in ["strict", "tolerant"]:
                verify_expanded(j, phase, "six")
        if opts.seven:
            for phase in ["strict", "tolerant"]:
                verify_expanded(j, phase, "seven")
        if not opts.forward:
            continue
        for shape in ["gaussian", "tidal"]:
            seed = 900024 + j * 10 + (shape == "tidal")
            row, _ = cloud(j, 50000, seed=seed, step=1.45, shape=shape)
            rows = read("forward_counts")
            expected = rows[(rows.j == j) & (rows["shape"] == shape)].iloc[0]
            print(
                "Reference counts",
                expected[["wide", "local", "rawA", "rawV", "rawC"]].to_dict(),
            )
            print(
                "Reference fractions",
                expected[["fracA", "fracV", "fracC"]].to_numpy(dtype=float).round(5),
            )


if __name__ == "__main__":
    main()
