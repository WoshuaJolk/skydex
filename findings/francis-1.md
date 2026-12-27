---
id: francis-1
name: Francis-1
short_description: A 180-350 km icy world that circles the Sun once for every two laps by Neptune
claim: Francis-1 is an unlisted trans-Neptunian object candidate seen on six nights in 2015, 2017 and 2018, plus a held-out night in 2016 (19 measurements). Its orbit (a 48.0 AU, e 0.362, i 9.4 deg, q 30.6 AU) stays in Neptune's 2:1 resonance in all 31 orbits integrated for 3 Myr.
claim_type: new discovery
kind: resonant-tno
uat: [Trans-Neptunian objects, Resonant Kuiper belt objects, Astrometry]
moving: true
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-26'
viewer: solar-orbit
coords: {ra_deg: 265.599247, dec_deg: -32.291379, epoch_mjd: 57871.367744}
identifiers: [PF26A01]
summary_rows:
- label: orbit
  value: a 48.0 AU, e 0.362, i 9.38 deg
  dim: heliocentric, epoch 2017-04-27, closest to the Sun 30.6 AU
- label: arc
  value: 3.4 yr (April 2015 to September 2018)
  dim: 17 fitted positions on 6 nights, 0.064 arcsec rms, plus 2 held-out positions
- label: brightness
  value: g 21.9, r 21.4
  dim: H about 6.4, or 180-350 km for reflectivity 0.15 to 0.04
- label: resonance
  value: 2:1 with Neptune
  dim: 31 of 31 orbits librate for 3 Myr, resonant angle 261 to 315 deg for the best fit
images:
  cutouts:
  - src: findings/assets/francis-1/2017-04-28_r.webp
    label: DECam r, 28 April 2017, object at centre
    crosshair: [0.5, 0.5]
  - src: findings/assets/francis-1/2017-04-29_r_same_spot.webp
    label: DECam r, 29 April 2017, same sky, object gone
    crosshair: [0.5, 0.5]
  - src: findings/assets/francis-1/2018-09-12_g.webp
    label: CFHT g, 12 September 2018, object at centre
    crosshair: [0.5, 0.5]
  - src: findings/assets/francis-1/2017-04-30_r_same_spot.webp
    label: DECam r, 30 April 2017, same sky as the CFHT frame, empty
    crosshair: [0.5, 0.5]
  fov_arcsec: 24
viewer_data:
  export_pill: Resonant TNO, 2:1 with Neptune
  el: {a: 48.006002, e: 0.3624734, i: 9.383125, node: 16.683604, peri: 286.098956, M0: 342.942476, n: 0.00296316, epoch: 2457870.862397}
  obs_jd: [2457139.72983, 2457624.687165, 2457864.901792, 2457871.867744, 2457872.818186, 2457873.860184, 2458373.770544]
credit:
  observed_by: DECam on the Blanco 4 m (DECaPS and archival programmes) and MegaCam on CFHT (programme 18BD98, PI J.-C. Cuillandre)
  measured_by: DECaPS DR1 (Schlafly et al. 2018) and NSC DR2 (Nidever et al. 2021) for DECam. Paul Friend, with AI assistance, for CFHT and for tying positions to Gaia DR3.
  found_by: Paul Friend, with AI assistance from Claude (Anthropic), using THOR (Moeyens et al. 2021) and the CADC image search SSOIS (Gwyn et al. 2012)
data:
  survey: DECaPS DR1, NOIRLab Source Catalog DR2, CFHT archive at CADC, Gaia DR3
  release: Public archive data, retrieved 26 December 2026
  usage_rules: Public research data, with attribution to the observers, facilities and archives
known_check:
  date: '2026-12-26'
  sources: [MPC Distant list, MPChecker, MPC Isolated Tracklet File, SkyBoT, Skydex, OrbitSift/GCT list, Huang et al. DECam candidates]
  result: No match. The nearest orbital planes (2011 UE411, 2014 DL143, GCT0662) belong to objects elsewhere on their orbits. The MPC flagged our positions as near-duplicates on 2026-12-27 without naming the source, so an earlier report by someone else is possible.
reported_to: "Minor Planet Center, 2026-12-26, submission ID 2026-12-26T21:36:55.706_0000CSIh: 17 of the 19 positions (the two of August 2016 were not sent), accepted for processing. MPC WAMO 2026-12-27: all 17 flagged near-duplicate (source not named). No designation."
reproduce:
  command: python3 findings/code/francis-1/fit.py
  data_inputs: astrometry.csv holds every position used. Source rows are public in decaps_dr1.meas and nsc_dr2.meas at NOIRLab Astro Data Lab, and CFHT exposures 2301765 to 2301768 at CADC.
  files:
  - {path: findings/code/francis-1/astrometry.csv, label: All 19 positions}
  - {path: findings/code/francis-1/astrometry.psv, label: ADES file of the 17 Gaia-tied positions}
  - {path: findings/code/francis-1/fit.py, label: Orbit fit and held-out predictions}
  - {path: findings/code/francis-1/resonance.py, label: 3 Myr integration}
  - {path: findings/code/francis-1/make_ades.py, label: Writes the ADES file}
  - {path: findings/code/francis-1/start.json, label: Starting orbit}
  - {path: findings/code/francis-1/results.json, label: Fit results}
  - {path: findings/code/francis-1/resonance.json, label: Integration results}
---

## Plain-language summary
Francis-1 is a small icy world beyond Neptune that had been recorded in public sky-survey pictures without being noticed. It goes round the Sun once every 333 years, in step with Neptune, which completes two laps in the same time.

## Introduction
Crowded star fields near the centre of the Milky Way hide slow-moving objects, so distant-object searches often avoid them. We searched one such field in DECaPS DR1, where Neptune's 2:1 resonance can bring objects unusually close to the Sun.

## Methods
We ran THOR with a faster linking step on DECaPS detections from August 2016 and April-May 2017. The search recovered 2026 ED138 and Ixion without being given their positions, and a control with shifted nights gave no links of four or more nights, against two in the real data. We then followed the predicted path through other public images, removed catalogued stars, and fitted 17 positions with all planets and light-travel time.

## Results
The four 2017 nights led to one uncatalogued source in CFHT images from September 2018, and then to a pair of detections in April 2015. The August 2016 night was kept out of the fit. Both of its measurements lie about 1 arcsec from the prediction, almost all of it along the direction of motion, where the uncertainty is 0.76 arcsec (0.07 across it). Neither is present on other nights. All 31 orbits drawn from the fit stay in the 2:1 resonance for 3 Myr.

## Discussion
We have inspected the 2017 and 2018 images, but not those from 2015 and 2016, which the image service did not return. Those two nights rest on published catalogue measurements. In 2015 only two consecutive exposures show the object. The size assumes a reflectivity of 0.04 to 0.15. A new image in the 2027 season, or archival DECam images from 2021 to 2024 near the predicted path, would be the decisive test.

**MPC near-duplicate flag.** On 2026-12-27 the MPC's WAMO service showed all 17 submitted positions as near-duplicates, meaning the MPC already holds nearly identical ones. It does not say whose. We had sent the same 17 positions 19 minutes earlier in a file that was refused for its comment lines (submission ID 2026-12-26T21:17:47.482_0000CSIM, which WAMO does not find), so the match may be with our own first file. It may also be with somebody else's report. Until the MPC clarifies this, priority for Francis-1 is open.
