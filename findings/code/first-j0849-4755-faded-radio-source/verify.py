#!/usr/bin/env python3
"""Recompute every number quoted for FIRST J0849+4755 (standard library only)."""
import csv, math
from pathlib import Path

HERE = Path(__file__).parent
rows = {r["survey"]: r for r in csv.DictReader((HERE / "measurements.csv").open())}
flux = {k: (float(r["flux_mjy"]), float(r["error_mjy"])) for k, r in rows.items()}

# Fade at (nearly) the same frequency: FIRST 1.4 GHz to RACS-mid 1.3675 GHz.
f, ef = flux["FIRST"]
r, er = flux["RACS-mid"]
print(f"RACS-mid / FIRST = {r / f:.2f}; fade factor {f / r:.1f} "
      f"({f / (r + er):.1f} to {f / (r - er):.1f} at 1 sigma, > {f / (r + 3 * er):.1f} at 3 sigma)")

# Control: other compact, isolated FIRST sources within 1.3 degrees, same two surveys.
near = [x for x in csv.DictReader((HERE / "neighbours.csv").open()) if float(x["separation_deg"]) > 0.002]
ratio = sorted(float(x["racs_mid_total_mjy"]) / float(x["first_peak_mjy"]) for x in near if x["racs_mid_total_mjy"])
print(f"Neighbours: {len(near)}, missing from RACS-mid: {len(near) - len(ratio)}, "
      f"ratio median {ratio[len(ratio) // 2]:.2f}, range {ratio[0]:.2f} to {ratio[-1]:.2f}")

# What the 1997 source would give at 3 GHz if it had stayed constant.
print(f"Expected at 3 GHz with alpha = -0.7: {f * (3 / 1.4) ** -0.7:.2f} mJy")
v = [flux[k] for k in flux if k.startswith("VLASS")]
w = [1 / e**2 for _, e in v]
mean = sum(x * y for (x, _), y in zip(v, w)) / sum(w)
print(f"VLASS weighted mean {mean:.2f} +/- {sum(w) ** -0.5:.2f} mJy")

# Luminosity: flat LCDM, H0 = 67.7, Om = 0.31, z from SDSS plate 764, MJD 52238, fibre 348.
z, h0, om, c = 0.092356, 67.7, 0.31, 299792.458
n = 10000
integral = sum(1 / math.sqrt(om * (1 + z * (i + 0.5) / n) ** 3 + 1 - om) for i in range(n)) * z / n
dl = (1 + z) * c / h0 * integral
cm = dl * 3.0857e24
lum = 4 * math.pi * cm**2 * f * 1e-26 / (1 + z)
print(f"Luminosity distance {dl:.0f} Mpc; 1997 luminosity {lum:.2g} erg/s/Hz at 1.4 GHz (flat spectrum)")
print(f"Star formation needed to explain it: {6.35e-29 * lum:.0f} Msun/yr (Murphy et al. 2011)")

# The faint emission left over: scale the extended 144 MHz emission to 1.4 GHz.
print(f"LoTSS emission scaled to 1.4 GHz with alpha = -0.7: {flux['LoTSS DR3'][0] * (1.4 / 0.144) ** -0.7:.2f} mJy")
print(f"[N II] / H-alpha = {75.2 / 122.1:.2f} (SDSS pipeline line fluxes)")
