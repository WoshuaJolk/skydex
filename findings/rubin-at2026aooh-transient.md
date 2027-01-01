---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aooh-transient
name: Rubin LSSTCam AT 2026aooh
short_description: WIS-TNS AT 2026aooh (PSN, g,i,r,z, 10 dets, 29.94 d, peak 23.093 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aooh (Report No. 338188, submitted
  as possible supernova (PSN)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171172017774002239). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 10 epochs across g,i,r,z-LSST over 29.94 d (first 2026-11-06 05:22:32 UTC at r=23.461 AB; peak
  z=23.09 AB, flux ratio 4.27x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 59.618963 -48.826172
  cutouts:
  - src: findings/assets/rubin-at2026aooh-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aooh
coords:
  ra_deg: 59.618963
  dec_deg: -48.826172
  epoch_mjd: 61350.224
identifiers:
- AT 2026aooh
- TNS Report 338188
- LSST-AP-DO-171172017774002239
- ICRS 59.618963 -48.826172
summary_rows:
- label: WIS-TNS
  value: AT 2026aooh (Report No. 338188)
  dim: 'Category: PSN · Filed 2026-12-19 UTC · First r=23.461 AB'
- label: Rubin/LSST
  value: 10 clean dets · g,i,r,z · 29.94 d
  dim: Peak z=23.09 AB (2102 nJy) · ratio 4.27x
- label: First epoch
  value: 2026-11-06 05:22:32 UTC
  dim: MJD 61350.2240 · internal LSST-AP-DO-171172017774002239
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aooh (PSN) · 10 LSST g,i,r,z dets · 29.94 d · peak 23.09 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61350.22
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=3)
      color: '#16a34a'
      style: points
      points:
      - - 2.9919
        - 696.06
        - 109.77
      - - 5.0174
        - 629.63
        - 89.27
      - - 24.9367
        - 492.52
        - 88.49
    - label: LSST i-band (n=2)
      color: '#db2777'
      style: points
      points:
      - - 2.9942
        - 1646.15
        - 229.14
      - - 24.939
        - 1142.01
        - 185.97
    - label: LSST r-band (n=4)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 1498.92
        - 135.26
      - - 5.9995
        - 1106.69
        - 104.67
      - - 7.9811
        - 1298.1
        - 133.85
      - - 29.9384
        - 1083.12
        - 120.87
    - label: LSST z-band (n=1)
      color: '#2563eb'
      style: points
      points:
      - - 6.0019
        - 2101.98
        - 350.78
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aooh-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (10 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aooh (Report No. 338188).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aooh (Report No. 338188); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aooh; classified as PSN pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aooh` (Report No. `338188`, https://www.wis-tns.org/object/2026aooh), filed `2026-12-19` UTC as `PSN` at J2000 `RA = 59.618963`, `Dec = -48.826172` (`LSST-AP-DO-171172017774002239`).
- **Rubin/LSST Light Curve:** `10` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r,z` spanning `29.94 d` from `2026-11-06 05:22:32` UTC (`r = 23.461 AB`) with peak `z = 23.09 AB` (`2102.0 nJy`, flux ratio `4.27x`). Full table in `findings/code/rubin-at2026aooh-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aooh-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
