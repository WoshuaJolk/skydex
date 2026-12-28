---
parent: gaia-four-block-periods
id: j0630-1808-two-frequencies
title: TESS recovers two fast cycles in a possible δ Scuti star
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-27'
summary: I found 20.24- and 19.25-minute cycles in Gaia DR4 3371260293243464576 using Gaia and ZTF. I recovered both independently in each of two TESS sectors. Both signals peak in the target pixel, making this a candidate for two rapid pulsation modes.
images:
  figure: findings/followups/gaia-four-block-periods/assets/j0630-1808-two-frequencies/figure.webp
  figure_caption: The two strongest signals in successive TESS searches (left) and their waves folded at my Gaia and ZTF frequencies (right). Each colour represents one sector.
  fov_arcsec: 90
reproduce:
  command: python3 findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/verify.py
  files:
  - path: findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/verify.py
    label: Blind searches and aperture comparisons
  - path: findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/plot.py
    label: Rebuild the periodograms and folds
  - path: findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/extract.py
    label: Rebuild photometry from TESSCut files
  - path: findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/README.md
    label: Data access and analysis instructions
  - path: findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/pixels.csv
    label: Target and peak pixels for both frequencies
  - path: findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/s43.csv
    label: Sector 43 light curves at three aperture radii
  - path: findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/s44.csv
    label: Sector 44 light curves at three aperture radii
  - path: findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/s45.csv
    label: Sector 45 light curves at three aperture radii
  - path: findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/s71.csv
    label: Sector 71 light curves at three aperture radii
  - path: findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/s72.csv
    label: Sector 72 light curves at three aperture radii
  - path: findings/followups/gaia-four-block-periods/code/j0630-1808-two-frequencies/s1751.csv
    label: Sector 1751 light curves at three aperture radii
  data_inputs: NASA TESS full-frame images via MAST TESSCut. Six sectors of derived photometry are included.
---
## Plain-language summary

I first reported both periods for Gaia DR4 3371260293243464576 in [my Gaia and ZTF analysis of 126 candidates](https://skydex.org/gaia-four-block-periods). I independently recovered both signals in two TESS sectors. The star appears to brighten every 20.24 minutes, with a second wave running almost a minute faster. If both waves come from one star, they could reveal two ways the star oscillates.

## Introduction

[VSX 3141448](https://www.aavso.org/vsx/index.php?view=detail.top&oid=3141448) lists a possible pulsator. In my earlier work, removing the main wave and its first harmonic revealed a 19.2541-minute signal in Gaia and in both ZTF colours. I tested whether a third telescope could recover both periods without using either as a search constraint.

## Methods

I extracted three aperture light curves per sector from [MAST TESSCut](https://mast.stsci.edu/tesscut/) images. I used sectors 71 and 72 for the main test because their 200-second sampling resolves both cycles. I searched each sector separately from 3 to 200 cycles per day with a Lomb–Scargle periodogram, subtracted the strongest fitted sinusoid and repeated the search. I then fitted both Gaia and ZTF frequencies together in each pixel to locate the strongest signals relative to local noise.

## Results

With a 0.78-pixel radius, sector 71 gave 20.24106 and 19.25449 minutes. Sector 72 gave 20.24057 and 19.25381 minutes. Both signals peaked in the pixel containing the target in each sector. The pair still led both searches at a radius of one pixel. At 1.5 pixels other peaks displaced one of the two in each individual sector.

The 600-second sampling in sectors 43–45 makes the shorter period ambiguous near the sampling limit. In sector 1751 the second signal peaked several pixels away.

## Discussion

The frequencies are close together and neither is a simple harmonic of the other. Two high-frequency pulsation modes in a δ Scuti star could explain the pair. A fainter Gaia source lies 3.81 arcseconds away, well inside one TESS pixel. Resolving the two stars during rapid photometry would test whether both waves belong to the brighter one.

Xinghang Yu, Tianjin University. I used NASA TESS data from MAST and AI assistance for coding and editing.
