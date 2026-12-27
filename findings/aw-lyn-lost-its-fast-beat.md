---
id: aw-lyn-lost-its-fast-beat
name: 'AW Lyn: an RR Lyrae star that lost its fast beat in 2021'
short_description: An old star with two beats lost the fast one between June and October 2021; it had not returned by spring 2026
claim: 'The two-beat RR Lyrae star AW Lyn lost its fast beat (0.3449 days) between June and October 2021. In ZTF data (green and red joined, on the green scale) the swing of that beat fell from 0.43-0.46 mag to under 0.05 mag, at or near the noise, while the slow beat (0.4644 days) grew from 0.55-0.62 to 1.0-1.1 mag and its period became 0.09% longer. ATLAS and TESS each show the loss as well, and in ATLAS the fast beat was still missing in spring 2026. Two more stars, Gaia DR4 4072585576067484288 and CSS J211253.2+071036, made the same change in ZTF. It is not shown that the losses are permanent. Other RR Lyrae stars that gained, lost or exchanged beats are known (Drake et al. 2014, Soszynski et al. 2014, Poleski 2014).'
claim_type: new behaviour of known stars
kind: RR Lyrae star that changed from two beats to one
uat:
- RR Lyrae variable stars
- Stellar pulsations
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/aw-lyn-lost-its-fast-beat/figure.webp
  figure_caption: 'Top: nine days of AW Lyn in TESS before and after the change; with two beats the pulses differ in height, with one they repeat. Bottom: swing of the fast beat divided by that of the slow beat, per season and survey, each fitted by itself. Bars are 1-sigma errors, often smaller than the symbols. The surveys use different filters. Open circle: the noisy ATLAS data of autumn 2026, which could hide a fast beat of up to half the old size.'
coords:
  ra_deg: 119.352776
  dec_deg: 43.207627
  epoch_mjd: null
identifiers:
- AW Lyn
- Gaia DR4 923032486735475584
- Gaia DR4 4072585576067484288
- '[CAG2000] vs7f372'
- CSS J211253.2+071036
- Gaia DR4 1739881699603743104
summary_rows:
- label: Fast beat, 0.3449 days
  value: 0.43-0.46 mag, then under 0.05 mag
  dim: ZTF, green and red joined, on the green scale; change between June and October 2021
- label: Slow beat, 0.4644 days
  value: 0.55-0.62 mag, then 1.0-1.1 mag
  dim: same data; period 0.09% longer afterwards
- label: Fast / slow in TESS
  value: 0.74 +- 0.02 in January 2020, under 0.02 in January 2022 and 2023
  dim: independent of ZTF
- label: Fast beat in ATLAS
  value: 304-318 microjansky, then 14-36 (noise)
  dim: autumn 2016 to spring 2021, then autumn 2021 to spring 2026; a sparse first season (2015/16) gives 409 +- 28
reproduce:
  command: 'cd findings/code/aw-lyn-lost-its-fast-beat/ && uv run --with numpy python measure.py && uv run --with numpy python details.py && python3 verify.py'
  files:
  - path: findings/code/aw-lyn-lost-its-fast-beat/README.md
    label: What each file is, definitions, references
  - path: findings/code/aw-lyn-lost-its-fast-beat/measure.py
    label: Fits both beats season by season (under a minute)
  - path: findings/code/aw-lyn-lost-its-fast-beat/verify.py
    label: Checks the quoted numbers against the tables
  - path: findings/code/aw-lyn-lost-its-fast-beat/seasons.csv
    label: Both beats of four stars, per survey and season, with controls
  - path: findings/code/aw-lyn-lost-its-fast-beat/details.py
    label: Dates the change in 2021, repeats the later seasons with a finer model, tests ATLAS in December 2026, searches the TESS data
  - path: findings/code/aw-lyn-lost-its-fast-beat/details.csv
    label: Results of details.py
  - path: findings/code/aw-lyn-lost-its-fast-beat/plants.py
    label: Adds weak fast beats to the later data and looks for them
  - path: findings/code/aw-lyn-lost-its-fast-beat/plants.csv
    label: Results of plants.py
  - path: findings/code/aw-lyn-lost-its-fast-beat/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: ZTF, ATLAS, TESS, Gaia and Catalina light curves, attached as tables
credit:
  observed_by: ZTF; ATLAS; NASA TESS; ESA Gaia (DPAC); Catalina Surveys
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. AW Lyn and CSS J211253.2+071036 were already known as two-beat stars (Catalina, Drake et al. 2014; AAVSO VSX; Gaia DR4). Gaia DR4 4072585576067484288 was found as an RR Lyrae star by Cseresnjes, Alard & Guibert (2000). The ZTF period of CSS J211253.2+071036 in Zhang et al. (2025), longer than the one in Gaia DR4, led us to that star.'
data:
  survey: ZTF; ATLAS; TESS; Gaia DR4; Catalina
  release: ZTF light curves 2018 to 2025 (SNAD copy); ATLAS forced photometry 2015 to 2026; TESS full-frame images, sectors 20, 47 and 60; Gaia DR4 epoch photometry; Catalina Surveys DR2
  usage_rules: 'Public data. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; SNAD viewer, Malanchev et al. 2023. ATLAS: Tonry et al. 2018, Smith et al. 2020, Heinze et al. 2018, Shingles et al. 2021. TESS: NASA TESS mission (Ricker et al. 2015), via MAST at STScI; TESScut (Brasseur et al. 2019). Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Catalina: Drake et al. 2009, 2014. VSX: AAVSO, Watson et al. 2006. GCVS: Samus et al. 2017. Catalogues read through VizieR, CDS.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex entries and code files (copy of 2026-12-26) by name, Gaia number and position, and open and merged pull requests by name and topic
  - NASA ADS full text by name, Gaia number and coordinate name, and papers on beat changes since 2024; arXiv
  - AAVSO VSX, GCVS, Zhang et al. 2025 and Cseresnjes et al. 2000 (through VizieR, Harvard mirror)
  - Zenodo records that mention Gaia DR4 (our own index); GitHub code
  - The known beat-changing RR Lyrae stars in Soszynski et al. 2014b, Drake et al. 2014, Poleski 2014, Kains et al. 2015, Khruslov et al. 2017 and Khruslov 2026
  result: 'No earlier report of these changes found. Earlier records of AW Lyn: a two-beat star in VSX (0.3449 days), Catalina and Gaia DR4; a one-beat star in the GCVS (type RRAB, no period) and in Kinman et al. 2012 (type ab, 0.4645 days, the slow beat; no observing dates given). Gaia DR4 4072585576067484288 is a one-beat star of 0.48279 days in Cseresnjes et al. 2000 and VSX. CSS J211253.2+071036 is a two-beat star in VSX (0.34674 days); Zhang et al. 2025 give it one period, 0.47814 days. ADS finds the name AW Lyn in two papers: Kinman et al. 2012, and one we have not read because its publisher does not allow AI tools. Not checked: SIMBAD (offline).'
reported_to: not yet
---

## Plain-language summary
RR Lyrae stars are old stars that swell and shrink once or more a day. AW Lyn did so in two rhythms at once. For years the slower one gained on the faster one. Then, within four months of 2021, the faster one vanished, and the slower one has been much stronger since.

## Results
"Swing" is the full height of a beat's main wave, here in ZTF. The slow beat is the fundamental mode and the fast beat the first overtone; stars with both are called RRd, stars with only the slow one RRab.

| Star | Beats (days) | Fast beat before | Fast beat after | Changed between |
|---|---|---|---|---|
| AW Lyn | 0.3449, 0.4644 | 0.43-0.46 mag | under 0.05 mag | June and October 2021 |
| Gaia DR4 4072585576067484288 (280.9412, -27.1501) | 0.3586, 0.4825 | 0.45-0.48 mag (mostly red data) | not detected | October 2019 and May 2021 |
| CSS J211253.2+071036 (318.2216, +7.1768) | 0.3468, 0.478 | 0.32-0.42 mag | under 0.06 mag, within the noise | late 2022 and late 2023 |

**Date.** AW Lyn's fast beat was still at full size in ZTF from 30 March to 15 June 2021 (0.41 ± 0.05 mag). From 16 August to 8 September the star was still 0.12 mag off the one-beat curve it has followed since 2022. From 4 to 18 October it followed that curve within the noise in ATLAS (0.06 mag off in ZTF), and from 22 October to 20 November in ZTF too.

**Before.** Fast against slow, the swings stood at 1.7 ± 0.2 in Catalina (2005-08), 1.1 in Gaia (2014-19) and 0.7 in ZTF and ATLAS (2020/21). Filters differ, so this is approximate.

**After.** With a finer model of the slow beat, the fitted fast beat is 0.005 to 0.017 mag in each full ZTF season since, which is within the noise.

**Ruled out for AW Lyn**

| Explanation | Why |
|---|---|
| Light of a neighbour, or a wrong zero point | both beats would shrink alike; the slow one grew |
| The fast beat moved to another period | TESS shows no other wave above about 3% of the slow beat, except next to its multiples |
| Too few data | a planted fast beat a quarter (ZTF) or a third (ATLAS) as strong is found in every full season |

## Limits
- In autumn 2026 ATLAS could miss a fast beat of up to half the old size, partly because its last five nights (18 to 22 December) lie about 230 microjansky too high at every phase covered. That points to a step in the zero point, not to the star.
- After the change, the other two stars rest on ZTF alone.
- A loss may be temporary. In V338 Boo the fast beat vanished for days in 2022, then became the stronger one (Carrell et al. 2024); V79 in M3 had two beats from 1992 to 2007 (Kaluzny et al. 1998; Goranskij et al. 2010).
- Gaia DR4 4072585576067484288 may have had one beat before, too: on plates of 1996 its period was 0.48279 days (Cseresnjes et al. 2000), as now (0.48282), not as in its two-beat years (0.4823-0.4825).

## Discussion
The first two stars have the ordinary period ratio (0.743), the third an unusual one (0.726). Other stars that gained, lost or exchanged beats: Drake et al. 2014, Soszynski et al. 2014a, 2014b, Poleski 2014, Kains et al. 2015, Khruslov et al. 2017 and Khruslov 2026; Josh Ludan describes related stars on Skydex, such as [VY Octantis](https://skydex.org/vy-octantis-changes-its-beat).

The lead can also change and change back: in Gaia DR4 3086232798760817024 (114.6031, -0.5525) the fast beat led until 2022 and the slow one in early 2025 (ZTF and ATLAS); in 2026 the fast one led again (ATLAS). There the fast beat grew weaker but did not vanish (0.18 mag in ZTF in 2024/25).

## Corrections
- 2026-12-27: The claim now names earlier reports of other RR Lyrae stars that changed their beats. The measurements are unchanged.
