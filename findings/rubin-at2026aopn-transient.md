---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aopn-transient
name: Rubin LSSTCam AT 2026aopn
short_description: WIS-TNS AT 2026aopn (Other, i,z, 6 dets, 15.94 d, peak 21.196 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aopn (Report No. 338221, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141204222672930). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 6 epochs across i,z-LSST over 15.94 d (first 2026-10-30 01:54:33 UTC at i=21.894 AB; peak z=21.20
  AB, flux ratio 2.24x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker, Swift LSXPS,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 349.444817 -5.959029
  cutouts:
  - src: findings/assets/rubin-at2026aopn-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aopn
coords:
  ra_deg: 349.444817
  dec_deg: -5.959029
  epoch_mjd: 61343.0796
identifiers:
- AT 2026aopn
- TNS Report 338221
- LSST-AP-DO-171141204222672930
- ICRS 349.444817 -5.959029
summary_rows:
- label: WIS-TNS
  value: AT 2026aopn (Report No. 338221)
  dim: 'Category: Other · Filed 2026-12-20 UTC · First i=21.894 AB'
- label: Rubin/LSST
  value: 6 clean dets · i,z · 15.94 d
  dim: Peak z=21.20 AB (12073 nJy) · ratio 2.24x
- label: First epoch
  value: 2026-10-30 01:54:33 UTC
  dim: MJD 61343.0796 · internal LSST-AP-DO-171141204222672930
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aopn (Other) · 6 LSST i,z dets · 15.94 d · peak 21.20 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.08
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=5)
      color: '#db2777'
      style: points
      points:
      - - 0.0
        - 6347.13
        - 324.26
      - - 10.9421
        - 5392.05
        - 549.74
      - - 10.9434
        - 6174.64
        - 453.53
      - - 12.969
        - 6677.34
        - 329.24
      - - 15.9356
        - 5942.07
        - 335.15
    - label: LSST z-band (n=1)
      color: '#2563eb'
      style: points
      points:
      - - 12.9947
        - 12073.23
        - 511.53
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aopn-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (6 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aopn (Report No. 338221).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aopn (Report No. 338221); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aopn; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aopn` (Report No. `338221`, https://www.wis-tns.org/object/2026aopn), filed `2026-12-20` UTC as `Other` at J2000 `RA = 349.444817`, `Dec = -5.959029` (`LSST-AP-DO-171141204222672930`).
- **Rubin/LSST Light Curve:** `6` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,z` spanning `15.94 d` from `2026-10-30 01:54:33` UTC (`i = 21.894 AB`) with peak `z = 21.20 AB` (`12073.2 nJy`, flux ratio `2.24x`). Full table in `findings/code/rubin-at2026aopn-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aopn-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
