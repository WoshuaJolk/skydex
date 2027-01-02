---
parent: roman-1089-1091-sixteen-distant-movers
id: rd-25-two-dates
title: "RD-25: we find it too, with six positions from 7 December"
kind: follow-up
author: Devanshi Singh (@devanshi-s04)
date: 2027-01-02
summary: "Our own search of the same Roman images also picked up RD-25. It shows in all six images that cover it on 7 December 2026, and those positions are given here. Together with 15 December they agree with the distance in the entry."
images:
  cutouts:
    - src: findings/followups/roman-1089-1091-sixteen-distant-movers/assets/rd-25-two-dates/2026-12-07-there.webp
      label: "7 Dec 2026, six images added along its path"
    - src: findings/followups/roman-1089-1091-sixteen-distant-movers/assets/rd-25-two-dates/2026-12-07-gone.webp
      label: "The same sky on 15 Dec"
    - src: findings/followups/roman-1089-1091-sixteen-distant-movers/assets/rd-25-two-dates/2026-12-15-there.webp
      label: "15 Dec 2026, images added along its path"
    - src: findings/followups/roman-1089-1091-sixteen-distant-movers/assets/rd-25-two-dates/2026-12-15-gone.webp
      label: "The same sky on 7 Dec"
  fov_arcsec: 4.8
  scale_label: "4.8 arcsec across, north up, east left"
  crosshair: false
evidence:
  - label: 7 December
    value: "above 3 sigma in 6 of 6 images, on three detectors; added together 14.9, best of 120 displaced paths 9.6"
  - label: 15 December
    value: "above 3 sigma in 13 of 14 images; added together 19.5, best of 120 displaced paths 6.1"
  - label: Distance from the Sun
    value: "43 to 48 au"
    dim: "the entry gives 44 to 48 au"
  - label: Orbit tilt
    value: "18 to 28 degrees"
reproduce:
  command: python3 findings/followups/roman-1089-1091-sixteen-distant-movers/code/rd-25-two-dates/verify.py
  files:
    - path: findings/followups/roman-1089-1091-sixteen-distant-movers/code/rd-25-two-dates/verify.py
      label: Rechecks the detections, motion and distance (Python 3, no packages)
    - path: findings/followups/roman-1089-1091-sixteen-distant-movers/code/rd-25-two-dates/positions.csv
      label: Eleven positions on 7 and 15 December, with brightness and Roman's location
    - path: findings/followups/roman-1089-1091-sixteen-distant-movers/code/rd-25-two-dates/images.csv
      label: Signal in every image of both dates that covers it
    - path: findings/followups/roman-1089-1091-sixteen-distant-movers/code/rd-25-two-dates/controls.csv
      label: The same measurements beside it and with shuffled times
  data_inputs: "Public Roman WFI level-2 images of COSMOS, programs 1091 and 1095, from MAST; JPL Horizons positions of Roman"
---

## Findings

@KammaKamma found and posted RD-25 first. It also came out of our own search of the 15 December images, which added them along the paths distant objects can take. The entry traces RD-25 back to 7 and 8 December and attaches its 15 December positions. We add six positions from 7 December.

The entry's five positions lie within 0.04 arcsec of the line through ours, so we take it to be the same object.

| | 7 December | 15 December |
|---|---|---|
| **Images above 3 sigma** | 6 of 6 | 13 of 14 |
| **Most at 40 places beside it** | 2 | 0 |
| **Added along the path** | 14.9 | 19.5 |
| **Best of 120 displaced paths** | 9.6 | 6.1 |

Each place is empty on the other date. Its brightness agrees between the dates within about 2 sigma.

One orbit fits all eleven positions. @sfjc's published fitting program gives 44 to 47 au from the Sun, and @pmcao's gives 43 to 48. The tilt is 18 to 28 degrees. No bound orbit nearer than 30 au fits both dates.

## What is still open

Both measurements use the same Roman images, so this is a second look at the same data and not a confirmation from new data. Eight days do not give the size or shape of the orbit. Images from another month would help with both.
