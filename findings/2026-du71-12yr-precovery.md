---
id: 2026-du71-12yr-precovery
name: 2026 DU71
short_description: Archival DECam detections extend Rubin Kuiper Belt object 2026 DU71 from 88 days to 12.07 years
claim: Archival DECam (W84) images and MPC ITF tracklet RL021V2 extend the Rubin (X05) trans-Neptunian object 2026
  DU71 from an 88-day arc to 12.07 years across four oppositions (2014-2026) with an N-body fit RMS = 0.1465 arcsec
  (heliocentric a = 44.0329 au, e = 0.0415, i = 0.595 deg).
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
  cutout: findings/assets/2026-du71-12yr-precovery/du71_2014_05_01.png
  cutout_label: DECam VR · 30 Apr–1 May 2014 UTC · 3-frame star-subtracted precovery stack (diff Z_peak = 8.42)
  fov_arcsec: 32.3
  crosshair:
  - 0.5
  - 0.5
  cutouts:
  - src: findings/assets/2026-du71-12yr-precovery/du71_2014_05_01.png
    label: 2014-04-30/05-01 UTC · DECam VR 3-frame star-subtracted stack (diff Z_fixed=7.15, Z_peak=8.42)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/2026-du71-12yr-precovery/du71_2019_05_08.png
    label: 2019-05-08 UTC · DECam VR 16-frame star-subtracted stack (Z=16.1)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/2026-du71-12yr-precovery/du71_2021_05_16.png
    label: 2021-05-16 UTC · DECam VR 20-frame star-subtracted stack (Z=25.3)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/2026-du71-12yr-precovery/du71_2021_05_17.png
    label: 2021-05-17 UTC · DECam VR single blind frame 998207 (Z_fixed=8.85)
    crosshair:
    - 0.5
    - 0.5
coords:
  ra_deg: 209.586428
  dec_deg: -12.030199
  epoch_mjd: 56778.026898
identifiers:
- 2026 DU71
- RL021V2
viewer_data:
  el:
    a: 44.0329
    e: 0.04152
    i: 0.5949
    node: 207.2765
    peri: 151.8681
    M0: 221.4899
    n: 0.003373169
    epoch: 2458576.559093
  obs_jd:
  - 2456778.484421
  - 2456778.526898
  - 2456778.561738
  - 2458576.73419
  - 2458576.83605
  - 2458576.86873
  - 2458611.581648
  - 2458611.659706
  - 2459350.637323
  - 2459350.72817
  - 2459351.635086
  - 2461098.867009
  - 2461130.732983
  - 2461138.825279
  - 2461157.770015
  - 2461172.747
  - 2461172.772
  - 2461174.745022
  - 2461179.791338
  - 2461180.604782
  - 2461185.690579
  - 2461186.575099
reproduce:
  command: python3 findings/code/2026-du71-12yr-precovery/check.py PATH_TO_DE440S
  files:
  - path: findings/code/2026-du71-12yr-precovery/astrometry.csv
    label: Multi-opposition UTC astrometry (X05 + W84, 2014-2026)
  - path: findings/code/2026-du71-12yr-precovery/measurements.json
    label: Fitted N-body orbital elements, residuals, and photometry
  - path: findings/code/2026-du71-12yr-precovery/controls.json
    label: Difference-image controls, shifted nulls, and raw_ori provenance
  - path: findings/code/2026-du71-12yr-precovery/catalogs.json
    label: Same-day MPC, ITF, Horizons, SkyBoT, Gaia, NED, and Skydex checks
  - path: findings/code/2026-du71-12yr-precovery/check.py
    label: DE440s state-propagation residual check
  - path: findings/code/2026-du71-12yr-precovery/README.md
    label: Provenance and reproduction notes
  data_inputs: Public MPC observations of 2026 DU71 (X05), MPC ITF tracklet RL021V2 (W84), public NOIRLab DECam
    exposures (W84), Gaia DR3, and JPL DE440s.
credit:
  observed_by: Vera C. Rubin Observatory (X05, discovery of 2026 DU71); CTIO Blanco/DECam teams including DEEP (2019A-0337,
    Trilling) and 2014 archival programs (W84)
  measured_by: Foudress (@foudress), local Skydex pipeline; MPC ITF (RL021V2) and Rubin (X05)
  found_by: Foudress (@foudress)
data:
  survey: DECam at CTIO Blanco 4 m (W84) + Vera C. Rubin Observatory (X05)
  release: Public NOIRLab DECam InstCal/raw exposures (2014-2021) and public MPC/ITF observations (2019-2026)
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
  result: Precovery extension of known short-arc TNO 2026 DU71 (X05, 88-day arc, 11 obs) linked to MPC ITF tracklet
    RL021V2 (W84, 2019-04-03). 0 matches in JPL sb_ident (TNO,CEN,TJN, complete=True; ALL-class timed out while local
    1.60M ALL-class MPCORB is clear), IMCCE SkyBoT (3/3 anchors), skydex.org/llms.txt (3206 entries), or open PRs.
    SIMBAD was unavailable (timeout/404) and is recorded honestly in catalogs.json.
reported_to: not yet
---

## Plain-language summary

We traced the recently discovered Kuiper Belt object 2026 DU71 back 12.07 years through public archival images from the Dark Energy Camera in Chile. Linking observations from 2014, 2019, 2021, and 2026 indicates a nearly circular, low-inclination orbit beyond Neptune.

## Introduction

Short-arc trans-Neptunian objects discovered in a single season often have sky uncertainties of arcminutes when extrapolated over years, causing routine catalog cross-matches to miss them. The Rubin Observatory discovery 2026 DU71 currently carries an 88-day public arc (`X05`, 11 observations), leaving its long-term path poorly constrained without archival precoveries. Prior archival links connected 2016–2019 DECam detections as `GCT0235` (`arXiv:2611.14330v4`) and `NSC0767` (3.17 yr; Zenodo `10.5281/zenodo.25157200`); our 2014–2026 precovery extends that baseline by 8.90 years to 12.07 years across four oppositions.

## Methods

We linked the 11 public Rubin (`X05`) positions of 2026 DU71 with the three public MPC Isolated Tracklet File observations of `RL021V2` (`W84`, 3 April 2019) using JPL DE440s N-body integration with light-time correction. We tested that public-only orbit blindly on DECam `VR` archival exposures from 2019, 2021, and April–May 2014 using empirical per-frame PSF matched filtering, cross-convolved difference imaging against off-epoch references (`308144`, `309798`), 80 shifted sky controls, jackknife tests, reverse-velocity controls, and targeted raw `ori` checks.

Stack scores are local matched-filter statistics; shifted samples probe nearby background fluctuations and do not establish a survey-wide false-alarm probability.

## Results

The public-only `2026 DU71 + RL021V2` fit (14 observations, RMS `0.085"`) predicts the independent May 2019 and May 2021 DECam half-nights to `0.115–0.279"` (`Z = 16.1` and `25.3`) and recovers a single blind frame on 17 May 2021 (`998207`, CCD 24) at `Z = 8.85` (`0.095"` offset, 0/80 controls). In difference imaging on 30 April–1 May 2014 (`308368`, `308377`, `308386`, CCD 3), the static neighbor `WISEA J135820.69-120146.0` (`2.73"` away) subtracts out while the moving source persists on 3/3 frames (`Z = 2.63, 4.63, 3.92`; combined `Z_fixed = 7.15`, `Z_peak = 8.42`, halves `5.25 / 5.55`, jackknife min `5.25`, reverse `3.18`, 0/80 controls exceeding `Z_fixed`). The 22-observation, 4-opposition N-body fit spanning `12.07 yr` yields RMS `0.1465"`, `a = 44.0329 au`, `e = 0.0415`, `i = 0.595°`, and `H_VR ≈ 7.5` (diameter `111–215 km` for albedo `0.15–0.04`). Raw provenance passes on 2019 `845662` CCD 53 (`field_corr = 0.9674`, `SNR = 4.6`) and 2014 `308368/308386` CCD 3 HDU 36 (`DATASUM/CHECKSUM = OK`).

## Discussion

Exposures `308144/308153` (30 April 2014) and `309798/309808/309817` (4 May 2014) placed the object near or off the CCD boundary and were excluded from the fit. Raw `308377` failed an earlier checksum test and is flagged separately. Residual PSF-variation bias on the 2014 centroid cannot be entirely excluded. Discovery credit remains with Rubin (`X05`) and archival observers; independent MPC/ADES ingestion would test the four-opposition orbit.
