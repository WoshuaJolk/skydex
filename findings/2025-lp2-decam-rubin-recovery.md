---
id: 2025-lp2-decam-rubin-recovery
name: "2025 LP2 — candidate recovery"
short_description: "Two telescopes trace a possible second season for an object beyond Neptune"
claim: "Four DECam positions and two Rubin alerts may extend the observed arc of 2025 LP2 from 109 to 400 days. A 43-position fit gives 0.098 arcsec RMS per coordinate."
claim_type: recovery
status: candidate
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Astrometry
moving: true
discoverer: "Anthony Keen (@Ktell123)"
discovered_date: "2026-12-29"
viewer: solar-orbit
coords:
  ra_deg: 321.7309526750814
  dec_deg: -10.992153743405312
  epoch_mjd: 61217.25607828558
identifiers:
  - "2025 LP2"
  - "K25L02P"
  - "Rubin diaSource 170644243878510851"
  - "Rubin diaSource 170648660066435139"
images:
  fov_arcsec: 7.5
  cutouts:
    - src: findings/assets/2025-lp2-decam-rubin-recovery/june1.webp
      label: "DECam r · 26 Jun 2026 06:08:45 UTC · used in fit"
      crosshair: [0.4136, 0.4679]
    - src: findings/assets/2025-lp2-decam-rubin-recovery/june2.webp
      label: "DECam r · 26 Jun 2026 06:50:24 UTC · motion check only"
      crosshair: [0.5864, 0.5321]
summary_rows:
  - label: "Candidate arc"
    value: "109 to 400 days"
    dim: "37 MPC + 4 DECam + 2 Rubin"
  - label: "Motion in 41.7 min"
    value: "1.41″ measured · 1.33″ predicted"
    dim: "0.21″ vector discrepancy"
  - label: "July prediction errors"
    value: "0.14″ and 0.32″"
    dim: "Both alerts withheld from refit"
viewer_data:
  el: {a: 46.64748, e: 0.10696582, i: 3.865916, node: 216.827146, peri: 106.997137, M0: 355.546213, n: 0.00309358318, epoch: 2460890.5}
  obs_jd: [2460831.799378609, 2460831.802927544, 2460831.8064795462, 2460831.8132422892, 2460831.8216393497, 2460835.834457485, 2460835.858497103, 2460836.820979105, 2460847.750064032, 2460847.7741977824, 2460847.7895110575, 2460847.8139813584, 2460857.8151583, 2460858.7241786467, 2460858.745689642, 2460874.7384071257, 2460874.7590650306, 2460875.8841829123, 2460875.893906882, 2460876.720496859, 2460877.652526106, 2460877.652966824, 2460878.5996064185, 2460878.6198563143, 2460879.6077189874, 2460879.642845978, 2460879.645182726, 2460880.742051256, 2460894.8664980223, 2460901.8396045947, 2460901.851679479, 2460901.8661109605, 2460901.8771629166, 2460915.6772640245, 2460921.753229081, 2460940.5040572616, 2460940.6020091367, 2460958.5991922966, 2461172.8571384815, 2461172.870719271, 2461217.7568790293, 2461230.7935168594, 2461231.7389247934]
credit:
  observed_by: "Vera C. Rubin Observatory (X05, original discovery observations and alerts). CTIO Blanco / DECam (W84), DESI Transients Survey, PI Palmese, programme 2025A-729671."
  measured_by: "Rubin for X05. Anthony Keen (PlanetHunt) with OpenAI Codex for the DECam measurements using Gaia DR3."
  found_by: "Anthony Keen (@Ktell123), PlanetHunt, with OpenAI Codex. Candidate linkage and archival recovery using OrbitSift and Kete."
data:
  survey: "Rubin via Fink and ALeRCE, DECam through NOIRLab, Gaia DR3, MPC and JPL"
  release: "Public Rubin alerts and MPC observations, public NOIRLab instcal frames released by 22 December 2026."
  usage_rules: "Public archive analysis. Both displayed images are DECam cutouts. The Rubin inputs are tabulated alert measurements."
known_check:
  date: "2026-12-29"
  sources:
    - "MPC get-obs and query-identifier, MPC Distant catalogue, JPL SBDB and Horizons, IMCCE SkyBoT"
    - "SkyDex findings, code and open PRs, Solar System Alert Linking, PyRoOrb Rubin Finds, Cerati tables, Rubin community"
    - "Fink, ALeRCE, Gaia DR3, arXiv and OpenAlex"
  result: "Known object 2025 LP2. MPC lists 37 observations ending 22 September 2025. No duplicate recovery found in the public checks. No claim of priority. Rubin PPDB, MPC unidentified observations and private or pending reports remain unchecked. Zenodo API unavailable."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/2025-lp2-decam-rubin-recovery/fit.py"
  files:
    - path: findings/code/2025-lp2-decam-rubin-recovery/inputs.json
      label: "MPC baseline, Rubin alerts, JPL seed, DECam measurements and exclusions"
    - path: findings/code/2025-lp2-decam-rubin-recovery/fit.py
      label: "N-body orbit, withheld nights and signed residuals"
    - path: findings/code/2025-lp2-decam-rubin-recovery/measure.py
      label: "DECam frames, Gaia registration and forced photometry"
    - path: findings/code/2025-lp2-decam-rubin-recovery/motion.py
      label: "June motion, stellar profile and April comparison"
    - path: findings/code/2025-lp2-decam-rubin-recovery/README.md
      label: "Reproduction steps, selection and checks"
  data_inputs: "MPC 2025 LP2 observations as of 29 December 2026. Rubin alerts by diaSource ID. NOIRLab public archive file identifiers and HDUs in measure.py. Gaia DR3 cones and SPICE kernels as documented."
---

## Plain-language summary

Two faint points recorded by Rubin in July 2026 may be a second season of sightings of 2025 LP2, an object beyond Neptune. Images from another telescope in Chile show a source moving close to its predicted path, including a shift visible in two exposures taken 42 minutes apart.

## Introduction

The Minor Planet Center (MPC) lists 37 Rubin positions from 5 June to 22 September 2025. We tested whether a single orbit could also explain two July alerts and observations in the intervening months.

## Methods

We searched public Rubin alerts with [OrbitSift](https://github.com/gioelecerati/orbitsift), then used the resulting orbit to locate DECam exposures. Of 12 frames inspected, one missed the usable detector and four passed a retrospective signal-to-noise and image-width screen. We measured positions against Gaia DR3, fitted an independent N-body model with [Kete](https://dahlend.github.io/kete/api/fitting.html) and checked for stationary sources on other dates.

## Results

On 26 June 2026, registering the DECam frames against 36 stars gave a shift of 1.41″ versus 1.33″ predicted, with a formal 0.14″ uncertainty along the predicted direction. The displacement vectors differed by 0.21″, mostly in declination. With both June frames withheld, the signed observed-minus-calculated offsets from the Gaia-calibrated centroids were as follows.

| UTC midpoint | ΔRA cos Dec | ΔDec | Separation |
| --- | ---: | ---: | ---: |
| 06:08:45 | +0.104″ | +0.019″ | 0.106″ |
| 06:50:24 | +0.102″ | −0.164″ | 0.193″ |

The 43-position fit gives 0.098″ RMS per coordinate. Adding the four DECam positions to the MPC arc reduced the errors for the two withheld July alerts from 1.89″ and 1.72″ to 0.14″ and 0.32″.

## Discussion

The July alerts guided the image search, so these are retrospective tests. We excluded the weaker June exposure from the main fit and found that omitting a narrow May image changed the larger July error to 0.33″. A separately measured observation on a further night would test this candidate recovery, which remains outside the MPC record.
