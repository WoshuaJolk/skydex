---
parent: multi-mission-archival-space-surveys
id: ccor-nova-v8056-sgr
title: "Nova V8056 Sgr stayed near magnitude 8.6 beside the Sun; two Decembers show no other nova brighter than 10"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-28'
summary: "Two other solar cameras, CCOR-1 and CCOR-2, saw nova V8056 Sgr near magnitude 8.6 from 15 to 25 December 2026, 4 to 7° from the Sun. Of other fixed sources brighter than 10 in 370 square degrees, only four known Mira stars changed by over 1 magnitude since December 2025."
reproduce:
  command: cd findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/ && uv run --with numpy python analyse.py
  files:
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/README.md
    label: What each file is, and how the numbers were obtained
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/analyse.py
    label: The measured numbers in the text
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/numbers.json
    label: Results of analyse.py
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/daily.csv
    label: Brightness of the nova, one row per camera and day
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/second_reduction.csv
    label: The same from the second reduction
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/fluxes.csv
    label: Measured light of the nova and its comparison stars
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/comparison_daily.csv
    label: Daily brightness of the comparison stars
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/changed_sources.csv
    label: Sources that changed between the two Decembers
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/planted_constant.csv
    label: Artificial stars put into the single pictures
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/planted_novae.csv
    label: Artificial novae put into the daily maps
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/expected.py
    label: Rough estimate of the number of novae to expect
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/make_figure.py
    label: Draws the figure
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/cutouts.csv
    label: The three pictures of the figure
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/from_maps_nova.py
    label: How fluxes.csv was measured (needs the daily maps)
  - path: findings/followups/multi-mission-archival-space-surveys/code/ccor-nova-v8056-sgr/from_maps_decembers.py
    label: How the two Decembers were compared (needs the daily maps)
  data_inputs: NOAA CCOR-1 (GOES-19) and CCOR-2 (SOLAR-1) level 1A pictures, December 2025 and December 2026; Gaia star brightnesses
images:
  figure: findings/followups/multi-mission-archival-space-surveys/assets/ccor-nova-v8056-sgr/figure.webp
  figure_caption: 'Top: the place of the nova (circle) a year earlier and in December 2026, median of several days; ecliptic north up, east left. Bottom: brightness of the nova each day in both cameras, and a constant star for comparison. Bars: scatter of the comparison stars that day.'
evidence:
- label: V8056 Sgr, 15 to 25 December 2026
  value: median magnitude 8.57 in both cameras (daily values 8.3 to 8.8 in two reductions)
- label: The same place in December 2025
  value: fainter than magnitude 12
- label: Changed by more than 1 magnitude, brighter than 10
  value: 5 sources; the nova and four catalogued Mira stars
- label: Planted stars found (magnitude 8 to 10)
  value: about 9 in 10 or better, in two separate tests
---

The parent entry by Brian Jordan recovered V8056 Sgr in SOHO C3 pictures of December 2026 and found no unknown nova in 30 Decembers. It gives no brightness for V8056 Sgr. We looked at the last two Decembers with two newer cameras, NOAA's CCOR-1 (on GOES-19) and CCOR-2 (on SOLAR-1). They reach about one magnitude fainter but cover less sky.

## V8056 Sgr beside the Sun
- **Brightness:** median 8.57 in each camera from 15 to 25 December 2026 (CCOR-1 from 17 December, without the 22nd), 64 to 74 days after discovery. A second, separate reduction also gives 8.57. Daily values lie between 8.3 and 8.8.
- **It is the nova:** both cameras put it within 2 arcseconds of the catalogued place. In December 2025 nothing brighter than magnitude 12 was there.
- **Fading:** at most a hint, 0.12 to 0.16 magnitudes in ten days; 0.16 to 0.18 with 26 December (8.77 and 8.66 in the two reductions), when only one camera saw the nova, at the edge of its field.
- **For comparison:** it was found at 10.8 on 12 October and [reported at 7.8 to 8.4](https://www.cbat.eps.harvard.edu/unconf/followups/J17541876-2736362.html) on 14 October, in other or unstated filters.

The magnitudes are tied to Gaia stars and hold for an object of colour zero; the scale is good to about 0.15. The cameras see a broad band (about 470 to 755 nm) that includes the red hydrogen line, so V is probably fainter, by some tenths of a magnitude or more.

## No other nova brighter than magnitude 10
We compared 1 to 31 December 2025 (CCOR-1 only) with 1 to 26 December 2026 over about 370 square degrees, within about 5 degrees of the ecliptic. Five fixed sources were brighter than magnitude 10 in one December and differed by more than 1 magnitude: V8056 Sgr and four known Mira stars (pulsating red giants), V1280 Sgr, V4120 Sgr, S Oph and X Sco. Both reductions give the same five. We left out a sixth, a constant star of magnitude 9.9: on its only day of December 2025 it moved into a dark strip at the edge of the picture and then out of view.

A search of the daily maps for anything seen on two days or more also found V8056 Sgr and no other nova; a place stays in view for at most about two weeks. Other recent novae in the field, such as V8055 Sgr (August 2026), were fainter than magnitude 11.

| Artificial stars | Found |
|---|---|
| Constant, magnitude 8 to 9.5, in the single pictures | 579 of 583 (543 if two days a year are required) |
| The same, magnitude 10 | 152 of 154 (135) |
| Rising and fading, magnitude 8 to 10, in the daily maps, two days or more | 861 of 942 |

## Limits
- Only 0.1 to 0.2 novae were to be expected in two such Decembers, known ones included, so finding no unknown one does not tell how many are missed behind the Sun.
- The cameras see little within about 1.1 degrees (CCOR-2) and 1.4 degrees (CCOR-1) of the Sun. A nova within about 1.5 arcminutes of a very bright star could be missed.
- We set the northern edge of the area after seeing false changes there.

## Prior work
K. Itagaki, M. Yamamoto and Y. Nakamura discovered the nova; [Craig et al. (ATel 18122)](https://www.astronomerstelegram.org/?read=18122) reported its gamma rays and cite its spectrum (CBET 5763). Cameras that watch for solar eruptions have followed other novae ([Hounsell et al. 2010](https://arxiv.org/abs/1009.1737), [Holdsworth et al. 2014](https://arxiv.org/abs/1312.5235)). We found no other brightness of V8056 Sgr for these days and no nova search with CCOR (27 December 2026: Skydex and its pull requests, ADS, arXiv, GitHub, a local index of Zenodo). SIMBAD was offline; the AAVSO's observations were not checked.

Measured by Haden Wasserbaech, working with Claude AI agents. Data: NOAA (GOES-19 and SOLAR-1), Gaia (ESA/Gaia/DPAC), AAVSO VSX.
