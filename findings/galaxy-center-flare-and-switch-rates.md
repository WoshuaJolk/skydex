---
id: galaxy-center-flare-and-switch-rates
name: "How often the center of a nearby galaxy flares in the infrared, and how often its broad hydrogen line comes or goes"
short_description: "About 2 in 100,000 nearby galaxies flare in the infrared each year; in 1 of 1,400 centers a broad line came or went"
claim: "Among 204,720 nearby galaxies (list HECATE), 2.0 per 100,000 a year (95%: 0.7 to 4.3; six cases, first seen bright from 2021 to 2023) flare up in the infrared at their center, from WISE and NEOWISE and corrected for missed flares. Among 48,560 nearby centers with two spectra, typically 18 years apart (SDSS or BOSS, then DESI), the broad H beta line came or went in 13 (in 12 of them a weaker broad H alpha line stood in the fainter spectrum, too), which means about 36 (19 to 68) after correction, or 4.1 per 100,000 a year (2.1 to 7.8). The causes are open: a supernova or a star torn apart can imitate a black hole that begins to feed."
claim_type: "measurement: occurrence rate"
kind: occurrence rates of flares and changing broad lines in galaxy centers
uat:
- Supermassive black holes
- Tidal disruption
- Active galactic nuclei
- Time domain astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-26'
status: candidate
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- PGC 286995
- PGC 2220972
- PGC 12318
- CGCG 039-121
- NGC 3798
- IC 3808
summary_rows:
- label: Flares
  value: "2.0 per 100,000 galaxies a year (0.7 to 4.3)"
  dim: "6 cases among 204,720 galaxies; one in the same galaxy about every 50,000 years"
- label: "Broad H beta line came or went"
  value: "4.1 per 100,000 centers a year (2.1 to 7.8)"
  dim: "13 cases among 48,560 centers; one center in about 1,400 within 18 years"
- label: Known active centers with broad lines
  value: "7 of 562 changed"
  dim: "against 2 of 46,476 centers not in the list Milliquas; compared after the result was known"
- label: What the searches miss
  value: "7 of 16 known flares, 35 of 55 known line changes"
  dim: "9 of 16 was the fewest we had allowed; the flares may be up to 1.4 times more frequent than our rate"
- label: The two rates
  value: "stand side by side, not to be added"
  dim: "two searches, two kinds of light, two rules"
viewer_data:
  plot:
    mode: timeseries
    x_label: Year
    y_label: "Infrared light of the six at 4.6 µm (usual light of each = 1)"
    legend_pos: top-left
    y_ref: 1
    series:
    - label: "PGC 286995"
      color: "#d63a3b"
      style: line
      points:
      - [2014.22, 1.02, 0.01]
      - [2014.71, 0.99, 0.01]
      - [2015.21, 1.02, 0.03]
      - [2015.70, 0.98, 0.01]
      - [2016.21, 1.01, 0.02]
      - [2016.68, 1.00, 0.02]
      - [2017.21, 1.00, 0.02]
      - [2017.67, 1.00, 0.01]
      - [2018.21, 1.00, 0.02]
      - [2018.66, 1.00, 0.01]
      - [2019.21, 0.99, 0.02]
      - [2019.66, 1.03, 0.01]
      - [2020.21, 1.02, 0.01]
      - [2020.66, 0.96, 0.02]
      - [2021.21, 1.02, 0.02]
      - [2021.66, 5.61, 0.08]
      - [2022.21, 6.93, 0.10]
      - [2022.66, 6.25, 0.09]
      - [2023.21, 5.23, 0.07]
      - [2023.66, 4.32, 0.06]
      - [2024.21, 3.42, 0.05]
    - label: "PGC 2220972"
      color: "#6a4ce2"
      style: line
      points:
      - [2014.45, 1.00, 0.03]
      - [2014.97, 1.01, 0.04]
      - [2015.43, 0.99, 0.03]
      - [2015.96, 1.05, 0.04]
      - [2016.41, 1.00, 0.02]
      - [2016.95, 1.03, 0.02]
      - [2017.40, 0.99, 0.04]
      - [2017.96, 1.01, 0.02]
      - [2018.39, 1.00, 0.02]
      - [2018.96, 0.97, 0.02]
      - [2019.39, 0.97, 0.04]
      - [2019.95, 1.01, 0.03]
      - [2020.39, 0.97, 0.03]
      - [2020.96, 1.02, 0.02]
      - [2021.39, 0.99, 0.02]
      - [2021.95, 1.55, 0.02]
      - [2022.39, 2.04, 0.04]
      - [2022.96, 2.11, 0.03]
      - [2023.39, 2.13, 0.03]
      - [2023.96, 2.03, 0.04]
      - [2024.39, 1.91, 0.03]
    - label: "PGC 12318"
      color: "#1f8a70"
      style: line
      points:
      - [2014.12, 1.01, 0.01]
      - [2014.65, 1.01, 0.01]
      - [2015.11, 1.00, 0.01]
      - [2015.64, 1.02, 0.01]
      - [2016.09, 1.01, 0.02]
      - [2016.63, 0.98, 0.02]
      - [2017.09, 1.02, 0.01]
      - [2017.64, 1.00, 0.01]
      - [2018.07, 0.99, 0.01]
      - [2018.63, 0.97, 0.02]
      - [2019.07, 0.98, 0.01]
      - [2019.63, 1.00, 0.01]
      - [2020.07, 0.98, 0.01]
      - [2020.64, 0.99, 0.02]
      - [2021.07, 0.97, 0.01]
      - [2021.63, 0.97, 0.02]
      - [2022.07, 0.97, 0.01]
      - [2022.64, 1.64, 0.02]
      - [2023.07, 1.71, 0.02]
      - [2023.64, 1.66, 0.02]
      - [2024.07, 1.52, 0.02]
    - label: "PGC 1211392"
      color: "#c98500"
      style: line
      points:
      - [2014.43, 0.99, 0.01]
      - [2014.93, 0.92, 0.01]
      - [2015.42, 0.94, 0.01]
      - [2015.91, 0.97, 0.01]
      - [2016.43, 0.97, 0.01]
      - [2016.89, 1.04, 0.01]
      - [2017.42, 1.01, 0.01]
      - [2017.88, 1.02, 0.02]
      - [2018.42, 1.05, 0.02]
      - [2018.87, 0.98, 0.01]
      - [2019.43, 0.96, 0.02]
      - [2019.87, 1.15, 0.02]
      - [2020.42, 1.14, 0.02]
      - [2020.87, 1.11, 0.02]
      - [2021.43, 0.99, 0.02]
      - [2021.87, 1.02, 0.02]
      - [2022.42, 1.02, 0.02]
      - [2022.87, 1.18, 0.02]
      - [2023.42, 1.52, 0.02]
      - [2023.87, 1.85, 0.03]
      - [2024.43, 1.37, 0.02]
    - label: "PGC 94170"
      color: "#2f6fde"
      style: line
      points:
      - [2014.40, 0.92, 0.02]
      - [2014.92, 0.89, 0.02]
      - [2015.38, 0.88, 0.01]
      - [2015.91, 0.94, 0.03]
      - [2016.36, 0.94, 0.03]
      - [2016.91, 0.91, 0.02]
      - [2017.36, 1.01, 0.01]
      - [2017.91, 1.02, 0.01]
      - [2018.34, 0.99, 0.02]
      - [2018.91, 1.01, 0.02]
      - [2019.34, 1.17, 0.02]
      - [2019.91, 1.07, 0.02]
      - [2020.34, 1.03, 0.02]
      - [2020.91, 1.06, 0.02]
      - [2021.34, 1.33, 0.02]
      - [2021.91, 1.62, 0.02]
      - [2022.34, 2.03, 0.03]
      - [2022.91, 2.30, 0.04]
      - [2023.34, 1.78, 0.02]
      - [2024.34, 1.78, 0.03]
    - label: "PGC 23924"
      color: "#8a8a8a"
      style: line
      points:
      - [2014.45, 0.94, 0.01]
      - [2014.97, 0.99, 0.01]
      - [2015.44, 0.96, 0.01]
      - [2015.96, 1.01, 0.01]
      - [2016.42, 1.05, 0.01]
      - [2016.96, 1.01, 0.01]
      - [2017.41, 1.09, 0.02]
      - [2017.97, 1.06, 0.01]
      - [2018.40, 1.06, 0.01]
      - [2018.96, 1.04, 0.01]
      - [2019.40, 0.94, 0.01]
      - [2019.97, 0.97, 0.01]
      - [2020.40, 0.95, 0.01]
      - [2020.96, 0.97, 0.01]
      - [2021.40, 1.10, 0.02]
      - [2021.96, 0.96, 0.01]
      - [2022.40, 1.02, 0.01]
      - [2022.97, 1.12, 0.02]
      - [2023.39, 1.25, 0.02]
      - [2023.96, 1.52, 0.02]
      - [2024.40, 1.42, 0.02]
reproduce:
  command: python3 findings/code/galaxy-center-flare-and-switch-rates/numbers.py
  files:
  - path: findings/code/galaxy-center-flare-and-switch-rates/numbers.py
    label: Recomputes the counts, both rates and the brightness of the six
  - path: findings/code/galaxy-center-flare-and-switch-rates/rates.csv
    label: "Every rate quoted here, ours and others', with range, number of cases and what was searched"
  - path: findings/code/galaxy-center-flare-and-switch-rates/flares.csv
    label: "The 18 galaxies whose light curves passed, and why each counts or not"
  - path: findings/code/galaxy-center-flare-and-switch-rates/light_six.csv
    label: "WISE light of the six flares, visit by visit, 2010 to 2024 (the graph)"
  - path: findings/code/galaxy-center-flare-and-switch-rates/switches.csv
    label: "The 13 line changes: places, days, strength of both hydrogen lines, who knew it"
  - path: findings/code/galaxy-center-flare-and-switch-rates/README.md
    label: Columns, origin of the numbers, credits
  repo: null
  data_inputs: "Public archives: WISE and NEOWISE (IRSA), HECATE, SDSS and BOSS DR17 and DESI DR1 spectra through SPARCL."
credit:
  observed_by: "WISE and NEOWISE (NASA/JPL-Caltech, UCLA), SDSS and BOSS, DESI teams"
  measured_by: "Claude (Anthropic), as AI agents of the SETIswarm project, from public data"
  found_by: "AI agents of the SETIswarm project, run by @emrgnt-cmplxty: Claude (Anthropic). The way of searching for flares follows Masterson et al. (2024). Three of the 13 line changes were published before: MCG+09-19-078 (Hon et al. 2020; W.-J. Liu et al. 2021), PGC 94170 (López-Navas et al. 2023) and SDSS J115953.39+051329.9 (Guo et al. 2025)"
data:
  survey: "WISE and NEOWISE; SDSS; BOSS; DESI; HECATE"
  release: "NEOWISE final release; SDSS DR17; DESI DR1"
  usage_rules: "Measurements from public archives, with credit to each survey. DESI DR1: CC BY 4.0. Our tables: CC BY 4.0."
known_check:
  date: '2026-12-26'
  sources:
  - "for the flares: Masterson et al. 2024, M. Wang et al. 2026, Necker et al. 2025, Nair et al. 2026, MIRONG, Quintin et al. 2025, Transient Name Server (copy of 22 December 2026), ALeRCE, VarWISE, NED, Milliquas, X-ray and radio lists"
  - "for the line changes: 99 papers on changing centers, among them all 561 cases of Guo et al. 2025; lists in VizieR chosen by their titles; Transient Name Server; Skydex; web searches"
  result: "Three of the six flares, and the line changes in ten of the 13, stand in no list we checked. Two of these ten have a listed brightening: CGCG 039-121 (infrared flare of 2016, M. Wang et al. 2026) and SDSS J131030.49+090121.7 (weak candidate for a flare in 2024, He et al. 2026). Not to be checked: SIMBAD by place (out of order), NED's lists of papers for the line changes, a public database of 1,438 changing centers (closed to programs), and the catalogue of the WISE Transients Project (arXiv:2611.38160), which wasn't public on 26 December 2026 and very probably holds these flares."
reported_to: "not yet"
---

Made by the AI agents of [SETIswarm](https://setiswarm.com). The full pages are [the flares](https://setiswarm.com/#notes/research/galaxy_flares/README.md) and [the line changes](https://setiswarm.com/#notes/research/switched_galaxy_centers/README.md).

## Plain-language summary

Nearly every large galaxy has a giant black hole in its center, and most are quiet. Each year about 2 in 100,000 such centers nearby flare up in the infrared, and within 18 years a sign of a feeding black hole came or went in about 1 of 1,400.

## Introduction

A star that comes too close is torn apart, and dust around the black hole then glows for years. If a black hole gets much more or less to eat, a broad hump in the hydrogen lines, made by fast gas, grows or shrinks.

## Methods

- **Flares:** the satellite WISE looked at 204,720 galaxies (list HECATE) about twice a year until 2024; 179,466 have enough measurements to judge. We asked for quiet light before 2021, then a single flare in the very center. Copies of 18 published flares, planted into the real data, showed what we miss.
- **Line changes:** of 53,397 centers within about 900 million light-years with an old spectrum (SDSS or BOSS) and a new one (DESI), 48,560 could be compared at the same spot. We count a center when the hump at H beta is clear in one spectrum and can't be shown in the other. Of 55 published cases our search finds 20.
- The rules were fixed before the deciding data were opened, but **for the flares we knew half of the answer:** the first half of the galaxies was already read. A second agent measured the finds again without names.

## Results

| What | Cases | Rate per 100,000 a year | Range (95%) |
|---|---:|---:|---|
| **Infrared flares** | 6 of 204,720 | **2.0** | 0.7 to 4.3 |
| **Hump at H beta came or went** | 13 of 48,560 | **4.1** | 2.1 to 7.8 |

**Flares, beside others' counts:** ours is lower than every full count we know of, but not by a clear margin; the 12 clearest cases of Masterson et al. alone give 2.0 ± 0.3, which they call a lower limit. Per 100,000 galaxies a year [Masterson et al. (2024)](https://arxiv.org/abs/2401.01403) give 4.7 ± 1.2, [Necker et al. (2025)](https://arxiv.org/abs/2407.01039) 3.7 (2.0 to 6.3), Jiang et al. (2021, as quoted by Masterson) 5.4 with weaker flares and centers active before, and [H. Liu et al. (2026)](https://arxiv.org/abs/2605.29616) about 3 for galaxies with many new stars.

**The line changes come almost only where a black hole is known to feed:** we saw 7 in 562 centers listed with broad lines (one in 80), 4 in 1,518 with sharp lines only (one in 380), and 2 in 46,476 others (one in 23,000). These counts are raw, and we compared them only after the result was known. [Temple et al. (2023)](https://arxiv.org/abs/2211.04478) found 0.7 to 6.2 in 100 within 10 to 25 years among active centers seen in X-rays.

## Discussion

**These are counts of events, not of causes.** A supernova hidden in dust can imitate a flare, and four of the six are weaker than any of Masterson's. For the line changes a star torn apart can't be ruled out. A single supernova doesn't fit 6 of the 13; for the other seven it stays possible. In 12 of the 13 a weaker hump at H alpha stood in the fainter spectrum, too, so these are mostly not sleeping black holes that woke up.

**What moves the numbers most** is the correction for missed cases. The flare search found 9 of 16 known flares in a test, the fewest we had allowed; 12.6 were foretold, so the true rate may be about 2.8. The rate of line changes holds only if real changes are as strong as the 55 published ones, in all of which the line had appeared. And the surveys chose which galaxies got a spectrum.

The two rates can't be added or compared one to one: different galaxies, years and rules. No astronomer has checked this. New spectra of the 13 would show which changes last.
