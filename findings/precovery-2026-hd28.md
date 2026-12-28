---
id: precovery-2026-hd28
name: 2026 HD28
short_description: Images from 2014 to 2019 trace a distant 2026 discovery back 12 years along its steeply tilted orbit
claim: Ten candidate DECam positions on seven nights from 2014 to 2019 extend the 75-day Rubin arc of 2026 HD28 to 12 years. A joint fit gives a barycentric semimajor axis of 171.44 ± 0.014 au and a perihelion of 33.57 au.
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
  mpc: 2026 HD28
summary_rows:
- label: arc
  value: 75 days to 12 years
  dim: 10 DECam and 10 Rubin positions
- label: orbit
  value: a 171.44 ± 0.014 au, q 33.57 au
  dim: barycentric, e = 0.804, i = 40.72 deg
- label: shifted-sky control
  value: 0 of 429
  dim: shifted searches reaching 3 or more nights
viewer_data:
  el:
    a: 171.44
    e: 0.80418
    i: 40.719
    node: 233.88
    peri: 26.626
    M0: 1.16405
    n: 0.00043936
    epoch: 2461165.5
  obs_jd:
  - 2456855.51
  - 2456855.51
  - 2457077.8
  - 2457077.8
  - 2457455.88
  - 2457951.67
  - 2457951.67
  - 2458635.76
  - 2458641.78
  - 2458717.55
  - 2461160.78
  - 2461161.8
  - 2461162.79
  - 2461186.79
  - 2461189.74
  - 2461189.74
  - 2461196.75
  - 2461222.75
  - 2461235.68
  - 2461235.7
reproduce:
  command: null
  files:
  - path: findings/code/precovery-2026-hd28/astrometry.psv
    label: The 6 DECam positions sent to the MPC (ADES PSV)
  data_inputs: Public MPC X05 astrometry for 2026 HD28 and public calibrated DECam images from the NOIRLab Astro Data Archive (proposals 2014A-0239, 2015A-0371, 2016A-0189, 2017A-0389, 2019A-0305), cross-checked against Gaia DR3 and Legacy Surveys DR10.
credit:
  observed_by: 'Discovery and 2026 positions: Vera C. Rubin Observatory (X05). Original DECam observers from NOIRLab archive headers: A. De Cia, C. Smith (2014A-0239); A. Zenteno (2015A-0371); A. Rest (2016A-0189); K. Vivas (2017A-0389); M. McNanna, B. Mutlu-Pakdil, A. Hughes, A. Drlica-Wagner (2019A-0305).'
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
  result: The MPC listed 10 positions, all from Rubin in 2026. On Skydex, our own 100-outer-solar-system-finds catalog already lists this precovery. This entry gives its measurements.
reported_to: Minor Planet Center, 2026-12-27, 6 of the 10 positions, submission 2026-12-27T15:36:30.455_0000CSUd, pending
---

## Plain-language summary

Rubin Observatory discovered 2026 HD28 beyond Neptune in 2026. We found it in public images taken as early as 2014, which extends the record of its orbit to 12 years.

## Introduction

The published Rubin positions run from 30 April to 14 July 2026, too short a span to fix the size of such a wide orbit. Older images can. We first listed this find in our [catalog of 100 outer Solar System objects](https://skydex.org/100-outer-solar-system-finds). This entry gives the measurements.

## Methods

We followed the Rubin orbit back through public DECam catalogs, then measured the object in the images against Gaia DR3 stars. Shifting the search on the sky 429 times never gave a match on three or more nights. Images from other dates show empty sky at all seven positions.

## Results

One orbit fits all 10 DECam and 10 Rubin positions with an rms of 0.06″ per coordinate. The barycentric orbit, for 5 May 2026, has a = 171.44 ± 0.014 au, e = 0.804, q = 33.57 au and i = 40.72°. Every left-out year falls within 0.2″ of its prediction, and a second orbit fitter gives the same semimajor axis. For an assumed reflectivity of 4 to 9%, its brightness suggests a diameter of roughly 130 to 190 km.

| Night (UTC) | Filter | Positions | Peak S/N | Miss |
|---|---|---:|---:|---:|
| 2014-07-17 | r | 2 | 14.7 | 0.05″ |
| 2015-02-24 | r | 2 | 10.7 | 0.11″ |
| 2016-03-08 | VR | 1 | 20.0 | 0.02″ |
| 2017-07-17 | VR | 2 | 9.3 | 0.18″ |
| 2019-06-01 | g | 1 | 11.3 | 0.11″ |
| 2019-06-07 | g | 1 | 8.5 | 0.12″ |
| 2019-08-22 | g | 1 | 7.9 | 0.08″ |

The last column is the miss when that year is left out of the fit.

## Discussion

We left out three weak or blended detections. The object looks 0.4 to 0.7 mag brighter in June 2019 than on the other nights. That may be rotation, but a faint second exposure leaves it uncertain. Four of the seven nights have only one usable position.

The Minor Planet Center has received the six positions from the paired nights in 2014, 2015 and 2017 but has not yet accepted them. The orbit above also uses the four single-position nights, which we have not sent. New positions in 2027 would be the best next test.
