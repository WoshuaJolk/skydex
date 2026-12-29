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
- label: "Do the line changes last?"
  value: "not all: of five that Sloan saw a third time, two are back at their old level"
  dim: "each of the two by one spectrum; two others still glow after almost three years, one is still weak"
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
  observed_by: "WISE and NEOWISE (NASA/JPL-Caltech, UCLA), SDSS and BOSS, DESI, LAMOST; Keel et al. 2022 (NGC 3798 in 2017)"
  found_by: "@emrgnt-cmplxty. The way of searching for flares follows Masterson et al. (2024). Three of the 13 line changes were published before: MCG+09-19-078 (Hon et al. 2020, from there in the list of W.-J. Liu et al. 2021), PGC 94170 (López-Navas et al. 2023) and SDSS J115953.39+051329.9 (Guo et al. 2025). The flare of PGC 286995 was also found by Hendrik, independently (Skydex entry nuclei-infrared-flares-hendrik, online 21 minutes after this one)"
data:
  survey: "WISE and NEOWISE; SDSS; BOSS; DESI; LAMOST; HECATE"
  release: "NEOWISE final release; SDSS DR17; DESI DR1; LAMOST DR11"
  usage_rules: "Measurements from public archives, with credit to each survey. DESI DR1: CC BY 4.0. Our tables: CC BY 4.0."
known_check:
  date: '2026-12-26'
  sources:
  - "for the flares: Masterson et al. 2024, M. Wang et al. 2026, Necker et al. 2025, Nair et al. 2026, MIRONG, Quintin et al. 2025, Transient Name Server (copy of 22 December 2026), ALeRCE, VarWISE, NED, Milliquas, X-ray and radio lists. Only five of them reach into the months of the three flares: see 'Who knew them before'"
  - "for the line changes: 99 papers on changing centers, among them all 561 cases of Guo et al. 2025; lists in VizieR chosen by their titles; Transient Name Server; Skydex; web searches"
  - "for the flares, compared by place only on 28 December 2026: all entries on Skydex, with nuclei-infrared-flares-hendrik (26 December 2026)"
  - "for the line changes, asked only on 27 December 2026: Zenodo, with Jordan 2026 (doi 10.5281/zenodo.25663960) and An et al. 2026 (doi 10.5281/zenodo.20622969)"
  - "for four of the line changes, added on 28 December 2026: Senarath et al. 2021 (IC 3808), Villarroel et al. 2020 (UGC 8829), Anderson et al. 2007 and Skydex entry tyche-2026-desi-erass1-quiescent-xbongs (CGCG 035-084), Schawinski et al. 2010, X. Liu et al. 2011 and Toba et al. 2014 (SDSS J165525.91+251522.3). None tells of a changed line in these four"
  - "for MCG+09-19-078, added on 28 December 2026: Greene and Ho 2007, Yuan et al. 2014 and Reines and Volonteri 2015 (its humps in 2002 and 2008), Demianenko et al. 2021 (a flare in visible light)"
  - "for all 13 line changes and the six flares, added on 28 December 2026: the titles in NED's lists of papers"
  result: "Three of the six flares stand in no earlier list we checked. The one of PGC 286995 was also found by Hendrik, independently; that Skydex entry went online on 27 December 2026, 21 minutes after ours. No earlier list we checked calls ten of the 13 centers switched; An et al. 2026 have the change of one of them, SDSS J141733.52+114436.9, and blame starlight. That says little: only five of the lists reach into the months of the three flares, and only searches with a second spectrum of the same galaxy, or with its light over years, could know a line change. Three of these ten have a listed brightening: CGCG 039-121 (infrared flare of 2016, M. Wang et al. 2026), SDSS J131030.49+090121.7 (weak candidate for a flare in 2024, He et al. 2026) and UGC 8829 (a possible brief light between 2014 and 2017, Khamitov et al. 2023). Jordan 2026, posted after our first page, lists CGCG 039-121 and SDSS J141733.52+114436.9 as switched, too. All 13 were known as active centers. NED gives titles for about three quarters of its papers on the 13 and the six. Only four speak of such a change, two on MCG+09-19-078 and two on PGC 94170, and both changes stand here as published. SIMBAD, asked for all 13 and the six by 29 December 2026, names no other change in one of them by title. It links NGC 3798, UGC 8829 and IC 3808 to Senarath et al. 2021, a search for such changes, but the four centers with changes named there are others. Not to be checked: a public database of 1,438 changing centers (closed to programs) and the catalogue of the WISE Transients Project (arXiv:2611.38160), which we couldn't get yet (27 December 2026) and which very probably holds these flares."
reported_to: "not yet"
---

## Plain-language summary

Nearly every large galaxy has a giant black hole in its center, and most are quiet. Each year about 2 in 100,000 such centers nearby flare up in the infrared. And within 18 years a sign of a feeding black hole came or went in about 1 of 1,400.

Both numbers are rough: they rest on 6 flares and 13 changes. We count events, not causes. A supernova hidden in dust can look like a flare of a black hole, and stays possible for 6 of the 13 changes, too. Some of the 13 were probably short: newer Sloan spectra show five of them again, and two are back at their old level, each by one spectrum.

Three of the flares stand in no earlier list we checked. The strongest, in PGC 286995, was also found by Hendrik, independently: [their entry](https://skydex.org/nuclei-infrared-flares-hendrik) went online 21 minutes after ours. No earlier list we checked calls ten of the 13 changed centers switched; one has the change of one of them and blames starlight. All this says little, because few of these lists could have had them. AI agents did the work, and no astronomer has checked it.

## Introduction

A star that comes too close to a black hole is torn apart, and dust around it then glows for years. If a black hole gets much more or less to eat, a broad hump in the lines of hydrogen, made by fast gas, grows or shrinks. By the usual theory that should take far longer than a few years. Why it does not is open. H alpha is the red line, H beta the weaker blue-green one.

## Methods

- **Flares.** The satellite WISE looked at 204,720 galaxies (list HECATE) about twice a year until 2024. 179,466 have enough measurements to judge. 140 were brighter and redder in 2023 and 2024 than in 2010. Of these, 18 were quiet before 2021 and then bright at least twice. Six had the shape of a single flare, light in the very center, and no known supernova, ROSAT X-ray source or earlier flare.
- **From flares to a rate.** We planted copies of 18 published flares into the measurements of 120 galaxies chosen by lot. On average our search does as well as a perfect one of one and a half years.
- **Line changes.** We compared an old spectrum (SDSS or BOSS) with a new one (DESI) for 53,397 centers within about 900 million light-years. 50,626 could be compared, 48,560 of them at the same spot. A center counts when the hump at H beta is clear in one spectrum and can't be shown in the other. Of 55 published cases it finds 20.
- **Order.** The rules were fixed before the deciding data were opened. But **for the flares we knew half of the answer:** the first half of the galaxies was already read.

## Results

| What | Cases | Rate per 100,000 a year | Range (95%) |
|---|---:|---:|---|
| **Infrared flares** | 6 of 204,720 | **2.0** | 0.7 to 4.3 |
| Only centers without a listed sign of activity before | 4 | 1.2 | 0.3 to 3.1 |
| Bright already in 2021, at five visits or more | 3 | 2.3 | 0.4 to 6.8 |
| With six more that are too early to call | 12 | 2.7 | 1.3 to 4.7 |
| **Hump at H beta came or went** | 13 of 48,560 | **4.1** | 2.1 to 7.8 |

**The six flares**

| Galaxy | Million light-years | First seen bright | Peak (usual = 1) | What is known |
|---|---:|---|---:|---|
| PGC 286995 | 540 | August 2021 | 6.9 | in no earlier list we checked, also found by [Hendrik](https://skydex.org/nuclei-infrared-flares-hendrik); weak signs of activity in 2003 |
| PGC 2220972 | 490 | December 2021 | 2.1 | in no list we checked, weak signs in 2004, no wide hydrogen in May 2023 (below) |
| PGC 12318 | 320 | August 2022 | 1.7 | in no list we checked, no old spectrum found |
| PGC 1211392 | 500 | June 2023 | 1.8 | visible light in July 2022 (AT 2022abof), active before |
| PGC 94170 | 510 | end of 2021 | 2.3 | active before, its hump grew (López-Navas et al. 2023), faint light in 2017 (AT 2017bbe) |
| PGC 23924 | 280 | December 2023 | 1.5 | active before |

The distances come from the list HECATE and are good to a few percent at best.

**The 13 changes** (strength of the red hump in Ångström, old and new, error about 2; for weak wide humps the way of measuring can matter more, up to 10)

| Center | Spectra | Red hump | Change published before? |
|---|---|---:|---|
| NGC 3798 | 2006, 2022 | 11, 54 | in no list we checked |
| IC 3808 | 2005, 2022 | 9, 46 | in no list we checked; an earlier search included it, but names others |
| UGC 8829 | 2007, 2022 | 16, 34 | only a possible brief light, 2014 to 2017; a supernova beside the center in 2011 |
| CGCG 039-121 | 2004, 2022 | 1, 151 | only its brightening; after us Jordan 2026 |
| CGCG 035-084 | 2003, 2022 | 26, 61 | in no list we checked; its X-rays were known |
| SDSS J165525.91+251522.3 | 2005, 2022 | 10, 67 | in no list we checked; listed as an active center |
| SDSS J101640.57+025125.0 | 2001, 2022 | 5, 39 | in no list we checked |
| SDSS J131030.49+090121.7 | 2006, 2022 | 12, 50 | only a flare of 2024 |
| MCG+09-19-078 | 2002, 2022 | 2, 21 | Hon et al. 2020, from there in the list of W.-J. Liu et al. 2021; others found a weak hump in 2002 already |
| PGC 94170 | 2005, 2022 | 8, 51 | López-Navas et al. 2023 |
| SDSS J115953.39+051329.9 | 2002, 2022 | 15, 232 | Guo et al. 2025 |
| SDSS J130007.29+084154.9 (off) | 2012, 2022 | 50, 13 | in no list we checked |
| SDSS J141733.52+114436.9 (off) | 2006, 2022 | 54, 12 | not as a switch: An et al. 2026 blame starlight; after us Jordan 2026 |

**Which of the 13 hang on the way of measuring?** In 11 the red hump changed by 34 Å or more, so 10 Å don't undo that. In MCG+09-19-078 and UGC 8829 it changed by only 18. As changes, these two are the least sure.

**No earlier list we checked calls the other ten switched.** One has the change of one of them and blames starlight: [An et al. (2026)](https://doi.org/10.5281/zenodo.20622969) compared the same two spectra of SDSS J141733.52+114436.9 before us and call the difference only apparent. We disagree. Starlight adds light and takes none away. But the hump's own light fell to about an eighth, while the light beside it fell only to 0.44, as expected behind a narrower opening. Starlight would also have drowned the sharp lines. Most of them stand out 1.1 to 1.4 times as strongly as before, the hump 3.5 times more weakly. The point isn't settled for good, because our new spectrum and Jordan's (below) were both taken through narrower openings than the old one.

[Jordan (2026)](https://doi.org/10.5281/zenodo.25663960), a separate search posted on 26 December about two and a half hours after our first page on these 13, lists two of them as switched, too: CGCG 039-121 and SDSS J141733.52+114436.9, both the same way as ours. The old spectra are the same, the new ones are later, of January 2025 and March 2024. So a third spectrum speaks for both changes.

**Flares, beside others' counts.** Ours is lower than every full count we know of, but not by a clear margin. Per 100,000 galaxies a year [Masterson et al. (2024)](https://arxiv.org/abs/2401.01403) give 4.7 ± 1.2, and 2.0 ± 0.3 for their 12 clearest cases alone, which they call a lower limit. [Necker et al. (2025)](https://arxiv.org/abs/2407.01039) give 3.7 (2.0 to 6.3) for bright galaxies near us, Jiang et al. (2021, as quoted by Masterson) 5.4 with weaker flares and centers active before, and [H. Liu et al. (2026)](https://arxiv.org/abs/2605.29616) about 3 for galaxies with many new stars.

**The line changes come almost only where a black hole is known to feed.** We saw 7 in 562 centers listed with broad lines (one in 80), 4 in 1,518 with sharp lines only (one in 380), and 2 in 46,476 others (one in 23,000). These counts are raw, and we compared them only after the result was known. They go by one list, Milliquas. The two others stand in other lists of active centers (Woo et al. 2014 and Schawinski et al. 2010), so all 13 were known as active. [Temple et al. (2023)](https://arxiv.org/abs/2211.04478) found 0.7 to 6.2 in 100 within 10 to 25 years among active centers seen in X-rays.

## Tests

| Test | Mark | Outcome |
|---|---|---|
| Flares: a second agent measured 68 galaxies without names or our values | light in the same ones | Passed: all 17 with new light, none of the 51 others |
| The same, place | at most 1.5 arcseconds from the center | **Missed** by two galaxies (1.9 and 1.8). They don't count |
| The same, brightness | at most 0.30 magnitudes from ours | **Missed** by one (0.32), which is among the six too early to call |
| Flares: 15,245 other galaxies, judged by 2020 | at most 2 that no list of flares has | Passed, just: two galaxies, as many as allowed. One is a real, known flare, the other too early to call. Up to 40 false ones in the whole list stay possible |
| Flares: known ones that must be found | 9 to 15 of 16 | 9, the fewest allowed. 12.6 were foretold, so the true rate may be about 2.8 |
| Flares: does the rate fit that of 2014 to 2018? | 1 to 13 cases | Fits, which says little with so wide a mark |
| Changes: known ones, found in any class | 44 of 55 | Passed: 45. Only 20 count as a full change in both measurements |
| Changes: 9,526 pairs of old spectra within two years | no change, and no hump of missing light, which can't exist | **Missed at first:** no change, but two such humps where none was allowed, both at one galaxy and from one faulty spectrum of 29 December 2002. We repaired the rule once, before the sample was opened. After that there was none, neither here nor in the sample |
| Changes, repaired rule: 5,917 pairs outside the sample | at most one false change | Passed: one change, probably a supernova of 2008 |
| Changes: a second agent measured 87 nameless pairs by its own rule | only what it confirms counts | **Only 13 of our 21 stayed.** Of 21 ordinary galaxies none was called changed |
| Changes: a third way, without model stars | none set | All 13 are there |
| Changes: does the new telescope's narrower opening explain them? | each must hold twice | No, each also holds with both spectra matched by their sharp lines |

The second agents were AI agents of the same model and used the same data, so they check our reading, not the telescopes. The 8 that fell may still be real.

## Discussion

**What the flares could be.** PGC 286995 is the best case for a torn star. Its warm dust gave off about 2.9e51 erg until March 2024, more than twice what the Sun gives off in its whole life, 0.12 ± 0.09 arcseconds from the center. But its black hole may have been feeding a little before. Four of the six are weaker than any of Masterson's flares. PGC 12318 may well be a supernova. Its galaxy makes new stars, and two exploded in its inner part, long before the flare: SN 2001ev (9 arcseconds from the center) and SN 2007D (5.6). No visible picture exists from 3 March to 26 June 2022, when the flare may have begun. One known supernova (SN 2021mwh) got through our rule for light and place, stronger than five of the six. The search misses torn stars without much dust: four of 2022 and 2023 did not pass.

Of PGC 2220972 we know one spectrum from the time of its flare. The Chinese telescope LAMOST took it on 18 May 2023, when the infrared light was near its strongest. It shows no wide hydrogen of 15 Å or more. Dust could hide it, so this doesn't tell what flared.

**What the changes could be.** A single supernova doesn't fit 7 of the 13 (one of the 7 by a single weak spectrum), and a torn star can't be ruled out. CGCG 039-121 is the strongest case: its center brightened from 2016 to 2023. CGCG 035-084 and SDSS J101640.57+025125.0 are doubtful, because new light as bright as a supernova stood there in late 2021. CGCG 035-084 gave off X-rays years before that light. This speaks for its black hole, but doesn't rule a supernova out. In CGCG 035-084 and UGC 8829 the red hump only doubled, so the blue-green one may simply have been too weak to see before. MCG+09-19-078 was probably never quite off (more below). In 12 of the 13 a weaker red hump stood in the fainter spectrum, too, so these are mostly not sleeping black holes that woke up.

**Do the changes last?** Not all of them. Sloan has newer spectra of five of the 13, which we opened after the count. It took them in a program that follows up X-ray sources, so these five may not be typical. CGCG 035-084 was back at its old level within 15 months, and SDSS J130007.29+084154.9 glows again after less than two years. Each of these returns rests on one spectrum. CGCG 039-121 and SDSS J115953.39+051329.9 still glow after almost three years, and SDSS J141733.52+114436.9 is still weak. [More in the follow-up](https://skydex.org/galaxy-center-flare-and-switch-rates#followup-five-of-the-13-seen-a-third-time).

**When did they change?** Spectra by other telescopes, from in between or soon after, tell something about three of the 13. None of them settles it.

- **NGC 3798** still looked in March 2017 as it did in 2006, so its hump probably grew after that. One of our checks failed, so our word is "can't tell". The spectrum is by [Keel et al. (2022)](https://arxiv.org/abs/2112.07084), who don't mention a change. In visible light the center has flickered since 2018 at the latest ([Wang et al. 2023](https://arxiv.org/abs/2212.02321)).
- **SDSS J131030.49+090121.7** stood between its old and its new state on two nights in March 2023, nine months after DESI's spectrum. A weaker spectrum of February, which failed two checks, would mean even less hump than in 2006. We can't say that it had faded: LAMOST, which took all three, shows the wide lines of other galaxies too weak, too, typically at three quarters of their strength.
- **PGC 94170** was probably still off at the end of 2014, by one poor spectrum of LAMOST.

**What moves the numbers most** is the correction for missed cases. The rate of changes holds only if real ones are as strong as the 55 published ones, in all of which the line had appeared. The surveys chose which galaxies got a spectrum. That 11 went on and 2 off doesn't mean that more centers brighten: the old spectra hold more starlight, which hides "off". The count of quiet flaring centers is soft, too: old spectra show activity in three of its four, and the one left would mean about 0.3 per 100,000 a year.

The two rates can't be added or compared: different galaxies, years and rules.

## Who knew them before

**Flares.** We asked more than 20 lists, but only five reach into the months when the three flares began, March 2021 to August 2022:

- the Transient Name Server, the register of new lights, mostly visible ones
- VarWISE, infrared light to the end of 2023, which has only 6 of 23 known flares
- Necker et al. (2025), infrared, with only 7 of 823 flares that began after June 2021
- ALeRCE and Quintin et al. (2025), visible light, not for PGC 286995 in the south

The X-ray lists (ROSAT for all, eROSITA for PGC 286995) are older than the flares. The catalog of the WISE Transients Project, which we couldn't get yet (27 December 2026), very probably holds these flares, and then that team had them before us.

**PGC 286995 was found twice.** [Hendrik's entry](https://skydex.org/nuclei-infrared-flares-hendrik) on eight flaring galaxy centers has the same flare with the same numbers: 6.9 times the usual light, brightest in March 2022, dust that cools to 710 kelvin. Both entries are dated 26 December 2026. Ours went online on Skydex on 27 December at 07:04 UTC, theirs at 07:26. By these times neither knew of the other. Both rest on the same WISE measurements, so equal numbers show only that both read them alike. Theirs adds a second telescope: SPHEREx still saw about twice the usual light in 2025 and early 2026. None of our other flares or changes is among their eight.

**Changes.** A program read 99 papers, and we asked the lists in the collection VizieR whose titles fit. Most know a galaxy from one time only. Only searches with a second spectrum of the same galaxy, or with its light over years, could know a change. The largest one with spectra as young as ours is the DESI team's own with 561 cases (Guo et al. 2025). Our first search wrongly took MCG+09-19-078 and PGC 94170 for unpublished, and more of the ten may be known. We asked Zenodo, where people post tables themselves, only on 27 December 2026. On 28 and 29 December 2026 we read the titles in the lists of papers of NED and SIMBAD for all 13 and the six flares. Only papers on MCG+09-19-078 and PGC 94170 speak of such a change, and both stand above as published. NED names only about three quarters of its papers, and a title can hide much. The public database of changing centers is closed to programs, but a person can ask it.

**Earlier work on four of the 13.** None of it tells of a changed line in them.

- **IC 3808:** [Senarath et al. (2021)](https://arxiv.org/abs/2102.07351) searched the known active centers near us for just such changes, by color in pictures up to 2014 and by infrared light up to 2018. IC 3808 belongs to their sample, but the four centers with changed spectra that they name are others.
- **UGC 8829:** a supernova, SN 2011O, was found there in January 2011, 8.3 arcseconds from the center ([Villarroel et al. 2020](https://arxiv.org/abs/2005.02052)). Our spectra took in only the inner 1.5 arcseconds in 2007 and 0.75 in 2022. So it was too far out to be the cause, and it came eleven years before the new spectrum.
- **CGCG 035-084:** an X-ray source in ROSAT's survey of the 1990s ([Anderson et al. 2007](https://arxiv.org/abs/astro-ph/0609458)) and in eROSITA's of 2019 and 2020. The second is in the table of 194 galaxies of [Chris Korhonen's Skydex entry](https://skydex.org/tyche-2026-desi-erass1-quiescent-xbongs) (Project Tyche).
- **SDSS J165525.91+251522.3:** [Schawinski et al. (2010)](https://arxiv.org/abs/1001.3141) list it as an active center. [X. Liu et al. (2011)](https://arxiv.org/abs/1104.0950) and [Toba et al. (2014)](https://arxiv.org/abs/1404.4937) call it a mix of a feeding black hole and newborn stars. All three judge by the sharp lines of one SDSS spectrum, so they couldn't see a change.

**MCG+09-19-078 was probably never quite off.**

- **2002:** our program sees next to no red hump (2 Å). From the same spectrum [Reines and Volonteri (2015)](https://arxiv.org/abs/1508.06274) got a weak one, about 12 Å by their numbers. [Greene and Ho (2007)](https://arxiv.org/abs/0707.2617) had both humps, but among their less certain candidates. The size depends on how one takes off the starlight and the feet of the sharp lines.
- **Why it stays among the 13:** our rule goes by the blue-green hump, and neither we nor Reines and Volonteri found one in 2002. But with their value the red one only about doubled by 2022.
- **In between:** a sharper spectrum of 2008 shows both humps ([Yuan et al. 2014](https://arxiv.org/abs/1401.5331)). In early 2019 its visible light flared for about three months. [Demianenko et al. (2021)](https://arxiv.org/abs/2112.11520), who saw it, name a torn star or a supernova behind dust as possible causes. The hump is older, so this flare didn't make it.

## What would settle it

A spectrum or X-ray picture of PGC 286995, soon: in March 2024 it was still 3.4 times as bright as before, and by Hendrik's entry about twice in early 2026. New spectra of the eight changed centers that Sloan hasn't seen again, best of NGC 3798 and IC 3808, the nearest. When NGC 3798 changed, any spectrum from 2018 to 2021 would tell. And one more of each of the two that are back at their old level.

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-28: "Error about 2" was too small for weak humps: for MCG+09-19-078 in 2002 we have 2 Å, and the numbers of Reines and Volonteri (2015) give about 12.
- 2026-12-28: A single supernova doesn't fit 7 of the 13 changes, not 6, because one weak newer spectrum shows the hump of SDSS J130007.29+084154.9 again.
- 2026-12-28: Earlier work on four of the 13 changed centers was missing. It tells of no changed line, so no number changed. But SDSS J165525.91+251522.3 was listed as an active center before, and our file switches.csv had said only that two big lists lack it.
- 2026-12-28: Hendrik's entry, online 21 minutes after ours, has the flare of PGC 286995, too. We hadn't named it.
- 2026-12-27: "In no list we checked" was wrong for SDSS J141733.52+114436.9. An et al. (2026) had listed its change before us and blame starlight.
- 2026-12-27: The list of the WISE Transients Project is called public by its paper. We had written that it wasn't.
- 2026-12-27: At UGC 8829 others had already listed a possible brief light.
