---
superseded_by: 2017-ht119
id: jwlaa
name: JWLAA
short_description: ~600 km dwarf planet candidate twice as far as Pluto
subtitle: 5:2 resonant TNO · ~600 km dwarf planet candidate · 78.6 AU
claim: Dwarf-planet candidate JWLAA discovered in Rubin DP2 at 78.6 AU and confirmed across a 12.3-year archival CFHT MegaCam
  and DECam arc (2013–2025).
claim_type: new discovery
status: reported
kind: dwarf-planet-candidate
moving: true
discoverer: Joshua Wolk, Will DePue, Luke Farritor (@WoshuaJolk)
discovered_date: '2026-11-10'
viewer: solar-orbit
coords:
  ra_deg: 251.589
  dec_deg: -32.005
  epoch_mjd: 60875.0
identifiers:
- JWLAA
- AP3258
- MGR-DP2-A
images:
  cutouts:
  - src: findings/assets/jwlaa/cfht_1.webp
    label: CFHT MegaCam r · 2013-04-08 (1/3)
  - src: findings/assets/jwlaa/cfht_2.webp
    label: CFHT MegaCam r · 2013-04-08 (2/3)
  - src: findings/assets/jwlaa/cfht_3.webp
    label: CFHT MegaCam r · 2013-04-08 (3/3)
  - src: findings/assets/jwlaa/cfht_4.webp
    label: CFHT MegaCam r · 2017-04-21 (1/3)
  - src: findings/assets/jwlaa/cfht_5.webp
    label: CFHT MegaCam r · 2017-04-21 (2/3)
  - src: findings/assets/jwlaa/cfht_6.webp
    label: CFHT MegaCam r · 2017-04-21 (3/3)
  fov_arcsec: 9.5
  scale_label: 2.5" (~140,000 km)
summary_rows:
- label: size
  value: ~600 km
  dim: 475–725 km (68%) · H_V 4.01
- label: orbit
  value: a 55.26 AU · e 0.428 · i 12.19°
  dim: 5:2 resonance · q 31.6 AU
- label: distance
  value: 78.60 AU
  dim: near aphelion (Q 78.93 AU)
- label: arc
  value: 12.3 yr (2013–2025)
  dim: CFHT · DECam · Rubin X05 · RMS 0.08"
viewer_data:
  export_pill: a = 55.26 AU · 78.6 AU now · ~600 km
  el:
    a: 55.25734
    e: 0.428401
    i: 12.18984
    node: 305.19336
    peri: 134.88248
    M0: 166.39731
    n: 0.0023994906
    epoch: 2460868.23578
  obs_jd:
  - 2456391.11781
  - 2456391.12485
  - 2456391.1319
  - 2456794.7928
  - 2457083.85833
  - 2457865.08242
  - 2457865.08503
  - 2457865.08763
  - 2457936.54104
  - 2458250.70961
  - 2458250.71142
  - 2458604.71141
  - 2458642.77331
  - 2460858.6
  - 2460868.6
  - 2460875.6
  nights:
  - - 2456391.11781
    - 0
    - W84
  - - 2456391.12485
    - 0
    - W84
  - - 2456391.1319
    - 0
    - W84
  - - 2456794.7928
    - 0
    - W84
  - - 2457083.85833
    - 0
    - W84
  - - 2457865.08242
    - 0
    - W84
  - - 2457865.08503
    - 0
    - W84
  - - 2457865.08763
    - 0
    - W84
  - - 2457936.54104
    - 0
    - W84
  - - 2458250.70961
    - 0
    - W84
  - - 2458250.71142
    - 0
    - W84
  - - 2458604.71141
    - 0
    - W84
  - - 2458642.77331
    - 0
    - W84
  - - 2460858.6
    - 1
    - X05
  - - 2460868.6
    - 1
    - X05
  - - 2460875.6
    - 1
    - X05
credit:
  observed_by: CFHT MegaCam (CADC), DECam (NOIRLab), NSF-DOE Vera C. Rubin Observatory
  measured_by: Joshua Wolk, Will DePue, Luke Farritor
  found_by: Macrogrants (with Rubin SSP vetting by M. Juric, dynamics by J. Murtagh & C. Chandler)
data:
  survey: Rubin DP2 + CFHT MegaCam + DECam
  release: DP2 / public CADC & NOIRLab archives
  usage_rules: Public CFHT cutouts only; no proprietary Rubin images shown
known_check:
  date: '2026-11-10'
  sources:
  - MPC Distant.txt
  - MPC ITF
  - JPL SBDB
  result: No known object within 0.4 deg (nearest 2004 TY328 at 196").
reported_to: MPC as JWLAA (2026-11-10, submission 2026-11-10T05:59:45.452_0000CJZY)
---

## Evidence
Linked on 6 nights in Rubin DP2 8° from the Galactic plane, then independently recovered in 6 public CFHT MegaCam exposures (2013-04-08, 2017-04-21) and 7 clean DECam exposures (2014–2019). The 13 archival positions alone predict the 2025 Rubin detections to 0.3", and the combined n-body fit yields RMS 0.078" (one Rubin row dropped on Rubin SSP review). Reversed-parallax and rotated-sky null controls produce 0 chains.

## Measured
- 2025-07-19 position: RA 251.589°, Dec -32.005° (b = +8°).
- Photometry: H_r = 3.64 ± 0.07, g - r = 1.05, phase-corrected H_V = 4.01.
- Barycentric osculating elements (DE440s): a = 55.257 ± 0.003 AU, e = 0.42840 ± 0.00004, i = 12.1898°, q = 31.59 AU, Q = 78.93 AU.

## Inferred
- Diameter ~600 km (68% range 475–725 km from TNO albedo prior; 395–987 km for p_V = 0.25–0.04).
- Dynamical classification: likely 5:2 mean-motion resonance with Neptune (P ≈ 410 yr).
