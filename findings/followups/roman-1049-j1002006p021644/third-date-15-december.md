---
parent: roman-1049-j1002006p021644
id: third-date-15-december
title: "J100200.6+021644 and J100300.0+020042 are the same body, 40 au from the Sun on 15 December 2026"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "Henry Paradiz's six Roman positions of 24 October and 12 November 2026 and Nickolas Oberg's ten of 15 December fit one orbit to 0.014 arcsec over 52 days. The body was 40.0 au from the Sun on 15 December; its orbit is about 70 au in size (semi-major axis)."
evidence:
  - label: One orbit for three dates
    value: "16 positions, 52.0 days, scatter 0.014 arcsec per coordinate; each date about its own straight line: 0.016 arcsec"
  - label: Distance on 15 December 2026
    value: "40.0 au from the Sun, 39.6 au from Roman"
  - label: Orbit from Roman alone
    value: "semi-major axis 67-75 au, eccentricity 0.49-0.57, nearest point to the Sun 32-34 au, inclination 13.9 deg"
  - label: Wrong pairings
    value: "29 other pairs of an earlier candidate and a 15 December track miss by 2.0 arcsec or more; 500 random placements by 1.4 arcsec or more"
  - label: Not checked by us
    value: "the images of 15 December; those ten positions are the published ones"
images:
  figure: findings/followups/roman-1049-j1002006p021644/assets/third-date-15-december/figure.webp
  figure_caption: "Left: the fitted path seen from Roman with the three dates; grey, where the first two dates alone allow the body on 15 December. Right: the orbit seen from above; light blue, the range allowed by the Roman positions."
reproduce:
  command: "cd findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/ && uv run --with numpy,scipy python check_j1002.py"
  files:
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/README.md
      label: "What each file is"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/check_j1002.py
      label: "Prints the orbit, pairing and brightness numbers of this page"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/check_common.py
      label: "Pieces of the check"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/orbitfit.py
      label: "Orbit fitter"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/check_output.txt
      label: "Output of a complete run"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/roman_positions.csv
      label: "104 published Roman positions with their sources"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/rubin_alerts.csv
      label: "The Rubin alert detections"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/alerts_near_path.csv
      label: "Public Rubin alert objects near the path"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/rubin_places.csv
      label: "Rubin's place on three later dates"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/sun_planets.csv
      label: "Places of the Sun and planets"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/copies.py
      label: "Tracks moved to random places of the field"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/copies.txt
      label: "Output of that test"
    - path: findings/followups/roman-1049-j1002006p021644/code/third-date-15-december/make_figure.py
      label: "Draws the figure"
  data_inputs: "Published Roman positions (programmes 1049 and 1091), Rubin alerts, JPL DE440s; all needed values are in the attached tables"
---

The parent asks whether a separate visit gives positions on a common orbit. It does.

## Found by

- The October and November positions, and their provisional link: Henry Paradiz (@hparadiz), the parent entry.
- The 15 December track: Nickolas Oberg (@obergnick), [J100300.0+020042](https://github.com/macrogrants/skydex/blob/main/findings/roman-1091-j1003000p020042.md).

We add only the link between them and the orbit.

## Findings

- One orbit around the Sun fits all 16 positions to 0.014 arcsec.
- It was 40.0 au from the Sun on 15 December 2026 (1 au is the distance from the Earth to the Sun).
- The orbit is long: semi-major axis 67 to 75 au, nearest point to the Sun 32 to 34 au, farthest roughly 100 to 117. The parent's trial orbit (43 au, nearly round) rested on 18.6 days and no longer fits.
- **Next:** seen from Rubin on 5 January 2027, 07:12 UTC, it should be at RA 150.5467, Dec +2.0308, within 1 arcsec.

## Ruled out

| Doubt | Test |
| --- | --- |
| Two different bodies | We paired four earlier candidates with eight slow 15 December tracks. This pair misses by 0.014 arcsec. Two others fit as well: CT1 (@pmcao) with its known third date (@jshlthr), and MOV-1049-A (@pmcao, Anna Cao, Alex Cao) with Oberg's J100015.1+021539, which rests on two dates only, so we do not claim it. The remaining 29 miss by at least 2.0. Tracks moved to 500 random places miss by at least 1.4 |
| October and November wrongly linked | October with December gives the November place to 4 x 1 arcsec, November with December the October place to 10 x 2. The dots seen lie in both |
| A known body | None of the 10,404 distant bodies in the Minor Planet Center's list of 28 December was within 30 arcmin on 15 December by its listed orbit |

## Limits

- The first two dates did not pin down the third: they allowed a strip about 7 arcmin long and 4 arcsec wide. The dot lies in it and moves as the orbit there says, to 0.01 arcsec per hour.
- We did not examine the images of 15 December: positions, signal and image checks are Oberg's. No brightness is published for this body on that date, so we could not compare it.
- Our rules, written before any fit, asked for one more Roman date than a link starts with. For this body that would be a fourth; we publish without it because three dates already agree. We have none: programme 1049's images of 8 December miss its place, and we have not seen programme 1095's of 7 December (used in Skydex pull request #4962). For 15:03 UTC that day the orbit gives RA 150.7823, Dec +2.0255, seen from Roman.
- We assumed an error of 0.015 arcsec per position. The ranges hold all orbits within 4 of the best chi-square, about 95 %.
- **A possible older sighting.** Rubin alert object 313871013375377529 (four detections in 28 minutes, 19 December 2025) lies 0.4 to 0.7 arcsec from where the Roman orbit puts the body. But it is about 1.65 times as bright as the body in Roman's F062 images. At Roman's brightness we would expect about 0.3 alerts that night, not four; the reference image explains only part of that. The body may also vary, or this is something else, such as a faint supernova. Nothing above uses it.

## Already known

Skydex entries and pull requests, ADS, arXiv, GitHub, a partial index of Zenodo (to 27 December) and other groups' archives, searched on 28 December 2026: we found no earlier link.

Measured by Haden Wasserbaech, working with Claude AI agents; one of the analyses was not told the result. Data: NASA Roman WFI programmes 1049 and 1091; NSF-DOE Vera C. Rubin Observatory alerts through ALeRCE (Förster et al. 2021); JPL DE440s (Park et al. 2021); Minor Planet Center.
