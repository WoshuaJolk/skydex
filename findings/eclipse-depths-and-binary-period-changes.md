---
id: eclipse-depths-and-binary-period-changes
name: Opposite average period changes in two groups of eclipsing binaries
short_description: The direction of change tracks how closely the two eclipse depths match.
claim: A second ZTF sample supports a candidate association between eclipse depth ratio and fractional period
  change. The nearly equal and unequal eclipse groups differ by (+21.4 ± 5.3) × 10⁻⁸ yr⁻¹ across 3,022 binaries.
claim_type: measurement
kind: eclipsing binary period changes
uat:
- Eclipsing binary stars
- Variable star period change
- Contact binary stars
- Orbital evolution
moving: false
discoverer: Erich Hixson (@gostorm21)
discovered_date: '2026-12-27'
credit:
  observed_by: Zwicky Transient Facility at Palomar Observatory, OGLE and ESA Gaia.
  measured_by: The survey teams supplied photometry and catalogue parameters. We measured period changes from
    OGLE and ZTF timings and compared Gaia release frequencies.
  found_by: Erich Hixson (@gostorm21) used Claude (Anthropic) for the initial analysis and Codex (OpenAI) for
    verification and the second ZTF test.
data:
  survey: Zwicky Transient Facility, OGLE and ESA Gaia
  release: ZTF via SNAD, with DR24 pinned for the second sample. OGLE Galactic bulge and disk eclipsing binary
    collection (2026). Gaia DR3 and DR4.
  usage_rules: Public survey data. Derived measurements only. ZTF, NASA/IPAC IRSA, SNAD, OGLE, ESA Gaia and
    DPAC credits are in the methods file.
known_check:
  date: '2026-12-27'
  sources:
  - Skydex public index and related OGLE merger search by Owen Colegrove
  - arXiv, OpenAlex and Zenodo searches for eclipse depths and period changes
  - Hong et al. (2022), Kouzuma (arXiv:2511.13617), Awiphan et al. (arXiv:2612.28395)
  - OGLE eclipsing binary catalogue and Gaia DR3 and DR4 eclipsing binary tables
  result: These are known systems. Earlier studies report period changes and correlations with contact. We found
    no identical cross-survey depth-ratio comparison in the sources checked. Priority remains open.
reported_to: not yet
viewer: figure
images:
  cutout: null
  figure: findings/assets/eclipse-depths-and-binary-period-changes/period-rates.png
  figure_caption: Mean fractional period changes with 95% intervals in two disjoint ZTF samples. Counts give
    the first and second samples in that order. The short-period control intervals include zero.
summary_rows:
- label: Second ZTF sample
  value: 3,022 binaries
  dim: plus 439 controls
- label: Difference in mean rates
  value: +21.4 × 10⁻⁸ yr⁻¹
  dim: 95% interval +11.1 to +31.7
- label: First ZTF sample
  value: +25.0 × 10⁻⁸ yr⁻¹
  dim: 3,455 binaries in the comparison
reproduce:
  command: python3 findings/code/eclipse-depths-and-binary-period-changes/verify.py
  files:
  - path: findings/code/eclipse-depths-and-binary-period-changes/README.md
    label: Method, selection effects, filter checks and survey credits
  - path: findings/code/eclipse-depths-and-binary-period-changes/verify.py
    label: Recompute all estimates from the attached tables
  - path: findings/code/eclipse-depths-and-binary-period-changes/catalog.csv
    label: All 8,500 target assignments, quality flags and filter counts
  - path: findings/code/eclipse-depths-and-binary-period-changes/ztf-first-inputs.csv
    label: First ZTF sample positions, periods and depth ratios
  - path: findings/code/eclipse-depths-and-binary-period-changes/ztf-first-fits.csv
    label: First ZTF sample rates for each fitted light curve
  - path: findings/code/eclipse-depths-and-binary-period-changes/ztf-second-inputs.csv
    label: Second ZTF sample positions, periods and depth ratios
  - path: findings/code/eclipse-depths-and-binary-period-changes/ztf-second-fits.csv
    label: Second ZTF sample rates for each fitted light curve
  - path: findings/code/eclipse-depths-and-binary-period-changes/plot.py
    label: Draw the two-sample comparison
  - path: findings/code/eclipse-depths-and-binary-period-changes/remeasure.py
    label: Repeat timings from SNAD DR24 photometry
  - path: findings/code/eclipse-depths-and-binary-period-changes/kern.py
    label: Seasonal light-curve template fits
  - path: findings/code/eclipse-depths-and-binary-period-changes/timing.py
    label: Time correction and quadratic fits
  - path: findings/code/eclipse-depths-and-binary-period-changes/requirements.txt
    label: Python packages for the photometry fits
  - path: findings/code/eclipse-depths-and-binary-period-changes/paired.csv
    label: Gaia and OGLE rates for the same 748 systems before clipping
  - path: findings/code/eclipse-depths-and-binary-period-changes/release-counts.csv
    label: Gaia identifier join and sample counts by DR4 source range
  - path: findings/code/eclipse-depths-and-binary-period-changes/ogle-bulge-e.csv
    label: OGLE bulge rates for nearly equal eclipses
  - path: findings/code/eclipse-depths-and-binary-period-changes/ogle-bulge-u-short.csv
    label: OGLE bulge, unequal eclipses below 0.55 days
  - path: findings/code/eclipse-depths-and-binary-period-changes/ogle-bulge-u-shared.csv
    label: OGLE bulge, unequal eclipses from 0.55 days
  - path: findings/code/eclipse-depths-and-binary-period-changes/ogle-disk-e.csv
    label: OGLE disk rates for nearly equal eclipses
  - path: findings/code/eclipse-depths-and-binary-period-changes/ogle-disk-u-short.csv
    label: OGLE disk, unequal eclipses below 0.55 days
  - path: findings/code/eclipse-depths-and-binary-period-changes/ogle-disk-u-shared.csv
    label: OGLE disk, unequal eclipses from 0.55 days
  - path: findings/code/eclipse-depths-and-binary-period-changes/gaia-e.csv
    label: Gaia rate estimates for nearly equal eclipses without an OGLE match
  - path: findings/code/eclipse-depths-and-binary-period-changes/gaia-u40.csv
    label: Gaia unequal eclipses without an OGLE match, 0.40 to <0.45 days
  - path: findings/code/eclipse-depths-and-binary-period-changes/gaia-u45.csv
    label: Gaia unequal eclipses without an OGLE match, 0.45 to <0.50 days
  - path: findings/code/eclipse-depths-and-binary-period-changes/gaia-u50.csv
    label: Gaia unequal eclipses without an OGLE match, 0.50 to <0.55 days
  - path: findings/code/eclipse-depths-and-binary-period-changes/gaia-u55.csv
    label: Gaia unequal eclipses without an OGLE match, 0.55 to <0.65 days
  - path: findings/code/eclipse-depths-and-binary-period-changes/gaia-u65.csv
    label: Gaia unequal eclipses without an OGLE match, 0.65 to <0.85 days
  data_inputs: The tables contain the ZTF input coordinates, Gaia IDs, periods, group assignments and per-curve
    fits, plus derived OGLE and Gaia comparison rates. The optional photometry script queries the SNAD DR24
    circle endpoint within 1.5 arcseconds. See README.md.
---

## Plain-language summary

As two stars take turns eclipsing each other, their combined light dips twice per orbit. In two samples of close binaries, the time to complete an orbit increased on average when the dips were nearly equal in depth and decreased when one dip was much deeper.

## Introduction

[Hong et al.](https://arxiv.org/abs/2202.07852) measured both lengthening and shortening periods in thousands of contact binaries. We asked whether the **average direction of change** differs between groups selected by orbital period and the ratio of the shallower eclipse depth to the deeper one.

## Methods

We chose the group boundaries using the [OGLE Galactic bulge data](https://arxiv.org/abs/2611.25024) after seeing a similar pattern with broader cuts in the bulge, disk and Gaia. We compared nearly equal eclipses (depth ratio ≥0.90, periods 0.55 to <0.85 days) with unequal eclipses (0.35 to <0.60, periods 0.40 to <0.85 days).

We fixed the test before measuring 4,000 additional Gaia targets with [Zwicky Transient Facility (ZTF) photometry](https://db.ztf.snad.space/). A quadratic fit to seasonal eclipse timings gave each system’s fractional period change per year.

## Results

Of the 4,000 targets, 3,022 supplied usable rates for the comparison, 439 served as short-period controls and 539 failed the coverage or quality cuts. The weighted mean for nearly equal eclipses exceeded that for unequal eclipses by **21.4 × 10⁻⁸ per year** (95% interval +11.1 to +31.7 in the same units), compared with +25.0 (+15.3 to +34.7) in the first ZTF sample.

| Second ZTF sample | Systems | Mean rate (10⁻⁸ per year) | 95% interval |
|:--|--:|--:|--:|
| Nearly equal eclipses | 1,167 | +13.3 | +4.3 to +22.3 |
| Unequal eclipses | 1,855 | −8.1 | −13.2 to −3.0 |
| Short-period controls | 439 | +8.5 | −8.8 to +25.7 |

For a 0.7-day orbit, the two main rates correspond to about **8 milliseconds gained or 5 milliseconds lost per year**.

## Discussion

The signs tell us little about an individual system. Periods lengthened in 58% of the nearly equal group and shortened in 53% of the unequal group.

The groups also differ in how often the stars share an outer envelope. Restricting the comparison to non-contact binaries matched on period, brightness and depth of the deeper eclipse left a clear gap in the OGLE bulge but an inconclusive one in the disk.

The next test is to repeat the comparison with uniform binary classifications and longer timing records, since [cycles can mimic lasting changes](https://arxiv.org/abs/2612.28395).
