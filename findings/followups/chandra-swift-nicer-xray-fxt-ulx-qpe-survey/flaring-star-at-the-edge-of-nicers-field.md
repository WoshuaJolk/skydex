---
parent: chandra-swift-nicer-xray-fxt-ulx-qpe-survey
id: flaring-star-at-the-edge-of-nicers-field
title: "The March 2025 flare toward AT 2024kmq: a flaring star stands at the edge of NICER's field"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-29"
summary: "The flare is real: the same NICER photons give us the same rates. But a star that flares in X-rays stands 4.5 arcminutes from NICER's aim, and Swift saw AT 2024kmq faint before and after. By our reading it isn't known which of the two flared."
evidence:
  - label: The flare, counted again
    value: "4.24 and 2.23 counts per second (0.35 to 1.2 keV) in the two orbits, 0.41 just before: the page's values"
  - label: The flaring star
    value: "2RXS J120243.0+352012 = Gaia DR3 4029897827345367168, G = 11.1, at 180.68518 +35.33592, 4.5 arcminutes from NICER's aim. In Chandra's picture its X-rays lie 0.6 arcseconds from the Gaia star"
  - label: The star in Swift
    value: "111 ± 8 and 96 ± 7 counts per 1,000 seconds on 21 July and 17 October 2024, 10 to 30 on 26 of 32 days"
  - label: AT 2024kmq in Swift
    value: "3.3 ± 1.5 five days before the flare, 3.7 ± 1.3 nine days after. Brightest visit: 53 ± 6 (16 November 2024)"
  - label: Size of the flare
    value: "about 130 times AT 2024kmq's light in those two visits (100 to 180), or about 190 times the star's usual light (100 to 530)"
  - label: A second star
    value: "Gaia DR3 4029903977738535168, G = 14.6, at 180.67571 +35.36454, 2.6 arcminutes from the page's place. No X-rays from it in Swift or Chandra"
  - label: Places
    value: "AT 2024kmq: 180.65525 +35.39319 (Anna Ho and others 2025, arXiv 2502.07885). NICER's aim: 180.6479 +35.40398"
  - label: Test on known values
    value: "Our Swift rates of the first four visits agree with those that Ho and others published"
  - label: Data
    value: "Swift 00016717001 to 036 (32 visits, 50,530 seconds), Chandra 30886 (5 May 2025, 14,877 seconds), NICER 7716010103, Gaia DR3, ROSAT 2RXS"
reproduce:
  command: python3 findings/followups/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/code/flaring-star-at-the-edge-of-nicers-field/recount.py
  data_inputs: "The attached tables are enough. They were made from public files of Swift and NICER in NASA's HEASARC archive"
  files:
    - path: findings/followups/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/code/flaring-star-at-the-edge-of-nicers-field/chart.csv
      label: The numbers in the chart
    - path: findings/followups/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/code/flaring-star-at-the-edge-of-nicers-field/recount.py
      label: Counts the numbers of this follow-up again (plain Python, no packages)
    - path: findings/followups/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/code/flaring-star-at-the-edge-of-nicers-field/rates.csv
      label: "Swift: AT 2024kmq and two stars, visit by visit"
    - path: findings/followups/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/code/flaring-star-at-the-edge-of-nicers-field/rates.py
      label: Makes that table from Swift's public files
    - path: findings/followups/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/code/flaring-star-at-the-edge-of-nicers-field/nicer-orbits.csv
      label: "NICER on 6 March 2025, orbit by orbit"
    - path: findings/followups/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/code/flaring-star-at-the-edge-of-nicers-field/orbits.py
      label: Makes that table from NICER's public file
viewer_data:
  plot:
    made_from: {"file": "findings/followups/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/code/flaring-star-at-the-edge-of-nicers-field/chart.csv", "x": "days_from_flare", "y": ["counts_per_1000s"], "err": "error", "by": "source"}
    mode: "scatter"
    x_label: "Days before and after NICER's flare of 6 March 2025"
    y_label: "Swift, X-ray counts per 1,000 seconds"
    highlight_x: [-1.0, 1.0]
    series:
      - label: "AT 2024kmq"
        style: points
        points:
          [[-230.4, 15.1, 2.9], [-227.6, 6, 1.9], [-226, 3.9, 1.8], [-221.5, 25.6, 6], [-220.4, 9.1, 3], [-140.1, 23.9, 3.4], [-131.3, 42.2, 5.1], [-124.7, 9.4, 2.4],
           [-116.8, 14.8, 3.2], [-109.8, 53.1, 5.8], [-85.1, 41.6, 4.8], [-67.7, 35.7, 4.4], [-56.6, 17.2, 6.6], [-51.6, 26.6, 4.6], [-33.2, 4.7, 2.3], [-25.1, 7.6, 2.8],
           [-23.6, 4, 2.4], [-14.9, 1.2, 1.9], [-8.6, 2.1, 1.8], [-4.9, 3.3, 1.5], [9.2, 3.7, 1.3], [23, 2.3, 2.4], [26.7, 4.3, 2], [36.7, 1.3, 0.9],
           [50.8, 1.8, 1], [77.8, 0.6, 1.8], [84.8, 1.9, 1.9], [89.9, 5.1, 8.1], [91.9, 4.8, 1.4], [106.2, 3.9, 1.3], [120, 1.9, 1.1], [144.6, 1.8, 1]]
      - label: "The flaring star"
        style: points
        points:
          [[-230.4, 21.1, 3.3], [-227.6, 110.8, 7.7], [-226, 27.1, 4.2], [-221.5, 12.9, 4.4], [-220.4, 32.4, 5.4], [-140.1, 96.1, 6.7], [-131.3, 15.2, 3.1], [-124.7, 19.6, 3.4],
           [-116.8, 15.7, 3.2], [-109.8, 43.5, 5.3], [-85.1, 16.2, 3.1], [-67.7, 21.3, 3.4], [-56.6, 26.3, 8], [-51.6, 10.4, 3], [-33.2, 27.8, 5], [-25.1, 11.5, 3.4],
           [-23.6, 23, 5.1], [-14.9, 27, 6.3], [-8.6, 25.1, 4.9], [-4.9, 20.9, 3.4], [9.2, 23.1, 3.1], [23, 2.4, 2.4], [26.7, 16.7, 3.6], [36.7, 28.1, 3.4],
           [50.8, 22.6, 3.1], [77.8, 24.9, 5.8], [84.8, 15.7, 4.3], [89.9, 9.5, 9.9], [91.9, 19.2, 2.8], [106.2, 16.4, 2.5], [120, 27.5, 3.5], [144.6, 13.8, 2.5]]
---

## What holds

**The flare is real.** From the same NICER photons we get the page's rates, and above 5 keV the light hardly changed. That is a repeat, not an independent check.

NICER takes no pictures. So the page says that it can't place the flare, and asks for X-ray pictures. Swift and Chandra have taken some, though none during the flare.

## What we add

**A star that flares in X-rays stands at the edge of NICER's field.** It is 2RXS J120243.0+352012 (Gaia G = 11.1), 4.5 arcminutes from NICER's aim. Swift caught it flaring on two days, at about five times its usual light. By NICER's calibration at 1.5 keV, about a tenth of its light still gets in at that angle (4 to 20 in 100).

**The team that asked for these visits had already allowed for a neighbor.** It moved the aim by about 0.7 arcminutes "to minimize contamination from a nearby X-ray source" ([Yuhan Yao and others 2026](https://arxiv.org/abs/2602.21624)). It isn't named there, but the shift points almost straight away from this star.

**The page counts no star brighter than G = 15 within 3.5 arcminutes.** The flaring star lies outside that circle, but inside it stands one of G = 14.6, without X-rays.

**Swift saw AT 2024kmq faint** five days before the flare and nine days after. The shaded line in the chart marks the day of NICER's flare, without a height, because NICER counts in other units.

**Either owner would have flared by a factor of about 100 or more:** AT 2024kmq against its light in those two visits, the star against its usual light.

## What it means

**By our reading the owner of the flare isn't known.** So it isn't yet a sign of repeating eruptions from AT 2024kmq, a galaxy's center where a black hole probably tore a star apart. The page leaves that open, too. An X-ray picture taken during a flare would settle it.

What we can't show:

- **The colors don't decide.** In three broad bands the flare matches AT 2024kmq as Swift saw it. In ten finer ones the match is poor (chi-squared 25.8 for 9), but a plain smooth spectrum does hardly better (21.4 for 8). For the star we lack NICER's response by energy at that angle. The programs for this point aren't attached.
- **Swift never saw either of them that bright.** The flare had about 8 times the light of AT 2024kmq's best visit, or 20 to 100 times that of the star's.
- **A third source,** in none of the pictures, isn't ruled out.

Made with AI agents. No journal has reviewed it.
