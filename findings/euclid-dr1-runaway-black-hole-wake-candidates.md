---
id: euclid-dr1-runaway-black-hole-wake-candidates
name: Eight Look-alikes of the Runaway Black Hole Trail RBH-1 (Euclid DR1)
batch_count: 8
short_description: Eight thin lines of light that point at a galaxy, as the trail of a runaway giant black hole would
claim: Eight thin, straight, one-sided shapes in Euclid DR1 that point at a galaxy resemble RBH-1, the one trail of young
  stars so far attributed to a runaway supermassive black hole; none is confirmed, and ordinary causes (tidal tails, rows
  of star clusters, edge-on galaxies) are likelier for each. If none is real, trails as bright as RBH-1 number fewer than
  2.5 per 1,000 square degrees (95% confidence).
claim_type: candidate
kind: galaxy-wake-candidate
uat:
- Supermassive black holes
- Galaxy mergers
- Tidal tails
- Sky surveys
moving: false
discoverer: Franco Ranzoni (@francoranzoni-web)
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: findings/assets/euclid-dr1-runaway-black-hole-wake-candidates/187.webp
  cutouts:
  - src: findings/assets/euclid-dr1-runaway-black-hole-wake-candidates/187.webp
    label: 187 · 0.56 of RBH-1's light
  - src: findings/assets/euclid-dr1-runaway-black-hole-wake-candidates/549.webp
    label: 549 · 0.30 of RBH-1's light
  - src: findings/assets/euclid-dr1-runaway-black-hole-wake-candidates/n2116.webp
    label: N2116 · 0.26 of RBH-1's light
  - src: findings/assets/euclid-dr1-runaway-black-hole-wake-candidates/p290.webp
    label: P290 · 0.48 of RBH-1's light
  - src: findings/assets/euclid-dr1-runaway-black-hole-wake-candidates/734.webp
    label: 734 · 0.35 of RBH-1's light
  - src: findings/assets/euclid-dr1-runaway-black-hole-wake-candidates/n1668.webp
    label: N1668 · 0.85 of RBH-1's light
  - src: findings/assets/euclid-dr1-runaway-black-hole-wake-candidates/d64.webp
    label: D64 · 0.19 of RBH-1's light
  - src: findings/assets/euclid-dr1-runaway-black-hole-wake-candidates/1299.webp
    label: 1299 · 0.25 of RBH-1's light
  crosshair: false
  cutout_label: Euclid VIS, DR1, CC BY-NC 3.0 IGO (N up, E left, galaxy at the centre)
  fov_arcsec: 14.1
  scale_label: 14.1″ field
  figure: findings/assets/euclid-dr1-runaway-black-hole-wake-candidates/figure.webp
  figure_caption: RBH-1 (Hubble, blurred to Euclid's sharpness) and the eight on one scale; light relative to RBH-1 along
    the bar. CC BY-NC 3.0 IGO
coords:
  ra_deg: 47.403622
  dec_deg: -56.941004
  epoch_mjd: null
identifiers:
- '187 galaxy: Euclid DR1 MER object -474036218569410040'
- '187 line: Euclid DR1 MER object -474049730569416380'
- '549 galaxy: Euclid DR1 MER object -548339974558173711'
- '549 line: Euclid DR1 MER object -548337070558166380'
- 'N2116 galaxy: Euclid DR1 MER object 1384226323639367601'
- 'N2116 line: Euclid DR1 MER object 1384221326639360915'
- 'P290 galaxy: Euclid DR1 MER object 2575338600581566568'
- 'P290 line: Euclid DR1 MER object 2575356179581567999'
- '734 galaxy: Euclid DR1 MER object -366446511575942621'
- '734 line: Euclid DR1 MER object -366435208575947109'
- 'N1668 galaxy: Euclid DR1 MER object -589151741288323385'
- 'N1668 line: Euclid DR1 MER object -589160594288323995'
- 'D64 galaxy: Euclid DR1 MER object -664058021470172711'
- 'D64 line: Euclid DR1 MER object -664070299470178133'
- '1299 galaxy: Euclid DR1 MER object -718772658357524889'
- '1299 line: Euclid DR1 MER object -718776899357517291'
summary_rows:
- label: Best lead
  value: '187: 0.56 of RBH-1''s light, far half 1.30 ± 0.07 times the near half'
  dim: 'RBH-1 measured the same way: 1.53 ± 0.06. Its galaxy is disturbed, so a tidal tail is the simplest reading'
- label: Second lead
  value: 'P290: far half 1.52 ± 0.08 times the near half, galaxy at z = 0.948'
  dim: redshift from its Euclid spectrum; the line is a bent row of knots
- label: All eight
  value: 0.19 to 0.85 of RBH-1's light, reaching 3.6 to 5.0 arcsec
  dim: 187, 549, N2116 and P290 brighten away from their galaxy, as RBH-1 does
- label: Limit if none is real
  value: fewer than 2.5 per 1,000 square degrees
  dim: 0.7 to 1.6 times RBH-1's light, 95% confidence
- label: Chance test
  value: 67 such lines beside real galaxies, none (95% limit 32) with the galaxies swapped
  dim: thin, straight, blue and brightest at the far end; shows tails and companions, not black holes
viewer_data: {}
reproduce:
  command: 'python3 findings/code/euclid-dr1-runaway-black-hole-wake-candidates/measure_lines.py   # measures the eight
    and RBH-1 from the public pictures (needs numpy; about 200 MB, under a minute)'
  files:
  - path: findings/code/euclid-dr1-runaway-black-hole-wake-candidates/measure_lines.py
    label: Measures the light along the eight and along RBH-1 from the public pictures
  - path: findings/code/euclid-dr1-runaway-black-hole-wake-candidates/catalog.csv
    label: 'The eight: positions, Euclid ids, light, colours, redshifts, points for and against'
  - path: findings/code/euclid-dr1-runaway-black-hole-wake-candidates/line_measurements.csv
    label: 'Output of the script: light, far end, far and near half, opposite side'
  - path: findings/code/euclid-dr1-runaway-black-hole-wake-candidates/line_profiles.csv
    label: 'Output of the script: light in steps of 0.2 arcsec'
  - path: findings/code/euclid-dr1-runaway-black-hole-wake-candidates/search_numbers.csv
    label: Area, counts, catch rate, chance test and limits of the whole search
  repo: null
  data_inputs: Euclid DR1 VIS mosaics (public copy at IRSA on AWS); Hubble ACS pictures jety02010 and jety02020 (MAST)
credit:
  observed_by: ESA Euclid (DR1 wide and deep surveys); Hubble programme GO-16912 (PI P. van Dokkum) for RBH-1
  measured_by: Euclid DR1 catalogues (photometric redshifts, two spectra); this work (light along the lines, colours, catch
    rate)
  found_by: Franco Ranzoni, with Claude (Anthropic) used for the search, measurements and write-up
data:
  survey: Euclid DR1 (VIS pictures; MER, photometric-redshift and spectroscopic catalogues); Hubble ACS for RBH-1
  release: Euclid DR1 (DR1-Foundation, November 2026), DOI 10.57780/esa-d079c51; Hubble GO-16912
  usage_rules: 'The pictures here are made from Euclid DR1 data (cropped, smoothed, enlarged and, in the figure, turned).
    They and the Euclid catalogue values in the tables stay under Euclid''s own licence, CC BY-NC 3.0 IGO (https://creativecommons.org/licenses/by-nc/3.0/igo/),
    for non-commercial use only; this site''s CC BY 4.0 and MIT licences do not cover them. Credit: Data from ESA Euclid/Euclid
    Consortium/NASA/DR1-2026. This work has made use of the Euclid DR1 data from the Euclid mission of the European Space
    Agency (ESA), 2026, https://doi.org/10.57780/esa-d079c51. Hubble picture of RBH-1: NASA/ESA, programme GO-16912.'
known_check:
  date: '2026-12-28'
  sources:
  - 'SIMBAD (20 arcsec around the galaxy): answered for N2116, D64 and 1299 only'
  - 'MAST: public Hubble and Webb pictures'
  - radio and X-ray lists on VizieR (RACS, SUMSS, NVSS, VLASS, LoTSS DR2, eRASS1, 2RXS), where they cover the position and
    answered
  - 'arXiv: papers on RBH-1 and on black hole trails; strong-lens and odd-object lists from Euclid (arXiv 2611.15883; Zenodo
    19654904, 24531470, 15025832, 25537232)'
  - macrogrants/skydex by position, Euclid number and subject (all text files, copy of 28 December, 21:37 UTC); arXiv, GitHub
    and Zenodo by subject; web search
  result: 'No earlier listing found for any of the eight, no Hubble or Webb picture, no radio or X-ray source, and no published
    Euclid search for such trails. A public code project, github.com/FZenji/rbh-search, names Euclid as a later step of
    its own search. SIMBAD gave no answer for 187, 549, 734, N1668 and P290. Not checked: the ESO, Gemini and Keck archives,
    and the 4,432 faint lens candidates of arXiv 2612.10219, whose list is not in the paper.'
reported_to: not yet
---

## Plain-language summary

When galaxies merge, their giant black holes can be thrown out, and one that rushes through gas should leave a thin trail of young stars that points back at its galaxy. We searched ESA's Euclid DR1 for such trails and found eight look-alikes: none is confirmed, an ordinary cause is likelier for each, and only a spectrum along the line can tell.

## Introduction

One such trail of stars has been reported, RBH-1 (arXiv 2302.04888, 2512.04166), and others read it as a galaxy seen from its edge (arXiv 2602.10682). A second clear case, or a limit on how common such shapes are, would help to settle that.

## Methods

We read all 940 million entries of the Euclid DR1 wide and deep catalogues (about 2,057 square degrees), measured in the VIS pictures 141,083 thin shapes that point at a galaxy, and viewed or tested the 2,271 best. To learn the catch rate we planted 400 copies of RBH-1, of varied brightness, length and direction, in real wide-survey pictures: about 7 in 10 survived the search at RBH-1's own brightness, and in two blind tests 93 of 105 were then recognised by eye. The script measures the eight and RBH-1 (its Hubble picture, blurred to Euclid's sharpness) in one way: the light within 0.3 arcsec of the line, from 1.2 arcsec outward.

## Results

In 187, 549, N2116 and P290 the light grows away from the galaxy, as it does in RBH-1 (far half over near half 1.53 ± 0.06). The names are ours.

| Name | Line, RA Dec (deg) | Light (RBH-1 = 1) | Far / near half | Far end (arcsec) | z, galaxy | z, line |
|---|---|---|---|---|---|---|
| 187 | 47.40497 −56.94164 | 0.56 | 1.30 ± 0.07 | 5.0 | 0.93 (0.80–1.01) | 0.87 (0.66–0.97) |
| 549 | 54.83371 −55.81664 | 0.30 | 1.37 ± 0.13 | 4.4 | 1.89 (1.71–2.06) | 1.46 (1.05–1.95) |
| N2116 | 138.42213 +63.93609 | 0.26 | 1.58 ± 0.16 | 3.6 | poorly known | poorly known |
| P290 | 257.53562 +58.15680 | 0.48 | 1.52 ± 0.08 | 5.0 | 0.948 (s) | 0.95 (0.88–1.81) |
| 734 | 36.64352 −57.59471 | 0.35 | 1.02 ± 0.08 | 3.6 | 1.01 (0.93–1.12) | 1.03 (0.93–1.14) |
| N1668 | 58.91606 −28.83240 | 0.85 | 0.70 ± 0.03 | 4.8 | 0.72 (0.67–0.77) | 0.53–0.74 (own fit) |
| D64 | 66.40703 −47.01781 | 0.19 | 0.96 ± 0.06 | 5.0 | 1.308 (s) | poorly known |
| 1299 | 71.87769 −35.75173 | 0.25 | 1.22 ± 0.12 | 4.4 | poorly known | poorly known |

Redshifts are Euclid's photometric estimates with 90% ranges, or from a Euclid spectrum where marked (s). If none of the eight is real, trails with 0.7 to 1.6 times the light of RBH-1 number fewer than 2.5 per 1,000 square degrees (95%). Hubble's one find in about 27 square degrees (area from arXiv 2207.06997) would by itself suggest 37 (0.9 to 206).

## Discussion

A tidal tail, a row of star clusters or an edge-on galaxy is likelier for each; our judgment, not a calculation, is about 1 chance in 20 that any of the eight is real. Lines that are thin, straight, blue and brightest at the far end number 67 beside real galaxies and none (95% limit 32) when lines are paired with wrong galaxies, which shows only that real galaxies have tails and companions. Left out are the list of all 2,271 ranked shapes, six curved arcs that may be gravitational lenses, trails reddened by dust, and a catch rate for the deep fields, where D64 lies. The decisive test is a spectrum along the line: a jump in gas velocity with shock lines at the far end, at the redshift of the galaxy, would support a black hole, and smooth rotation or old stars would rule it out.

The pictures and the Euclid catalogue values stay under Euclid's licence, [CC BY-NC 3.0 IGO](https://creativecommons.org/licenses/by-nc/3.0/igo/) (non-commercial use), not this site's CC BY 4.0.
