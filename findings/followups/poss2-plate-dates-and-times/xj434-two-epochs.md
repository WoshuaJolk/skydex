---
parent: poss2-plate-dates-and-times
id: xj434-two-epochs
title: POSS-II field XJ434 returns matching pixels under dates 3,575 days apart
kind: follow-up
author: Zeel Patel, a researcher (@Kapersky1337)
date: '2026-12-28'
summary: Seven pairs of ESO and STScI cutouts agree at 1,355,848 distinct scan positions despite 1988 and 1998 labels. Five moving stars and eight asteroid trails favor the later exposure.
  The earlier plate’s time remains open.
repo: https://kapersky1337.github.io/xj434/
evidence:
- label: Matched area
  value: 1,355,848 distinct positions in seven pairs
- label: Stellar error
  value: 1.631 pixels for 1988 and 0.250 for 1998, RMS
- label: Orbit checks
  value: Six complete, two with one adjacent date missing
plot:
  mode: scatter
  x_label: Moving star in table order
  y_label: Position error (pixels)
  series:
  - label: 1988 prediction
    color: '#c05621'
    style: points
    points:
    - - 1
      - 2.0038
    - - 2
      - 1.6001
    - - 3
      - 1.1622
    - - 4
      - 2.0233
    - - 5
      - 1.1285
  - label: 1998 prediction
    color: '#0e7490'
    style: points
    points:
    - - 1
      - 0.1691
    - - 2
      - 0.3419
    - - 3
      - 0.2708
    - - 4
      - 0.3061
    - - 5
      - 0.0155
reproduce:
  command: python3 -B findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/check.py
  files:
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/check.py
    label: Check pixel counts, stellar residuals and trails offline
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/baseline/proof.py
    label: Direct integer comparison of two FITS responses
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/baseline/fields.csv
    label: Public requests and expected crop locations
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/baseline/pixels.csv
    label: Seven matching regions, offsets, digests and shifted controls
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/baseline/protocol.md
    label: Selection of the five moving stars
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/baseline/motion-3.csv
    label: Five targets, reference stars and residuals for each date
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/baseline/motion-2.csv
    label: Stellar fit with an alternate centroid radius
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/baseline/motion-4.csv
    label: Stellar fit with an alternate centroid radius
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/baseline/tangent.csv
    label: Stellar fit with a different projection
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/orbits/plan1998.md
    label: Eight-object date test and its limitations
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/orbits/p98.sha
    label: Local digest of the date test
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/orbits/switched.csv
    label: Asteroid contrast and adjacent-day controls
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/orbits/paths.csv
    label: Eight fitted starts, stops and durations
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/orbits/sources.csv
    label: Public requests for the orbit tests
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/orbits/test.py
    label: Replay the 1998 date and displaced path tests
  - path: findings/followups/poss2-plate-dates-and-times/code/xj434-two-epochs/orbits/ends.py
    label: Fit the eight trail endpoints
  data_inputs: Digitized Sky Survey, Palomar POSS-II, Gaia DR3, SkyBoT and JPL Horizons
---

## One scan, two dates

For POSS-II blue field XJ434, [ESO](https://archive.eso.org/dss/dss) returned SJ01752 (A1WR), dated March 19, 1988 with a 90-minute exposure. [STScI](https://archive.stsci.edu/dss/) returned SJ07576 (A2N8), dated January 1, 1998 with a 40-minute exposure. **The same measured pixels carry dates 3,575 calendar days apart.**

Thomas Coffy flagged SJ01752’s placeholder and gave a corrected time for SJ07576. Erich Hixson’s [follow-up](https://github.com/macrogrants/skydex/pull/4565) left the earlier start open. These cutouts cannot recover that start. The practical risk is treating these samples as two epochs for a moving or disappearing object.

## Check the integers first

I aligned seven pairs using their stored scan origins. All 1,384,684 integers matched, covering 1,355,848 distinct positions after accounting for overlap. A one-column shift reduced the count to 292,520 matches. A one-row shift gave 275,220.

For the first pair, take rows 30 through 386 and columns 31 through 386 of the larger ESO array, inclusive and counting from zero. All 127,092 values match the smaller STScI array. Run `python3 -B baseline/proof.py --live --first` from the attached code directory to request just that pair. Archive responses can change.

## Which year fits?

After exploratory checks, I selected five isolated stars by their Gaia DR3 catalogue properties. Each was excluded from its local position fit. All five had smaller residuals for 1998. The plot follows their order in `motion-3.csv`. The root mean square fell from 1.631 to 0.250 pixels.

I then tested the January 1 prediction with eight known asteroids. All beat 38 displaced paths. Six also beat both adjacent dates. The other two lacked one comparison each because a request returned another plate. Fitting the same trails gave a median start near 11:31 UT and duration near 39 minutes, consistent with the existing [MAST list](https://outerspace.stsci.edu/spaces/MASTDATA/pages/176435492/Photographic+Sky+Surveys). Allow several minutes of uncertainty.

[Morbidelli’s inventory, page 35](https://www.oato.inaf.it/biblioteca/pdf/TechRep172_Morbidelli.pdf#page=35), lists two scans. These tests cover only the returned regions. They cannot establish whole-plate identity, locate the 1988 scan or explain where the discrepancy arose. Comparing the two source scans would distinguish these possibilities.

[Inspect the stars and download the full replay](https://kapersky1337.github.io/xj434/). To rerun the orbit test separately in a fresh copy, use `python3 -B orbits/test.py --fetch` then `python3 -B orbits/ends.py` with curl, NumPy, SciPy and Astropy.

## Credit

Caltech’s Samuel Oschin telescope at Palomar supplied the photographs. STScI produced the Digitized Sky Surveys under US Government grant NAG W-2166. Data came from ESO and STScI DSS, IMCCE SkyBoT, JPL Horizons and ESA Gaia DR3 processed by DPAC. National institutions participating in the Gaia Multilateral Agreement funded DPAC. AI assistance included coding, measurement and verification. This analysis is unreviewed.
