---
id: precovery-2026-ho17
name: 2026 HO17
short_description: Images from 2014 to 2021 trace a distant 2026 discovery back 12 years along its 2,400-year orbit
claim: Eighteen candidate DECam positions on seven nights from 2014 to 2021 extend the 69-day Rubin arc of 2026 HO17 to 12 years. A joint fit gives a barycentric semimajor axis of 179.36 ± 0.03 au and a perihelion of 35.86 au.
claim_type: precovery
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Small Solar System bodies
moving: true
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
discovered_date: '2026-12-25'
viewer: solar-orbit
identifiers:
  mpc: 2026 HO17
summary_rows:
- label: arc
  value: 69 days to 12 years
  dim: 18 DECam and 12 Rubin positions
- label: orbit
  value: a 179.36 ± 0.03 au, q 35.86 au
  dim: barycentric, e = 0.800, i = 7.21 deg
- label: shifted-sky control
  value: 0 of 2,100
  dim: shifted searches reaching 4 or more nights
viewer_data:
  el:
    a: 179.36
    e: 0.80007
    i: 7.208
    node: 147.292
    peri: 81.412
    M0: 0.63159
    n: 0.0004106
    epoch: 2461165.5
  obs_jd:
  - 2456770.67
  - 2456770.67
  - 2456770.67
  - 2456770.68
  - 2456771.69
  - 2456771.69
  - 2456771.69
  - 2456771.7
  - 2456771.7
  - 2456772.69
  - 2456772.69
  - 2456772.69
  - 2456772.7
  - 2456772.7
  - 2457487.75
  - 2458255.61
  - 2458543.9
  - 2459336.81
  - 2461151.77
  - 2461157.69
  - 2461158.69
  - 2461159.7
  - 2461180.7
  - 2461180.7
  - 2461182.74
  - 2461184.7
  - 2461185.64
  - 2461187.64
  - 2461203.57
  - 2461220.55
reproduce:
  command: null
  files:
  - path: findings/code/precovery-2026-ho17/astrometry.psv
    label: The 14 DECam positions sent to the MPC (ADES PSV)
  data_inputs: Public MPC X05 astrometry for 2026 HO17 and public calibrated DECam images from the NOIRLab Astro Data Archive (proposals 2013B-0536, 2014B-0404, 2019A-0305, 2021A-0149), cross-checked against Gaia DR3 and Legacy Surveys DR10.
credit:
  observed_by: 'Discovery and 2026 positions: Vera C. Rubin Observatory (X05). Original DECam observers from NOIRLab archive headers: L. Allen, D. Herrera, D. James (2013B-0536); A. Dey, D. James, E. Savary, A. Prakash (2014B-0404); A. Pace, J. Carlin (2019A-0305); A. Zenteno (2021A-0149).'
  measured_by: Rubin Observatory for the 2026 positions. Wentao Li, Samir Mohammad and Mithil Salunkhe, equally, for the DECam positions.
  found_by: Rubin Observatory discovered the object. Wentao Li, Samir Mohammad and Mithil Salunkhe, equally, found it in the older images. Claude (Anthropic) helped prepare this text.
data:
  survey: DECam on the Blanco 4 m telescope (W84) and Rubin Observatory (X05)
  release: NOIRLab Astro Data Archive and published MPC observations
  usage_rules: Public images and published astrometry only.
known_check:
  date: '2026-12-27'
  sources:
  - Minor Planet Center observations
  - Skydex
  result: The MPC listed 12 positions, all from Rubin in 2026. On Skydex, our own 100-outer-solar-system-finds catalog already lists this precovery. This entry gives its measurements.
reported_to: Minor Planet Center, 2026-12-27, 14 of the 18 positions, submission 2026-12-27T15:35:58.109_0000CSUc, pending
---

## Plain-language summary

Rubin Observatory discovered 2026 HO17 beyond Neptune in 2026. We found it in public images taken as early as 2014, which extends the record of its orbit to 12 years.

## Introduction

The published Rubin positions run from 21 April to 29 June 2026, too short a span to fix the size of such a wide orbit. Older images can. We first listed this find in our [catalog of 100 outer Solar System objects](https://skydex.org/100-outer-solar-system-finds). This entry gives the measurements.

## Methods

We followed the Rubin orbit back through public DECam catalogs, then measured the object in the images against Gaia DR3 stars. Shifting the search on the sky 2,100 times never gave a match on four or more nights. The orbit from six nights predicted the seventh, on 2 May 2021, before we looked at that image.

## Results

One orbit fits all 18 DECam and 12 Rubin positions with an rms of 0.06″ per coordinate. The barycentric orbit, for 5 May 2026, has a = 179.36 ± 0.03 au, e = 0.800, q = 35.86 au and i = 7.21°. Every left-out night falls within 0.37″ of its prediction. For an assumed reflectivity of 4 to 9%, its brightness suggests a diameter of roughly 120 to 200 km.

| Night (UTC) | Filter | Positions | Peak S/N | Miss |
|---|---|---:|---:|---:|
| 2014-04-23 | VR | 4 | 9.3 | 0.27″ |
| 2014-04-24 | VR | 5 | 9.6 | 0.29″ |
| 2014-04-25 | VR | 5 | 9.6 | 0.37″ |
| 2016-04-09 | r | 1 | 7.5 | 0.11″ |
| 2018-05-17 | r | 1 | 9.6 | 0.07″ |
| 2019-03-01 | i | 1 | 12.1 | 0.02″ |
| 2021-05-02 | i | 1 | 7.4 | 0.17″ |

The last column is the miss when that night is left out of the fit.

## Discussion

We left out four weak or poorly shaped detections. A faint source lies 2.5″ from the 2018 detection, and masking it barely changes the signal. Four of the seven nights have only one usable position.

The Minor Planet Center has received the 14 positions from April 2014 but has not yet accepted them. With the 2026 data, those 14 alone give a = 178.6 ± 0.6 au. The orbit above also uses the four single-position nights, which we have not sent. New positions in 2027 would be the best next test.
