---
parent: roman-1400-xmm-lss-tnos
id: vg39-4391-day-arc
title: Archival images may extend the observation arc of 2025 VG39 to 12 years
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-27'
summary: Roman source R1400-K004 appears to be the known trans-Neptunian object 2025 VG39. DECam images from December 2014 to 2018 support the link and extend the candidate observation arc to 4,391 days.
images:
  cutout: findings/followups/roman-1400-xmm-lss-tnos/assets/vg39-4391-day-arc/roman.webp
  crosshair: false
  fov_arcsec: 26.2
  cutout_label: Four Roman WFI exposures on 23 December 2026. Brackets follow R1400-K004. North is up and east is left.
  figure: findings/followups/roman-1400-xmm-lss-tnos/assets/vg39-4391-day-arc/paired.webp
  figure_caption: Eleven Dark Energy Survey fields stacked at the predicted positions, alternating with the same sky on other dates. Only two pairs use the same filter. The brackets mark the predicted center. North is up and east is left.
evidence:
- label: Observation arc
  value: 17 December 2014 to 25 December 2026, spanning 4,391.18 days.
- label: Early DECam dates
  value: Positive flux on all six 2014–15 validation nights and five of six additional nights.
- label: Same sky on other dates
  value: The difference score was 8.73 versus a maximum of 4.55 on 2,403 comparison paths.
- label: Orbit estimate
  value: Heliocentric semimajor axis 54.20 au and perihelion distance 35.94 au at MJD 61200 TDB.
reproduce:
  command: python3 -B findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/replay.py
  files:
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/METHODS.md
    label: Methods and limitations
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/README.md
    label: Summary, results and full reconstruction
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/archive.csv
    label: DES image retrieval and hashes
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/astrometry.csv
    label: 41 catalog directions
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/final_chips.csv
    label: All 94 imaging records
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/raw.py
    label: Recover the 24 DES measurements and translated paths
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/replay.py
    label: Offline replay and numerical checks
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/scoring.py
    label: Search and withheld date checks
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/accuracy.py
    label: accuracy.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/all94.csv
    label: all94.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/all94.py
    label: all94.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/blink.py
    label: blink.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/audit/check-result.json
    label: audit/check-result.json
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/profiles/check-targets.csv
    label: profiles/check-targets.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/profiles/check.csv
    label: profiles/check.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/compact.py
    label: compact.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/audit/controls_check.csv
    label: audit/controls_check.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/audit/controls_new.csv
    label: audit/controls_new.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/audit/controls_repeat.csv
    label: audit/controls_repeat.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/audit/controls_train.csv
    label: audit/controls_train.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/dynamics.py
    label: dynamics.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/exposures.csv
    label: exposures.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/wfi_data/exposures.csv
    label: wfi_data/exposures.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/forecast/extension.csv
    label: forecast/extension.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/forecast/extra_refined.csv
    label: forecast/extra_refined.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/audit/extra_results.csv
    label: audit/extra_results.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/final_fit.csv
    label: final_fit.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/final_heliocentric.csv
    label: final_heliocentric.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/final_stats.csv
    label: final_stats.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/forecasts.py
    label: forecasts.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/gm.csv
    label: gm.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/literature.csv
    label: literature.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/forecast/models.csv
    label: forecast/models.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/mpc_check.csv
    label: mpc_check.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/mpc_receipts.csv
    label: mpc_receipts.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/native.py
    label: native.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/profiles/new-targets.csv
    label: profiles/new-targets.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/profiles/new.csv
    label: profiles/new.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/visual/paired_stats.csv
    label: visual/paired_stats.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/visual/pairs.csv
    label: visual/pairs.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/patch-00.csv
    label: patch-00.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/patch-20.csv
    label: patch-20.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/patch-40.csv
    label: patch-40.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/patch-60.csv
    label: patch-60.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/patch-80.csv
    label: patch-80.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/audit/plan.txt
    label: audit/plan.txt
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/planets.csv
    label: planets.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/pre_heliocentric.csv
    label: pre_heliocentric.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/forecast/predictions.csv
    label: forecast/predictions.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/projection-00.csv
    label: projection-00.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/projection-20.csv
    label: projection-20.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/projection-40.csv
    label: projection-40.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/projection-60.csv
    label: projection-60.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/projection-80.csv
    label: projection-80.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/psf-00.csv
    label: psf-00.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/psf-20.csv
    label: psf-20.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/psf-40.csv
    label: psf-40.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/psf-60.csv
    label: psf-60.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/psf-80.csv
    label: psf-80.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/published.csv
    label: published.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/forecast/queue.csv
    label: forecast/queue.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/refit.py
    label: refit.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/profiles/repeat-targets.csv
    label: profiles/repeat-targets.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/profiles/repeat.csv
    label: profiles/repeat.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/requirements.txt
    label: requirements.txt
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/roman.csv
    label: roman.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/rubin-ranges.csv
    label: rubin-ranges.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/rubin-visits.csv
    label: rubin-visits.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/rubin.csv
    label: rubin.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/samefield.py
    label: samefield.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/seed.json
    label: seed.json
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/sensitivity.py
    label: sensitivity.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/stars.csv
    label: stars.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/sun_61200.csv
    label: sun_61200.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/audit/train-lock.json
    label: audit/train-lock.json
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/audit/train-result.json
    label: audit/train-result.json
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/profiles/train-targets.csv
    label: profiles/train-targets.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/profiles/train.csv
    label: profiles/train.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/vg39-obs80.csv
    label: vg39-obs80.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/wfi_gallery.py
    label: wfi_gallery.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/wfi_source.py
    label: wfi_source.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-4391-day-arc/wfi_transform.py
    label: wfi_transform.py
  data_inputs: Public Dark Energy Survey and DECam images, VST OmegaCAM, Roman WFI program 1400, MPC observations, public Rubin alerts, Gaia DR3 and JPL DE440s.
---

[The Roman XMM-LSS catalog by @lbillings-pixel with Claude](https://skydex.org/roman-1400-xmm-lss-tnos) proposed that R1400-K004 is 2025 VG39, a known trans-Neptunian object. The [JPL orbit I checked](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2025%20VG39&full-prec=true) used observations spanning 38 days. Its prediction missed the Roman positions by about 36 arcseconds.

**The earliest candidate image is from 17 December 2014.** I started with an orbit fitted to 2023–26 data. Its unadjusted path failed in earlier Dark Energy Survey images. Of 21 nearby trajectories tested on eight nights in 2016–18, one gave positive flux on every night. Its score of 8.67 exceeded the largest absolute score of 5.41 across 2,440 shifted paths, each searched over the same 21 trajectories.

I kept that trajectory fixed for the remaining tests.

| Test | Positive nights | Score | Strongest comparison |
| --- | --- | --- | --- |
| Six earlier nights in 2014–15 | 6 of 6 | 8.26 | 4.13 |
| Six additional nights | 5 of 6 | 5.84 | 4.21 |

Each test used 2,776 overlapping comparison paths. The scores cannot be read as Gaussian significance. An alternative aperture measurement on the additional nights scored 4.15, below the strongest comparison of 4.41. Four more exposures repeated dates already tested.

**The combined orbit spans 4,391 days of observations.** The fit uses 41 catalog positions and 93 image patches from DECam and VST. I excluded one noisy patch from the fit but kept it in the detection tests. Restoring it shifted the semimajor axis by only 0.0003 au.

At the same epoch as the JPL solution, the estimated semimajor axis changes from 52.10 to 54.20 au and perihelion distance from 38.09 to 35.94 au. An independent astrometric review is still needed before adopting the earlier observations.

Analysis by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).
