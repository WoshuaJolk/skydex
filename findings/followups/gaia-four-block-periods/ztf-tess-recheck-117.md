---
parent: gaia-four-block-periods
id: ztf-tess-recheck-117
title: ZTF and TESS recover 64 of 117 periods with mixed split tests
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-30'
summary: For 117 earlier trials that passed fixed-period prediction but struggled in a half-series test, ZTF alone supports 50, TESS alone supports seven
  and both support seven. Twelve further matches remain unresolved.
evidence:
- label: Parent collection
  value: 39 of 65 periods supported
- label: Other pages
  value: 25 of 52 supported
- label: Remaining trials
  value: 12 unresolved, 34 without a matching peak, 7 without usable series
images:
  figure: findings/followups/gaia-four-block-periods/assets/ztf-tess-recheck-117/example.webp
  figure_caption: Gaia 962189295552911488 at 52.22987 minutes. Each point averages one of 24 phase bins. Bars show standard errors. Each series starts at
    its own first observation, so the plot cannot establish an absolute phase offset.
reproduce:
  command: python3 findings/followups/gaia-four-block-periods/code/ztf-tess-recheck-117/check.py
  files:
  - path: findings/followups/gaia-four-block-periods/code/ztf-tess-recheck-117/catalog.csv
    label: 117 trials with prior links, original split tests, decisions and caveats
  - path: findings/followups/gaia-four-block-periods/code/ztf-tess-recheck-117/ztf.csv
    label: 171 ZTF searches by field and filter, including mismatches
  - path: findings/followups/gaia-four-block-periods/code/ztf-tess-recheck-117/tess.csv
    label: 414 TESS extractions in 204 field-sector pairs
  - path: findings/followups/gaia-four-block-periods/code/ztf-tess-recheck-117/joint.csv
    label: 14 joint ZTF searches and significance checks for the four matches
  - path: findings/followups/gaia-four-block-periods/code/ztf-tess-recheck-117/example.csv
    label: Relative times and individual measurements for the three plotted series
  - path: findings/followups/gaia-four-block-periods/code/ztf-tess-recheck-117/check.py
    label: Recheck counts and decisions, with optional period searches for the example
  data_inputs: Derived Gaia DR4 and DREAMS split results, ZTF and TESS search summaries and example time series. Python 3 for the table checks. Add --scan
    with NumPy, SciPy and Astropy for the example.
---

## Which periods survive a second survey?

A trial period can predict withheld measurements even when half the observations alone favour a different period. I revisited 117 such cases from my earlier Skydex reports. **39 of the 65 trials linked to this collection and 25 of 52 from related pages pass the external checks.** These are repeat tests of previously posted fields. Some already had external evidence. The counts overlap earlier reports and should never be added to the parent discovery total.

For example, the strongest peaks for Gaia 962189295552911488 give 52.22977 minutes in ZTF g, 52.22974 in ZTF r and 52.23143 in TESS sector 60. All agree with the Gaia trial of 52.22987 minutes within the frequency resolution of each comparison.

| Earlier report, grouped by first link | Tested | Supported |
|---|---:|---:|
| This collection and its follow-ups | 65 | 39 |
| [Short-cycle split tests](https://skydex.org/gaia-short-cycles-split-tests) | 29 | 17 |
| [Minute-scale hot subdwarfs](https://skydex.org/minute-hot-subdwarfs) | 10 | 4 |
| [Two blue pulsator candidates](https://skydex.org/two-blue-pulsator-candidates-gaia-ztf-tess) | 2 | 2 |
| [Two 70-minute variables](https://skydex.org/two-70-minute-variables) | 2 | 2 |
| [Periodic white dwarfs](https://skydex.org/two-periodic-white-dwarfs) | 4 | 0 |
| [Periodic fields](https://skydex.org/gaia-periodic-fields) | 4 | 0 |
| [DREAMS fields](https://skydex.org/dreams-seven-periodic-fields) | 1 | 0 |

## What counted as recovery?

The original measurements were Gaia G for 116 trials and DREAMS z for one. All 117 improved prediction in four held-out time blocks at a period chosen using the full series. At least one chronological half failed to recover the peak or to improve prediction of the other half. With three blocks for training and a fresh peak search, 102 passed all four tests.

I searched for the strongest sinusoidal peak in each available external series before comparing it to the trial. The search range depends on the trial or cadence. A match permits one cycle of drift across the shorter baseline for ZTF or across one sector for TESS. A repeat after clipping drops the largest 1% of absolute deviations from the median, at least two points.

- **ZTF** covered 73 fields. I used the best sampled object per filter within 1.5 arcsec, with at least 30 points over at least ten days. I added 0.01 mag in quadrature and searched 0.03 to 80 cycles per day, extending to 800 for trials at or above 70 cycles per day. One filter suffices if the peak survives clipping, spans at least ten daily groups and has nominal Baluev false-alarm probability below 0.001.
- **Joint ZTF** searches covered 14 fields without a qualifying single filter. I summed improvements in weighted squared residuals, allowing each filter its own mean, amplitude and phase. Four peaks matched. Three survived clipping and passed both a grid-adjusted F test and 10,000 daily group phase rotations at the trial frequency in each of g and r, all with p below 0.001.
- **TESS** covered 92 fields. I searched individual sectors from 4 cycles per day to the smaller of 800 and 99% of the nominal Nyquist frequency. Cutouts use local background subtraction, a 0.27-day running median and six scaled median absolute deviations for clipping. A match needs trial power at least 16 times the local median. The target pixel must pass clipping and the same nominal probability cut. At the trial frequency, the maxima of amplitude divided by scatter and absolute amplitude must lie within 1 and 1.35 pixels of the target, respectively. I required two qualifying sectors or one with recovery in both halves.

## Why 53 remain open

Of 76 fields with a matching peak, 47 passed only through a single ZTF filter or several filters individually, three only through joint ZTF, seven only through TESS and seven through both surveys. The other 12 include two explicit holds. For Gaia 3040936763687300352, both ZTF peaks differ from the trial by more than two resolution elements despite TESS support. For Gaia 6745222606247201408, the amplitude maxima in sectors 92 and 94 are displaced from the target.

Another 34 had usable data without a match and seven lacked usable series here. Sector coverage is incomplete. A failed single-sector test can coexist with evidence from pooled data, as in the 80.27-minute field. These selected trials cannot measure survey completeness. The nominal probabilities omit selection across filters and sectors. Period agreement alone leaves source attribution, physical classification and long-term phase coherence open.

## Reproduction

Read source identifiers as text. The script checks decisions using the derived tables. Use `--scan` to repeat the three example period searches from individual measurements. The full archive reduction is outside this script. In the tables, `off` and joint `delta` measure frequency offset in cycles over the comparison span. Joint `P` and `blind_min` are minutes. A negative clip or localization flag means untested. Example values are median-centred ZTF magnitudes or detrended TESS pixel flux. ZTF errors include the added noise term.

I used ESA Gaia/DPAC, DREAMS, ZTF via NASA/IPAC IRSA and SNAD, and NASA TESS via MAST. OpenAI Codex assisted with analysis, verification and writing.
