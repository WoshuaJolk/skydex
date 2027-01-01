---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aopg-transient
name: Rubin LSSTCam AT 2026aopg
short_description: WIS-TNS AT 2026aopg (Other, i,r,z, 8 dets, 15.96 d, peak 22.116 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aopg (Report No. 338214, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141198040793106). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 8 epochs across i,r,z-LSST over 15.96 d (first 2026-10-30 01:21:01 UTC at r=22.570 AB; peak
  z=22.12 AB, flux ratio 1.62x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
  Swift LSXPS, or Astrogeo RFC matches prior to submission. Caveat: unclassified pending spectroscopy.'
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 346.458590 -3.630779
  cutouts:
  - src: findings/assets/rubin-at2026aopg-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aopg
coords:
  ra_deg: 346.45859
  dec_deg: -3.630779
  epoch_mjd: 61343.0563
identifiers:
- AT 2026aopg
- TNS Report 338214
- LSST-AP-DO-171141198040793106
- ICRS 346.458590 -3.630779
summary_rows:
- label: WIS-TNS
  value: AT 2026aopg (Report No. 338214)
  dim: 'Category: Other · Filed 2026-12-20 UTC · First r=22.570 AB'
- label: Rubin/LSST
  value: 8 clean dets · i,r,z · 15.96 d
  dim: Peak z=22.12 AB (5171 nJy) · ratio 1.62x
- label: First epoch
  value: 2026-10-30 01:21:01 UTC
  dim: MJD 61343.0563 · internal LSST-AP-DO-171141198040793106
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aopg (Other) · 8 LSST i,r,z dets · 15.96 d · peak 22.12 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.06
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=4)
      color: '#db2777'
      style: points
      points:
      - - 0.026
        - 4001.82
        - 330.79
      - - 0.0273
        - 4281.91
        - 295.93
      - - 12.9927
        - 4425.12
        - 267.04
      - - 15.9593
        - 3191.58
        - 245.27
    - label: LSST r-band (n=3)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 3403.69
        - 183.32
      - - 0.0015
        - 3197.4
        - 168.04
      - - 10.9782
        - 3358.53
        - 270.19
    - label: LSST z-band (n=1)
      color: '#2563eb'
      style: points
      points:
      - - 13.0185
        - 5170.84
        - 441.43
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aopg-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (8 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aopg (Report No. 338214).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aopg (Report No. 338214); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aopg; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aopg` (Report No. `338214`, https://www.wis-tns.org/object/2026aopg), filed `2026-12-20` UTC as `Other` at J2000 `RA = 346.458590`, `Dec = -3.630779` (`LSST-AP-DO-171141198040793106`).
- **Rubin/LSST Light Curve:** `8` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,r,z` spanning `15.96 d` from `2026-10-30 01:21:01` UTC (`r = 22.570 AB`) with peak `z = 22.12 AB` (`5170.8 nJy`, flux ratio `1.62x`). Full table in `findings/code/rubin-at2026aopg-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aopg-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
