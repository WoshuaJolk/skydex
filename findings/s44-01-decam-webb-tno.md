---
id: s44-01-decam-webb-tno
name: A trans-Neptunian candidate tracked for 834 days with DECam and Webb
short_description: S44-01 crossed a crowded field near the Galactic center. The fitted distance is about 40 au.
claim: Forty DECam positions from 2024 and 2025 and four Webb positions from September 2026 fit a single trans-Neptunian orbit with no close nominal catalog match in the checks performed.
claim_type: new discovery
kind: trans-Neptunian object candidate
uat:
- Trans-Neptunian objects
moving: true
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: findings/assets/s44-01-decam-webb-tno/webb1.6.webp
  cutout_label: Webb NIRCam F212N on 14 September 2026. The orange ticks follow the measured source across four exposures in 22.9 minutes. The 1.6″ field stays fixed on the sky, north up and east left. Brightness is stretched and smoothed. Dark patches mark unusable pixels.
  crosshair: false
  fov_arcsec: 1.6
  figure: findings/assets/s44-01-decam-webb-tno/seasons.webp
  figure_caption: Six DECam r-band difference images. The top left pair is from an independent observing program. Each 15″ field is centered on the tested position. The July 2024 center includes an offset selected from that season. Blue-white marks positive light and brown marks negative residuals.
coords:
  ra_deg: 265.28371808554965
  dec_deg: -29.72862888114014
  epoch_mjd: 60463.16942281854
identifiers:
- S44-01
summary_rows:
- label: Observation arc
  value: 834.04 days
- label: Barycentric distance
  value: 40.18 au
- label: Semimajor axis
  value: 40.25 au
- label: Median r magnitude
  value: '22.4'
reproduce:
  command: python3 -B findings/code/s44-01-decam-webb-tno/verify.py
  data_inputs: Included astrometry, control scores and DE440s samples. The README explains how to retrieve DECam and Webb images and repeat the search.
  files:
  - path: findings/code/s44-01-decam-webb-tno/README.md
    label: Methods, tests, limitations and archive reconstruction
  - path: findings/code/s44-01-decam-webb-tno/astrometry.csv
    label: Forty ground positions with W84 observer vectors
  - path: findings/code/s44-01-decam-webb-tno/astrometry.psv
    label: Provisional astrometry in ADES format
  - path: findings/code/s44-01-decam-webb-tno/gridnative1.csv
    label: Native-image comparison of 1,083 forward-motion peaks
  - path: findings/code/s44-01-decam-webb-tno/ground-ties.csv
    label: Gaia DR3 reference-star offsets in all 40 DECam images
  - path: findings/code/s44-01-decam-webb-tno/rebuild.py
    label: DECam reconstruction from archived images
  - path: findings/code/s44-01-decam-webb-tno/recovery.csv
    label: Provisional 2027 positions and formal uncertainties for W84
  - path: findings/code/s44-01-decam-webb-tno/space.csv
    label: Four Webb positions and spacecraft vectors
  - path: findings/code/s44-01-decam-webb-tno/spacecheck.py
    label: Repeat the Webb and Gaia analysis
  - path: findings/code/s44-01-decam-webb-tno/verify.py
    label: Offline orbit refit and control tests
  - path: findings/code/s44-01-decam-webb-tno/DE440.csv
    label: DE440.csv
  - path: findings/code/s44-01-decam-webb-tno/absolute44.csv
    label: absolute44.csv
  - path: findings/code/s44-01-decam-webb-tno/accepted-1.csv
    label: accepted-1.csv
  - path: findings/code/s44-01-decam-webb-tno/accepted1.csv
    label: accepted1.csv
  - path: findings/code/s44-01-decam-webb-tno/additional1.csv
    label: additional1.csv
  - path: findings/code/s44-01-decam-webb-tno/all.csv
    label: all.csv
  - path: findings/code/s44-01-decam-webb-tno/archives.csv
    label: archives.csv
  - path: findings/code/s44-01-decam-webb-tno/choices.csv
    label: choices.csv
  - path: findings/code/s44-01-decam-webb-tno/confirm.py
    label: confirm.py
  - path: findings/code/s44-01-decam-webb-tno/core-cov.csv
    label: core-cov.csv
  - path: findings/code/s44-01-decam-webb-tno/dated.py
    label: dated.py
  - path: findings/code/s44-01-decam-webb-tno/defsus.csv
    label: defsus.csv
  - path: findings/code/s44-01-decam-webb-tno/detect.py
    label: detect.py
  - path: findings/code/s44-01-decam-webb-tno/early-grid.csv
    label: early-grid.csv
  - path: findings/code/s44-01-decam-webb-tno/early-r-peaks.csv
    label: early-r-peaks.csv
  - path: findings/code/s44-01-decam-webb-tno/early-z-held.csv
    label: early-z-held.csv
  - path: findings/code/s44-01-decam-webb-tno/engine.cpp
    label: engine.cpp
  - path: findings/code/s44-01-decam-webb-tno/ext2024-alt.csv
    label: ext2024-alt.csv
  - path: findings/code/s44-01-decam-webb-tno/ext2024-sc.csv
    label: ext2024-sc.csv
  - path: findings/code/s44-01-decam-webb-tno/exterior.csv
    label: exterior.csv
  - path: findings/code/s44-01-decam-webb-tno/fastfit.py
    label: fastfit.py
  - path: findings/code/s44-01-decam-webb-tno/fastlink.py
    label: fastlink.py
  - path: findings/code/s44-01-decam-webb-tno/figures.py
    label: figures.py
  - path: findings/code/s44-01-decam-webb-tno/find_sources.py
    label: find_sources.py
  - path: findings/code/s44-01-decam-webb-tno/first-webb-plan.txt
    label: first-webb-plan.txt
  - path: findings/code/s44-01-decam-webb-tno/first_obs.csv
    label: first_obs.csv
  - path: findings/code/s44-01-decam-webb-tno/fititf.py
    label: fititf.py
  - path: findings/code/s44-01-decam-webb-tno/fixed44.py
    label: fixed44.py
  - path: findings/code/s44-01-decam-webb-tno/fullscan.py
    label: fullscan.py
  - path: findings/code/s44-01-decam-webb-tno/further-controls.csv
    label: further-controls.csv
  - path: findings/code/s44-01-decam-webb-tno/further.csv
    label: further.csv
  - path: findings/code/s44-01-decam-webb-tno/gaia44.csv
    label: gaia44.csv
  - path: findings/code/s44-01-decam-webb-tno/gaia44.json
    label: gaia44.json
  - path: findings/code/s44-01-decam-webb-tno/geom.py
    label: geom.py
  - path: findings/code/s44-01-decam-webb-tno/gm.csv
    label: gm.csv
  - path: findings/code/s44-01-decam-webb-tno/grid.py
    label: grid.py
  - path: findings/code/s44-01-decam-webb-tno/gridnative-1.csv
    label: gridnative-1.csv
  - path: findings/code/s44-01-decam-webb-tno/hold44.md
    label: hold44.md
  - path: findings/code/s44-01-decam-webb-tno/image.cpp
    label: image.cpp
  - path: findings/code/s44-01-decam-webb-tno/initial-fit.csv
    label: initial-fit.csv
  - path: findings/code/s44-01-decam-webb-tno/injections.csv
    label: injections.csv
  - path: findings/code/s44-01-decam-webb-tno/itf-nearest.csv
    label: itf-nearest.csv
  - path: findings/code/s44-01-decam-webb-tno/last_obs.csv
    label: last_obs.csv
  - path: findings/code/s44-01-decam-webb-tno/link.py
    label: link.py
  - path: findings/code/s44-01-decam-webb-tno/literature.csv
    label: literature.csv
  - path: findings/code/s44-01-decam-webb-tno/lw-weighted-grid1.csv
    label: lw-weighted-grid1.csv
  - path: findings/code/s44-01-decam-webb-tno/matching.py
    label: matching.py
  - path: findings/code/s44-01-decam-webb-tno/measurements.csv
    label: measurements.csv
  - path: findings/code/s44-01-decam-webb-tno/mpc.csv
    label: mpc.csv
  - path: findings/code/s44-01-decam-webb-tno/native44.csv
    label: native44.csv
  - path: findings/code/s44-01-decam-webb-tno/newr-alt.csv
    label: newr-alt.csv
  - path: findings/code/s44-01-decam-webb-tno/newr-sc.csv
    label: newr-sc.csv
  - path: findings/code/s44-01-decam-webb-tno/newz-alt.csv
    label: newz-alt.csv
  - path: findings/code/s44-01-decam-webb-tno/newz-sc.csv
    label: newz-sc.csv
  - path: findings/code/s44-01-decam-webb-tno/obscodes.txt
    label: obscodes.txt
  - path: findings/code/s44-01-decam-webb-tno/orbit.py
    label: orbit.py
  - path: findings/code/s44-01-decam-webb-tno/planets.csv
    label: planets.csv
  - path: findings/code/s44-01-decam-webb-tno/previous-grid.csv
    label: previous-grid.csv
  - path: findings/code/s44-01-decam-webb-tno/previous-plan.md
    label: previous-plan.md
  - path: findings/code/s44-01-decam-webb-tno/previous-r-peaks.csv
    label: previous-r-peaks.csv
  - path: findings/code/s44-01-decam-webb-tno/previous-z-held.csv
    label: previous-z-held.csv
  - path: findings/code/s44-01-decam-webb-tno/previous-z-plan.md
    label: previous-z-plan.md
  - path: findings/code/s44-01-decam-webb-tno/process.py
    label: process.py
  - path: findings/code/s44-01-decam-webb-tno/psfgrid-1.csv
    label: psfgrid-1.csv
  - path: findings/code/s44-01-decam-webb-tno/psfgrid1.csv
    label: psfgrid1.csv
  - path: findings/code/s44-01-decam-webb-tno/quadlinks.py
    label: quadlinks.py
  - path: findings/code/s44-01-decam-webb-tno/quads.cpp
    label: quads.cpp
  - path: findings/code/s44-01-decam-webb-tno/refine.py
    label: refine.py
  - path: findings/code/s44-01-decam-webb-tno/scan.csv
    label: scan.csv
  - path: findings/code/s44-01-decam-webb-tno/seal.txt
    label: seal.txt
  - path: findings/code/s44-01-decam-webb-tno/selected.csv
    label: selected.csv
  - path: findings/code/s44-01-decam-webb-tno/sensitivity.csv
    label: sensitivity.csv
  - path: findings/code/s44-01-decam-webb-tno/solar.py
    label: solar.py
  - path: findings/code/s44-01-decam-webb-tno/space-cov.csv
    label: space-cov.csv
  - path: findings/code/s44-01-decam-webb-tno/space-state.csv
    label: space-state.csv
  - path: findings/code/s44-01-decam-webb-tno/split44.csv
    label: split44.csv
  - path: findings/code/s44-01-decam-webb-tno/states.csv
    label: states.csv
  - path: findings/code/s44-01-decam-webb-tno/sw-tie.csv
    label: sw-tie.csv
  - path: findings/code/s44-01-decam-webb-tno/sw-weighted-grid-1.csv
    label: sw-weighted-grid-1.csv
  - path: findings/code/s44-01-decam-webb-tno/sw-weighted-grid1.csv
    label: sw-weighted-grid1.csv
  - path: findings/code/s44-01-decam-webb-tno/tests.csv
    label: tests.csv
  - path: findings/code/s44-01-decam-webb-tno/trajectory.cpp
    label: trajectory.cpp
  - path: findings/code/s44-01-decam-webb-tno/trip.cpp
    label: trip.cpp
  - path: findings/code/s44-01-decam-webb-tno/variants.csv
    label: variants.csv
  - path: findings/code/s44-01-decam-webb-tno/visits.csv
    label: visits.csv
  - path: findings/code/s44-01-decam-webb-tno/webb.csv
    label: webb.csv
  - path: findings/code/s44-01-decam-webb-tno/webbfiles.csv
    label: webbfiles.csv
credit:
  observed_by: DEFSuS and Blanco DECam programs 2024A-496962, 2025A-697040 and 2024A-537967, plus JWST GO 10678, the Galactic Center Legacy Survey.
  measured_by: Wentao Li and collaborators using public DECam and NIRCam images and Gaia DR3 reference stars.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Blanco DECam and JWST NIRCam
  release: Public calibrated DECam images and Webb F212N images and rate integrations, 2024 to 2026.
  usage_rules: NOIRLab Astro Data Archive and NASA MAST public products. Includes derived measurements and display cutouts. Survey credits and observation identifiers are in the supplement.
known_check:
  date: '2026-12-27'
  sources:
  - MPCORB
  - MPC Isolated Tracklet File
  - JPL Small-Body Database
  - IMCCE SkyBoT
  - Skydex
  - Crossref
  - OpenAlex
  result: No close nominal counterpart identified. The nearest MPCORB two-epoch mismatch was 2,907″. Unpublished or poorly determined orbits remain possible. No priority claim.
reported_to: not yet
---

## Plain-language summary

A faint source moves across a dense field of stars near the Galactic center. Images from Chile and the James Webb Space Telescope trace a candidate Solar System object beyond Neptune over **834 days**.

## Introduction

We searched public [Blanco DECam images](https://astroarchive.noirlab.edu/) for moving sources hidden by the Milky Way. We call this source **S44-01** after the DEFSuS field where we first found it.

## Methods

Four detections among 11,773 selected peaks led to an eight-night orbit estimate. We tested its predictions on additional DECam images, searched a wider uncertainty region in 2024 and checked two earlier nights from a separate program. In [Webb program 10678](https://www.stsci.edu/jwst/science-execution/program-information?id=10678) we searched for the predicted motion against the fixed stars and measured the source on four exposures using Gaia DR3 reference stars.

## Results

In 2025 the combined signal at the predicted coordinates exceeded every comparison track in both r and z. Webb measured 0.188″ of motion in 22.9 minutes, close to the predicted 0.211″. The joint fit puts the candidate about 40.18 au from the Solar System barycenter, with an orbital inclination near 17.9°.

| Test | Candidate | Comparison |
| --- | --- | --- |
| 11 new r nights in 2025 | 15.14 | Maximum absolute score 6.37 |
| 11 z nights in 2025 | 10.02 | Maximum absolute score 8.29 |
| June 2 and 8, 2024 | 8.46 | Maximum absolute score 6.24 |
| Consistent motion in four Webb images | 1 of 1,083 forward peaks | 0 of 1,152 reverse peaks |

## Discussion

Bright stars produced stronger single peaks, and we chose the four-image checks after inspecting the field. Recalibrating all 40 ground positions against Gaia changed the distance by less than 0.001 au. The 2026 DECam tests were mixed and we excluded them. The 44-position orbit gives χ² of 109.7 on 82 degrees of freedom, so the formal uncertainties may be optimistic. We found no convincing catalog match, but only a further recovery and a check against current minor-planet records can establish identity. The source has no official designation or measured diameter.
