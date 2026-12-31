---
id: 2025-od831-precovery
name: 2025 OD831 (precovery)
short_description: DECam and CFHT images from 2017–2025 turn centaur 2025 OD831's 41-day arc into an 8-year orbit
claim: Archival DECam (W84) and CFHT MegaCam (568) images show centaur 2025 OD831 on 36 nights from 2017-05-25 to 2025-05-06, extending its MPC arc from 41 days (2025-07-18 to 08-28) to 8.3 years and fixing its orbit at a = 20.11 AU, e = 0.238, q = 15.32 AU, i = 8.40°.
claim_type: precovery
kind: centaur-precovery
uat:
- Centaur group
- Astrometry
- Orbit determination
moving: true
discoverer: C. Kissane (@cannonkissane)
discovered_date: '2026-11-12'
viewer: solar-orbit
images:
  cutout: findings/assets/2025-od831-precovery/cutout.webp
  cutout_label: DECam g, 2021-06-06, 120 s, S/N 16 (detector orientation, 21″ across)
  crosshair: false
  fov_arcsec: 21
  survey: auto
  blink_surveys: []
  scale_label: 21″
  figure: findings/assets/2025-od831-precovery/mosaic.webp
  figure_caption: Every public DECam detection used in the fit (21″ cutouts, detector orientation; NOIRLab Astro Data Archive)
coords:
  ra_deg: 349.1683727
  dec_deg: -9.9972866
  epoch_mjd: 60557.178456
identifiers:
- 2025 OD831
- _PO01N8
- trkSub C16AU
summary_rows:
- label: orbit
  value: a 20.111 AU · q 15.32 AU
  dim: e 0.2382 · i 8.40° · P 90 yr · public data only
- label: public fit
  value: 65 obs · 36 nights · 7.9 yr
  dim: χ²/dof 1.25 · rms 568 0.14″, W84 0.16″
- label: blind test
  value: predicts 21 unseen Rubin detections to 0.11″ rms
  dim: worst 0.27″
- label: MPC
  value: 2025 OD831
  dim: '2025 OD831: 14 MPC observations 2025-07-18 to 2025-08-28, all X05'
- label: size
  value: H_r 10.6
  dim: no albedo measured; diameter depends on it
viewer_data:
  export_pill: 2025 OD831 (precovery) · a 20.11 AU · q 15.32 AU · i 8.4°
  el:
    a: 20.11141
    e: 0.238231
    i: 8.4009
    node: 18.9799
    peri: 277.8692
    M0: 34.151
    n: 0.010927987
    epoch: 2460891.48231
  obs_jd:
  - 2457899.100049
  - 2457899.101272
  - 2457899.102522
  - 2459343.116823
  - 2459343.119795
  - 2459347.114781
  - 2459348.116708
  - 2459370.114343
  - 2459371.121997
  - 2459372.072248
  - 2459372.078214
  - 2459372.081319
  - 2459374.107089
  - 2459374.110014
  - 2459374.113013
  - 2459375.118034
  - 2459376.113884
  - 2459376.116869
  - 2459377.108823
  - 2459377.111803
  - 2459377.11574
  - 2459379.113148
  - 2459379.116154
  - 2459380.107875
  - 2459380.110844
  - 2459382.108405
  - 2459382.111389
  - 2459382.114387
  - 2459418.706674
  - 2459442.830037
  - 2459444.716008
  - 2459444.861486
  - 2459478.754837
  - 2459480.579348
  - 2459483.681992
  - 2459483.682497
  - 2459483.683031
  - 2459486.689509
  - 2459486.690006
  - 2459489.692309
  - 2459489.692804
  - 2459533.576507
  - 2460094.842711
  - 2460094.848453
  - 2460101.883657
  - 2460109.900225
  - 2460127.834201
  - 2460156.740317
  - 2460156.769716
  - 2460229.550745
  - 2460229.551899
  - 2460292.543873
  - 2460292.555416
  - 2460292.566939
  - 2460292.5787
  - 2460546.867424
  - 2460557.677045
  - 2460557.678456
  - 2460558.640968
  - 2460640.587623
  - 2460799.90799
  - 2460799.908928
  - 2460799.916584
  - 2460801.906016
  - 2460801.906943
  - 2460874.776409
  - 2460874.804275
  - 2460874.816591
  - 2460875.770751
  - 2460875.805617
  - 2460904.746652
  - 2460904.759216
  - 2460914.814193
  - 2460914.825701
  - 2460914.88967
  - 2460915.661956
  - 2460915.662419
  - 2460915.686563
  - 2460915.687041
reproduce:
  command: null
  files:
  - path: findings/code/2025-od831-precovery/submitted_to_mpc_astrometry_W84.psv
    label: ADES 2022 PSV exactly as sent to the MPC on 2026-11-19 (W84)
  - path: findings/code/2025-od831-precovery/submitted_to_mpc_astrometry_568.psv
    label: ADES 2022 PSV exactly as sent to the MPC on 2026-11-19 (568)
  - path: findings/code/2025-od831-precovery/all_fit_positions_astrometry_W84_ades.psv
    label: Every public DECam/CFHT position used in the orbit fit, including S/N < 5 rows held back from the MPC (ADES PSV)
  - path: findings/code/2025-od831-precovery/all_fit_positions_astrometry_568_ades.psv
    label: Every public DECam/CFHT position used in the orbit fit, including S/N < 5 rows held back from the MPC (ADES PSV)
  - path: findings/code/2025-od831-precovery/summary.json
    label: Orbit, fit statistics, identification offsets and check dates
  repo: null
  data_inputs: 'Public DECam images: NOIRLab Astro Data Archive (programme IDs in the ADES comment blocks). CFHT MegaCam images: Canadian Astronomy Data Centre. MPC observations: data.minorplanetcenter.net/api/get-obs. Orbit and known-object checks used MPCORB.DAT and itf.txt downloaded 2026-12-30.'
credit:
  observed_by: DECam/Blanco 4 m (W84) archival programmes and CFHT/MegaCam (568) archival programmes; observers and PIs listed in each ADES file
  measured_by: C. Kissane
  found_by: Rubin Observatory (X05) discovered 2025 OD831 (2025-07-18); C. Kissane found the 2017–2025 archival images
data:
  survey: DECam (NOIRLab Astro Data Archive), CFHT MegaCam (CADC); Rubin DP2 used only to find the track
  release: Public archival images; MPC MPCORB/ITF 2026-12-30
  usage_rules: 'Only public archival astrometry and derived statistics are published. Rubin DP2 is proprietary: no Rubin rows or images appear here.'
known_check:
  date: '2026-12-30'
  sources:
  - MPC MPCORB.DAT (2026-12-30, 1,604,187 orbits)
  - MPC itf.txt (2026-12-30, 8,889,353 observations)
  - MPC get-obs API
  - JPL Horizons
  - 'Control: (2060) Chiron recovered by the same query'
  result: 'Known object: 2025 OD831: 14 MPC observations 2025-07-18 to 2025-08-28, all X05. Our archival positions are not in the MPC database.'
reported_to: 'MPC, 2026-11-19 (ADES PSV via submit_psv): W84 batch 2026-11-19T02:18:43.632_0000CL9p in ''whatcode'' as of 2026-12-31; CFHT 568 batch 2026-11-19T02:18:59.847_0000CL9q deleted by the MPC (no reason given)'
---

## Plain-language summary
A 20–45 km icy body orbiting between Saturn and Uranus, spotted by Rubin Observatory over six weeks in 2025, appears in public telescope images going back to 2017. Eight years of positions instead of six weeks turn a rough guess at its orbit into a precise 90-year ellipse.

## Introduction
2025 OD831 is a centaur that Rubin Observatory reported from 14 observations over 41 days in 2025. An arc that short leaves the orbit loose: the MPC's fit puts it at a = 19.5 AU, e = 0.19.

## Methods
The track was first noticed in Rubin Observatory Data Preview 2 (doi:10.71929/rubin/3382528), which is open only to data-rights holders; no Rubin rows or images are reproduced here, only fit statistics derived from them (RDO-013 DPOL-601/701). We searched public DECam images (NOIRLab Astro Data Archive) and CFHT MegaCam images (CADC) along the track's orbit, measured Gaussian-fit positions against Gaia DR3 stars propagated to each epoch, and fitted an orbit to public positions alone (568 28, W84 37). As a blind test, that orbit was used to predict the Rubin detections it never saw. On 2026-12-30 we re-checked the fresh MPC orbit and unlinked-observation files, confirmed the query path recovers (2060) Chiron, and compared our positions with JPL Horizons ephemerides for each candidate designation.

## Results
The public-only fit uses 65 positions on 36 nights over 7.9 years, with reduced χ² 1.25 and rms 568 0.14″, W84 0.16″. With eight years of data the orbit becomes a = 20.111 AU, e = 0.2382, i = 8.401°, perihelion 15.32 AU, period 90 years. All 14 positions the MPC publishes for 2025 OD831 are among the Rubin detections our track was built from (matching to 0.01″), and the public-only orbit predicts those detections, which it never saw, to 0.11″ rms. JPL's current ephemeris for 2025 OD831 is 2410″ off in 2021 and 228″ off in 2024, as expected from its 41-day arc. Absolute magnitude H_r ≈ 10.6, which means a diameter of roughly 20–45 km for albedos between 0.20 and 0.04.

## Discussion
Rubin's designation reached the MPC orbit file after our 11 November check; credit for the discovery is Rubin's. The 2025-05 DECam frames (S/N 4–6) are in the full position file but were not sent to the MPC. Some detections sit where no other-night image covers the spot, so a faint star cannot be excluded there; they agree with the orbit. Our archival positions went to the MPC on 2026-11-19: the DECam batch is still unprocessed, and the MPC deleted the CFHT batch without giving a reason. The decisive next step is the MPC adding these positions to the designation, and refitting the orbit with them.

## Corrections
