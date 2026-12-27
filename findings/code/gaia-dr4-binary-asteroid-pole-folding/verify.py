#!/usr/bin/env python3
"""Offline deterministic verification of Gaia DR4 AstrometricSatellitePhysModel pole folding and wobble floor."""
import math
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

BASE = Path(__file__).resolve().parent
pm = pd.read_csv(BASE / "astrometric_satellite_phys_model_719.csv")
det = pd.read_csv(BASE / "astrometric_satellite_detections_1200.csv")

assert len(pm) == 719, len(pm)
assert pm["number_mp"].nunique() == 718
assert len(det) == 1200

poles = pm.dropna(subset=["pole_long", "pole_lat"]).copy()
assert len(poles) == 494, len(poles)

is_int = (np.isclose(poles["pole_long"], np.round(poles["pole_long"]), atol=1e-6) &
          np.isclose(poles["pole_lat"], np.round(poles["pole_lat"]), atol=1e-6))
damit = poles[is_int]
gaia_only = poles[~is_int]

n_pos_all = int((poles["pole_lat"] > 0).sum())
z_all = (n_pos_all - 0.5 * len(poles)) / math.sqrt(0.25 * len(poles))
n_pos_damit = int((damit["pole_lat"] > 0).sum())
n_pos_gaia = int((gaia_only["pole_lat"] > 0).sum())

abs_sin_damit = np.abs(np.sin(np.deg2rad(damit["pole_lat"].to_numpy())))
ks_d, ks_p = stats.kstest(abs_sin_damit, "uniform")

# Cross-match detections for wobble/diameter floor check
det_mp = det.groupby("number_mp", as_index=False).agg(
    radius=("radius", "median"),
    app_diam=("average_apparent_diam", "median"),
    wobble=("wobble_amplitude", "median"),
)
m = pm.merge(det_mp, on="number_mp", how="inner").dropna(subset=["k1", "app_diam", "wobble"])
m["ratio"] = m["wobble"] / m["app_diam"]
rho_wob, p_wob = stats.spearmanr(m["k1"], m["ratio"])

assert len(damit) == 252 and n_pos_damit == 132, (len(damit), n_pos_damit)
assert len(gaia_only) == 242 and n_pos_gaia == 242, (len(gaia_only), n_pos_gaia)
assert n_pos_all == 374 and abs(z_all - 11.43) < 0.05

print("=== Gaia DR4 Binary Asteroid Pole Folding & Wobble Floor — Verification PASSED ===")
print(f"Models: {len(pm)} ({pm['number_mp'].nunique()} unique MPs) | Solved poles: {len(poles)}")
print(f"Naive all poles >0:      {n_pos_all}/{len(poles)} ({100*n_pos_all/len(poles):.1f}%, z = +{z_all:.2f} sigma)")
print(f"Integer DAMIT poles >0:  {n_pos_damit}/{len(damit)} ({100*n_pos_damit/len(damit):.1f}%, median = {damit['pole_lat'].median():+.1f} deg)")
print(f"Gaia non-int poles >0:   {n_pos_gaia}/{len(gaia_only)} ({100*n_pos_gaia/len(gaia_only):.1f}%, min={gaia_only['pole_lat'].min():+.2f}, max={gaia_only['pole_lat'].max():+.2f}, median={gaia_only['pole_lat'].median():+.1f} deg)")
print(f"DAMIT <|sin(beta)|>:     {abs_sin_damit.mean():.4f} +/- {abs_sin_damit.std(ddof=1)/math.sqrt(len(abs_sin_damit)):.4f} (KS D={ks_d:.4f}, p={ks_p:.2e})")
print(f"Wobble/app_diam vs k1:   Spearman rho = {rho_wob:+.3f}, p = {p_wob:.2e} (N={len(m)})")
