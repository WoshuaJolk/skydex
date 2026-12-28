---
id: edge-on-slow-rotators-misread-bars
name: "Most extreme slow rotators listed as edge-on are bars or disturbed"
short_description: "Bars in round discs and disturbed galaxies pass as edge-on and mimic galaxies short of dark matter"
claim: "Of 1,832 ALFALFA galaxies that SDSS lists as nearly edge-on (axis ratio below 0.35) and that FAST confirms, 45 have hydrogen lines at least 40 % too narrow for their mass, and 2 are as far too wide. In deep Legacy Survey images, 23 of 42 such slow galaxies are bars inside rounder discs or disturbed systems, against 4 of 84 matched normal galaxies. Among those with lines at most half the expected width the share is 18 of 22."
claim_type: measurement
kind: dark-matter-deficient candidate vetting
hunt: lsb-dwarf-galaxies
uat:
  - Dwarf galaxies
  - Low surface brightness galaxies
  - Galaxy rotation
  - Inclination
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-27"
viewer: data-plot
summary_rows:
  - label: Slow galaxies with misleading images
    value: "23 of 42"
    dim: "8 bars in round discs, 15 disturbed"
  - label: Normal comparison galaxies
    value: "4 of 84"
    dim: "matched in brightness, axis ratio and distance"
  - label: Slowest group
    value: "18 of 22 misleading"
    dim: "line at most half the expected width"
  - label: Sample
    value: "1,832 catalogued edge-on galaxies"
    dim: "widths from Arecibo and FAST"
viewer_data:
  plot:
    mode: scatter
    title: "Hydrogen line width against mass for catalogued edge-on galaxies"
    x_label: "log10 mass of stars and gas (solar masses)"
    y_label: "log10 line width (km/s)"
    series:
      - label: "Slow: bar in a round disc"
        points: [[9.53, 1.92], [10.03, 1.95], [9.69, 1.91], [9.43, 1.72], [9.71, 1.59], [9.71, 1.96], [9.53, 1.71], [8.95, 1.73]]
      - label: "Slow: disturbed"
        points: [[10.06, 2.08], [10.32, 2.06], [10.18, 2.03], [10.29, 2.21], [9.83, 2.08], [9.91, 2.0], [9.97, 2.13], [9.54, 1.83], [9.56, 1.77], [9.79, 2.03], [9.95, 1.8], [9.55, 1.98], [9.4, 1.84], [9.8, 1.99], [9.57, 1.93]]
      - label: "Slow: regular"
        points: [[10.26, 2.22], [8.87, 1.83], [9.61, 2.0], [8.94, 1.82], [9.48, 2.0], [9.79, 1.95], [10.29, 2.2], [9.67, 2.03], [10.07, 2.18], [10.14, 2.1], [9.89, 2.07], [8.21, 1.67], [9.64, 2.0], [8.63, 1.63], [10.02, 2.15], [9.94, 2.07], [9.07, 1.89], [9.5, 1.94], [9.54, 1.72]]
      - label: "Comparison galaxies"
        points: [[9.47, 2.27], [9.61, 2.17], [9.81, 2.35], [10.27, 2.45], [10.19, 2.43], [9.75, 2.36], [9.41, 2.28], [10.33, 2.45], [10.22, 2.45], [9.43, 2.27], [9.79, 2.27], [10.56, 2.56], [10.47, 2.6], [10.4, 2.52], [9.62, 2.3], [9.75, 2.27], [9.49, 2.16], [10.14, 2.4], [9.77, 2.27], [8.8, 2.01], [9.39, 2.21], [9.23, 2.16], [9.55, 2.19], [9.39, 2.27], [9.23, 2.17], [9.24, 2.22], [10.23, 2.48], [9.43, 2.18], [10.25, 2.49], [9.22, 2.05], [10.1, 2.45], [9.83, 2.33], [8.24, 1.9], [9.86, 2.24], [9.65, 2.28], [9.78, 2.29], [9.87, 2.27], [9.18, 2.17], [8.6, 1.99], [9.36, 2.25], [9.59, 2.24], [9.42, 2.18], [9.78, 2.24], [10.0, 2.47], [9.38, 2.22], [9.48, 2.13], [10.28, 2.5], [8.83, 2.16], [9.7, 2.27], [8.25, 1.92], [9.66, 2.23], [9.51, 2.14], [10.04, 2.39], [9.81, 2.38], [10.44, 2.53], [9.57, 2.2], [9.84, 2.33], [10.2, 2.36], [10.04, 2.31], [8.58, 1.98], [9.51, 2.25], [9.99, 2.3], [9.85, 2.35], [9.71, 2.33], [9.48, 2.16], [10.14, 2.47], [9.48, 2.22], [10.0, 2.36], [10.21, 2.46], [9.89, 2.27], [9.89, 2.32], [9.94, 2.29], [9.24, 2.21], [9.79, 2.37], [9.8, 2.27], [9.42, 2.26], [9.47, 2.22], [9.94, 2.33], [9.54, 2.18], [9.86, 2.26], [9.1, 2.14], [10.06, 2.42], [9.61, 2.18], [9.54, 2.25]]
reproduce:
  command: "python findings/code/edge-on-slow-rotators-misread-bars/analyze.py"
  files:
    - path: findings/code/edge-on-slow-rotators-misread-bars/analyze.py
      label: "Repeats the relation, the outlier selection and the image statistics"
    - path: findings/code/edge-on-slow-rotators-misread-bars/galaxies.csv
      label: "1,832 galaxies with widths, masses, image class and deep axis ratio"
  data_inputs: "ALFALFA alpha.100 and its SDSS cross-match (VizieR J/AJ/160/271); FASHI DR2; Legacy Survey DR9 and DR10 image cutouts in g and r"
credit:
  observed_by: "Arecibo (ALFALFA), FAST (FASHI), SDSS, DESI Legacy Imaging Surveys"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance"
  found_by: "SputnikKaputtnik"
data:
  survey: "ALFALFA, FASHI, SDSS, DESI Legacy Imaging Surveys"
  release: "Durbala et al. 2020; FASHI DR2; Legacy Surveys DR9/DR10"
  usage_rules: "Public data; credit ALFALFA, FASHI, SDSS and the DESI Legacy Imaging Surveys."
known_check:
  date: "2026-12-27"
  sources: ["Skydex", "arXiv"]
  result: "That wrong inclinations can mimic missing dark matter is known (arXiv:1908.00046, arXiv:2605.17253). Searches of Skydex and arXiv abstracts found no earlier image check of slow edge-on rotators against matched normal galaxies."
reported_to: "not yet"
---

## Plain-language summary

Some galaxies seem to rotate too slowly for their mass, as if they lacked dark matter. A galaxy seen from above can fake this, because its rotation is then hidden from us. Edge-on galaxies should be safe from this trap. We found that they are not: most of the extreme cases are disturbed galaxies, or round discs in which the catalogue measured only the bright central bar.

## Introduction

Lists of dwarf galaxies short of dark matter often rely on the width of the hydrogen line and on an inclination from SDSS images. [Guo et al. (2020)](https://arxiv.org/abs/1908.00046) noted that a bar in a face-on disc can mislead this method, and quoted a share of about 10 % for dwarfs. [New radio maps](https://arxiv.org/abs/2605.17253) of six candidates found that their optical axis ratios were too small, although four still appear short of dark matter. We asked how common misleading images are among the outliers themselves.

## Methods

We took ALFALFA galaxies with an SDSS axis ratio below 0.35 and required FAST to confirm the line width within 26 %. We fitted the usual relation between line width and the mass of stars and gas. Slow galaxies lie more than 0.22 dex below it, about 3.4 times the scatter.

For each slow galaxy we chose normal ones with similar brightness, axis ratio and distance. We mixed 42 slow and 84 normal galaxies, turned the images at random and removed the names. We then sorted them by eye into three classes, and fixed the classes before revealing the names. Three slow galaxies had no usable image.

## Results

| Group | Bar in round disc | Disturbed | Regular |
|---|---|---|---|
| Slow, line at most half as wide as expected | 8 | 10 | 4 |
| Slow, 50-60 % of the expected width | 0 | 5 | 15 |
| Normal comparison | 1 | 3 | 80 |

**The difference is large.** Chance would produce it with a probability of about 4 in 10 billion.

**The outliers are one-sided.** 45 galaxies are too slow, but only 2 are too fast by the same amount. Wrong inclinations produce exactly this pattern.

**Bars alone** make up 8 of 42 slow galaxies and 8 of the 22 slowest, more than the 10 % quoted for dwarfs in general. They are AGC 7261, 12385, 123269, 190438, 219522, 225868, 246350 and 748819. Their inclinations should not be taken from the SDSS axis ratio.

**The regular galaxies are less extreme than they seem.** Four of them have lines at most half as wide as expected: AGC 102638, 194599, 239083 and 739579. Measured lower on the line profile (at 20 % of the peak), their offsets shrink from 0.33-0.52 to 0.17-0.25 dex. They deserve radio maps, but do not by themselves show missing dark matter.

## Discussion

A small catalogued axis ratio does not protect a search for galaxies without dark matter. Selecting the slowest rotators also selects the misleading images. A look at deep images flags about half of the slow galaxies and most of the extreme ones at almost no cost.

The sorting by eye was not fully blind, because we had seen colour images of 40 slow galaxies before. An automatic measurement of the faint outer shape points the same way, but more weakly: 12 of 42 slow galaxies are rounder than 0.5, against 14 of 132 normal ones (chance probability 1 %).

Disturbed galaxies may have real unusual motions, so not every one is a measurement error. We tested catalogued edge-on galaxies only. The published candidates have mostly larger axis ratios, and we did not re-examine them.
