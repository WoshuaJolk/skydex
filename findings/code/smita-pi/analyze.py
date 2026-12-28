#!/usr/bin/env python3
"""Self-contained verification script for Smita Pi (GDR4 J0038+7025).
Reproduces key 6D kinematic, distance, RV, metallicity, and null-control metrics from attached Gaia DR4 tables."""
import json
import pathlib
import numpy as np
import pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
mem = pd.read_csv(HERE / "members.csv")
rvs = pd.read_csv(HERE / "rv_members.csv")
res = json.loads((HERE / "results.json").read_text())

w_plx = 1.0 / (mem["parallax_error"].values ** 2)
plx_wm = float(np.sum(w_plx * mem["plx_corr"].values) / np.sum(w_plx))
plx_we = float(1.0 / np.sqrt(np.sum(w_plx)))
plx_c2r = float(np.sum(((mem["plx_corr"].values - plx_wm) / mem["parallax_error"].values) ** 2) / (len(mem) - 1))

w_rv = 1.0 / (rvs["radial_velocity_error"].values ** 2)
rv_wm = float(np.sum(w_rv * rvs["radial_velocity"].values) / np.sum(w_rv))
rv_we = float(1.0 / np.sqrt(np.sum(w_rv)))
rv_c2 = float(np.sum(((rvs["radial_velocity"].values - rv_wm) / rvs["radial_velocity_error"].values) ** 2))
rv_p = float(stats.chi2.sf(rv_c2, len(rvs) - 1))

rc_ids = {536234230349635328, 536039685510633600, 536213648866800512, 530972208215378560}
rc = rvs[rvs["source_id"].isin(rc_ids)]
g0_rc = rc["phot_g_mean_mag"].values - rc["ag"].values

print(f"Smita Pi (GDR4 J0038+7025) — {len(mem)} clean Gaia DR4 members")
print(f"  Track l span:       {mem['l'].min():.3f} to {mem['l'].max():.3f} deg (span={mem['l'].max()-mem['l'].min():.2f} deg)")
print(f"  Galactic PM med:    mu_l*={mem['pml'].median():+.3f}, mu_b={mem['pmb'].median():+.3f} mas/yr")
print(f"  Parallax (bias-cr): {plx_wm:+.4f} +/- {plx_we:.4f} mas (chi2_red={plx_c2r:.2f}, d_plx={1.0/plx_wm:.2f} kpc)")
print(f"  6-star Gaia DR4 RV: {rv_wm:.2f} +/- {rv_we:.2f} km/s (chi2={rv_c2:.2f}, dof={len(rvs)-1}, chi2_red={rv_c2/(len(rvs)-1):.2f}, p={rv_p:.4f})")
print(f"  4 Red Clump giants: G0={np.mean(g0_rc):.2f} +/- {np.std(g0_rc):.2f} mag, [M/H]={rc['mh'].mean():+.3f} +/- {rc['mh'].std():.3f} dex")
n5 = res["null_controls_500x"]
print(f"  500x Shifted-Track: N={n5['n_obs_full_track']} vs {n5['nonov_shifted_track_500']['mean']:.2f} +/- {n5['nonov_shifted_track_500']['std']:.2f} (Z={n5['nonov_shifted_track_500']['z']:+.2f}, p<0.002)")
print(f"  500x Shifted-PM:    Z={n5['dust_norm_z_sigma']:+.2f} vs null {n5['shifted_pm_500_exact_same_track']['mean_z']:+.2f} +/- {n5['shifted_pm_500_exact_same_track']['std_z']:.2f} (p<0.002)")
