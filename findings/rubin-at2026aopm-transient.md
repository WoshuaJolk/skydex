---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aopm-transient
name: Rubin LSSTCam AT 2026aopm
short_description: WIS-TNS AT 2026aopm (Other, i,r,z, 5 dets, 15.99 d, peak 22.854 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aopm (Report No. 338220, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141191870971911). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 5 epochs across i,r,z-LSST over 15.99 d (first 2026-10-30 00:51:07 UTC at r=23.248 AB; peak
  z=22.85 AB, flux ratio 1.44x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 335.878709 -10.594315
  cutouts:
  - src: findings/assets/rubin-at2026aopm-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aopm
coords:
  ra_deg: 335.878709
  dec_deg: -10.594315
  epoch_mjd: 61343.0355
identifiers:
- AT 2026aopm
- TNS Report 338220
- LSST-AP-DO-171141191870971911
- ICRS 335.878709 -10.594315
summary_rows:
- label: WIS-TNS
  value: AT 2026aopm (Report No. 338220)
  dim: 'Category: Other · Filed 2026-12-20 UTC · First r=23.248 AB'
- label: Rubin/LSST
  value: 5 clean dets · i,r,z · 15.99 d
  dim: Peak z=22.85 AB (2621 nJy) · ratio 1.44x
- label: First epoch
  value: 2026-10-30 00:51:07 UTC
  dim: MJD 61343.0355 · internal LSST-AP-DO-171141191870971911
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aopm (Other) · 5 LSST i,r,z dets · 15.99 d · peak 22.85 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.04
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=2)
      color: '#db2777'
      style: points
      points:
      - - 13.0203
        - 2033.61
        - 245.95
      - - 15.9771
        - 2076.82
        - 260.78
    - label: LSST r-band (n=2)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 1823.33
        - 157.7
      - - 15.9897
        - 2071.95
        - 166.12
    - label: LSST z-band (n=1)
      color: '#2563eb'
      style: points
      points:
      - - 13.0462
        - 2620.63
        - 439.77
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aopm-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (5 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aopm (Report No. 338220).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aopm (Report No. 338220); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aopm; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aopm` (Report No. `338220`, https://www.wis-tns.org/object/2026aopm), filed `2026-12-20` UTC as `Other` at J2000 `RA = 335.878709`, `Dec = -10.594315` (`LSST-AP-DO-171141191870971911`).
- **Rubin/LSST Light Curve:** `5` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,r,z` spanning `15.99 d` from `2026-10-30 00:51:07` UTC (`r = 23.248 AB`) with peak `z = 22.85 AB` (`2620.6 nJy`, flux ratio `1.44x`). Full table in `findings/code/rubin-at2026aopm-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aopm-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
