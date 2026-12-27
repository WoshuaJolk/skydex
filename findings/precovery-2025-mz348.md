---
id: precovery-2025-mz348
name: 2025 MZ348
short_description: "Older images trace a bright object beyond Neptune back to 2021, four years before its discovery"
claim: "Six candidate DECam positions on four nights from 2021 to 2023 extend the 69-day Rubin arc of 2025 MZ348 to 4.1 years. A joint fit gives a barycentric semimajor axis of 47.83 au and a perihelion of 37.45 au."
claim_type: precovery
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Small Solar System bodies
moving: true

discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-27"

viewer: figure
images:
  figure: findings/assets/precovery-2025-mz348/cutouts.webp
  figure_caption: "Top: DECam at the predicted place. Bottom: same place, other nights. Dates are Chile local. Two frames were dropped."

identifiers:
  mpc: "2025 MZ348"

summary_rows:
  - label: arc
    value: "69 days to 4.1 years"
    dim: "6 DECam and 20 Rubin positions"
  - label: orbit
    value: "a 47.83 au, q 37.45 au"
    dim: "barycentric, e = 0.217, i = 11.18 deg"
  - label: shifted-sky control
    value: "0 of 1,024"
    dim: "real score 44.1, best control 33.3"

reproduce:
  command: null
  files:
    - path: findings/code/precovery-2025-mz348/astrometry.psv
      label: "The four DECam positions sent to the MPC (ADES PSV)"
  data_inputs: "Public MPC astrometry for 2025 MZ348, public DECam images from the NOIRLab Astro Data Archive (proposals 2019A-0305 and 2014B-0404), Gaia DR3 and Pan-STARRS DR2."

credit:
  observed_by: "Discovery and 2025 positions: Vera C. Rubin Observatory (X05). DECam images: D. James, A. Drlica-Wagner, S. Mau, P. Ferguson (2019A-0305); D. Schlegel, S. Tolley (2014B-0404)."
  measured_by: "Rubin Observatory for the 2025 positions. Wentao Li, Samir Mohammad and Mithil Salunkhe, equally, for the DECam positions."
  found_by: "Rubin Observatory discovered the object. Wentao Li, Samir Mohammad and Mithil Salunkhe, equally, found it in the older images. Claude (Anthropic) helped prepare this text."

data:
  survey: "DECam on the Blanco 4 m telescope (W84) and Rubin Observatory (X05)"
  release: "NOIRLab Astro Data Archive and published MPC observations"
  usage_rules: "Public images and published astrometry only."

known_check:
  date: "2026-12-27"
  sources:
    - "Minor Planet Center observations"
    - "Skydex"
  result: "The MPC listed 20 positions, all from Rubin between 2025-06-30 and 2025-09-07. Skydex had no report of earlier images of this object."

reported_to: "Minor Planet Center, 2026-12-27, four of the six positions, submission 2026-12-27T15:18:06.432_0000CSUZ, pending"
---

## Plain-language summary

Rubin Observatory discovered 2025 MZ348 beyond Neptune in 2025. We found it in public images taken as early as July 2021, which gives a much longer view of its orbit.

## Introduction

The published Rubin positions cover only 69 days, from 30 June to 7 September 2025. Older images can tie down an orbit that such a short arc leaves loose.

## Methods

We measured eight archival DECam frames near the predicted path against Gaia DR3, fitting the object together with its nearest fixed star. We kept frames within 0.25″ of a joint orbit and dropped two. As a control, we repeated the linking search 1,024 times with the nights shifted on the sky.

## Results

Six positions on four nights fit one orbit with the 20 Rubin positions. The DECam rms is 0.04″. The barycentric orbit has a = 47.834 au, e = 0.2171, q = 37.451 au and i = 11.180°. None of the 1,024 controls reached the real linking score of 44.1, and the best scored 33.3.

| Night (UTC) | Filter | Magnitude | S/N | Offset from orbit |
|---|---|---:|---:|---:|
| 2021-07-27 | z | 22.22 | 7.7 | 0.01″ |
| 2021-07-27 | z | 22.08 | 7.6 | 0.01″ |
| 2022-09-15 | g | 23.31 | 7.6 | 0.03″ |
| 2023-06-16 | r | 22.63 | 14.0 | 0.03″ |
| 2023-06-16 | r | 22.64 | 13.5 | 0.04″ |
| 2023-06-18 | r | 22.63 | 10.8 | 0.09″ |

## Discussion

The small offsets are partly a result of the 0.25″ cut, and the control score uses only five of the six frames. The 2023-06-18 position needed a two-source fit because a star lies 2.4″ away. One 2021 frame is at a chip edge and has no comparison image. We dropped a 2019 frame (0.32″ from the orbit) and an August 2022 frame (a star 0.48″ away).

The Minor Planet Center has received the four positions from the two nights with paired exposures, but has not yet accepted them. The orbit above also uses the two single-exposure nights, which we have not sent. An independent measurement of the same frames would be the best next test.
