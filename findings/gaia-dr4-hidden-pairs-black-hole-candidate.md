---
id: gaia-dr4-hidden-pairs-black-hole-candidate
name: "TIC 358318526 and three more hidden pairs"
batch_count: 4
short_description: "A black hole candidate shows eclipses, so its unseen companion is probably two ordinary stars"
claim: "TIC 358318526 (Gaia DR4 2165325668017028992), listed as a black hole candidate of 5.3 Suns, shows eclipses every 8.36010 days in TESS and in Gaia's own photometry, deeper in blue light (at least 12%) than in red (4 to 5%). Its unseen companion is probably two hot ordinary stars. Three more Gaia DR4 stars with heavy unseen companions also show eclipses. In two of them, TIC 301868495 and TIC 14850215, the eclipse times follow the Gaia orbit."
claim_type: new discovery
status: candidate
kind: hierarchical-triple-star
topic: stars-transients
uat:
  - Multiple stars
  - Eclipsing binary stars
  - Eclipsing binary minima timing method
moving: false
discoverer: "cenobyte (@cenobyte)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 317.239571
  dec_deg: 48.006746
  epoch_mjd: null
identifiers:
  - "TIC 358318526"
  - "Gaia DR4 2165325668017028992"
  - "2MASS J21085751+4800243"
  - "TIC 301868495"
  - "Gaia DR4 5272116340604356736"
  - "TIC 14850215"
  - "Gaia DR4 3164974495779932032"
  - "TIC 63049376"
  - "Gaia DR4 5608707739272940288"
summary_rows:
  - label: "TIC 358318526"
    value: "Eclipses every 8.36010 days"
    dim: "Seen in 8 TESS sectors and on 2 dates by Gaia"
  - label: "TIC 301868495 (magnitude 8.9)"
    value: "Eclipses every 0.754085 days"
    dim: "Times predicted blind to within 1 minute; a steady clock misses by 16 to 22"
  - label: "TIC 14850215"
    value: "Eclipses every 1.202942 days"
    dim: "Times predicted blind to 1.5 to 3.1 minutes; a steady clock misses by 6 to 14"
  - label: "TIC 63049376"
    value: "Eclipses every 1.693550 days"
    dim: "Too few dates to test the clock"
reproduce:
  command: "python3 findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/analyze.py"
  files:
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/eclipse_chart.csv
      label: The numbers in the chart
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/clock_fits.csv
      label: Clock fits and masses
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/blind_tests.csv
      label: Hidden visits predicted from the others
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/wrong_orbits.csv
      label: The same test with 35 wrong orbits
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/clock_chart.csv
      label: Eclipse delays of TIC 301868495
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/eclipse_times.csv
      label: Eclipse times
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/location.csv
      label: Where the light of TIC 358318526 is lost
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/gaia_eclipse.csv
      label: Gaia brightness of TIC 358318526 against eclipse time
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/gaia_tic358318526.csv
      label: Gaia DR4 epoch photometry of TIC 358318526
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/gaia_eclipse_tic63049376.csv
      label: Gaia brightness of TIC 63049376 against eclipse time
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/tess_folded.csv
      label: Average TESS eclipse of TIC 358318526
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/orbits.csv
      label: Gaia DR4 orbits
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/analyze.py
      label: Runs every test, offline
    - path: findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/measure.py
      label: Downloads the TESS data and times the eclipses
  data_inputs: "TESS QLP light curves and full-frame image cutouts (MAST), Gaia DR4 orbits and epoch photometry (ESA)"
credit:
  observed_by: "NASA TESS, ESA Gaia"
  measured_by: "cenobyte, with Claude (AI)"
  found_by: "cenobyte, with Claude (AI)"
data:
  survey: "TESS, Gaia"
  release: "TESS sectors 5 to 90, Gaia DR4"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-29"
  sources: ["VSX", "TESS Ten Thousand Catalog (Kostov 2025)", "TESS Eclipsing Binary Catalog (Prsa 2022)", "ATLAS variables (Heinze 2018)", "Gaia DR3 and DR4 eclipsing binaries", "SB9", "ExoFOP", "OpenAlex", "Zenodo", "Skydex"]
  result: "The eclipses of TIC 14850215 were already published (Kostov 2025). TIC 358318526 is only in that paper's unvetted machine list of about 900,000 targets. No eclipses were found listed for the other two. SIMBAD, NED and ZTF could not be reached."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-hidden-pairs-black-hole-candidate/eclipse_chart.csv", "x": "hours", "y": ["tess", "gaia_red", "gaia_blue"]}
    mode: "scatter"
    x_label: "Hours from predicted eclipse"
    y_label: "Brightness (%)"
    series:
      - label: "TESS, red light"
        style: points
        points:
          [[-23, 100.13], [-22, 100.16], [-21, 100.16], [-20, 100.1], [-19, 100.02], [-18, 99.99], [-17, 100.02], [-16, 99.93],
           [-15, 99.93], [-14, 99.92], [-13, 99.85], [-12, 99.85], [-11, 99.81], [-10, 99.8], [-9, 99.8], [-8, 99.79],
           [-7, 99.76], [-6, 99.63], [-5, 99.22], [-4, 98.37], [-3, 97.5], [-2, 96.69], [-1, 96.15], [0, 95.89],
           [1, 96.1], [2, 96.67], [3, 97.5], [4, 98.38], [5, 99.18], [6, 99.68], [7, 99.83], [8, 99.79],
           [9, 99.85], [10, 99.86], [11, 99.87], [12, 99.89], [13, 99.92], [14, 99.92], [15, 99.98], [16, 99.96],
           [17, 99.98], [18, 100.03], [19, 100.01], [20, 100.07], [21, 100.05], [22, 100.1], [23, 100.12]]
      - label: "Gaia, red light"
        style: points
        points:
          [[-22.46, 100.03], [-20.68, 99.82], [-18.04, 100.64], [-12.97, 99.35], [-11.19, 99.57], [-10.87, 99.53], [-9.12, 99.53], [-9.11, 99.69],
           [-9.1, 101.41], [-7.43, 99.6], [-7.34, 99.65], [-6.86, 99.32], [-4.05, 97.32], [-2.63, 96.24], [-2.27, 95.46], [4.96, 99.34],
           [9.18, 99.47], [9.59, 99.59], [10.66, 99.71], [11.06, 99.56], [11.37, 99.05], [12.33, 99.85], [12.44, 99.49], [13.84, 99.48],
           [14.11, 99.73]]
      - label: "Gaia, blue light"
        style: points
        points:
          [[-22.46, 100.22], [-22.27, 100], [-20.68, 100.41], [-18.04, 97.72], [-12.97, 98.82], [-11.19, 99.16], [-10.87, 99.08], [-9.12, 99.73],
           [-9.11, 98.72], [-9.1, 98.49], [-7.43, 98.19], [-7.34, 98.68], [-6.86, 98.9], [-5.66, 98.23], [-4.05, 93.31], [-2.63, 89.82],
           [-2.27, 87.58], [4.96, 97.94], [9.18, 98.83], [9.59, 98.69], [10.66, 98.57], [11.06, 99.15], [11.37, 98.79], [12.33, 99.01],
           [12.44, 98.88], [13.84, 99.4], [14.11, 100.69]]
---

## Plain-language summary

Gaia found a red giant pulled around by something heavy and unseen, and it was listed as a possible black hole. But the light dims every 8.36 days, as if two stars were hiding each other. A black hole cannot do that.

## Introduction

TIC 358318526 is listed as an "airtight" black hole candidate in an [audit of Gaia orbits](https://skydex.org/gaia-dr4-6d-dark-companion-audit-and-rv-swings). A close pair of ordinary stars can also be heavy and faint next to a giant. A [catalog of such triples](https://skydex.org/gaia-dr4-bh-impostor-triples) already exists; these four stars are not in its files.

## Methods

We searched TESS light curves of 1,559 bright Gaia DR4 stars with heavy unseen companions for repeating dips. We located the lost light, looked for the same eclipses in Gaia photometry, and tested whether eclipse times shift as the Gaia orbit predicts. As controls, we hid whole visits and tried 35 wrongly timed orbits per star.

## Results

- **TIC 358318526, on target.** The dips fall within 5" of the star in seven of eight sectors. No Gaia star within 16" is bright enough to cause them.
- **TIC 358318526, in Gaia.** Gaia caught two eclipses at the predicted times. Blue light fell by at least 12%, red by 4 to 5%.
- **TIC 301868495.** The Gaia orbit improves the timing fit from chi-squared 1138 to 17 (30 points). The pair weighs about 2.4 Suns.
- **TIC 14850215.** Chi-squared falls from 344 to 7 (12 points). The pair weighs about 3.5 Suns.
- **TIC 63049376.** Eclipses are 2.5% deep and also seen by Gaia, but wrong orbits fit the timing equally well.

## Discussion

- The Gaia orbit of TIC 358318526 needs 4.5 to 5.5 Suns for a giant of 1 to 2 Suns. Two hot stars can supply that, but we have not modeled them.
- Its eclipse timing is too weak to prove that the pair is the body Gaia sees. A pair aligned by chance within about 1" is not excluded.
- One sector places its dips 14" away, and their depth varies from 2.8% to 4.8% between sectors. We have not explained either.
- The masses assume the pair adds little light.

Spectra taken during and outside an eclipse would settle the case.
