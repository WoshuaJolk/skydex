---
id: 2025-wx46-roman-recovery
name: "2025 WX46, found again by Roman"
short_description: "A distant icy world, last reported in January 2026, found again 11 months later in Roman survey images"
claim: "2025 WX46, a trans-Neptunian object known from 49 days of Rubin observations, is in seven public Roman exposures of 25-27 December 2026, 15 arcsec from its predicted place and within the error of the prediction. The arc grows to 399 days and the orbit becomes a = 141-168 au, q = 38.2-39.4 au, i = 20.1 deg (95 per cent)."
claim_type: recovery
kind: trans-Neptunian object
uat:
  - Trans-Neptunian objects
  - Scattered disk objects
moving: true
discoverer: "J. Cody (@sfjc)"
discovered_date: "2026-12-29"
viewer: solar-orbit
identifiers: ["2025 WX46", "K25W46X"]
images:
  cutouts:
    - src: findings/assets/2025-wx46-roman-recovery/epoch1.webp
      label: "Roman F129, 2026-12-25 12:15 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2025-wx46-roman-recovery/epoch2.webp
      label: "Roman F106, 2026-12-26 05:51 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2025-wx46-roman-recovery/epoch3.webp
      label: "Roman F146, 2026-12-27 11:33 UTC"
      crosshair: [0.5, 0.5]
  fov_arcsec: 3.2
  scale_label: '3.2" wide (~105,000 km at the object), north up, east left'
  figure: findings/assets/2025-wx46-roman-recovery/figure.webp
  figure_caption: "2025 WX46 in all seven exposures, their median, and the same four places on other dates (3.2 arcsec wide)"
coords:
  ra_deg: 37.3835914
  dec_deg: -4.2768722
  epoch_mjd: 61399.5107376
summary_rows:
  - label: new positions
    value: "7 on 3 dates, 25-27 December 2026"
    dim: "Roman WFI, four filters, AB 23.5-24.0"
  - label: observed arc
    value: "399 days, was 49"
    dim: "23 November 2025 to 27 December 2026"
  - label: orbit
    value: "a 141-168 au, q 38.2-39.4 au, i 20.1 deg"
    dim: "95 per cent; heliocentric; from the 49 days alone a was 105 au or more"
  - label: distance
    value: "46.3 au from the Sun in late 2025, 45.9 now"
viewer_data:
  export_pill: "2025 WX46 · Rubin 2025-26 and Roman 2026"
  el:
    a: 151.06125
    e: 0.74329
    i: 20.10949
    node: 153.30835
    peri: 293.22918
    M0: -5.57013
    n: 0.0005308532
    epoch: 2461400.5
  obs_jd: [2461002.722953, 2461006.707157, 2461006.707642, 2461006.708178, 2461006.708669, 2461007.576483, 2461008.557704, 2461024.632966, 2461024.642226, 2461026.691204, 2461051.561986, 2461400.010738, 2461400.743767, 2461401.582586, 2461401.586510, 2461401.981796, 2461401.985685, 2461401.989608]
reproduce:
  command: python3 findings/code/2025-wx46-roman-recovery/fit.py
  files:
    - path: findings/code/2025-wx46-roman-recovery/fit.py
      label: Prediction, joint orbit, left-out dates and moved tracks (numpy, scipy, astropy)
    - path: findings/code/2025-wx46-roman-recovery/positions.csv
      label: 11 Minor Planet Center positions and 7 Roman ones, with the observers' places
    - path: findings/code/2025-wx46-roman-recovery/images.csv
      label: Signal on the body, on the same sky at other dates, and at blank places
  repo: null
  data_inputs: "Public Roman WFI program 1400 detector catalogues and images at MAST; Minor Planet Center observations of 2025 WX46"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, High-Latitude Wide-Area Survey (program 1400); discovery observations by the Vera C. Rubin Observatory (X05)"
  measured_by: "J. Cody (@sfjc) with Claude (Anthropic), on Roman's public source catalogues"
  found_by: "J. Cody (@sfjc) with Claude (Anthropic), recovery only; the discovery is Rubin's"
data:
  survey: Roman WFI program 1400, XMM-LSS field
  release: "MAST public products, images of 25-27 December 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-29"
  sources: ["Skydex, with roman-1400-xmm-lss-tnos and its follow-ups", "Minor Planet Center observations and orbit of 2025 WX46"]
  result: "Known object. The Minor Planet Center lists 11 observations, 23 November 2025 to 11 January 2026, and none from Roman. No earlier Skydex entry reports it; roman-1400-xmm-lss-tnos notes that it lies on a pass that was not searched there."
reported_to: "not yet"
---

## Plain-language summary
2025 WX46 is an icy body probably 150 to 200 kilometres across, beyond Neptune. It had been followed for only seven weeks; Roman's survey images show it again eleven months later, which turns a rough orbit into a usable one. It is on a long path that takes it from about 39 to some 260 times the Earth's distance from the Sun.

## Introduction
The Rubin Observatory discovered 2025 WX46 in November 2025. Its 49 days of positions gave a stretched orbit, but left the size open: anything from about 105 au upwards. The [first search of this Roman field](https://skydex.org/roman-1400-xmm-lss-tnos) noted that the object lay on a pass it had not searched. We met it while searching [the rest of the field](https://skydex.org/sfjc-roman-xmm-lss-tnos).

## Methods
We fitted an orbit to the 11 Minor Planet Center positions alone, with the pull of the Sun and the four giant planets, and predicted the object's place as seen from Roman. We then looked in Roman's single-exposure catalogues for a source with that motion near the prediction. In the images we measured the signal at the place of the source, at 40 blank places around it, and on the same sky at other dates.

## Results
One source follows the predicted motion of 32 arcsec a day to within 0.03, and appears in all seven exposures that hold its path. It lies 15.3 arcsec west and 1.1 south of the prediction, whose own error is 17 arcsec along the path and 1 across. One orbit fits all 18 positions (chi-square 10.5 for 30 degrees of freedom), with a scatter of 0.006 arcsec for Roman's.

| | Rubin alone (49 days) | With Roman (399 days) |
|---|---|---|
| Semi-major axis (au) | 105-1400 | 141-168 |
| Perihelion (au) | 34.6-42.3 | 38.2-39.4 |
| Eccentricity | 0.60-0.98 | 0.72-0.77 |
| Inclination (deg) | 20.08-20.13 | 20.10-20.11 |

Ranges are 95 per cent limits from the fit, for bound orbits.

Two checks: with any one Roman date left out, the other positions predict it to 0.05 arcsec; and none of 40 tracks moved by up to an arcminute, with slightly wrong motions, fits the Rubin positions (smallest chi-square 1,395). The signal-to-noise ratio is 90 to 169 in five exposures and 16 in the two F213 ones. At other dates the same places show no source; one comparison is spoiled by a dead pixel.

## Discussion
The object never comes nearer than about 38 au, eight beyond Neptune, so that planet affects its orbit only weakly today. The ranges are formal ones. We assumed errors of 0.1 arcsec for the Rubin positions and 0.01 to 0.02 for Roman's; the measured scatter is smaller. Roman positions have not yet been reported to the Minor Planet Center, which needs a program code for this survey first. Older images could lengthen the arc again: the new orbit now says where to look.
