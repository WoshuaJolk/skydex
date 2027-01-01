---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aope-transient
name: Rubin LSSTCam AT 2026aope
short_description: WIS-TNS AT 2026aope (PSN, i,r, 26 dets, 38.98 d, peak 22.633 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aope (Report No. 338212, submitted
  as possible supernova (PSN)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171185213363716136). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 26 epochs across i,r-LSST over 38.98 d (first 2026-11-09 05:46:16 UTC at i=23.372 AB; peak r=22.63
  AB, flux ratio 1.98x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker, Swift LSXPS,
  or Astrogeo RFC matches prior to submission. Caveat: unclassified pending spectroscopy.'
claim_type: new discovery
status: candidate
kind: transient-candidate
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-20'
viewer: data-plot
images:
  crosshair: true
  fov_arcsec: 15.0
  scale_label: 3" (40 DR10 pixels)
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 53.837450 -28.435141
  cutouts:
  - src: findings/assets/rubin-at2026aope-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aope
coords:
  ra_deg: 53.83745
  dec_deg: -28.435141
  epoch_mjd: 61353.2405
identifiers:
- AT 2026aope
- TNS Report 338212
- LSST-AP-DO-171185213363716136
- ICRS 53.837450 -28.435141
summary_rows:
- label: WIS-TNS
  value: AT 2026aope (Report No. 338212)
  dim: 'Category: PSN · Filed 2026-12-20 UTC · First i=23.372 AB'
- label: Rubin/LSST
  value: 26 clean dets · i,r · 38.98 d
  dim: Peak r=22.63 AB (3213 nJy) · ratio 1.98x
- label: First epoch
  value: 2026-11-09 05:46:16 UTC
  dim: MJD 61353.2405 · internal LSST-AP-DO-171185213363716136
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aope (PSN) · 26 LSST i,r dets · 38.98 d · peak 22.63 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61353.24
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=12)
      color: '#db2777'
      style: points
      points:
      - - 0.0
        - 1625.77
        - 223.28
      - - 1.9956
        - 2077.54
        - 219.74
      - - 1.996
        - 1780.88
        - 195.56
      - - 18.0241
        - 1916.84
        - 325.09
      - - 19.984
        - 1980.07
        - 183.8
      - - 19.9846
        - 2266.39
        - 192.67
      - - 27.9606
        - 2639.61
        - 185.6
      - - 27.961
        - 2504.42
        - 196.96
      - - 30.0657
        - 2503.58
        - 224.01
      - - 35.9155
        - 2589.4
        - 226.5
      - - 37.9645
        - 2433.87
        - 204.32
      - - 37.965
        - 2765.66
        - 225.6
    - label: LSST r-band (n=14)
      color: '#ea580c'
      style: points
      points:
      - - 3.044
        - 2023.03
        - 121.31
      - - 3.0444
        - 1908.3
        - 112.95
      - - 5.0273
        - 2040.9
        - 122.2
      - - 5.0277
        - 2131.96
        - 121.54
      - - 20.9827
        - 2788.12
        - 314.7
      - - 20.9831
        - 2523.19
        - 297.49
      - - 26.9834
        - 2556.62
        - 101.34
      - - 26.9838
        - 2697.79
        - 101.96
      - - 28.968
        - 3212.89
        - 168.48
      - - 28.9684
        - 3041.87
        - 143.89
      - - 35.0702
        - 2894.54
        - 256.83
      - - 36.9443
        - 2781.28
        - 249.19
      - - 36.9448
        - 3175.74
        - 214.1
      - - 38.9765
        - 2987.94
        - 175.89
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aope-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (26 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aope (Report No. 338212).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aope (Report No. 338212); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aope; classified as PSN pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aope` (Report No. `338212`, https://www.wis-tns.org/object/2026aope), filed `2026-12-20` UTC as `PSN` at J2000 `RA = 53.837450`, `Dec = -28.435141` (`LSST-AP-DO-171185213363716136`).
- **Rubin/LSST Light Curve:** `26` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,r` spanning `38.98 d` from `2026-11-09 05:46:16` UTC (`i = 23.372 AB`) with peak `r = 22.63 AB` (`3212.9 nJy`, flux ratio `1.98x`). Full table in `findings/code/rubin-at2026aope-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aope-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
