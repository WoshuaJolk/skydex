"""Measure the velocity of the star in each phase bin of the Gaia spectra. Run: python3 check_spectra.py (needs numpy)
The spectrum of a bright reference star (model_star) is shifted until it fits each bin best; the motion on the 555-day orbit is already removed."""
import csv, os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
read = lambda n: list(csv.DictReader(open(os.path.join(here, n))))
mean = read("gaia_spectrum_mean.csv")
wave = np.array([float(r["wavelength_nm"]) for r in mean]); model = np.array([float(r["model_star"]) for r in mean])
rows = read("gaia_spectra_by_phase.csv"); v = np.arange(-80, 80.1, 0.5)
for b in sorted({int(r["phase_bin"]) for r in rows}):
    q = [r for r in rows if int(r["phase_bin"]) == b]
    w, f, e = (np.array([float(r[k]) for r in q]) for k in ("wavelength_nm", "flux", "flux_error"))
    k = (w > 847.8) & (w < 868.2)
    chi = np.array([np.sum(((f - np.interp(w, wave * (1 + x / 299792.458), model)) / e)[k] ** 2) for x in v])
    ok = v[chi < chi.min() + 1]
    print(f"phase {float(q[0]['mean_phase']):.2f}  {q[0]['spectra']:>2} spectra  measured {v[chi.argmin()]:6.1f} (+/- {max((ok.max() - ok.min()) / 2, 0.5):.1f}) km/s   orbit {float(q[0]['orbit_velocity_km_s']):6.1f}")
