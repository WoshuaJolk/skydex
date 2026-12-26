"""Replay the HD 278427 and Hyades analysis offline.

Run with Python 3.12, numpy, pandas, astropy, scipy, numba and matplotlib.
Pass --figure PATH.webp to save the plot. Pass --results PATH.csv to save
the summary rows. Input provenance and retrieval details are in NOTES.md.
Credit: ESA/Gaia/DPAC, Hunt & Reffert (2024), @SinatrasC and collaborators.
The units of the component masses and scale lengths are solar masses and kpc.
The halo argument multiplies the NFW mass only.
Calculations use kpc and km/s with a time conversion from Julian Myr.
"""

import os

# Configure numerical libraries before importing them.
# ruff: noqa: E402

for k in (
    "OPENBLAS_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "MKL_NUM_THREADS",
    "OMP_NUM_THREADS",
):
    os.environ[k] = "1"
import numpy as np
import pandas as pd
from pathlib import Path
from astropy import coordinates as coords, units as u
from numba import njit

BASE = Path(__file__).resolve().parent
C = 1.022712165045695e-3
G = 4.300917270036279e-6
FRAME = coords.Galactocentric(
    galcen_distance=8.178 * u.kpc,
    z_sun=20.8 * u.pc,
    galcen_v_sun=coords.CartesianDifferential([12.9, 245.6, 7.78] * u.km / u.s),
)
PARAMS = ["ra", "dec", "parallax", "pmra", "pmdec", "radial_velocity"]


# Standard four-component model from Gala MilkyWayPotential v1.
@njit
def acc(x, y, z, halo):
    r = np.sqrt(x * x + y * y + z * z)
    w = np.sqrt(z * z + 0.28**2)
    d = -G * 6.8e10 / (x * x + y * y + (3.0 + w) ** 2) ** 1.5
    a = (
        -G
        * (
            1.71e9 / (r + 0.07) ** 2
            + 5e9 / (r + 1.0) ** 2
            + 5.4e11 * halo * (np.log1p(r / 15.62) - r / (r + 15.62)) / r**2
        )
        / r
    )
    return (a + d) * x, (a + d) * y, (a + d * (3 + w) / w) * z


@njit
def energy(x, y, z, vx, vy, vz, halo):
    r = np.sqrt(x * x + y * y + z * z)
    w = np.sqrt(z * z + 0.28**2)
    return (vx * vx + vy * vy + vz * vz) * 0.5 - G * (
        6.8e10 / np.sqrt(x * x + y * y + (3.0 + w) ** 2)
        + 1.71e9 / (r + 0.07)
        + 5e9 / (r + 1.0)
        + 5.4e11 * halo * np.log1p(r / 15.62) / r
    )


@njit
def update(x, y, z, vx, vy, vz, ax, ay, az, halo, h):
    vx += ax * h * 0.5
    vy += ay * h * 0.5
    vz += az * h * 0.5
    x += vx * h
    y += vy * h
    z += vz * h
    ax, ay, az = acc(x, y, z, halo)
    vx += ax * h * 0.5
    vy += ay * h * 0.5
    vz += az * h * 0.5
    return x, y, z, vx, vy, vz, ax, ay, az


@njit
def trace(star, core, n=1200, delta=-0.25, halo=1.0, min_t=0.0, max_t=300.0):
    cnt = len(star)
    h = delta * C
    out = np.zeros((cnt, 5))
    for j in range(cnt):
        x, y, z, vx, vy, vz = star[j]
        a, b, c, va, vb, vc = core[j % len(core)]
        ax, ay, az = acc(x, y, z, halo)
        aa, ab, ac = acc(a, b, c, halo)
        en = energy(x, y, z, vx, vy, vz, halo)
        worst = 0.0
        best, at = 1e60, 0.0
        window = 1e60
        vmin = 0.0
        for k in range(n + 1):
            d = (x - a) ** 2 + (y - b) ** 2 + (z - c) ** 2
            if d < best:
                best = d
                at = k * delta
                vmin = np.sqrt((vx - va) ** 2 + (vy - vb) ** 2 + (vz - vc) ** 2)
            if min_t <= abs(k * delta) <= max_t and d < window:
                window = d
            if j < 2 and k % 10 == 0:
                worst = max(worst, abs(energy(x, y, z, vx, vy, vz, halo) / en - 1.0))
            x, y, z, vx, vy, vz, ax, ay, az = update(
                x, y, z, vx, vy, vz, ax, ay, az, halo, h
            )
            a, b, c, va, vb, vc, aa, ab, ac = update(
                a, b, c, va, vb, vc, aa, ab, ac, halo, h
            )
        out[j, 0] = np.sqrt(best) * 1000
        out[j, 1] = at
        out[j, 2] = vmin
        out[j, 3] = np.sqrt(window) * 1000
        out[j, 4] = worst
    return out


def state(par):
    a, d, p, m, n, v = np.atleast_2d(np.asarray(par, float)).T
    s = coords.SkyCoord(
        ra=a * u.deg,
        dec=d * u.deg,
        distance=(1.0 / p) * u.kpc,
        pm_ra_cosdec=m * u.mas / u.yr,
        pm_dec=n * u.mas / u.yr,
        radial_velocity=v * u.km / u.s,
    ).transform_to(FRAME)
    return np.column_stack(
        [s.cartesian.xyz.to_value(u.kpc).T, s.velocity.d_xyz.to_value(u.km / u.s).T]
    )


def boot(rows, n, rng):
    return rows[rng.integers(0, len(rows), (n, len(rows)))].mean(axis=1)


def perturb(r, z, rng):
    cor = np.eye(6)
    for i, a in enumerate(PARAMS[:5]):
        for j, b in enumerate(PARAMS[i + 1 : 5], i + 1):
            cor[i, j] = cor[j, i] = r[a + "_" + b + "_corr"]
    err = np.array([r[a + "_error"] for a in PARAMS], float)
    err[:2] /= 3.6e6
    err[0] /= np.cos(np.radians(r.dec))
    return (
        np.array(r[PARAMS], float)
        + (rng.standard_normal((z, 6)) @ np.linalg.cholesky(cor).T) * err
    )


def matches(r, z, rng, p=0.0):
    a = perturb(r, z, rng)
    a[:, -1] += p
    return state(a)


def stats(seq):
    d, t, v, w, en = seq.T
    return {
        "d16": np.quantile(d, 0.16),
        "d50": np.median(d),
        "d84": np.quantile(d, 0.84),
        "at16": -np.quantile(t, 0.84),
        "at50": -np.median(t),
        "at84": -np.quantile(t, 0.16),
        "p25": np.mean(d < 25),
        "p10": np.mean(d < 10),
        "p5": np.mean(d < 5),
        "p25time": np.mean(w < 25),
        "p10time": np.mean(w < 10),
        "v16": np.quantile(v, 0.16),
        "v50": np.median(v),
        "v84": np.quantile(v, 0.84),
        "d25_v2": np.mean((d < 25) & (v < 2)),
        "p10_v2": np.mean((d < 10) & (v < 2)),
        "p_edge": np.mean((t == 0) | (np.abs(t) == 300)),
    }


def los(a=29.16006570, d=37.79271833):
    p = np.array([[a, d, 2.3, 0, 0, v] for v in [0.0, 1.0]])
    o = state(p)[:, 3:]
    unit = o[1] - o[0]
    return unit / np.linalg.norm(unit), o[0]


def projection(st):
    line, solar = los()
    return (st[:, 3:] - solar) @ line


def swap(st, wanted):
    line, _ = los()
    s = st.copy()
    s[:, 3:] += (wanted - projection(st))[:, None] * line
    return s


def core(tag):
    """Keep membership fixed as the parallax prescription is varied."""
    d = pd.read_csv(BASE / "cores.csv")
    d = d[(d.parent_cluster == tag) & (d.radial_velocity_error < 0.6)].sort_values(
        "source_id"
    )
    s = core_state(d, 1.0)
    dv = np.linalg.norm(s[:, 3:] - np.median(s[:, 3:], axis=0), axis=1)
    return d.loc[dv < 2.0].copy()


def core_state(d, bias):
    a = d[PARAMS].to_numpy(dtype=float, copy=True)
    a[:, 2] -= bias * d.tentative_parallax_bias.to_numpy()
    return state(a)


def check_integrator(st, co):
    """Point estimate vs an independently stepped fourth-order or better solution."""
    from scipy.integrate import solve_ivp

    def rhs(t, y):
        z = np.reshape(y, (2, 6))
        dy = np.zeros_like(z)
        dy[:, :3] = z[:, 3:]
        for i in range(2):
            dy[i, 3:] = acc(*z[i, :3], 1.0)
        return C * dy.ravel()

    ti = -np.arange(4801) * 0.0625
    sol = solve_ivp(
        rhs,
        (0.0, -300.0),
        np.r_[st[0], co[0]],
        t_eval=ti,
        rtol=1.0e-11,
        atol=1.0e-12,
        method="DOP853",
    )
    assert sol.success
    d = np.linalg.norm(sol.y[:3] - sol.y[6:9], axis=0) * 1000
    primary = trace(st, co)[0]
    fine = trace(st, co, 4800, -0.0625)[0]
    print(
        "primary vs DOP853 (pc)",
        round(primary[0] - d.min(), 5),
        "fine vs DOP853",
        round(fine[0] - d.min(), 5),
    )
    assert abs(primary[0] - d.min()) < 0.15 and abs(fine[0] - d.min()) < 0.02


def run():
    n = 8192
    rng = np.random.default_rng(17752)
    targets = pd.read_csv(BASE / "targets.csv")
    sep = np.hypot(
        (targets.ra - targets.ra_dr3) * 3.6e6 * np.cos(np.radians(targets.dec))
        - 1.5 * targets.pmra_dr3,
        (targets.dec - targets.dec_dr3) * 3.6e6 - 1.5 * targets.pmdec_dr3,
    )
    print("DR3 propagated to DR4, max separation (mas)", sep.max())
    assert sep.max() < 0.5 and len(targets) == 6
    r = targets.iloc[0]
    cat = core("NGC_752")
    red = ((cat.logg < 3.3) & (cat.bp_rp > 0.9)).to_numpy()
    assert len(cat) == 25 and red.sum() == 14 and r.source_id == 125384736914984704
    m = core_state(cat, 1.0)
    g = m[red]
    base = perturb(r, n, rng)
    im = rng.integers(0, len(m), (n, len(m)))
    ig = rng.integers(0, len(g), (n, len(g)))
    full = m[im].mean(axis=1)
    giants = g[ig].mean(axis=1)
    p = projection(m)
    diff = projection(boot(m[~red], n, rng)) - projection(giants)
    for name, mask in [
        ("mixed", np.ones(len(cat), bool)),
        ("giants", red),
        ("others", ~red),
    ]:
        print("Sightline", name, mask.sum(), p[mask].mean())
        k = mask & cat.dr3_los.notna().to_numpy()
        print("DR3 overlap", k.sum(), cat.dr3_los[k].mean(), p[k].mean())
    print(
        "Non-giants minus giants, percentiles 2.5, 50, 97.5",
        np.percentile(diff, [2.5, 50, 97.5]),
    )
    results = []
    curves = {}

    def record(key, r, s, b, h=1.0):
        t = abs(r.tmin_back_myr)
        seq = trace(s, b, 1200, -0.25, h, max(0.0, t - 10), t + 10)
        results.append(dict(test=key, source_id=int(r.source_id), n=n, **stats(seq)))
        return seq

    for name, c, ix in [("mixed", cat, im), ("giants", cat[red], ig)]:
        for bias in [0.0, 1.0]:
            cc = core_state(c, bias)
            bb = cc[ix].mean(axis=1)
            x = base.copy()
            x[:, 2] -= bias * r.tentative_parallax_bias
            sta = state(x)
            nom = r[PARAMS].to_numpy(dtype=float, copy=True)
            nom[2] -= bias * r.tentative_parallax_bias
            ctr = cc.mean(axis=0, keepdims=True)
            nc = state(nom)
            key = name + ("_bias_subtracted" if bias else "_raw")
            print(
                key,
                "nominal d_now (pc), dv (km/s), d_min (pc), t (Myr)",
                np.round(
                    [
                        np.linalg.norm(nc[0, :3] - ctr[0, :3]) * 1e3,
                        np.linalg.norm(nc[0, 3:] - ctr[0, 3:]),
                        *trace(nc, ctr, 4800, -0.0625)[0, :2],
                    ],
                    4,
                ),
            )
            check_integrator(nc, ctr)
            curves[key] = record(key, r, sta, bb)[:, 0]
            if name == "giants":
                for h in [0.88, 1.12]:
                    record(key + "_halo_" + str(h), r, sta, bb, h)
            if bias:
                leave = (cc.sum(axis=0) - cc) / (len(cc) - 1)
                dv = trace(np.repeat(nc, len(cc), axis=0), leave)[:, 0]
                print("leave-one-out range (pc)", dv.min(), dv.max())
    # Hold the mixed centroid, tangential velocity and all target draws fixed.
    # Replace only the projection on the central sightline, and then reverse.
    record("mixed_with_giant_los", r, sta, swap(full, projection(giants)))
    record("giants_with_mixed_los", r, sta, swap(giants, projection(full)))
    w = (cat.radial_velocity_error.to_numpy() ** 2 + 0.4**2) ** -1
    vv = np.average(p[im], weights=w[im], axis=1)
    record("mixed_with_weighted_los", r, sta, swap(full, vv))
    # Whole six-row table. Direction-randomized controls preserve position
    # and peculiar speed relative to each sampled cluster centre.
    for tag in ("NGC_752", "Melotte_25"):
        c = core_state(core(tag), 1.0)
        assert len(c) == (25 if tag == "NGC_752" else 94)
        alt = np.random.default_rng(752)
        b = boot(c, n, alt)
        for j, row in targets[targets.parent_cluster == tag].iterrows():
            row = row.copy()
            row.parallax -= row.tentative_parallax_bias
            s = matches(row, n, alt)
            check_integrator(state(row[PARAMS]), c.mean(axis=0, keepdims=True))
            record("six_rows", row, s, b)
            ahead = trace(
                s,
                b,
                1200,
                0.25,
                1.0,
                max(0.0, -row.tmin_back_myr - 10),
                -row.tmin_back_myr + 10,
            )
            results.append(
                dict(test="future", source_id=int(row.source_id), n=n, **stats(ahead))
            )
            u = np.random.default_rng(7520 + j).standard_normal((n, 3))
            u /= np.linalg.norm(u, axis=1)[:, None]
            spun = s.copy()
            spun[:, 3:] = (
                b[:, 3:] + u * np.linalg.norm(s[:, 3:] - b[:, 3:], axis=1)[:, None]
            )
            record("isotropic", row, spun, b)
    results = pd.DataFrame(results)
    print(
        results[
            [
                "test",
                "source_id",
                "d16",
                "d50",
                "d84",
                "at50",
                "p25",
                "p10",
                "p25time",
                "v50",
            ]
        ]
        .round(4)
        .to_string(index=False)
    )
    return results, curves, p, red


def plot(path, curves):
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    from matplotlib.ticker import MultipleLocator

    fig = plt.figure(figsize=(10.8, 6.4), dpi=138, facecolor="#FAFBFD")
    ink = "#15293D"
    low = "#495F73"
    teal = "#026F72"
    russet = "#AF4226"
    fig.text(
        0.058, 0.922, "HD 278427   /   NGC 752", fontsize=12, color=low, weight="bold"
    )
    fig.text(
        0.058,
        0.844,
        "How close did the star come?",
        fontsize=23,
        color=ink,
        weight="bold",
    )
    fig.text(
        0.058,
        0.785,
        "The reference stars and the parallax correction both shift the closest approach.",
        fontsize=12,
        color=low,
    )
    ax = fig.add_axes([0.295, 0.215, 0.50, 0.45])
    ax.set_facecolor("#FAFBFD")
    ax.set_xlim(0, 50)
    ax.set_ylim(-0.48, 3.48)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.yaxis.set_visible(False)
    ax.tick_params(axis="x", colors=low, length=0, labelsize=11, pad=8)
    ax.xaxis.set_major_locator(MultipleLocator(10))
    ax.grid(axis="x", color="#DCE5EE", lw=0.9)
    ax.set_xlabel(
        "Minimum separation in 300 Myr of traceback (pc)",
        fontsize=11,
        color=ink,
        labelpad=10,
    )
    ax.axvline(25, color=ink, ls=(0, (3, 3)), lw=1.3)
    ax.text(25, 3.68, "25 pc cut", color=ink, fontsize=11, ha="center", weight="bold")
    ax.text(60, 3.68, "Below cut", ha="center", color=ink, fontsize=11, weight="bold")
    for i, (key, lab, sub, col) in enumerate(
        [
            ("mixed_raw", "25 mixed stars", "Raw parallax", teal),
            ("mixed_bias_subtracted", "25 mixed stars", "Bias subtracted", teal),
            ("giants_raw", "14 red giants", "Raw parallax", russet),
            ("giants_bias_subtracted", "14 red giants", "Bias subtracted", russet),
        ]
    ):
        z = 3 - i
        d = curves[key]
        q = np.percentile(d, [2.5, 16, 50, 84, 97.5])
        ax.plot([q[0], q[4]], [z, z], color=col, lw=1.5)
        ax.plot([q[1], q[3]], [z, z], color=col, lw=7, solid_capstyle="round")
        ax.scatter(q[2], z, s=77, lw=2, ec=col, fc="white", zorder=4)
        ax.text(
            q[2],
            z + 0.185,
            f"{q[2]:.1f}",
            ha="center",
            va="bottom",
            fontsize=10.5,
            weight="bold",
            color=col,
        )
        ax.text(
            -23.7, z + 0.10, lab, color=ink, fontsize=12, va="center", weight="bold"
        )
        ax.text(-23.7, z - 0.19, sub, color=low, fontsize=10, va="center")
        ax.text(
            60,
            z,
            f"{np.mean(d < 25):.1%}",
            fontsize=15,
            weight="bold",
            color=col,
            ha="center",
            va="center",
        )
    fig.text(
        0.058,
        0.045,
        "ESA/Gaia DR4 · 8,192 draws per row · Median, central 68% and 95% · Fractions measure sensitivity to model choices.",
        fontsize=9.4,
        color=low,
    )
    fig.savefig(path, format="webp", pil_kwargs={"quality": 91})
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--figure")
    parser.add_argument("--results")
    args = parser.parse_args()
    import chemistry

    chemistry.run()
    rows, curves, p, red = run()
    if args.results:
        rows.to_csv(args.results, index=False, float_format="%.8g")
    if args.figure:
        plot(args.figure, curves)
