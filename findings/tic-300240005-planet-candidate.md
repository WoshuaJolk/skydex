---
id: tic-300240005-planet-candidate
name: "TIC 300240005"
short_description: "Possible planet five times as wide as Earth, crossing a cool star every 99 days; next crossing 3 January 2027."
claim: "TESS shows a transit-like dip of about 0.46% at mid-transit in the 4910 K star TIC 300240005 every 99.4008 days: 10 clean events from 2018 to 2025, and 2 more in stray light that prove little. If a planet makes it, the planet has about 5.3 Earth radii. It is unconfirmed, no false-positive probability is given, no astronomer has reviewed it, and no earlier report was found in the sources listed."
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
    dim: "Straight line through the times of the 10 clean transits, TESS sectors 1 to 98"
  - label: Mid-transit
    value: "BJD_TDB 2460216.5461 ± 0.0059"
    dim: "Reference epoch of the fit"
  - label: Next transits (UTC)
    value: "2027-01-03 20:30 ± 10 min"
    dim: "Then 2027-04-13 06:06, 2027-07-21 15:44, 2027-10-29 01:22 (± 11 min)"
  - label: Depth
    value: "0.46 ± 0.04% at mid-transit"
    dim: "Planet's share of the star's disk, (Rp/R*)^2: 0.39 ± 0.035%. Mid-transit depth 0.42% to 0.49% between four light curves. Plain average of the chart points within 2.5 h of the middle: 0.41 ± 0.02%"
  - label: Duration
    value: "7.5 ± 0.3 h"
    dim: "First to last contact. A circular orbit around this star fits; other orbits are not ruled out"
  - label: Radius
    value: "5.3 ± 0.4 Earth radii"
    dim: "From (Rp/R*)^2 and a stellar radius of 0.78 solar radii, which is a catalogue estimate (TIC)"
  - label: Transits seen
    value: "10 clean, and 2 in stray light"
    dim: "Clean: sectors 1, 4, 8, 30, 33, 63, 66, 88, 96, 98; period and time rest on these. Sectors 12 and 37 are in stray light and prove little"
  - label: Upper mass limit
    value: "23 Jupiter masses (3-sigma)"
    dim: "Gaia DR4 single velocities and positions together; rests on our own model of the Gaia positions. Velocities alone: 77 on a circular orbit, 204 for eccentricity up to 0.8"
  - label: Host star
    value: "T = 12.98, G = 13.65, 4910 K, 0.78 solar radii, 0.84 solar masses"
    dim: "TESS Input Catalog and Gaia; radius and mass are catalogue estimates"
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
  command: "cd tess-candidates && python reproduce.py --lc-dir lightcurves --download   # fits all six signals of the list from the QLP light curves; it prints the average depth of a flat-bottomed dip, up to 15% less than the mid-transit depth given here"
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
  result: "No earlier report of this signal was found. ExoFOP-TESS lists no TOI, no community TOI, no observations and no notes for TIC 300240005. The NASA Exoplanet Archive TOI table has no row for it (the same query returns TOI-700). VSX has no variable star within 36 arcsec (the same query returns R Dor at its position). OpenAlex and DataCite have no work naming the star; a web search found none; no Skydex entry names it. Skydex's own checker found no confirmed planet within 30 arcsec, no Gaia DR4 planet candidate or orbit within 15 arcsec, and in NED only the star's own WISE source. Lookup that failed and is therefore not counted as a non-match: SIMBAD (CDS answered 'page unavailable' on 2026-12-30). Not covered: papers behind a paywall and private lists. One neighbour is in another list: TIC 300239996, 76 arcsec away and equally bright, is among about 900,000 stars that Kostov et al. (2025) flagged by computer as possible eclipsing binaries, without a period; TIC 300240005 itself is not in that list. That neighbour shows no dip at the transit times (0.01 ± 0.04%, where it would need about 8%)."
reported_to: "not yet. In our public list since 2026-12-22 (github.com/nichher/kepler-searched-again, folder tess-candidates). ExoFOP declined our account request on 2026-12-24, so it is not a community TOI."
---

## Plain-language summary

A star cooler and smaller than the Sun dims by a little under half a percent for seven and a half hours every 99.4 days. A planet about a third wider than Neptune would do that. The next dimming is due on 3 January 2027; southern Africa can see its second half and Australia its start.

## Introduction

TESS has watched the sky near the ecliptic poles for years, long enough to see planets that take months to go around their star. We searched its public light curves there for small dips that return only every month or longer. This star has no published candidate that we could find.

## Methods

We searched the QLP light curves of 174,815 stars within about 12 degrees of the two ecliptic poles (TESS sectors 1 to 98) and kept signals whose period is unique and whose every predicted transit, where the data are good, shows the dip. The transits were then fitted in the same way in four light curves, and the TESS pixels were used to locate the source of the dip. The chart shows the 10 clean transits in the QLP light curves, each divided by a straight line through the data on both sides, folded and averaged in 45-minute steps. Its plain average is shallower than the depth at mid-transit, because a star's disk is brightest in the middle.

## Results

Ten transits fall in good TESS data and all ten show the dip. Two more (sectors 12 and 37) fall in stray light; they are left out of the chart and of the timing, and prove little. The period is 99.40075 ± 0.00035 days and the transit lasts 7.5 ± 0.3 hours from first to last contact. The depth at mid-transit is 0.46 ± 0.04%; the planet's share of the star's disk is 0.39 ± 0.035%, which gives a radius of 5.3 ± 0.4 Earth radii. The missing light sits on this star: 0.2 ± 0.9 arcseconds east and 0.1 ± 0.9 north of it for the 10 clean transits, by a method that we trust to about 2 arcseconds. The nearest star that Gaia lists is 36 arcseconds away and 6.7 magnitudes fainter, too faint to make this dip. Gaia DR4 lists no orbit for the star. Its single velocities and positions limit a companion at this period to 23 Jupiter masses (3-sigma); that limit rests on our own model of the Gaia positions, and from the velocities alone it is 77 Jupiter masses on a circular orbit and 204 on a stretched one.

## Discussion

This is a candidate, not a planet. The dip is shallow, and its depth at mid-transit runs from 0.42% to 0.49% between the four light curves. A faint star closer than 1 to 2 arcseconds could add light or be the true source; only sharp images or spectra can test that. No mass limit here proves that the companion is light enough to be a planet, and a brown dwarf is still allowed. We give no false-positive probability: the tool we tried (TRICERATOPS) called two confirmed planets (TOI-4562 b and TOI-4600 b) false alarms with our data. The most useful next step is a ground-based light curve of a transit, showing the dip on this star and none on its neighbours; it would confirm the timing and the star, not the nature of the companion. The transit of 3 January 2027 runs from about 16:45 UTC to 00:15 UTC on 4 January. Corrected on 30 December 2026: the first version of this entry gave the depth, duration and radius error from before a correction of 23 December 2026 in our list (0.45 ± 0.07%, 7.6 ± 0.4 h, ± 0.5) and counted the two stray-light transits as detections. Prepared with an AI assistant (Claude); no astronomer has reviewed it.

## Updates

Update 2026-12-30: TESS will not observe the predicted 2027-01-03 transit of TIC 300240005; the star is outside the Sector 112 camera fields, so no TESS data for that event will exist. The next predicted transit is 2027-04-13, centre 06:06 UTC ±10.7 min (1σ), ingress 02:21 UTC, egress 09:51 UTC. No single land region sees the whole event in darkness; Chile can cover ingress, and New Zealand / eastern Australia can cover egress. No measured values have changed.
