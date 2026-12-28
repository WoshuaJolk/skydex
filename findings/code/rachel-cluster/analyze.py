#!/usr/bin/env python3
"""Self-contained verification script for Rachel (GDR4 J0432+5435).
Reproduces core astrometry, parallax distance, radial velocity, and null-control checks from attached Gaia DR4 tables."""
import json
import pathlib
import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
core = pd.read_csv(HERE / "members.csv")
res = json.loads((HERE / "results.json").read_text())

def wmean_chi2(v, e):
    ok = np.isfinite(v) & np.isfinite(e) & (e > 0)
    v, e = v[ok], e[ok]
    w = 1.0 / (e ** 2)
    mu = float(np.sum(w * v) / np.sum(w))
    emu = float(1.0 / np.sqrt(np.sum(w)))
    c2r = float(np.sum(((v - mu) / e) ** 2) / (len(v) - 1))
    return mu, emu, c2r

pmra, e_ra, c2_ra = wmean_chi2(core["pmra"].values, core["pmra_error"].values)
pmdec, e_de, c2_de = wmean_chi2(core["pmdec"].values, core["pmdec_error"].values)
plx, e_plx, c2_plx = wmean_chi2(core["plx_corr"].values, core["parallax_error"].values)
rvs = core.dropna(subset=["radial_velocity"])

print(f"Rachel (GDR4 J0432+5435) — {len(core)} core Gaia DR4 members (r <= 1.5', dPM <= 0.25 mas/yr)")
print(f"  Core PM:       pmra={pmra:+.4f} +/- {e_ra:.4f}, pmdec={pmdec:+.4f} +/- {e_de:.4f} mas/yr")
print(f"  Core parallax: {plx:+.4f} +/- {e_plx:.4f} mas ({plx/e_plx:.1f} sigma, chi2_red={c2_plx:.2f}, d={1.0/plx:.2f} kpc)")
print(f"  Gaia DR4 RVs:  N={len(rvs)}")
for _, r in rvs.iterrows():
    print(f"    source_id={int(r['source_id'])} G={r['phot_g_mean_mag']:.2f} RV={r['radial_velocity']:.2f} +/- {r['radial_velocity_error']:.2f} km/s (logg={r['logg']:.2f}, A_G={r['ag']:.2f})")
ring = res["killer_tests"]["dust_window_and_pm_ring_test"]["pm_ring_controls_8_offset"]
n2 = res["killer_tests"]["independent_nulls_200x"]
print(f"  8-Offset PM Ring: TARGET={ring[0]['z']:+.2f} sigma vs 8 controls [{min(x['z'] for x in ring[1:]):+.2f}, {max(x['z'] for x in ring[1:]):+.2f}]")
print(f"  200x Vel-Shuffle: N={n2['n_obs']} vs {n2['vel_shuffle']['mean']:.2f} +/- {n2['vel_shuffle']['std']:.2f} (Z={n2['vel_shuffle']['z']:+.2f})")
print(f"  200x Shift-Aper:  N={n2['n_obs']} vs {n2['shift_aper']['mean']:.2f} +/- {n2['shift_aper']['std']:.2f} (Z={n2['shift_aper']['z']:+.2f})")
