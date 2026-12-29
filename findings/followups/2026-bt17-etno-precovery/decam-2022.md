---
parent: 2026-bt17-etno-precovery
id: decam-2022
title: "2026 BT17 in nine DECam images of 2022, where the precovery orbit puts it"
kind: follow-up
author: Gioele Cerati (@gioelecerati)
date: 2026-12-29
summary: "Nine DECam images from seven nights of April and May 2022 show 2026 BT17 within 0.31 arcsec of the place given by David Jiménez Alba's orbit. They fill the gap between 2021 and 2026 and leave the orbit where it was."
images:
  figure: findings/followups/2026-bt17-etno-precovery/assets/decam-2022/figure.webp
  figure_caption: "Top: the nine DECam images, 10 arcsec wide, north up, east left, UTC times, smoothed. Bottom: the same places, median of the other nights. The circle is 2.8 arcsec across."
reproduce:
  command: null
  files:
    - path: findings/followups/2026-bt17-etno-precovery/code/decam-2022/2026-BT17-W84-2022.psv
      label: "The nine positions in ADES"
    - path: findings/followups/2026-bt17-etno-precovery/code/decam-2022/detections.csv
      label: "Exposures, magnitudes, offsets from the prediction and residuals"
  data_inputs: "DECam images of programmes 2021A-0275, 2022A-491860 and 2022A-129183 from the NOIRLab Astro Data Archive. MPC observations of 2026 BT17. The parent page's 15 positions. Gaia DR3."
evidence:
  - label: Data checked
    value: "9 DECam exposures, 7 nights, 2022 April 24 to May 5 (g, r, i)"
  - label: Offset from the prediction
    value: "0.09 to 0.31 arcsec, from an orbit without the 2022 positions"
  - label: Shifted copies of the path as good
    value: "0 of 20,000 (weakest of the nine: S/N 4.6 here, at most 0.7 there)"
  - label: Orbit without the parent page's positions
    value: "a 236.4 ± 1.0 au, q 42.24 ± 0.03 au (Rubin and 2022 only)"
  - label: Orbit with all 45 rows
    value: "a 236.40 ± 0.07 au, e 0.8213, q 42.240 au, i 24.352° (barycentric)"
---

## Findings
These nine detections came out of a blind search. My linker had joined them into one slow object with no orbit to start from, and I recognised 2026 BT17 afterwards. The parent page has nothing from 2022, so this is a check that does not depend on it.

| Mid-exposure (UTC) | Band | RA (°) | Dec (°) | Error | S/N | Magnitude | Offset RA, Dec |
|---|---|---:|---:|---|---:|---|---|
| 2022-04-24 01:03:04 | g | 150.053121 | −7.828215 | 0.12″ | 4.9 | 23.87 ± 0.23 | +0.20″, +0.03″ |
| 2022-04-28 00:56:04 | i | 150.037550 | −7.789853 | 0.12″ | 6.2 | 23.39 ± 0.18 | +0.02″, −0.09″ |
| 2022-04-28 02:07:31 | g | 150.037438 | −7.789321 | 0.13″ | 6.7 | 23.87 ± 0.17 | +0.24″, +0.13″ |
| 2022-04-28 23:24:08 | i | 150.034789 | −7.781045 | 0.13″ | 5.1 | 23.11 ± 0.22 | +0.23″, −0.16″ |
| 2022-05-01 01:49:57 | g | 150.029496 | −7.761484 | 0.08″ | 9.1 | 24.11 ± 0.13 | +0.19″, −0.11″ |
| 2022-05-01 02:17:28 | g | 150.029475 | −7.761245 | 0.12″ | 7.1 | 24.19 ± 0.16 | +0.28″, +0.11″ |
| 2022-05-02 00:28:50 | g | 150.027632 | −7.752827 | 0.05″ | 11.2 | 23.88 ± 0.11 | +0.09″, −0.11″ |
| 2022-05-04 03:37:22 | r | 150.024494 | −7.733495 | 0.14″ | 6.0 | 23.23 ± 0.19 | −0.21″, +0.17″ |
| 2022-05-05 01:27:40 | r | 150.023756 | −7.725499 | 0.10″ | 7.1 | 23.64 ± 0.16 | −0.08″, −0.16″ |

The offsets are from an orbit fitted to the 21 Rubin positions and the parent page's 15, without these nine. I measured positions and magnitudes in the images against Gaia DR3 stars on the same chip. The magnitudes are on the Pan-STARRS scale.

- **Nothing fixed there.** The object moves 6.4 arcmin in 11 days. In the median of the other nights each of the nine places is empty. One frame has a bright spot at the place of April 28, 23:24, but the other six frames do not.
- **Colour.** The averages are g 23.99 ± 0.07, r 23.47 ± 0.12 and i 23.28 ± 0.14, so g−r is about 0.5, close to the parent page's value.

**Orbit.** Barycentric, 21 Rubin positions plus:

| Rows added | a (au) | e | q (au) |
|---|---|---|---|
| none | 240.9 ± 6.6 | 0.825 | 42.17 ± 0.12 |
| the parent page's 15 | 236.32 ± 0.08 | 0.8213 | 42.240 |
| my nine only | 236.4 ± 1.0 | 0.8213 | 42.236 ± 0.029 |
| all 24 | 236.40 ± 0.07 | 0.8213 | 42.240 |

Without any of the parent page's measurements the orbit comes out the same. With all 45 rows the scatter is 0.11″ and no row has to be dropped.

**Caveats.** The arc stays at 11.2 years, so the orbit improves only slightly. The nine positions sit on average 0.11″ east of the prediction, about three times the error of that average. In the fit with all rows the shift drops to 0.02″, so I read it as a small difference between the two sets of measurements. I have not sent them to the Minor Planet Center.

**Credit.** Rubin Observatory discovered 2026 BT17 and David Jiménez Alba made the first precovery. The images come from the DECam programmes of principal investigators Brout, Puzia and Miller. The search, measurements and checks were run with an AI agent (Claude) under my direction.
