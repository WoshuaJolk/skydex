"""Test, rather than assume, continuity of a small metal-poor group to the north.

Use supplied positions, measured velocities and frozen fit parameters. The optional cache
check re-reads Sloan and northern DESI measurements, including individual coadd files.
"""

import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from geometry import ROOT, PAR, Model, acceleration, read, decode, rad


def grid(x0, p, extent=30):
    # Integrate about the Galactic center, parameterized by apparent longitude
    # for a fixed observer. Project velocities relative to the moving Sun.
    model = Model()
    h = model.state(x0, *p[:5])

    def rhs(angle, state):
        r = (state[:3] - model.origin) @ model.R.T
        u = state[3:] @ model.R.T
        rate = (r[0] * u[1] - r[1] * u[0]) / (r[0] ** 2 + r[1] ** 2)
        if rate <= 0:
            raise ArithmeticError("Outside monotonic track")
        return (
            np.r_[state[3:], acceleration(state[None, :3], model.pot)[0]] * rad / rate
        )

    def step(sign):
        t = sign * np.arange(0.0, extent + 0.125, 0.25)
        r = solve_ivp(
            rhs, (0, t[-1]), h, t_eval=t, method="DOP853", rtol=1.0e-11, atol=1.0e-11
        )
        assert r.success
        return r.y.T

    obs = model.obs(np.vstack([step(-1)[::-1], step(1)[1:]]))
    x = x0 + np.arange(-extent, extent + 0.125, 0.25)
    np.testing.assert_allclose(obs[:, 0], x, atol=1.0e-6)
    return x, obs[:, 1:]


def evaluate(t, p, center=-17.5, extent=30):
    x, z = grid(center, p, extent)
    assert min(t.x) > x[0] and max(t.x) < x[-1]
    a = np.column_stack([np.interp(t.x, x, v) for v in z.T])
    if len(p) > 5:
        a[:, 2:] += (t.y.to_numpy() - a[:, 0])[:, None] * p[None, 5:]
    return a


def validate(t, label, refit=False):
    p = PAR["northern"][label]
    g = t[t["sample"] == "seed"].copy()
    if label == "U":
        g = g[g.y > 0.0]
    if refit:
        # The 8-parameter alternative is weakly constrained. Keep the two fits separate.
        obs = g[["y", "mux", "muy", "vrad"]].to_numpy()
        sig = np.hypot(np.c_[g.y * 0, g.errx, g.erry, g.vrad_err], [1.5, 0.5, 0.25, 10])

        def residual(c):
            return ((obs - evaluate(g, c)[:, [0, 2, 3, 4]]) / sig).ravel()

        lo = [-4.0, 3.8, 8.0, -8.0, 30.0, -0.2, -0.7, -12.0]
        hi = [7.0, 13.0, 13.0, -3.0, 400.0, 0.8, 0.2, 12.0]
        init = [2.0, 7.5, 11.3, -5.0, 230.0, 0.4, -0.2, 1.0]
        result = least_squares(
            residual, init[: len(p)], bounds=(lo[: len(p)], hi[: len(p)])
        )
        print(
            label,
            "refit",
            result.x.round(4),
            "squared residual",
            round(2 * result.cost, 3),
        )
        np.testing.assert_allclose(result.x, p, atol=0.002)
    f = t[t.model == label]
    y, d, u, v, w = evaluate(f, p).T
    h = 1 + 0.025 * np.maximum(0, abs(f.x + 17.5) - 7.0)
    su, sv = (0.32, 0.18) if label == "U" else (0.27, 0.16)
    eta = (f.y - y) / (1.30 if label == "U" else 1.75)
    cx = f.errx**2 + (su * h) ** 2
    cy = f.erry**2 + (sv * h) ** 2
    c = f["cov"]
    a = f.mux - u - f.r * np.cos(f.j * np.pi / 6.0)
    b = f.muy - v - f.r * np.sin(f.j * np.pi / 6.0)
    q = np.sqrt(
        eta**2 + (cy * a * a + cx * b * b - 2.0 * a * b * c) / (cx * cy - c * c)
    )
    np.testing.assert_allclose(
        np.c_[q, d, w], f[["q", "dp", "wp"]].to_numpy(), atol=1.0e-5
    )
    assert np.all(q < 2.5)
    print(label, "verified forecasts including repeated controls", len(f))
    outer = f[(f.r == 0) & (f.x < -24.5) & f.vrad.notna()].copy()
    outer["old"] = evaluate(outer, decode()["orbit"], 0.0, 45)[:, 4]
    print(
        outer[["source_id", "sample", "x", "wp", "old", "vrad", "vrad_err", "feh"]]
        .round(2)
        .to_string(index=False)
    )
    unique = outer.sort_values("vrad_err").drop_duplicates("source_id")
    print(
        "One per star by smallest catalog error",
        len(unique),
        "median errors",
        round(np.median(abs(unique.wp - unique.vrad)), 2),
        round(np.median(abs(unique.old - unique.vrad)), 2),
    )
    print(
        "Median absolute velocity error over spectra, fitted and smooth",
        round(np.median(abs(outer.wp - outer.vrad)), 2),
        round(np.median(abs(outer.old - outer.vrad)), 2),
    )


def originals(t):
    # Identify the post hoc training subset in the original and expanded selections.
    a = read("desi_tests")
    a = a[(a.offset == 0) & (a.arm == 1)].merge(read("desi"), on="source_id")
    a = a[
        (abs(a.vrad - a.fit_pred + 45) < 35)
        & (a.feh < -2.2)
        & (a.sn_r >= 5)
        & (a.vrad_err < 20)
    ]
    b = t[t["sample"] == "seed"]
    assert len(a) == len(b) == 8 and set(a.source_id) == set(b.source_id)


def check_cache(t, folder, fetch=False):
    from astropy.io import fits

    sources = json.loads((ROOT / "sources.json").read_text())
    s = fits.getdata(folder / "SDSSssppDR9_rerun122.fit.gz", 1)
    a = t[t["sample"] == "sloan"].drop_duplicates("source_id")
    for r in a.itertuples():
        pl, date, fiber = map(int, r.spectrum.split("-"))
        row = (s["plate"] == pl) & (s["mjd"] == date) & (s["fiber"] == fiber)
        assert row.sum() == 1
        np.testing.assert_allclose(
            [s[k][row][0] for k in ["radVel", "radVelErr", "FeH"]],
            [r.vrad, r.vrad_err, r.feh],
            atol=0.0001,
        )
    print("Sloan spectra checked", len(a))
    b = t[(t["sample"] == "tile") & t.vrad.notna()].drop_duplicates("source_id")
    # Gaia source_id upper bits encode the equatorial nested Nside=64 tile.
    prog = {int(k): v for k, v in sources["northern_programs"].items()}
    for r in b.itertuples():
        pixel = r.source_id >> 47
        mode = prog[r.source_id]
        name = f"rvtab_coadd-main-{mode}-{pixel}.fits"
        u = sources["northern_coadd_root"] + f"{mode}/{pixel//100}/{pixel}/" + name
        sha = next(z[4] for z in sources["northern_coadds"] if z[:2] == [pixel, mode])
        path = folder / name
        if not path.exists() and fetch:
            import requests

            body = requests.get(u, timeout=120)
            body.raise_for_status()
            if hashlib.sha256(body.content).hexdigest() != sha:
                raise ValueError(name)
            path.write_bytes(body.content)
        if hashlib.sha256(path.read_bytes()).hexdigest() != sha:
            raise ValueError(name)
        with fits.open(path) as hd:
            s = hd[1].data
            row = s["TARGETID"] == int(r.spectrum)
            assert row.sum() == 1
            np.testing.assert_allclose(
                [s[k][row][0] for k in ["VRAD", "VRAD_ERR", "FEH"]],
                [r.vrad, r.vrad_err, r.feh],
                atol=0.0001,
            )
    print("Supplementary DESI coadds checked", len(b))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--refit", action="store_true")
    ap.add_argument("--cache", type=Path)
    ap.add_argument("--fetch-matches", action="store_true")
    args = ap.parse_args()
    t = read("northern")
    originals(t)
    for k in "UT":
        validate(t, k, args.refit)
    if args.cache:
        check_cache(t, args.cache, args.fetch_matches)
