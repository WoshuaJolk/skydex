#!/usr/bin/env python3
"""Refit CKB1301 across four strong oppositions (DECam 2013/2014, CFHT 2015, Subaru 2019-20)
and a supporting fifth opposition (VST 2019), verify leave-one-season-out predictions,
and compute Rubin X05 follow-up ephemerides.

Uses JPL DE440s (Sun + 8 planets) via orbit_de440_8planet.py.
The two 2014 DECam eight-frame half-stacks are modeled as weighted mean angular
displacements at their actual constituent frame midpoints. The input positions
and image scores are measurements. This script fits the positions only.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from astropy.time import Time
from astropy.utils import iers
from scipy.optimize import least_squares

import orbit_de440_8planet as o8

HERE = Path(__file__).resolve().parent
iers.conf.auto_download = False

PSV_FILES = (
    "astrometry.psv",
    "astrometry_568_cfht_2015.psv",
    "astrometry_T09_subaru_2019_2020.psv",
)
MULTI_JSON = "multi_opp_observations.json"
RUBIN_CSV = "rubin_april2026_visits.csv"
REFERENCE_JSON = "results_5opp_orbit.json"
FUTURE_UTC = "2027-03-15T06:00:00Z"
FUTURE_SITE = "X05"


def load_psv(path: Path) -> list[dict]:
    obs = []
    cols = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith(("#", "!")):
            continue
        fields = [x.strip() for x in line.split("|")]
        if cols is None:
            cols = fields
            continue
        if len(cols) != len(fields):
            raise ValueError(f"{path.name} has an inconsistent row")
        row = dict(zip(cols, fields))
        if row["trkSub"] != "CKB1301":
            raise ValueError(f"Unexpected trkSub in {path.name}: {row['trkSub']}")
        t = Time(row["obsTime"], format="isot", scale="utc")
        obs.append(
            {
                "obs_time": row["obsTime"],
                "obs_code": row["stn"],
                "jd_utc": float(t.jd),
                "mjd_utc": float(t.mjd),
                "jd_tdb": float(t.tdb.jd),
                "ra_deg": float(row["ra"]),
                "dec_deg": float(row["dec"]),
                "rms_ra": float(row["rmsRA"]),
                "rms_dec": float(row["rmsDec"]),
            }
        )
    return obs


def sky_offset_arcsec(radec: np.ndarray, ref: np.ndarray) -> np.ndarray:
    """East and North tangent-plane offset in arcseconds relative to ref (RA, Dec) in deg."""
    radec = np.asarray(radec, dtype=np.float64)
    ref = np.asarray(ref, dtype=np.float64)
    dra = ((radec[..., 0] - ref[..., 0] + 180.0) % 360.0) - 180.0
    ddec = radec[..., 1] - ref[..., 1]
    east = dra * np.cos(np.deg2rad(ref[..., 1])) * 3600.0
    north = ddec * 3600.0
    return np.stack([east, north], axis=-1)


def compute() -> dict:
    # 1. Load verified single-exposure ADES PSV files and multi-opposition metadata
    w84_2013 = sorted(load_psv(HERE / "astrometry.psv"), key=lambda x: x["jd_tdb"])
    cfht_list = load_psv(HERE / "astrometry_568_cfht_2015.psv")
    t09_2019 = sorted(load_psv(HERE / "astrometry_T09_subaru_2019_2020.psv"), key=lambda x: x["jd_tdb"])
    for group, n, station in ((w84_2013, 21, "W84"), (cfht_list, 1, "568"), (t09_2019, 8, "T09")):
        if len(group) != n or any(row["obs_code"] != station for row in group):
            raise ValueError(f"Expected {n} single exposures from {station}")
    cfht_obs = cfht_list[0]
    obs29 = w84_2013 + t09_2019

    multi = json.loads((HERE / MULTI_JSON).read_text(encoding="utf-8"))
    d14 = multi["decam_2014_g"]
    vst = multi["vst_2019_r"]
    cf_meta = multi["cfht_2015_g"]
    if (d14["station"], cf_meta["station"], vst["station"]) != ("W84", "568", "X11"):
        raise ValueError("Unexpected station for an intermediate season")
    if len(d14["frames"]) != 20 or len({fr["exposure_id"] for fr in d14["frames"]}) != 20:
        raise ValueError("The stack design requires 20 distinct DECam exposures")
    if len(vst["frames"]) != 4 or any(fr["exptime_s"] != 360 for fr in vst["frames"]):
        raise ValueError("Expected four 360 s VST exposures")
    np.testing.assert_allclose(Time(vst["reference_utc"], scale="utc").mjd, vst["reference_mjd_utc"], atol=1e-8, rtol=0)
    for fr in [*d14["frames"], *vst["frames"], cf_meta]:
        np.testing.assert_allclose(Time(fr["utc_mid"], scale="utc").mjd, fr["mjd_mid_utc"], atol=1e-8, rtol=0)

    # Cross-check CFHT ADES against multi_opp_observations.json
    np.testing.assert_allclose(cfht_obs["mjd_utc"], cf_meta["mjd_mid_utc"], atol=1e-7, rtol=0)
    np.testing.assert_allclose(
        cfht_obs["mjd_utc"], cf_meta["mjd_start_utc"] + cf_meta["exptime_s"] / 172800, atol=1e-8, rtol=0
    )
    np.testing.assert_allclose(
        [cfht_obs["ra_deg"], cfht_obs["dec_deg"]],
        [cf_meta["ra_deg"], cf_meta["dec_deg"]],
        atol=5.1e-8,
        rtol=0,
    )

    # 2. Fit the 29-observation baseline (2013 DECam + 2019-20 Subaru) to obtain exact reference epoch & state
    ephem = o8.DE440EphemerisTable()
    base_fit = o8.fit_8planet_de440(obs29, ephem)
    t0_tdb = float(base_fit["epoch_jd_tdb"])
    y29 = np.concatenate([base_fit["rb0"], base_fit["vb0"]])

    # 3. Assemble all evaluation epochs:
    #    [0..28]  = 29 baseline observations (21 W84 2013 + 8 T09 2019-20)
    #    [29..48] = 20 DECam 2014 frame midpoints (W84)
    #    [49]     = CFHT 2015-02-23T08:35:14.086Z (568)
    #    [50]     = VST  2019-02-15T06:46:08.728Z (X11)
    #    [51]     = Rubin follow-up 2027-03-15T06:00:00Z (X05)
    #    [52..56] = Five priority April 2026 Rubin visits (X05)
    with (HERE / RUBIN_CSV).open(encoding="utf-8") as fp:
        rubin_rows = list(csv.DictReader(fp))
    if len(rubin_rows) != 5 or len({r["utc"] for r in rubin_rows}) != 5:
        raise ValueError("Expected five distinct Rubin candidate epochs")

    d14_mjds = [float(fr["mjd_mid_utc"]) for fr in d14["frames"]]
    extra_epochs = [
        (cfht_obs["mjd_utc"], "568"),
        (float(vst["reference_mjd_utc"]), "X11"),
        (float(Time(FUTURE_UTC, format="isot", scale="utc").mjd), FUTURE_SITE),
    ] + [(float(Time(r["utc"], format="isot", scale="utc").mjd), "X05") for r in rubin_rows]

    all_mjd = np.array([x["mjd_utc"] for x in obs29] + d14_mjds + [e[0] for e in extra_epochs], dtype=np.float64)
    all_sites = [x["obs_code"] for x in obs29] + ["W84"] * len(d14_mjds) + [e[1] for e in extra_epochs]

    t_utc = Time(all_mjd, format="mjd", scale="utc")
    t_tdb = np.array(t_utc.tdb.jd, dtype=np.float64)
    obs_bary = np.array([o8.obs_bary_pos_de440(float(t.jd), s) for t, s in zip(t_utc, all_sites)], dtype=np.float64)

    def predict_sky(y: np.ndarray) -> np.ndarray:
        ra, dec, _ = o8.predict_obs_8planet(y[:3], y[3:], t0_tdb, t_tdb, obs_bary, ephem)
        return np.column_stack([ra, dec])

    ref_sky = predict_sky(y29)
    # The 2014 measurements are offsets from a recorded track. Check the
    # refit against that track before interpreting the offsets.
    ref14 = np.array([[fr["ref_29obs_ra_deg"], fr["ref_29obs_dec_deg"]] for fr in d14["frames"]])
    np.testing.assert_allclose(sky_offset_arcsec(ref_sky[29:49], ref14), 0, atol=0.005, rtol=0)
    ref_sky[29:49] = ref14

    # 4. Build 33 x N_epochs design matrix W mapping individual epoch offsets to the 33 observables:
    #    rows 0..28  = 29 baseline single exposures
    #    row 29      = 2014 DECam early 8-frame stack (weighted mean across actual frame times 0..7)
    #    row 30      = 2014 DECam late  8-frame stack (weighted mean across actual frame times 12..19)
    #    row 31      = 2015 CFHT single exposure (index 49)
    #    row 32      = 2019 VST 4-frame stack (index 50)
    W = np.zeros((33, len(all_mjd)), dtype=np.float64)
    W[:29, :29] = np.eye(29)
    for row_idx, key in ((29, "early"), (30, "late")):
        st = d14["stacks"][key]
        ix = np.array(st["frame_indices"], dtype=int)
        w = np.array(st["normalized_weights"], dtype=np.float64)
        expected_ix = np.arange(8) + (0 if key == "early" else 12)
        np.testing.assert_array_equal(ix, expected_ix)
        raw = np.array([d14["frames"][i]["weight"] for i in ix])
        if not np.all(raw > 0):
            raise ValueError("DECam frame weights must be positive")
        np.testing.assert_allclose(w, raw / raw.sum(), atol=1e-10, rtol=0)
        np.testing.assert_allclose(w @ np.array(d14_mjds)[ix], st["weighted_mjd_utc"], atol=1e-8, rtol=0)
        W[row_idx, 29 + ix] = w
    W[31, 49] = 1.0
    W[32, 50] = 1.0

    # Observed offsets relative to the 29-obs baseline prediction
    base_obs_off = sky_offset_arcsec(
        np.array([[x["ra_deg"], x["dec_deg"]] for x in obs29]),
        ref_sky[:29],
    )
    cfht_obs_off = sky_offset_arcsec(np.array([cfht_obs["ra_deg"], cfht_obs["dec_deg"]]), ref_sky[49])
    vst_earlier_off = sky_offset_arcsec(np.array(vst["earlier_centroid_radec_deg"]), ref_sky[50])
    vst_remeas_off = sky_offset_arcsec(np.array(vst["remeasured_centroid_radec_deg"]), ref_sky[50])

    def build_measurements(vst_mode: str) -> np.ndarray:
        if vst_mode not in ("earlier", "remeasured"):
            raise ValueError(f"Unknown VST centroid {vst_mode}")
        vals_2014 = [
            d14["stacks"]["early"]["offset_from_29obs_east_north_arcsec"],
            d14["stacks"]["late"]["offset_from_29obs_east_north_arcsec"],
        ]
        vst_off = vst_remeas_off if vst_mode == "remeasured" else vst_earlier_off
        return np.vstack([base_obs_off, vals_2014, cfht_obs_off, vst_off])

    def model_obs(y: np.ndarray) -> np.ndarray:
        return W @ sky_offset_arcsec(predict_sky(y), ref_sky)

    def elem_vec(y: np.ndarray) -> np.ndarray:
        el = o8.state_to_kepler(y[:3], y[3:], t0_tdb)["barycentric"]
        return np.array([el["a"], el["e"], el["q"], el["i"]], dtype=np.float64)

    def jacobian(y: np.ndarray):
        def eval_all(z):
            return np.concatenate([sky_offset_arcsec(predict_sky(z), ref_sky).ravel(), elem_vec(z)])
        h = np.array([1e-5, 1e-5, 1e-5, 1e-8, 1e-8, 1e-8])
        J = np.stack([(eval_all(y + v) - eval_all(y - v)) / (2.0 * d) for d, v in zip(h, np.diag(h))], axis=1)
        return J[:-4].reshape(-1, 2, 6), J[-4:]

    def design_jac(J_sky: np.ndarray) -> np.ndarray:
        return np.einsum("ij,jkl->ikl", W, J_sky).reshape(-1, 6)

    J0_obs = design_jac(jacobian(y29)[0])

    default_errors = (d14["stacks"]["early"]["sigma_east_north_arcsec"][0],
                      cfht_obs["rms_ra"], vst["sigma_east_north_arcsec"][0])
    for item, err in zip((d14["stacks"]["early"], d14["stacks"]["late"], cf_meta, vst),
                         (default_errors[0], *default_errors)):
        np.testing.assert_allclose(item["sigma_east_north_arcsec"], [err, err], rtol=0, atol=1e-12)
    np.testing.assert_allclose(cfht_obs["rms_dec"], cfht_obs["rms_ra"], rtol=0, atol=1e-12)

    def run_fit(
        idx: list[int],
        vst_mode: str = "remeasured",
        errors: tuple[float, float, float] = default_errors,
        floor: float = 0.0,
        decam_corr: float = 0.0,
        include_full_outputs: bool = False,
    ) -> dict:
        idx_arr = np.array(idx, dtype=int)
        meas = build_measurements(vst_mode)
        sd = np.vstack(
            [
                np.maximum(floor, [[x["rms_ra"], x["rms_dec"]] for x in obs29]),
                np.array(
                    [
                        [errors[0], errors[0]],
                        [errors[0], errors[0]],
                        [errors[1], errors[1]],
                        [errors[2], errors[2]],
                    ],
                    dtype=np.float64,
                ),
            ]
        )
        cov = np.diag(sd.ravel() ** 2)
        if decam_corr:
            for c_i in (0, 1):
                cov[58 + c_i, 60 + c_i] = cov[60 + c_i, 58 + c_i] = decam_corr * (errors[0] ** 2)
        ix = (idx_arr[:, None] * 2 + np.array([0, 1])).ravel()
        chol = np.linalg.cholesky(cov[np.ix_(ix, ix)])
        weight = np.linalg.inv(chol)

        def whiten(M: np.ndarray) -> np.ndarray:
            return weight @ M[ix]

        scale = np.array([1e-3, 1e-3, 1e-3, 1e-6, 1e-6, 1e-6])

        def inv_root(M: np.ndarray) -> np.ndarray:
            _, s_vals, vt = np.linalg.svd(whiten(M) * scale, full_matrices=False)
            return scale[:, None] * vt.T / s_vals

        T_pre = inv_root(J0_obs)

        def residual(z):
            return whiten((meas - model_obs(y29 + T_pre @ z)).ravel())

        sol = least_squares(
            residual,
            np.zeros(6),
            jac=lambda z: -whiten(J0_obs) @ T_pre,
            ftol=2e-10,
            xtol=2e-8,
            gtol=1e-6,
            max_nfev=30,
        )
        if not sol.success:
            raise RuntimeError(f"Fit failed to converge: {sol.message}")

        y = y29 + T_pre @ sol.x
        J_sky, J_el = jacobian(y)
        J_obs = design_jac(J_sky)
        S_mat = inv_root(J_obs)
        chi2 = float(sol.fun @ sol.fun)
        dof = 2 * len(idx) - 6
        red_chi2 = chi2 / dof
        cov_scaled = (S_mat @ S_mat.T) * red_chi2

        coords = predict_sky(y)
        omc = meas - model_obs(y)
        pred_cov = J_sky @ cov_scaled @ J_sky.transpose(0, 2, 1)
        el_all = o8.state_to_kepler(y[:3], y[3:], t0_tdb)
        el_sd = np.sqrt(np.diag(J_el @ cov_scaled @ J_el.T))

        # Accurate osculating two-body period using full barycentric GM_SSB (Julian years)
        a_b = el_all["barycentric"]["a"]
        p_ssb_yr = (2.0 * math.pi * math.sqrt((a_b ** 3) / o8.GM_SSB)) / 365.25
        el_all["barycentric"]["P_ssb_yr"] = float(p_ssb_yr)

        # Follow-up 2027-03-15T06:00:00Z X05
        c27 = pred_cov[51]
        ev27, vec27 = np.linalg.eigh(c27)
        follow_2027 = {
            "station": FUTURE_SITE,
            "utc": FUTURE_UTC,
            "ra_deg": float(coords[51, 0]),
            "dec_deg": float(coords[51, 1]),
            "sigma_east_north_arcsec": np.sqrt(np.diag(c27)).tolist(),
            "sigma_major_minor_arcsec": np.sqrt(ev27[::-1]).tolist(),
            "pa_east_of_north_deg": float(math.degrees(math.atan2(*vec27[:, 1])) % 180.0),
            "shift_from_29obs_arcsec": sky_offset_arcsec(coords[51], ref_sky[51]).tolist(),
        }

        # Season separations (O - C)
        seasons = {}
        for label, row_i in (("DECam_2014_early", 29), ("DECam_2014_late", 30), ("CFHT_2015", 31), ("VST_2019", 32)):
            seasons[label] = {
                "included": bool(row_i in idx),
                "omc_east_north_arcsec": omc[row_i].tolist(),
                "sep_2d_arcsec": float(np.linalg.norm(omc[row_i])),
            }

        out = {
            "n": len(idx),
            "chi2": chi2,
            "dof": dof,
            "reduced_chi2": red_chi2,
            "vst_mode": vst_mode,
            "errors_2014_2015_2019_arcsec": list(errors),
            "floor_arcsec": floor,
            "decam_2014_stack_correlation": decam_corr,
            "barycentric": el_all["barycentric"],
            "formal_sigma_barycentric": dict(zip(("a", "e", "q", "i"), el_sd.tolist())),
            "season_residuals": seasons,
            "follow_up_2027_X05": follow_2027,
        }
        if include_full_outputs:
            # Heliocentric mean motion in deg/day for solar-orbit viewer
            a_h = el_all["heliocentric"]["a"]
            n_deg_d = math.degrees(math.sqrt(o8.GM_SUN / (a_h ** 3)))
            el_all["heliocentric"]["n_deg_day"] = float(n_deg_d)
            out["heliocentric"] = el_all["heliocentric"]
            out["state_vector_ssb_icrf"] = {
                "epoch_jd_tdb": t0_tdb,
                "r_au": y[:3].tolist(),
                "v_aud": y[3:].tolist(),
                "cov_6x6_scaled_au_aud": cov_scaled.tolist(),
            }
            out["residuals_east_north_arcsec"] = omc.tolist()
            # Predictions at the five priority April 2026 Rubin visits
            rubin_preds = []
            for k_r, r_row in enumerate(rubin_rows):
                ep_i = 52 + k_r
                cr = pred_cov[ep_i]
                evr, vecr = np.linalg.eigh(cr)
                rubin_preds.append(
                    {
                        "utc": r_row["utc"],
                        "band": r_row["band"],
                        "ra_deg": float(coords[ep_i, 0]),
                        "dec_deg": float(coords[ep_i, 1]),
                        "sigma_major_minor_arcsec": np.sqrt(evr[::-1]).tolist(),
                        "pa_east_of_north_deg": float(math.degrees(math.atan2(*vecr[:, 1])) % 180.0),
                        "nearest_reported_object": r_row["nearest_designation"],
                        "nearest_arcsec": float(r_row["nearest_arcsec"]),
                    }
                )
            out["rubin_april2026_predictions"] = rubin_preds
        return out

    base = list(range(29))
    full = list(range(33))

    specs = [
        ("baseline_29", base, dict(vst_mode="earlier")),
        ("add_2014_31", base + [29, 30], dict(vst_mode="earlier")),
        ("add_2015_30", base + [31], dict(vst_mode="earlier")),
        ("omit_2014_31", base + [31, 32], dict(vst_mode="earlier")),
        ("four_opp_no_vst_32", base + [29, 30, 31], dict(vst_mode="earlier", include_full_outputs=True)),
        ("omit_cfht_earlier_vst_32", base + [29, 30, 32], dict(vst_mode="earlier")),
        ("omit_cfht_remeasured_vst_32", base + [29, 30, 32], dict(vst_mode="remeasured")),
        ("five_opp_full_33", full, dict(vst_mode="remeasured", include_full_outputs=True)),
        # Vary weights only. All three 33-position fits use the same VST centroid.
        ("tighter_weights_33", full, dict(vst_mode="remeasured", errors=(0.12, 0.08, 0.12))),
        ("cautious_weights_33", full, dict(vst_mode="remeasured", errors=(0.25, 0.15, 0.20), floor=0.07, decam_corr=0.5)),
    ]

    fits = {}
    for name, idx, kw in specs:
        res = run_fit(idx, **kw)
        fits[name] = res
        b = res["barycentric"]
        p27 = res["follow_up_2027_X05"]["sigma_major_minor_arcsec"]
        print(
            f"{name:28s} n={res['n']:2d}  chi2={res['chi2']:7.3f}/{res['dof']:2d} "
            f"(red={res['reduced_chi2']:.3f})  a={b['a']:.5f} AU  2027_1sig={p27[0]:.3f}x{p27[1]:.3f}\"",
            flush=True,
        )

    # Cross-check April 2026 Rubin CSV positions against five_opp_full_33
    for pred_r, csv_r in zip(fits["five_opp_full_33"]["rubin_april2026_predictions"], rubin_rows):
        sep = float(
            np.linalg.norm(
                sky_offset_arcsec(
                    np.array([pred_r["ra_deg"], pred_r["dec_deg"]]),
                    np.array([float(csv_r["ra_deg"]), float(csv_r["dec_deg"])]),
                )
            )
        )
        if sep > 0.005:
            raise ValueError(f"Rubin visit {pred_r['utc']} disagrees with CSV by {sep:.4f}\"")
        # The input visit search used east/north tangent offsets, including
        # for the more distant asteroids at the edge of a field.
        nearby = np.array([float(csv_r["near_ra"]), float(csv_r["near_dec"])])
        target = np.array([float(csv_r["ra_deg"]), float(csv_r["dec_deg"])])
        nearest = np.linalg.norm(sky_offset_arcsec(nearby, target))
        np.testing.assert_allclose(nearest, pred_r["nearest_arcsec"], atol=0.001, rtol=0)

    # Input file checksums (normalized LF)
    hashes = {}
    for fname in (*PSV_FILES, MULTI_JSON, RUBIN_CSV):
        raw = (HERE / fname).read_text(encoding="utf-8")
        hashes[fname] = hashlib.sha256(raw.encode("utf-8")).hexdigest()

    return {
        "primary_four_opp_model": "four_opp_no_vst_32",
        "full_five_opp_model": "five_opp_full_33",
        "arc_days_utc": float(obs29[-1]["jd_utc"] - obs29[0]["jd_utc"]),
        "observatory_counts_five_opp": {"W84_2013_single": 21, "W84_2014_8frame_stacks": 2, "568_2015_single": 1, "X11_2019_4frame_stack": 1, "T09_2019_2020_single": 8},
        "input_sha256_normalized_lf": hashes,
        "conventions": (
            "Osculating J2000 ecliptic elements at JD 2456335.451209 TDB from Sun + 8-planet JPL DE440s integration. "
            "Formal covariance scaled by chi2/dof. 2014 DECam stacks modeled as weighted mean angular offsets across constituent frame times. "
            "VST is a single stack at its reference epoch. Each fit uses one centroid choice for fitting or comparison. "
            "Residual pairs are in input order: 21 W84 (2013), 8 T09, 2 W84 (2014), 1 CFHT, 1 VST. Check included for held-out residuals. "
            "P_yr uses a**1.5, P_ssb_yr uses GM_SSB and Julian years."
        ),
        "fits": fits,
    }


def validate(data: dict) -> None:
    f = data["fits"]
    np.testing.assert_allclose(data["arc_days_utc"], 2545.298175, atol=1e-5, rtol=0)
    # Key nested-chi2 monotonicity & audited benchmarks
    nested = ("baseline_29", "add_2014_31", "four_opp_no_vst_32", "five_opp_full_33")
    if any(f[small]["chi2"] > f[large]["chi2"] for small, large in zip(nested, nested[1:])):
        raise ValueError("Chi-squared decreased when adding measurements at fixed weights")
    if f["five_opp_full_33"]["chi2"] < f["omit_cfht_remeasured_vst_32"]["chi2"]:
        raise ValueError("Chi-squared decreased when adding CFHT to the remeasured VST fit")
    checks = [
        ("baseline_29", 54.868, 52, 46.80911),
        ("add_2014_31", 63.130, 56, 46.79462),
        ("four_opp_no_vst_32", 63.647, 58, 46.79585),
        ("omit_cfht_remeasured_vst_32", 63.913, 58, 46.79479),
        ("five_opp_full_33", 64.029, 60, 46.79536),
    ]
    for name, chi, dof, a_au in checks:
        if f[name]["dof"] != dof:
            raise ValueError(f"Unexpected degrees of freedom for {name}")
        np.testing.assert_allclose(f[name]["chi2"], chi, atol=0.02, rtol=0)
        np.testing.assert_allclose(f[name]["barycentric"]["a"], a_au, atol=0.0002, rtol=0)
    # Key cross-season held-out prediction benchmarks
    for model, season, expected in (
        ("add_2014_31", "CFHT_2015", 0.179),
        ("add_2014_31", "VST_2019", 0.254),
        ("omit_2014_31", "DECam_2014_early", 0.323),
        ("omit_2014_31", "DECam_2014_late", 0.082),
        ("omit_cfht_earlier_vst_32", "CFHT_2015", 0.010),
        ("omit_cfht_remeasured_vst_32", "CFHT_2015", 0.067),
        ("four_opp_no_vst_32", "VST_2019", 0.176),
    ):
        residual = f[model]["season_residuals"][season]
        if residual["included"]:
            raise ValueError(f"{season} should have been omitted in {model}")
        np.testing.assert_allclose(residual["sep_2d_arcsec"], expected, atol=0.005, rtol=0)
    # 2027 Rubin uncertainty sensitivity range
    p5 = f["five_opp_full_33"]["follow_up_2027_X05"]["sigma_major_minor_arcsec"]
    np.testing.assert_allclose(p5[0], 0.943, atol=0.02, rtol=0)
    np.testing.assert_allclose(p5[1], 0.081, atol=0.005, rtol=0)
    for label, expected in (("tighter_weights_33", 0.80452), ("cautious_weights_33", 1.31133)):
        if f[label]["vst_mode"] != f["five_opp_full_33"]["vst_mode"] or f[label]["vst_mode"] != "remeasured":
            raise ValueError("Weight comparisons require the same remeasured VST centroid")
        major = f[label]["follow_up_2027_X05"]["sigma_major_minor_arcsec"][0]
        np.testing.assert_allclose(major, expected, atol=0.005, rtol=0)


def compare_with_saved(data: dict, saved: dict) -> None:
    validate(saved)
    if data["input_sha256_normalized_lf"] != saved["input_sha256_normalized_lf"]:
        raise ValueError("Input file checksums differ from saved reference")
    if data["fits"].keys() != saved["fits"].keys():
        raise ValueError("Reference and recomputed fit lists differ")
    for k, cur in data["fits"].items():
        ref = saved["fits"][k]
        for field in ("n", "dof", "vst_mode", "errors_2014_2015_2019_arcsec", "floor_arcsec", "decam_2014_stack_correlation"):
            if cur[field] != ref[field]:
                raise ValueError(f"{k}: reference mismatch for {field}")
        np.testing.assert_allclose(cur["chi2"], ref["chi2"], atol=0.01, rtol=0)
        for el_k in ("a", "e", "q", "i", "Om", "om", "M"):
            np.testing.assert_allclose(cur["barycentric"][el_k], ref["barycentric"][el_k], atol=0.0002, rtol=0)
        for key, sigma in cur["formal_sigma_barycentric"].items():
            np.testing.assert_allclose(sigma, ref["formal_sigma_barycentric"][key], rtol=0.005, atol=0)
        for label, residual in cur["season_residuals"].items():
            target = ref["season_residuals"][label]
            if residual["included"] != target["included"]:
                raise ValueError(f"{k}: inconsistent omission flag for {label}")
            for key in ("sep_2d_arcsec", "omc_east_north_arcsec"):
                np.testing.assert_allclose(residual[key], target[key], rtol=0, atol=0.002)
        for fit in (cur, ref):
            epoch = fit["follow_up_2027_X05"]
            if (epoch["station"], epoch["utc"]) != (FUTURE_SITE, FUTURE_UTC):
                raise ValueError(f"{k}: incorrect prediction site or time")
        for key, tol in (("ra_deg", 5e-6), ("dec_deg", 5e-6), ("sigma_major_minor_arcsec", 0.005)):
            np.testing.assert_allclose(cur["follow_up_2027_X05"][key], ref["follow_up_2027_X05"][key], rtol=0, atol=tol)
        for pred, expected in zip(cur.get("rubin_april2026_predictions", []), ref.get("rubin_april2026_predictions", []), strict=True):
            if (pred["utc"], pred["band"]) != (expected["utc"], expected["band"]):
                raise ValueError(f"{k}: inconsistent Rubin visit")
            for key in ("ra_deg", "dec_deg"):
                np.testing.assert_allclose(pred[key], expected[key], rtol=0, atol=5e-6)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    outputs = parser.add_mutually_exclusive_group()
    outputs.add_argument("--output", type=Path, help="Verify and write numerical report to a separate JSON path")
    outputs.add_argument("--write-reference", action="store_true", help="Update results_5opp_orbit.json in place")
    args = parser.parse_args()
    if args.output and args.output.resolve() == (HERE / REFERENCE_JSON).resolve():
        parser.error("Use --write-reference to replace the reference report")

    data = compute()
    validate(data)

    if args.write_reference:
        (HERE / REFERENCE_JSON).write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(f"Wrote reference report: {REFERENCE_JSON}")
    else:
        saved = json.loads((HERE / REFERENCE_JSON).read_text(encoding="utf-8"))
        compare_with_saved(data, saved)
        if args.output:
            args.output.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")
            print(f"Wrote output report: {args.output}")

    f = data["fits"]
    print("\nLeave-one-season-out prediction summary:")
    print(f"  2013+2014+Subaru -> 2015 CFHT: {f['add_2014_31']['season_residuals']['CFHT_2015']['sep_2d_arcsec']:.3f}\" (baseline: {f['baseline_29']['season_residuals']['CFHT_2015']['sep_2d_arcsec']:.3f}\")")
    print(f"  2013+2014+Subaru -> earlier VST centroid: {f['add_2014_31']['season_residuals']['VST_2019']['sep_2d_arcsec']:.3f}\" (baseline: {f['baseline_29']['season_residuals']['VST_2019']['sep_2d_arcsec']:.3f}\")")
    print(f"  All except 2014  -> 2014 early/late: {f['omit_2014_31']['season_residuals']['DECam_2014_early']['sep_2d_arcsec']:.3f}\" / {f['omit_2014_31']['season_residuals']['DECam_2014_late']['sep_2d_arcsec']:.3f}\"")
    print(f"  All except CFHT  -> 2015 CFHT (earlier/remeas VST): {f['omit_cfht_earlier_vst_32']['season_residuals']['CFHT_2015']['sep_2d_arcsec']:.3f}\" / {f['omit_cfht_remeasured_vst_32']['season_residuals']['CFHT_2015']['sep_2d_arcsec']:.3f}\"")
    print("All five-opposition orbit and leave-one-season-out checks passed.")


if __name__ == "__main__":
    main()
