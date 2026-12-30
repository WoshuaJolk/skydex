---
id: tic-300240005-planet-candidate
name: "TIC 300240005"
short_description: "Possible planet five times as wide as Earth, crossing a cool star every 99 days; next crossing 3 January 2027."
claim: "TESS shows a transit-like dip of about 0.4% in the K dwarf TIC 300240005 every 99.4008 days (10 clean events from 2018 to 2025, and 2 more in poor data), which makes it a planet candidate of about 5.3 Earth radii. It is unconfirmed, no false-positive probability is given, and no earlier report was found."
claim_type: candidate detection
status: candidate
kind: exoplanet-candidate
uat:
  - Exoplanets
  - Transit photometry
moving: false
discoverer: "Nicholas Hernandez (@nichher)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 109.453104
  dec_deg: -69.165284
  epoch_mjd: null
identifiers:
  - "TIC 300240005"
  - "2MASS J07174874-6909550"
  - "Gaia DR3 5268656589826850560"
summary_rows:
  - label: Period
    value: "99.40075 ± 0.00035 d"
    dim: "Straight line through the transit times, TESS sectors 1 to 98"
  - label: Mid-transit
    value: "BJD_TDB 2460216.5461 ± 0.0059"
    dim: "Reference epoch of the fit"
  - label: Next transits (UTC)
    value: "2027-01-03 20:30 ± 10 min"
    dim: "Then 2027-04-13 06:06, 2027-07-21 15:44, 2027-10-29 01:22 (± 11 min)"
  - label: Depth
    value: "0.45 ± 0.07%"
    dim: "Transit model; 0.39% to 0.55% between three light curves; folded QLP mean within 2.5 h of the middle 0.41 ± 0.01%"
  - label: Duration
    value: "7.6 ± 0.4 h"
    dim: "Fits a circular orbit around this star"
  - label: Radius
    value: "5.3 ± 0.5 Earth radii"
    dim: "Stellar radius 0.78 solar radii (TIC)"
  - label: Transits seen
    value: "12 (10 clean)"
    dim: "Sectors 1, 4, 8, 12, 30, 33, 37, 63, 66, 88, 96, 98; those in sectors 12 and 37 fall in poor data"
  - label: Upper mass limit
    value: "23 Jupiter masses"
    dim: "Gaia DR4 single velocities and positions together; 77 from velocities alone on a circular orbit"
  - label: Host star
    value: "T = 12.98, G = 13.65, 4910 K, 0.78 solar radii, 0.84 solar masses"
    dim: "TESS Input Catalog and Gaia"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-300240005-planet-candidate/folded_light_curve.csv", "x": "hours_from_mid_transit", "y": ["flux_change_ppm"], "err": "error_ppm"}
    mode: "scatter"
    x_label: "Hours from mid-transit"
    y_label: "Flux change (ppm)"
    series:
      - label: "TESS (QLP), 45-minute averages of 10 transits"
        style: points
        points:
          [[-14.62, -31, 684], [-13.88, 735, 515], [-13.12, 426, 416], [-12.38, 373, 409], [-11.62, 151, 418], [-10.88, -403, 460], [-10.12, -4, 488], [-9.38, 217, 457],
           [-8.62, -199, 453], [-7.88, -596, 386], [-7.12, 190, 562], [-6.38, 405, 457], [-5.62, 337, 474], [-4.88, 128, 493], [-4.12, -83, 458], [-3.38, -1969, 638],
           [-2.62, -3818, 478], [-1.88, -4309, 496], [-1.12, -4020, 523], [-0.38, -4588, 532], [0.38, -3824, 463], [1.12, -4054, 426], [1.88, -3614, 564], [2.62, -3649, 472],
           [3.38, -1889, 509], [4.12, 132, 438], [4.88, -454, 495], [5.62, 382, 563], [6.38, 175, 572], [7.12, 361, 504], [7.88, -165, 508], [8.62, 730, 412],
           [9.38, -445, 587], [10.12, -558, 569], [10.88, 180, 485], [11.62, -877, 426], [12.38, -736, 452], [13.12, -1058, 508], [13.88, -513, 544], [14.62, -749, 476]]
reproduce:
  command: "python tess-candidates/reproduce.py --lc-dir LC --download"
  files:
    - path: findings/code/tic-300240005-planet-candidate/folded_light_curve.csv
      label: Folded QLP light curve, 45-minute averages of the 10 clean transits
  repo: "https://github.com/nichher/kepler-searched-again/tree/c60578c5325bcc1818b1688f91b39fdec57250e4/tess-candidates"
  data_inputs: "TESS QLP full-frame-image light curves at MAST (https://archive.stsci.edu/hlsp/qlp), sectors 1, 4, 8, 30, 33, 63, 66, 88, 96 and 98, column SAP_FLUX, quality flag 0"
credit:
  observed_by: "NASA TESS mission (full-frame images)"
  measured_by: "MIT Quick-Look Pipeline (QLP) and TGLC light curves, and our own photometry of the TESS pixels; search, transit fit and checks run by Claude (Anthropic)"
  found_by: "Nicholas Hernandez, using Claude (Anthropic)"
data:
  survey: "TESS"
  release: "QLP light curves, sectors 1 to 98; Gaia DR3 and DR4"
  usage_rules: "Public data from the Mikulski Archive for Space Telescopes (MAST) and the Gaia archive."
known_check:
  date: "2026-12-30"
  sources: ["ExoFOP-TESS", "NASA Exoplanet Archive (TOI table)", "AAVSO VSX", "OpenAlex", "DataCite (Zenodo)", "web search", "Skydex"]
  result: "No earlier report of this signal was found. ExoFOP-TESS lists no TOI, no community TOI, no observations and no notes for TIC 300240005. The NASA Exoplanet Archive TOI table has no row for it (the same query returns TOI-700). VSX has no variable star within 36 arcsec (the same query returns R Dor at its position). OpenAlex and DataCite have no work naming the star; a web search found none; no Skydex entry names it. Skydex's own checker found no confirmed planet within 30 arcsec, no Gaia DR4 planet candidate or orbit within 15 arcsec, and in NED only the star's own WISE source. Lookup that failed and is therefore not counted as a non-match: SIMBAD (CDS answered 'page unavailable' on 2026-12-30)."
reported_to: "not yet. In our public list since 2026-12-22 (github.com/nichher/kepler-searched-again, folder tess-candidates). ExoFOP declined our account request on 2026-12-24, so it is not a community TOI."
---

## Plain-language summary

A star cooler and smaller than the Sun dims by about 0.4% for seven and a half hours every 99.4 days. A planet a little larger than Neptune would do that, and the next dimming is due on 3 January 2027, when telescopes in southern Africa and Australia could catch it.

## Introduction

TESS has watched the sky near the southern ecliptic pole for years, long enough to see planets that take months to go around their star. We searched its public light curves there for small dips that return only every month or longer. This star has no published candidate that we could find.

## Methods

We searched light curves made from the TESS full-frame images and kept signals whose period is unique and whose every predicted transit, where the data are good, shows the dip. The transits were then fitted in three separately made light curves (QLP, TGLC and our own from the pixels), and the TESS pixels were used to locate the source of the dip. The chart shows the 10 clean transits in the QLP light curves, each divided by a straight line through the data on both sides, folded and averaged in 45-minute steps; this simple average comes out a little shallower than the fitted model.

## Results

Twelve transits fall in TESS data and all show the dip; two of them (sectors 12 and 37) are in poor data and are left out of the chart. The period is 99.40075 ± 0.00035 days, the transit lasts 7.6 ± 0.4 hours, and the depth of 0.45 ± 0.07% gives a radius of 5.3 ± 0.5 Earth radii. The dip comes from this star to about 2 arcseconds, and Gaia lists no star brighter than magnitude 20 within 40 arcseconds. Gaia DR4 lists no orbit for the star; its single velocities and positions limit a companion at this period to 23 Jupiter masses.

## Discussion

This is a candidate, not a planet. The dip is shallow and its depth differs between light curves (0.39% to 0.55%). A faint star closer than 1 to 2 arcseconds could add light or be the true source, and the mass limit still allows a brown dwarf. We give no false-positive probability: the tool we tried (TRICERATOPS) called two confirmed long-period planets false alarms on the same kind of data. The decisive check is a ground-based light curve of a transit showing a 0.4% to 0.5% dip on this star and none on its neighbours; the transit of 3 January 2027 runs from 16:45 UTC to 00:15 UTC on 4 January. Prepared with an AI assistant (Claude); not peer reviewed.
