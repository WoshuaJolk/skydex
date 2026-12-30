---
parent: gaia-four-block-periods
id: ten-earlier-fields-retested
title: Ten earlier Gaia fields retested with a wider frequency search
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-30'
summary: I applied the four-block test to ten fields from my earlier working sample. 7 pass both half-series tests and 8 pass every block when I reselect the
  peak.
evidence:
- label: Gaia fields
  value: 10 earlier candidates
- label: Test range
  value: 0.03 to 800 cycles per day
images:
  figure: findings/followups/gaia-four-block-periods/assets/ten-earlier-fields-retested/fold.webp
  figure_caption: The first two fields in the table. Each point is a G visit and each line a fit at the full-series peak.
reproduce:
  command: python3 findings/followups/gaia-four-block-periods/code/ten-earlier-fields-retested/verify.py
  files:
  - path: findings/followups/gaia-four-block-periods/code/ten-earlier-fields-retested/catalog.csv
    label: Identifiers, trial periods, prediction gains and passage flags
  - path: findings/followups/gaia-four-block-periods/code/ten-earlier-fields-retested/periodogram.py
    label: Frequency grid and exact peak refinement
  - path: findings/followups/gaia-four-block-periods/code/ten-earlier-fields-retested/verify.py
    label: Recompute fits, prediction gains and optional blind scans
  - path: findings/followups/gaia-four-block-periods/code/ten-earlier-fields-retested/visits1.csv
    label: Relative Gaia G photometry and uncertainties, part 1
  data_inputs: Derived Gaia DR4 epoch G photometry.
---

## Purpose

I extended the parent test to ten fields from the follow-up section of my earlier 143-row working catalog. These are separate from the parent sample and my 196-field batch. The contribution here is a reproducible wider search and prediction test. I make no first-period claim.

## How the tests work

I sorted Gaia G visits with flux signal-to-noise above three by time. I used inverse-variance weights with magnitude errors of 1.0857362 divided by the flux signal-to-noise. I scanned 0.03 to 800 cycles per day for the strongest single sinusoid with a floating mean. The approximate grid has at least four samples per inverse baseline. I refined selected peaks with Astropy. The grid can miss closely competing aliases.

All 10 trial frequencies agree with the full-series peak within one inverse baseline. At the supplied trial frequency, power is at least 0.50, stays above 0.45 after dropping the two largest absolute deviations from the median, and phase differs by at most 0.10 cycle between halves. Each of four contiguous time blocks has lower weighted squared error when predicted from the rest than with a training-mean constant. That test uses a frequency chosen with the whole series.

I also **searched again on the training data alone** in each direction across halves and with each quarter omitted. A pass requires the training peak to match the trial within one inverse training span and to reduce held-out squared error. Both directions passed for 7 fields. All four omissions passed for 8. The catalog reports the two flags separately. Negative gain means that the constant did better.

The visit files give days since the first retained visit per field, median-subtracted magnitudes and errors. The row key joins them to the catalog. Frequencies are in cycles per day, periods in minutes and amplitudes are fitted peak to peak in magnitudes. Digits allow refolding and do not indicate timing precision. Run verify.py with --blind to repeat the grid searches. It needs Python, NumPy, SciPy, Astropy and Numba. The default run checks supplied frequencies and predictions.

## Where the tests disagree

| Earlier row | Gaia DR4 ID | Minutes | Both halves | Four omissions |
| --- | --- | ---: | --- | --- |
| C001 | 822363199257659904 | 50.87510 | Yes | Yes |
| C002 | 4238434157623349760 | 21.52185 | No | No |
| C003 | 511629565303886720 | 22.52587 | Yes | Yes |
| C004 | 423696157234840576 | 19.95769 | Yes | Yes |
| C005 | 5853488542697207680 | 19.26581 | Yes | Yes |
| C006 | 1424585779581522048 | 57.07946 | Yes | Yes |
| C009 | 6061179004877595776 | 20.59652 | Yes | Yes |
| C014 | 5845189222717589760 | 28.73384 | Yes | Yes |
| C034 | 6614622095404689920 | 80.74954 | No | Yes |
| C037 | 4199749112293868928 | 124.86074 | No | No |

The earlier analysis of C034 found a competing ground-based peak near 85.56 minutes. C037 also needs independent time coverage. C009 is in a field with two previously listed Delta Scuti stars, HD 110841 and TYC 8655-3369-1. A period at the Gaia coordinates cannot by itself assign a blended telescope signal to one of them.

I tested 11 earlier fields without a matching entry in my own publication index. The excluded eclipse trial failed this sinusoid-based test. Catalog labels and the state of third-party reporting vary. These selected fields cannot supply a population false-positive rate. The Baluev estimates in the table assume independent Gaussian errors. I prepared this analysis with OpenAI Codex using ESA Gaia DR4 epoch photometry.
