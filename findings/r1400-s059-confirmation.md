---
id: r1400-s059-confirmation
name: R1400-S059
short_description: "First reported by @lbillings-pixel: a distant world near 98 au, now followed for 4.4 days"
claim: "Confirmation, not a new discovery: @lbillings-pixel published this object first, on 25 December 2026, as R1400-S059 (skydex.org/roman-1400-xmm-lss-tnos). Later Roman exposures show it where their detections predict, and the longer 4.4-day arc puts this candidate at 98.5 au from the Sun (likely range 97-101 au)."
claim_type: confirmation
kind: trans-Neptunian object
uat:
  - Trans-Neptunian objects
  - Detached objects
moving: true
discoverer: "First reported by @lbillings-pixel with Claude (Anthropic); confirmed by Josh Wolk (@WoshuaJolk) with Claude (Anthropic)"
discovered_date: "2026-12-25"
viewer: solar-orbit
images:
  cutouts:
    - src: findings/assets/r1400-s059-confirmation/epoch1.webp
      label: "Roman F146, 2026-12-23 12:59 UTC"
      crosshair: [0.511, 0.508]
    - src: findings/assets/r1400-s059-confirmation/epoch2.webp
      label: "Roman F146, 2026-12-24 07:55 UTC"
      crosshair: [0.493, 0.510]
    - src: findings/assets/r1400-s059-confirmation/epoch3.webp
      label: "Roman F129, 2026-12-24 23:47 UTC"
      crosshair: [0.488, 0.512]
    - src: findings/assets/r1400-s059-confirmation/epoch4.webp
      label: "Roman F146, 2026-12-27 17:44 UTC (new)"
      crosshair: [0.487, 0.498]
  fov_arcsec: 2.0
  scale_label: '0.5" (~36,000 km)'
coords:
  ra_deg: 35.129673
  dec_deg: -5.633402
  epoch_mjd: 61399.21989
identifiers: ["R1400-S059"]
summary_rows:
  - label: first reported by
    value: "@lbillings-pixel, 2026-12-25"
  - label: distance from Sun
    value: "98.5 au"
    dim: "likely 97-101 au"
  - label: arc
    value: "4.43 d, 23 exposures"
    dim: "16 of them in the original table"
  - label: brightness
    value: "AB 26.1"
viewer_data:
  dots:
    - [35.129673, -5.633402, 98.5]
reproduce:
  command: python3 findings/code/r1400-s059-confirmation/fit.py
  files:
    - path: findings/code/r1400-s059-confirmation/fit.py
      label: Distance fit, perihelion limits and prediction test
    - path: findings/code/r1400-s059-confirmation/astrometry.csv
      label: 23 single-exposure positions with Roman's location
  repo: null
  data_inputs: "Public Roman WFI program 1400 detector catalogues from MAST (exposure names in astrometry.csv)"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, High-Latitude Wide-Area Survey (program 1400)"
  measured_by: "Josh Wolk (@WoshuaJolk) with Claude (Anthropic), on Roman's public source catalogues"
  found_by: "@lbillings-pixel with Claude (Anthropic), 2026-12-25; found again independently by Josh Wolk (@WoshuaJolk) with Claude (Anthropic), 2026-12-28"
data:
  survey: Roman WFI program 1400, XMM-LSS field
  release: "MAST public products, pipeline 1.2.0, images of 23-27 December 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-28"
  sources: ["Skydex", "IMCCE SkyBoT", "JPL Small-Body Identification"]
  result: "Already published on Skydex as R1400-S059 on 25 December 2026. No match in SkyBoT or JPL."
reported_to: "Minor Planet Center, 2026-12-28, submission 2026-12-28T18:10:10.009_0000CSlA, pending review"
---

## Plain-language summary
@lbillings-pixel first reported this faint object three days ago, among [164 distant candidates in Roman images](https://skydex.org/roman-1400-xmm-lss-tnos). We came across it separately, and newer images show it exactly where their data say it should be: about 98 times farther from the Sun than Earth is.

## Introduction
R1400-S059 was the farthest object in the original batch, at 93-113 au. We found it in our own blind search of the same field before we had seen that page, so this entry confirms their object and claims no discovery.

## Methods
We used positions from Roman's public catalogues of single exposures and fitted position, motion and parallax with Roman's own location, without assuming a bound orbit. Our search linked 171 moving objects, against none when the parallax was reversed; two known Kuiper belt objects came out about 1 per cent too close. As a test, we fitted only the 16 detections in the original table and predicted the seven they did not include.

## Results
All seven were found. The two from 27 December, 2.5 days after the last original detection, lie 0.08 arcsec from the prediction, whose expected error is 0.17 arcsec.

| Quantity | Value |
|---|---|
| Distance from the Sun | 98.5 au (formal 95%: 97.1-99.9; likely 97-101) |
| Leaving out any one day | 98.0-100.3 au |
| Smallest perihelion, if bound | 54 au (formal 95%: 50-58) |

If it is bound, it stays well beyond Neptune, as detached objects do. On distance alone it would rank about fourth to sixth among known Solar System objects, in a near-tie with 2020 FY30 and 2020 FA31.

## Discussion
This is not an independent data set: 16 of the 23 detections are the same catalogue entries, and only the later exposures are new. The arc is 4.4 days, so there is no orbit, and the motion along the line of sight is unmeasured; true errors may exceed the formal ones. The perihelion limit leans on the 27 December images: without them, the chance that it exceeds 45 au falls from over 99 to about 75 per cent. We left out two exposures blended with a background source. Images weeks from now would settle the orbit.
