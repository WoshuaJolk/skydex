---
id: j1433-97-minute-eclipse
name: A 97.58-minute eclipse candidate seen across four surveys
short_description: Gaia saw J1433−0655 fade by 1.58 mag. Two earlier Pan-STARRS dips land within a minute of the predicted time.
claim: I find a 97.576318-minute candidate eclipse cycle for Gaia DR4 6331368521196418304 by linking seven Gaia and ZTF fades and testing the timing against Pan-STARRS and TESS.
claim_type: link
kind: Short-period eclipsing binary
uat:
- Eclipsing binary stars
- Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
coords:
  ra_deg: 218.255426
  dec_deg: -6.926922
identifiers:
- Gaia DR4 6331368521196418304
- Gaia DR3 6331368521196418304
- WDJ143301.30-065536.73
- WISEA J143301.30-065536.5
summary_rows:
- label: Trial cycle
  value: 97.576318 min
  dim: One Gaia and six ZTF fades
- label: Earlier Pan-STARRS dips
  value: 1.17 and 0.95 mag
  dim: Two nights within 0.7 min of the fitted phase
- label: TESS sector 91
  value: 0.412 ± 0.089 electrons per second
  dim: Mean drop in the nearest pixel at the predicted phase
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j1433-97-minute-eclipse/evidence.webp
  figure_caption: The upper panel shows the Gaia and ZTF measurements around the fitted reference phase. Pan-STARRS and TESS were kept out of the fit. Shading marks the six-minute test window. The panels show part of a cycle.
reproduce:
  command: python3 findings/code/j1433-97-minute-eclipse/verify.py
  files:
  - path: findings/code/j1433-97-minute-eclipse/verify.py
    label: Recompute the timing tests and draw the figure
  - path: findings/code/j1433-97-minute-eclipse/README.md
    label: Data provenance and analysis choices
  - path: findings/code/j1433-97-minute-eclipse/photometry.csv
    label: Gaia and ZTF relative magnitudes
  - path: findings/code/j1433-97-minute-eclipse/ingress.csv
    label: Individual Gaia detector measurements during the dips
  - path: findings/code/j1433-97-minute-eclipse/ps1.csv
    label: Pan-STARRS detections in five bands
  - path: findings/code/j1433-97-minute-eclipse/s51.csv
    label: TESS sector 51 nearest-pixel residual flux
  - path: findings/code/j1433-97-minute-eclipse/s91.csv
    label: TESS sector 91 nearest-pixel residual flux
  data_inputs: Gaia DR4, ZTF DR24 via SNAD, Pan-STARRS1 DR2 and TESS sectors 51 and 91 via MAST
credit:
  observed_by: ESA Gaia / DPAC, ZTF, Pan-STARRS1 and NASA TESS
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: ESA Gaia / DPAC, ZTF, Pan-STARRS1 and NASA TESS
  release: Gaia DR4, ZTF DR24 via SNAD, Pan-STARRS1 DR2 and TESS sectors 51 and 91 via MAST
  usage_rules: Derived measurements from public survey products. Archive links and acknowledgments accompany the code.
known_check:
  date: '2026-12-29'
  sources:
  - Gentile Fusillo et al. (2021) and Gaia DR3 via VizieR
  - AAVSO VSX via VizieR within 5 arcsec
  - Skydex repository and pull requests by Gaia ID and WDJ name stem
  - Web searches by Gaia ID and coordinate name
  - NED, ALeRCE and the SkyDex checker VSX query within 20 arcsec for VSX
  result: NED lists WISEA J143301.30-065536.5 at 0.3 arcsec. Gaia DR3 gives a parallax of 4.05 ± 0.64 mas. ALeRCE lists ZTF24aatdjuh at 0.2 arcsec with a single detection. No VSX match within 20 arcsec. The white dwarf candidate is catalogued. I found no previous report of this eclipse timing in the sources checked. SIMBAD, OpenAlex and some Gaia archive queries were incomplete. This report links archival measurements without claiming priority.
reported_to: not yet
---

## Plain-language summary

J1433−0655 may undergo a brief eclipse about every 98 minutes. A cycle fitted to Gaia and ZTF places two much earlier Pan-STARRS fades within a minute of the predicted time. TESS also sees a drop at that phase.

## Introduction

WDJ143301.30−065536.73 is a possible white dwarf in the [Gentile Fusillo et al. catalog](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/508/3877). Its catalog probability of 0.502 leaves the stellar type uncertain. During one Gaia visit, the flux fell from 64% to 15% of its usual level in about 39 seconds.

## Methods

I fitted an integer number of cycles between seven measurements more than 0.6 mag below their respective medians. One came from Gaia G, two from ZTF r and four from ZTF i. I then checked Pan-STARRS and TESS within three minutes of the fitted reference phase, without adjusting the period to either survey.

## Results

The seven measurements span 6.32 minutes when folded at 97.576318 minutes. On two separate nights, Pan-STARRS recorded i-band dips of 1.17 and 0.95 mag just 0.68 and 0.13 minutes after the reference phase. The star had brightened again about 15 minutes later on both nights.

| Independent check | Result |
|---|---|
| Pan-STARRS | Four of nine significant faint points fall in the window |
| TESS sector 91 | Mean drop of 0.412 ± 0.089 electrons per second in the nearest pixel |
| TESS sector 51 | Weaker drop of 0.162 ± 0.085 electrons per second in a wider window |

In 50,000 random shifts of the Pan-STARRS observing days, 27 placed at least four faint points inside the window. Both halves of TESS sector 91 show a drop there. None of 3,000 day shifts of that series gave as large a standardized drop at this fixed period.

## Discussion

A short eclipse could account for the repeated fades. Five faint Pan-STARRS measurements fall outside the window, four on one night. A wider TESS aperture weakens the signal, and a blind box search in sector 91 favors a different period near 927 minutes. High-cadence imaging through several predicted events could test the 97.58-minute cycle and identify the star that fades.
