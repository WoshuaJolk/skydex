---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aood-transient
name: Rubin LSSTCam AT 2026aood
short_description: WIS-TNS AT 2026aood (PSN, g,i,r,z, 31 dets, 47.95 d, peak 21.998 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aood (Report No. 338184, submitted
  as possible supernova (PSN)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141212155674724). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 31 epochs across g,i,r,z-LSST over 47.95 d (first 2026-10-30 02:39:37 UTC at g=22.951 AB; peak
  r=22.00 AB, flux ratio 11.19x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
  Swift LSXPS, or Astrogeo RFC matches prior to submission. Caveat: unclassified pending spectroscopy.'
claim_type: new discovery
status: candidate
kind: transient-candidate
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-19'
viewer: data-plot
images:
  crosshair: true
  fov_arcsec: 15.0
  scale_label: 3" (40 DR10 pixels)
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 7.703758 -45.182822
  cutouts:
  - src: findings/assets/rubin-at2026aood-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aood
coords:
  ra_deg: 7.703758
  dec_deg: -45.182822
  epoch_mjd: 61343.1109
identifiers:
- AT 2026aood
- TNS Report 338184
- LSST-AP-DO-171141212155674724
- ICRS 7.703758 -45.182822
summary_rows:
- label: WIS-TNS
  value: AT 2026aood (Report No. 338184)
  dim: 'Category: PSN · Filed 2026-12-19 UTC · First g=22.951 AB'
- label: Rubin/LSST
  value: 31 clean dets · g,i,r,z · 47.95 d
  dim: Peak r=22.00 AB (5767 nJy) · ratio 11.19x
- label: First epoch
  value: 2026-10-30 02:39:37 UTC
  dim: MJD 61343.1109 · internal LSST-AP-DO-171141212155674724
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aood (PSN) · 31 LSST g,i,r,z dets · 47.95 d · peak 22.00 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.11
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=9)
      color: '#16a34a'
      style: points
      points:
      - - 0.0
        - 2397.25
        - 142.29
      - - 0.0002
        - 2624.02
        - 138.94
      - - 7.9896
        - 1995.48
        - 240.25
      - - 9.001
        - 2341.79
        - 147.34
      - - 9.9859
        - 2186.89
        - 130.0
      - - 11.9904
        - 2263.29
        - 139.77
      - - 16.0639
        - 1664.16
        - 209.26
      - - 29.9331
        - 777.91
        - 115.65
      - - 31.9387
        - 515.52
        - 93.44
    - label: LSST i-band (n=9)
      color: '#db2777'
      style: points
      points:
      - - 7.9873
        - 4958.33
        - 448.41
      - - 7.9878
        - 5546.18
        - 423.57
      - - 11.9878
        - 5306.84
        - 293.8
      - - 16.069
        - 4550.17
        - 452.47
      - - 28.1368
        - 3153.91
        - 594.62
      - - 29.9305
        - 2334.23
        - 204.91
      - - 31.941
        - 2737.69
        - 160.16
      - - 37.9596
        - 1949.82
        - 128.49
      - - 47.9527
        - 1272.08
        - 156.44
    - label: LSST r-band (n=7)
      color: '#ea580c'
      style: points
      points:
      - - 6.9831
        - 4731.58
        - 125.68
      - - 6.9835
        - 4796.06
        - 130.91
      - - 8.9907
        - 5766.51
        - 244.47
      - - 9.0304
        - 5279.81
        - 191.83
      - - 12.9775
        - 4522.96
        - 161.09
      - - 12.978
        - 4451.76
        - 158.51
      - - 16.0352
        - 3869.96
        - 316.46
    - label: LSST z-band (n=6)
      color: '#2563eb'
      style: points
      points:
      - - 6.9887
        - 4345.21
        - 342.55
      - - 6.9891
        - 4651.49
        - 335.11
      - - 12.9752
        - 4104.29
        - 428.81
      - - 28.9496
        - 2912.5
        - 380.74
      - - 28.9501
        - 2973.25
        - 420.47
      - - 37.028
        - 3116.93
        - 556.35
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aood-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (31 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aood (Report No. 338184).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aood (Report No. 338184); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aood; classified as PSN pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aood` (Report No. `338184`, https://www.wis-tns.org/object/2026aood), filed `2026-12-19` UTC as `PSN` at J2000 `RA = 7.703758`, `Dec = -45.182822` (`LSST-AP-DO-171141212155674724`).
- **Rubin/LSST Light Curve:** `31` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r,z` spanning `47.95 d` from `2026-10-30 02:39:37` UTC (`g = 22.951 AB`) with peak `r = 22.00 AB` (`5766.5 nJy`, flux ratio `11.19x`). Full table in `findings/code/rubin-at2026aood-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aood-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
