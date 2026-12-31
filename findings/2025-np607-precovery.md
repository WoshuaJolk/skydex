---
id: 2025-np607-precovery
name: 2025 NP607 (precovery)
short_description: DECam and CFHT images from 2019–2024 extend centaur 2025 NP607's arc five years back
claim: Archival DECam (W84) and CFHT MegaCam (568) images show centaur 2025 NP607 (a = 16.71 AU, q = 11.75 AU, i = 12.5°) on 11 nights from 2019-06-01 to 2024-06-03, all before the MPC's first observation (2024-09-10), extending its arc from 2.2 to 7.5 years.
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
  cutout: findings/assets/2025-np607-precovery/cutout.webp
  cutout_label: DECam r, 2023-07-28, 66 s, S/N 47 (detector orientation, 21″ across)
  crosshair: false
  fov_arcsec: 21
  survey: auto
  blink_surveys: []
  scale_label: 21″
  figure: findings/assets/2025-np607-precovery/mosaic.webp
  figure_caption: Every public DECam detection used in the fit (21″ cutouts, detector orientation; NOIRLab Astro Data Archive)
coords:
  ra_deg: 335.282602
  dec_deg: -19.123792
  epoch_mjd: 60464.3378
identifiers:
- 2025 NP607
- K25Ny7P
- trkSub C11AU
summary_rows:
- label: orbit
  value: a 16.707 AU · q 11.75 AU
  dim: e 0.2967 · i 12.50° · P 68 yr · public data only
- label: public fit
  value: 24 obs · 13 nights · 7.3 yr
  dim: χ²/dof 0.77 · rms W84 0.15″, 568 0.09″, F51 0.14″, G96 0.48″
- label: blind test
  value: predicts 35 unseen Rubin detections to 0.09″ rms
  dim: worst 0.20″
- label: MPC
  value: 2025 NP607
  dim: '2025 NP607: 76 MPC observations 2024-09-10 to 2026-11-13 (X05 69, G96 4, F51 3)'
- label: size
  value: H_r 10.8
  dim: no albedo measured; diameter depends on it
viewer_data:
  export_pill: 2025 NP607 (precovery) · a 16.71 AU · q 11.75 AU · i 12.5°
  el:
    a: 16.70706
    e: 0.296685
    i: 12.5047
    node: 5.3615
    peri: 4.8284
    M0: 341.4737
    n: 0.014432918
    epoch: 2460885.92713
  obs_jd:
  - 2458635.8804
  - 2458640.870689
  - 2459076.872012
  - 2459076.872958
  - 2459076.873905
  - 2459076.874856
  - 2459478.649312
  - 2459482.637319
  - 2459757.917422
  - 2459757.919094
  - 2460138.862115
  - 2460147.782848
  - 2460153.818295
  - 2460153.872669
  - 2460179.632904
  - 2460464.829169
  - 2460464.8378
  - 2460563.850756
  - 2460563.861885
  - 2460563.884137
  - 2460858.835272
  - 2460860.800052
  - 2460861.76714
  - 2460863.764818
  - 2460864.697774
  - 2460864.721236
  - 2460865.758433
  - 2460865.808019
  - 2460865.833722
  - 2460866.681593
  - 2460866.682488
  - 2460866.704927
  - 2460867.662716
  - 2460867.663925
  - 2460867.749587
  - 2460868.736478
  - 2460868.777648
  - 2460874.768101
  - 2460875.730731
  - 2460875.741232
  - 2460877.713444
  - 2460877.738907
  - 2460878.723433
  - 2460878.746939
  - 2460878.768486
  - 2460880.763459
  - 2460894.890558
  - 2460894.892349
  - 2460902.625006
  - 2460904.868831
  - 2460904.880303
  - 2460904.891135
  - 2460914.826342
  - 2460914.837494
  - 2460914.849801
  - 2460914.860983
  - 2460914.869594
  - 2460914.88011
  - 2460932.83841
  - 2460932.846012
  - 2461189.902982
  - 2461218.89235
  - 2461218.922235
  - 2461221.861349
  - 2461221.891011
  - 2461230.886355
  - 2461230.898895
  - 2461289.794356
  - 2461289.799913
  - 2461289.80547
  - 2461289.811024
  - 2461343.561655
  - 2461354.519355
  - 2461354.531272
  - 2461356.512138
  - 2461356.512587
  - 2461356.513038
  - 2461356.513484
  - 2461356.513936
  - 2461356.514493
  - 2461356.514926
  - 2461356.515385
  - 2461356.515838
  - 2461356.516269
  - 2461356.516719
  - 2461356.517161
  - 2461356.517591
  - 2461356.518013
  - 2461356.518475
  - 2461356.518912
  - 2461357.515359
  - 2461357.515809
  - 2461357.516334
reproduce:
  command: null
  files:
  - path: findings/code/2025-np607-precovery/submitted_to_mpc_astrometry_W84.psv
    label: ADES 2022 PSV exactly as sent to the MPC on 2026-11-19 (W84)
  - path: findings/code/2025-np607-precovery/submitted_to_mpc_astrometry_568.psv
    label: ADES 2022 PSV exactly as sent to the MPC on 2026-11-19 (568)
  - path: findings/code/2025-np607-precovery/all_fit_positions_astrometry_W84_ades.psv
    label: Every public DECam/CFHT position used in the orbit fit, including S/N < 5 rows held back from the MPC (ADES PSV)
  - path: findings/code/2025-np607-precovery/all_fit_positions_astrometry_568_ades.psv
    label: Every public DECam/CFHT position used in the orbit fit, including S/N < 5 rows held back from the MPC (ADES PSV)
  - path: findings/code/2025-np607-precovery/summary.json
    label: Orbit, fit statistics, identification offsets and check dates
  repo: null
  data_inputs: 'Public DECam images: NOIRLab Astro Data Archive (programme IDs in the ADES comment blocks). CFHT MegaCam images: Canadian Astronomy Data Centre. MPC observations: data.minorplanetcenter.net/api/get-obs. Orbit and known-object checks used MPCORB.DAT and itf.txt downloaded 2026-12-30.'
credit:
  observed_by: DECam/Blanco 4 m (W84) archival programmes and CFHT/MegaCam (568) archival programmes; observers and PIs listed in each ADES file
  measured_by: C. Kissane
  found_by: 'Rubin Observatory (X05) discovered 2025 NP607 (first MPC observation flagged as discovery: 2025-07-08); C. Kissane found the 2019–2024 archival images'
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
  result: 'Known object: 2025 NP607: 76 MPC observations 2024-09-10 to 2026-11-13 (X05 69, G96 4, F51 3). Our archival positions are not in the MPC database.'
reported_to: 'MPC, 2026-11-19 (ADES PSV via submit_psv): W84 batch 2026-11-19T02:19:01.159_0000CL9r in ''whatcode'' as of 2026-12-31; CFHT 568 batch 2026-11-19T02:19:02.341_0000CL9s deleted by the MPC (no reason given)'
---

## Plain-language summary
A 20–40 km icy body between Saturn and Uranus, found by Rubin Observatory in 2025, turns up in older public telescope images from 2019 to 2024. Those images stretch its observed path from about two years to seven and a half, which pins down its 68-year orbit much more tightly.

## Introduction
2025 NP607 is a centaur: an icy body on an unstable orbit between Saturn and Uranus. Rubin Observatory designated it in 2025, and its MPC orbit rests on observations from 2024 to 2026.

## Methods
The track was first noticed in Rubin Observatory Data Preview 2 (doi:10.71929/rubin/3382528), which is open only to data-rights holders; no Rubin rows or images are reproduced here, only fit statistics derived from them (RDO-013 DPOL-601/701). We searched public DECam images (NOIRLab Astro Data Archive) and CFHT MegaCam images (CADC) along the track's orbit, measured Gaussian-fit positions against Gaia DR3 stars propagated to each epoch, and fitted an orbit to public positions alone (W84 11, 568 6, F51 3, G96 4). As a blind test, that orbit was used to predict the Rubin detections it never saw. On 2026-12-30 we re-checked the fresh MPC orbit and unlinked-observation files, confirmed the query path recovers (2060) Chiron, and compared our positions with JPL Horizons ephemerides for each candidate designation.

## Results
The public-only fit uses 24 positions on 13 nights over 7.3 years, with reduced χ² 0.77 and rms W84 0.15″, 568 0.09″, F51 0.14″, G96 0.48″. The MPC's orbit for 2025 NP607 (a 16.687 AU, e 0.2959, i 12.510°) matches ours (a 16.707 AU, e 0.2967, i 12.505°). JPL's ephemeris for it lands 244″ from our 2019 positions and 15″ from our 2024 ones; the offset shrinks smoothly towards its observed arc, which is what a short arc run backwards looks like. Absolute magnitude H_r ≈ 10.8, which means a diameter of roughly 18–39 km for albedos between 0.20 and 0.04.

## Discussion
We linked this track independently in November 2026; Rubin's designation, which already contains the Catalina (G96) and Pan-STARRS (F51) tracklets we had also linked, reached the MPC orbit file on 13 November, after our last check. Credit for the discovery is Rubin's. Some detections sit where no other-night image covers the spot, so a faint star cannot be excluded there; they agree with the orbit. Our archival positions went to the MPC on 2026-11-19: the DECam batch is still unprocessed, and the MPC deleted the CFHT batch without giving a reason. The decisive next step is the MPC adding these positions to the designation, and refitting the orbit with them.

## Corrections
