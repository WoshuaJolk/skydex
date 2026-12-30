---
parent: gaia-false-quasar-redshift-stars
id: j0838-balmer-timing
title: A 126.63-minute eclipse candidate near J0838-5943 and a reversal in its Hβ wings
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-30'
summary: TESS finds recurring dips near the cataclysmic variable Gaia DR4 5302515565071142400. The red wing of Hβ is stronger in one SDSS exposure and the blue wing in the other. Does the switch repeat with the dips?
images:
  fov_arcsec: 45
  figure_caption: Five TESS sectors folded in two-minute bins. Coloured bands show the two SDSS exposure windows. Grey marks the dip at half depth. Below are the continuum-subtracted hydrogen lines.
  figure: findings/followups/gaia-false-quasar-redshift-stars/assets/j0838-balmer-timing/profiles.webp
evidence:
- label: TIC 808364853
  value: 126.6293746 min in a joint fit to ten TESS sectors. The dip spans 8.34 min at half depth.
- label: SDSS 96248576
  value: Hβ wing imbalance changes from +0.116 to −0.145 at phases 0.257 and 0.868.
reproduce:
  command: python3 findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/check.py
  data_inputs: Attached spectra and photometry. Python 3 with NumPy, SciPy, Astropy, Matplotlib and Pillow. Run timing.py for the sector searches.
  files:
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/5302_s10.csv
    label: TESS sector 10 photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/5302_s35.csv
    label: TESS sector 35 photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/5302_s36.csv
    label: TESS sector 36 photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/5302_s37.csv
    label: TESS sector 37 photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/5302_s62.csv
    label: TESS sector 62 photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/5302_s63.csv
    label: TESS sector 63 photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/5302_s64.csv
    label: TESS sector 64 photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/5302_s8.csv
    label: TESS sector 8 photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/5302_s89.csv
    label: TESS sector 89 photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/5302_s9.csv
    label: TESS sector 9 photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/5302_s90.csv
    label: TESS sector 90 photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/check.py
    label: Repeat the wing measurements and Gaia checks
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/epochs.csv
    label: SDSS times and offsets from the predicted dip
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/gaia.csv
    label: Gaia G visits and available colours
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/pixels.csv
    label: TESS difference maps for the five fastest sectors
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/plot.py
    label: Draw the comparison figure
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/README.md
    label: Sources, reduction and timing details
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/spectra.csv
    label: Balmer line samples, pixel weights and flags
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/j0838-balmer-timing/timing.py
    label: Search the TESS sectors and test cycle counts
---

## Findings

I find an **8.3-minute dip every 126.63 minutes** near J0838−5943 (Gaia DR4 5302515565071142400, TIC 808364853). Haden Wasserbaech included this star in the parent sample. Both SDSS spectra already classify it as a cataclysmic variable. The new question is whether we can see different sides of an accretion disc brighten as the system turns.

**The stronger wing changes sides.** I measured the excess light on the red and blue sides of Hβ out to 1,250 km/s. Dividing their difference by their sum gives positive values for a stronger red wing. Phase zero is the predicted centre of the TESS dip.

| SDSS date (UTC) | Phase | Time from dip | Hβ imbalance | Hα imbalance |
| --- | ---: | ---: | ---: | ---: |
| 2024 March 6 | 0.257 | +32.49 min | +0.116 ± 0.050 | +0.182 ± 0.044 |
| 2024 March 7 | 0.868 | −16.72 min | −0.145 ± 0.048 | −0.031 ± 0.039 |

The Hβ change is 3.8 times its formal error. It keeps the same direction in four velocity windows and when I move the dividing velocity by up to 200 km/s either way. Even allowing both peaks to shift together, letting their relative heights change improves the Hβ fit by 16.8 in chi-square. Hα loses its red excess but ends close to balance.

**Where is the dip?** Ten of eleven TESS sectors have their strongest box-shaped signal near this period. Sector 8 differs. In the five fastest sectors the strongest fading pixel lies 0.28 to 0.66 pixel from the target. A neighbour 9.8 arcsec away falls within one TESS pixel. The nine Gaia visits within 8.34 minutes of the predicted centre are 0.50 mag fainter at the median than the other 79. None falls within the narrower half-depth window, and one deep fade arrives 21.5 minutes early. The source assignment remains open.

I used BJD TDB 2460042.556358 + 0.08793706569 × cycle number. The five fastest sectors alone give nearly the same exposure phases. Each spectrum averages 0.118 cycle, outside the dip. Two nights cannot separate a repeating pattern from a change in accretion between nights. Spectra around phases 0.26 and 0.87 on successive cycles, together with resolved photometry through minimum, could test both the reversal and the source of the dip.
