#!/usr/bin/env python3
"""Refit CKB1301 from the DECam and HSC single exposures and predict omitted nights."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np
from astropy.time import Time
from astropy.utils import iers
import orbit_de440_8planet as o8

HERE = Path(__file__).resolve().parent
iers.conf.auto_download = False
FILES = ("astrometry.psv", "astrometry_T09_subaru_2019_2020.psv")
PRIMARY = "W84_T09_29"
CHECK = "pointlike_no_parent_24"
FUTURE = "2027-03-15T06:00:00Z"


def load_psvs(paths):
    obs = []
    for path in paths:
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
            if row["trkSub"] != "CKB1301" or (row["stn"] == "309") != ("K" in row["notes"]):
                raise ValueError(f"Check object and stacking flags in {path.name}")
            t = Time(row["obsTime"], format="isot", scale="utc")
            obs.append(dict(obs_time=row["obsTime"], obs_code=row["stn"],
                            jd_utc=float(t.jd), jd_tdb=float(t.tdb.jd),
                            ra_deg=float(row["ra"]), dec_deg=float(row["dec"]),
                            rms_ra=float(row["rmsRA"]), rms_dec=float(row["rmsDec"])))
    return sorted(obs, key=lambda x: x["jd_tdb"])


def predict(fit, ephem, obs):
    t = np.array([x["jd_tdb"] for x in obs])
    pos = np.array([o8.obs_bary_pos_de440(x["jd_utc"], x["obs_code"]) for x in obs])
    ra, dec, dist = o8.predict_obs_8planet(fit["rb0"], fit["vb0"], fit["epoch_jd_tdb"], t, pos, ephem)
    out = {}
    for x, a, d, r in zip(obs, ra, dec, dist):
        dx = (x["ra_deg"] - a) * math.cos(math.radians(x["dec_deg"])) * 3600.
        dy = (x["dec_deg"] - d) * 3600.
        out[x["obs_time"][:10]] = dict(ra_pred=a, dec_pred=d, delta_au=r,
                                       obs_minus_pred_ra_as=dx, obs_minus_pred_dec_as=dy,
                                       sep_2d_as=math.hypot(dx, dy))
    return out


def uncertainties(fit, ephem):
    """Central derivatives in Cartesian SSB coordinates for elements and sky plane."""
    ut = Time(FUTURE, scale="utc")
    observer = np.array([o8.obs_bary_pos_de440(ut.jd, "W84")])
    epoch = fit["epoch_jd_tdb"]
    state = np.r_[fit["rb0"], fit["vb0"]]
    keys = ("a", "e", "q", "i")
    def evaluate(y):
        elements = o8.state_to_kepler(y[:3], y[3:], epoch)["barycentric"]
        a, d, r = o8.predict_obs_8planet(y[:3], y[3:], epoch, np.array([ut.tdb.jd]), observer, ephem)
        return np.array([*(elements[k] for k in keys), a[0], d[0], r[0]])
    base = evaluate(state)
    steps = np.array([1.e-5] * 3 + [1.e-8] * 3)
    J = np.column_stack([(evaluate(state + v) - evaluate(state - v)) / (2 * h)
                         for h, v in zip(steps, np.diag(steps))])
    J[4] *= 3600 * math.cos(math.radians(base[5]))
    J[5] *= 3600
    cov = J @ fit["cov_cartesian_scaled"] @ J.T
    sigma = dict(zip(keys, np.sqrt(np.diag(cov)[:4]).tolist()))
    c = cov[4:6, 4:6]
    ev, vec = np.linalg.eigh(c)
    sky = dict(station="W84", utc=FUTURE, ra_deg=base[4], dec_deg=base[5], delta_au=base[6],
               sigma_east_north_arcsec=np.sqrt(np.diag(c)).tolist(),
               covariance_east_north_arcsec2=c.tolist(),
               sigma_major_minor_arcsec=np.sqrt(ev[::-1]).tolist(),
               pa_east_of_north_deg=math.degrees(math.atan2(*vec[:, 1])) % 180)
    return sigma, sky


def reference_sources(rows):
    """Match astrometry to the supplied source table before testing morphology."""
    with (HERE / "hsc_observations.csv").open(encoding="utf-8") as fp:
        catalog = list(csv.DictReader(fp))
    chosen = []
    for obs, src in zip(rows, catalog, strict=True):
        if obs["obs_time"][:10] != src["day"]:
            raise ValueError("HSC dates disagree")
        mid = (float(src["mjd_start"]) + float(src["mjd_end"])) / 2
        np.testing.assert_allclose(obs["jd_utc"], mid + 2400000.5, atol=1e-8, rtol=0)
        np.testing.assert_allclose([obs["ra_deg"], obs["dec_deg"]],
                                   [float(src["ra_gaia3_deg"]), float(src["dec_gaia3_deg"])],
                                   atol=5.1e-8, rtol=0)
        if int(src["parent_id"]) == 0 and float(src["extendedness"]) == 0:
            chosen.append(obs)
    if [x["obs_time"][:10] for x in chosen] != ["2020-01-01", "2020-01-03", "2020-01-22"]:
        raise ValueError("HSC morphology selection changed")
    return chosen


def compute():
    paths = [HERE / name for name in FILES]
    obs = load_psvs(paths)
    counts = Counter(x["obs_code"] for x in obs)
    if counts != {"W84": 21, "T09": 8} or len({x["obs_time"] for x in obs}) != 29:
        raise ValueError("Check counts or repeated observation times")
    decam = [x for x in obs if x["obs_code"] == "W84"]
    hsc = [x for x in obs if x["obs_code"] == "T09"]
    compact = reference_sources(hsc)
    selections = {PRIMARY: obs, CHECK: decam + compact}
    ephem = o8.DE440EphemerisTable()

    def fit(rows):
        return o8.fit_8planet_de440(rows, ephem)

    results = {}
    for key, rows in selections.items():
        f = fit(rows)
        report = dict(n=len(rows), chi2=f["chi2"], dof=f["dof"], reduced_chi2=f["red_chi2"],
                      barycentric=f["elements"]["barycentric"], fitted_times_utc=[x["obs_time"] for x in rows])
        report["formal_sigma_barycentric"], report["follow_up"] = uncertainties(f, ephem)
        if key == PRIMARY:
            residuals = np.column_stack((f["omc_ra_as"], f["omc_dec_as"]))
            report["heliocentric"] = f["elements"]["heliocentric"]
            report["residuals_east_north_arcsec"] = residuals.tolist()
            report["HSC_per_coordinate_rms_arcsec"] = float(np.sqrt(np.mean(residuals[-len(hsc):]**2)))
            state = dict(epoch_jd_tdb=f["epoch_jd_tdb"], r_au=f["rb0"].tolist(),
                         v_aud=f["vb0"].tolist(), cov_6x6_scaled_au_aud=f["cov_cartesian_scaled"].tolist())
        else:
            report["held_out_HSC"] = predict(f, ephem, [x for x in hsc if x not in compact])
        results[key] = report
        print(f"{key:26} a={report['barycentric']['a']:.6f}  chi2={f['chi2']:.4f}/{f['dof']}", flush=True)

    loo = {}
    for x in hsc:
        loo.update(predict(fit([v for v in obs if v is not x]), ephem, [x]))
    return dict(primary_model=PRIMARY, n_observations=len(obs), observatory_counts=dict(counts),
                arc_days_utc=obs[-1]["jd_utc"] - obs[0]["jd_utc"],
                psv_sha256_normalized_lf={p.name: hashlib.sha256(p.read_text(encoding="utf-8").encode()).hexdigest()
                                         for p in paths},
                primary_state_vector_ssb_icrf=state, fits=results,
                conventions="Osculating J2000 ecliptic elements in AU and degrees. Formal covariance scaled by chi2/dof.",
                leave_one_night_out_subaru=loo)


def validate(data):
    if data["primary_model"] != PRIMARY or data["observatory_counts"] != {"W84": 21, "T09": 8}:
        raise ValueError("Unexpected primary fit")
    if set(data["fits"]) != {PRIMARY, CHECK} or len(data["leave_one_night_out_subaru"]) != 8:
        raise ValueError("Incomplete fit or prediction set")
    np.testing.assert_allclose(data["arc_days_utc"], 2545.298175, rtol=0, atol=.00001)
    for k, n, chi, a in [(PRIMARY, 29, 54.8676, 46.80911), (CHECK, 24, 51.0853, 46.81458)]:
        f = data["fits"][k]
        if f["n"] != n or f["dof"] != 2*n - 6:
            raise ValueError("Check observation selection for " + k)
        np.testing.assert_allclose(f["chi2"], chi, rtol=0, atol=.01)
        np.testing.assert_allclose(f["barycentric"]["a"], a, rtol=0, atol=.0003)
    held = data["fits"][CHECK]["held_out_HSC"]
    if len(held) != 5 or max(x["sep_2d_as"] for x in held.values()) >= .103:
        raise ValueError("Check omitted HSC nights")
    f = data["fits"][PRIMARY]
    np.testing.assert_allclose([f["barycentric"][k] for k in ("e", "q", "i")],
                               [.246728, 35.25999, 29.481445], rtol=0, atol=.00003)
    sky = f["follow_up"]
    np.testing.assert_allclose([sky["ra_deg"], sky["dec_deg"]], [176.745104, 5.686510], rtol=0, atol=.00003)
    np.testing.assert_allclose(sky["sigma_major_minor_arcsec"][0], 10.67, rtol=0, atol=.1)


def compare(data, saved):
    validate(saved)
    if data["psv_sha256_normalized_lf"] != saved["psv_sha256_normalized_lf"]:
        raise ValueError("Input astrometry differs from the release")
    for key, f in data["fits"].items():
        ref = saved["fits"][key]
        if f["fitted_times_utc"] != ref["fitted_times_utc"]:
            raise ValueError(f"Observation selection changed for {key}")
        np.testing.assert_allclose(f["chi2"], ref["chi2"], rtol=0, atol=.01)
        for frame in (["barycentric", "heliocentric"] if key == PRIMARY else ["barycentric"]):
            cols = ["a", "e", "q", "i", "Om", "om", "M"]
            np.testing.assert_allclose([f[frame][k] for k in cols], [ref[frame][k] for k in cols],
                                       rtol=0, atol=.0003)
    for observations, expected in [(data["leave_one_night_out_subaru"], saved["leave_one_night_out_subaru"]),
                                   (data["fits"][CHECK]["held_out_HSC"], saved["fits"][CHECK]["held_out_HSC"])]:
        for day, h in observations.items():
            np.testing.assert_allclose(h["sep_2d_as"], expected[day]["sep_2d_as"], rtol=0, atol=.001)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write a separate numerical report")
    args = parser.parse_args()
    data = compute()
    validate(data)
    if args.output:
        args.output.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    else:
        compare(data, json.loads((HERE / "results_7yr_recovery.json").read_text(encoding="utf-8")))
    held = data["fits"][CHECK]["held_out_HSC"]
    for day, h in held.items():
        print(f"  {day}  omitted position offset {h['sep_2d_as']:.4f} arcsec")
    print("All orbit and omitted-night checks passed.")


if __name__ == "__main__":
    main()
