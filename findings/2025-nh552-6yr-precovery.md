---
id: 2025-nh552-6yr-precovery
name: 2025 NH552
short_description: Archival DECam detections extend Rubin Kuiper Belt object 2025 NH552 from 63 days to 6.16 years
claim: Archival DECam (W84) images and MPC ITF tracklet RL00k68 extend the Rubin (X05) trans-Neptunian object 2025
  NH552 from a 63-day arc to 6.16 years across two oppositions (2019 and 2025, 31 observations) with an N-body fit
  RMS = 0.1775 arcsec (heliocentric a = 43.6845 au, e = 0.0470, i = 1.229 deg).
claim_type: precovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
moving: true
discoverer: Foudress (@foudress)
discovered_date: '2026-12-23'
viewer: solar-orbit
images:
  cutout: findings/assets/2025-nh552-6yr-precovery/nh552_2019_08_29.png
  cutout_label: DECam VR · 29 Aug 2019 UTC · 13-frame star-subtracted precovery stack (RL00k68 epoch)
  fov_arcsec: 32.3
  crosshair:
  - 0.5
  - 0.5
  cutouts:
  - src: findings/assets/2025-nh552-6yr-precovery/nh552_2019_08_29.png
    label: 2019-08-29 UTC · DECam VR 13-frame star-subtracted stack (RL00k68 epoch)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/2025-nh552-6yr-precovery/nh552_2019_07_08.png
    label: 2019-07-08 UTC · DECam VR 28-frame star-subtracted stack (disjoint July ref template)
    crosshair:
    - 0.5
    - 0.5
coords:
  ra_deg: 308.709308
  dec_deg: -18.744657
  epoch_mjd: 58672.286955
identifiers:
- 2025 NH552
- RL00k68
viewer_data:
  el:
    a: 43.684487
    e: 0.046973
    i: 1.229013
    node: 123.483319
    peri: 104.215189
    M0: 72.909889
    n: 0.003413605
    epoch: 2458672.537756
  obs_jd:
  - 2458672.752153
  - 2458672.821726
  - 2458724.51153
  - 2458724.51326
  - 2458724.51499
  - 2458724.5253
  - 2458724.54934
  - 2458724.55106
  - 2458724.55277
  - 2458724.55448
  - 2458724.56476
  - 2458724.59049
  - 2458724.59392
  - 2458724.62859
  - 2458724.63203
  - 2458724.64427
  - 2458724.66886
  - 2458724.67059
  - 2458724.67231
  - 2458724.67402
  - 2458724.68436
  - 2460858.755332
  - 2460876.873935
  - 2460876.874389
  - 2460878.84994
  - 2460885.851418
  - 2460885.852331
  - 2460885.874963
  - 2460885.875866
  - 2460904.705329
  - 2460921.746485
reproduce:
  command: python3 findings/code/2025-nh552-6yr-precovery/check.py PATH_TO_DE440S
  files:
  - path: findings/code/2025-nh552-6yr-precovery/astrometry.csv
    label: Two-opposition UTC astrometry (X05 + W84, 2019 and 2025, 31 obs)
  - path: findings/code/2025-nh552-6yr-precovery/measurements.json
    label: Fitted N-body orbital elements, residuals, and excluded epochs
  - path: findings/code/2025-nh552-6yr-precovery/controls.json
    label: 2019 raw_ori provenance, contamination checks, and 2021 refutation
  - path: findings/code/2025-nh552-6yr-precovery/catalogs.json
    label: Same-day MPC, ITF, Horizons, SkyBoT, Gaia, NED, and Skydex checks
  - path: findings/code/2025-nh552-6yr-precovery/check.py
    label: DE440s state-propagation residual check
  - path: findings/code/2025-nh552-6yr-precovery/README.md
    label: Provenance and reproduction notes
  data_inputs: Public MPC observations of 2025 NH552 (X05), MPC ITF tracklet RL00k68 (W84), public NOIRLab DECam
    exposures (W84), Gaia DR3, and JPL DE440s.
credit:
  observed_by: Vera C. Rubin Observatory (X05, discovery of 2025 NH552); CTIO Blanco/DECam teams including DEEP
    (2019A-0337, Trilling) (W84)
  measured_by: Foudress (@foudress), local Skydex pipeline; MPC ITF (RL00k68) and Rubin (X05)
  found_by: Foudress (@foudress)
data:
  survey: DECam at CTIO Blanco 4 m (W84) + Vera C. Rubin Observatory (X05)
  release: Public NOIRLab DECam InstCal/raw exposures (2019) and public MPC/ITF observations (2019-2025)
  usage_rules: Derived archival measurements and motion-aligned stacks from public exposures. No bulk FITS files.
known_check:
  date: '2026-12-29'
  sources:
  - MPC get-obs
  - MPC ITF
  - MPC Distant
  - MPCORB
  - JPL Horizons
  - JPL SBDB
  - JPL sb_ident
  - IMCCE SkyBoT
  - Gaia DR3
  - NED
  - Skydex
  - OpenAlex
  - Zenodo
  - arXiv
  result: Precovery extension of known short-arc TNO 2025 NH552 (X05, 63-day arc, 10 obs) linked to MPC ITF tracklet
    RL00k68 (W84, 2019-08-29). 0 matches in JPL sb_ident (TNO,CEN,TJN, complete=True; ALL-class timed out while local
    1.60M ALL-class MPCORB is clear), IMCCE SkyBoT (2/2 anchors), skydex.org/llms.txt (3206 entries), or open PRs.
    The 2019-07-08 position has 0 Gaia DR3 and 0 NED sources within 15 arcsec. SIMBAD was unavailable (timeout/404)
    and is recorded honestly in catalogs.json.
reported_to: not yet
---

## Plain-language summary

We traced the recently discovered Kuiper Belt object 2025 NH552 back 6.16 years through public Dark Energy Camera archives from 2019. Linking the 2019 and 2025 observing seasons indicates a low-inclination, low-eccentricity classical orbit beyond Neptune.

## Introduction

The Rubin Observatory trans-Neptunian object 2025 NH552 carries a 63-day public arc (`X05`, 10 observations), causing a six-year backward extrapolation to miss its 2019 position by more than five arcminutes. Extending the arc with archival 2019 precoveries secures its orbit for future recovery.

## Methods

We linked the 10 public Rubin (`X05`) observations of 2025 NH552 with the 19 public MPC ITF observations of `RL00k68` (`W84`, 29 August 2019) and two DECam `VR` half-night measurements on 8 July 2019 (31 observations total across two oppositions), excluding our overlapping local August 2019 stack to avoid double-counting four shared exposure times. We fitted the orbit using JPL DE440s N-body integration with light-time correction and verified targeted 2019 raw `ori` exposures on CCD 15 HDU 25.

Stack scores are local matched-filter statistics and do not establish a survey-wide false-alarm probability.

## Results

The 31-observation, two-opposition N-body fit spanning `6.16 yr` (`2019-07-08` to `2025-09-03`) yields RMS `0.1775"` (`chi2_red = 0.78`), heliocentric `a = 43.6845 au`, `e = 0.0470`, `i = 1.229°`, and `H_VR ≈ 7.9` (illustrative diameter `90–175 km` for albedo `0.15–0.04`). Raw provenance verification passes for 3/3 2019 DECam CCD 15 HDU 25 exposures (`871326`, `871626`, `891407`, `EXTNAME S16`, `DATASUM/CHECKSUM = OK`). The 8 July 2019 reference position has 0 Gaia DR3 and 0 NED sources within `15"`; on 29 August 2019 the nearest Gaia DR3 star is `6.88"` away.

## Discussion

An earlier candidate epoch on 12–13 September 2021 (CCD 19) was refuted by Alard-Lupton static-sky subtraction near a Gaia `G = 15.34` star halo (`3.69–7.35"` away: `FAR N=9 Z_pk=2.46 passed=False`; `ALL N=17 Z_pk=4.39 split=(0.34, 8.73) passed=False`) and has been completely removed from the fit and assets. Nights 7 July 2019 (`Z = 2.93`) and the noisy first half of 9 July 2019 (`1.24"` offset) were also excluded. Discovery credit remains with Rubin (`X05`) and archival observers; independent MPC/ADES verification and a third opposition would further tighten the orbit.
