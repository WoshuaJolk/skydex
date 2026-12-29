---
id: decam-short-arc-tno-batch-2026
name: Five Archival DECam Short-Arc TNO Tracklets (2014-2021)
batch_count: 5
short_description: Five uncataloged 3-to-4-night DECam TNO tracklets (3.2-52.9 d,
  2014-2021) awaiting second-opposition recovery
claim: Five distinct, uncataloged moving trans-Neptunian objects (VR/r = 23.8-25.2)
  are verified across 3-4 archival CTIO/DECam (W84) observing nights spanning 3.2-52.9
  days (2014-2021), including one 52.9-day arc linking MPC ITF tracklet W84:Hw1e1YY;
  all are single-opposition arcs with unconstrained semi-major axes.
claim_type: catalog
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
moving: true
discoverer: Foudress (@foudress)
discovered_date: '2026-12-28'
viewer: solar-orbit
coords:
  ra_deg: 26.338083
  dec_deg: 0.969
  epoch_mjd: 59502.12738
viewer_data:
  dots:
  - - 209.749744
    - -11.997142
    - 44.5
  - - 309.534814
    - -19.739213
    - 36.8
  - - 26.338083
    - 0.969
    - 41.0
  - - 26.553146
    - -0.42366
    - 35.0
  - - 26.359223
    - -0.193094
    - 44.0
images:
  cutout: findings/assets/decam-short-arc-tno-batch-2026/dec_sa03_2021_r_ccd03.png
  cutout_label: DEC-SA03 · DECam r 2021-10-13..16 · 47-frame star-subtracted stack
    (Z=16.16)
  fov_arcsec: 32.3
  crosshair:
  - 0.5
  - 0.5
  cutouts:
  - src: findings/assets/decam-short-arc-tno-batch-2026/dec_sa01_2014_vr_ccd03.png
    label: DEC-SA01 · DECam VR (3 nights, 4.0 d, Z=7.68)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/decam-short-arc-tno-batch-2026/dec_sa02_2019_vr_ccd55.png
    label: DEC-SA02 · DECam VR (4 nights, 52.9 d, Z=7.46)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/decam-short-arc-tno-batch-2026/dec_sa03_2021_r_ccd03.png
    label: DEC-SA03 · DECam r (4 nights, 3.2 d, Z=16.16)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/decam-short-arc-tno-batch-2026/dec_sa04_2021_r_ccd49.png
    label: DEC-SA04 · DECam r (4 nights, 3.2 d, Z=12.13)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/decam-short-arc-tno-batch-2026/dec_sa05_2021_r_ccd43.png
    label: DEC-SA05 · DECam r (4 nights, 3.2 d, Z=7.62)
    crosshair:
    - 0.5
    - 0.5
reproduce:
  command: python3 findings/code/decam-short-arc-tno-batch-2026/check.py
  files:
  - path: findings/code/decam-short-arc-tno-batch-2026/catalog.csv
    label: Five-object DECam short-arc catalog
  - path: findings/code/decam-short-arc-tno-batch-2026/measurements.json
    label: Astrometry, kinematics, and stack metadata
  - path: findings/code/decam-short-arc-tno-batch-2026/controls.json
    label: Split A/B, reverse-velocity, static, and raw ori status
  - path: findings/code/decam-short-arc-tno-batch-2026/catalogs.json
    label: Same-day catalog cross-checks and exclusions
  - path: findings/code/decam-short-arc-tno-batch-2026/check.py
    label: Offline consistency verification script
  - path: findings/code/decam-short-arc-tno-batch-2026/README.md
    label: Provenance and reproduction notes
  data_inputs: Public NOIRLab DECam InstCal and raw ori exposures (W84, 2014-2021),
    MPCORB, MPC ITF, Gaia DR3, and JPL DE440s.
credit:
  observed_by: CTIO Blanco/DECam observing teams (NOIRLab public archive)
  measured_by: Foudress (@foudress), local Skydex pipeline
  found_by: Foudress (@foudress)
data:
  survey: DECam at CTIO Blanco 4 m (W84)
  release: Public NOIRLab DECam InstCal/raw ori exposures, 2014-2021
  usage_rules: Derived archival catalog and clean star-subtracted cutouts. No bulk
    FITS files.
known_check:
  date: '2026-12-29'
  sources:
  - MPCORB
  - MPC Distant
  - MPC ITF
  - JPL sb_ident
  - IMCCE SkyBoT
  - GCT
  - Giorgi
  - ATHEON
  - Skydex
  result: Zero kinematic matches across MPCORB (1.60M objects, DE440s), MPC Distant
    (10,376), JPL SBDB (10,447), MPC ITF (8.93M rows, 2026-12-23), live IMCCE SkyBoT
    (5/5 complete), live JPL sb_ident (TNO,CEN,TJN; 5/5 ok_no_match, complete=True),
    GCT (561), Giorgi Zenodo 25157200 (2,830), ATHEON Zenodo 25476979/25476980, skydex.org/llms.txt,
    and open GitHub PRs (0 open). Two passing main-belt asteroids within 60" (2002
    CX276, 2008 GE135) are excluded by dv > 26"/h.
reported_to: not yet
---

## Plain-language summary

This catalog groups five faint, moving outer-Solar-System objects found in public Dark Energy Camera images from 2014 to 2021. Each object is tracked across three to four observing nights spanning 3.2 to 52.9 days, and none matches any cataloged planet, asteroid, or public TNO list. Because single-season arcs cannot pin down full orbits, they are published together to aid archival or future second-opposition recovery.

## Introduction

Multi-night shift-and-stack searches of public DECam fields routinely detect faint trans-Neptunian objects (TNOs) without archival second oppositions. Here we consolidate five vetted, mutually distinct tracklets spanning 3-4 observing nights and 3.2-52.9 days into one reproducible catalog entry.

## Methods

Each object was re-stacked with per-night static-sky subtraction, empirical PSF matched filtering, sigma-clipped pixel rejection, alternating-half A/B splits, reverse-velocity controls, and static-sky nulls. For `DEC-SA01`, exposures were grouped by observing night across UTC midnight (`2014-04-30`, `05-01`, `05-04`) to retain all 8 frames; `DEC-SA02` was stacked along its prograde DE440s trajectory linking `2019-07-07..09` DECam CCD 55 to `W84:Hw1e1YY` (`RMS=0.1000"`). `DEC-SA03` through `DEC-SA05` used multi-night centroid-refined linear rates. All five entries were screened on 2026-12-29 UTC against local `MPCORB` (1.60M objects, DE440s), `MPC Distant`, `JPL SBDB`, the 8.93M-row `MPC ITF`, live `IMCCE SkyBoT` (5/5 complete), live `JPL sb_ident` (`TNO,CEN,TJN`, 5/5 `ok_no_match`), GCT (561), Giorgi (Zenodo 25157200), ATHEON (Zenodo 25476979/25476980), `skydex.org/llms.txt`, and open GitHub PRs. Two April-May 2019 self-duplicates were excluded before assembly: one 34.72-day pair matching our published 2-opposition discovery `fdr0002` (0.08"-0.27"), and one 34.80-day tracklet matching our published 4-opposition discovery `fdr0001`/`skydex-a` (2014-2021; joint DE440s fit `RMS=0.2582"`).

## Results

| ID | Epoch (UTC) | RA (deg) | Dec (deg) | Rate ("/h) | Band / mag | Nights (span) | Z (ctr / pk) | Split A / B | Rev-vel |
| :--- | :--- | ---: | ---: | :---: | :---: | :---: | :---: | :---: | ---: |
| DEC-SA01 | 2014-05-01 | 209.74974 | -11.99714 | -2.69, +0.98 | VR=24.73 | 3 (4.0 d) | 7.68 / 7.70 | 5.80 / 5.93 | -4.26 |
| DEC-SA02 | 2019-07-08 | 309.53481 | -19.73921 | -2.96, -0.82 | VR=23.76 | 4 (52.9 d) | 7.46 / 7.46 | 4.85 / 6.75 | -0.80 |
| DEC-SA03 | 2021-10-15 | 26.33808 | +0.96900 | -2.98, -0.98 | r=24.54 | 4 (3.2 d) | 16.16 / 16.16 | 11.63 / 11.04 | -0.62 |
| DEC-SA04 | 2021-10-15 | 26.55315 | -0.42366 | -2.80, -1.18 | r=24.95 | 4 (3.2 d) | 12.13 / 12.13 | 9.24 / 7.81 | -0.78 |
| DEC-SA05 | 2021-10-15 | 26.35922 | -0.19309 | -2.49, -1.11 | r=25.22 | 4 (3.2 d) | 7.62 / 7.62 | 4.95 / 6.54 | -0.70 |

All five cutouts peak on the central pixel (`peak_offset <= 0.27"`), show strong alternating-half splits (`A = 4.85-11.63`, `B = 5.93-11.04`), and vanish under static-sky stacking (`|static Z| <= 1.37`). Every observing night shows positive signal, including all three July 2019 nights of `DEC-SA02` (`Z = 2.54, 5.63, 7.44`) before linking to `W84:Hw1e1YY` (`2019-08-28T23:51..2019-08-29T04:28 UTC`, 1 CTIO night; 52.93 d total span). On `DEC-SA01`, the strongly negative reverse-velocity score (`-4.26`) arises from the 2-frame `2014-04-30` night (`0.83 h` baseline), where reverse-shifting aligns the moving source onto its own static-sky median dip (`-7.34`). `DEC-SA01` (3/3) passed local raw `ori` checks. Archival 2021 precovery of `DEC-SA02` across ~32% of its prograde line of variations (100 DECam `VR` exposures, median `m5=25.07`, plus CFHT `2021-07-08`) returned a clean null.

## Discussion

No semi-major axis or eccentricity locks are claimed; all five entries remain `status: candidate` single-opposition arcs pending independent second-opposition detections (e.g., Vera C. Rubin LSST or deep archival recovery). Raw `ori` exposures for `DEC-SA02` through `DEC-SA05` have not yet been retrieved and remain pending. This batch is not reported to the MPC (`reported_to: not yet`).
