---
id: tess-chime-fast-radio-bursts-no-light
name: 'No convincing visible flash with fast radio bursts that went off while TESS was watching'
short_description: 'At most about 1 in 20 of 373 radio bursts had light of magnitude 15.5 or brighter, averaged over one TESS picture'
claim: 'For 373 fast radio bursts of the second CHIME/FRB catalogue (November 2018 to January 2023) we searched the TESS full-frame picture that was being exposed when the burst arrived, over the part of the CHIME position map that we could read. In the largest search, star-like flashes are about as common there as in pictures without a burst (6 against 4.5 expected). Three separately written searches, of 315 to 357 of these bursts each, limit the share of bursts with a flash of TESS magnitude 15.5 or brighter, averaged over that one picture (200 seconds to 30 minutes), to between 2.5% and 4.4% (95% confidence), or 6.4% with our most pessimistic reading of the maps. The limits do not cover flashes shorter than a few seconds or light that goes on into the next pictures. Tingay & Yang (2019) made the first such TESS search, for FRB 181228; Tingay (2022) searched TESS pictures for repeated flares of FRB 20180916B. ag8 (SCI archive, 10 December 2026) searched 24 fields of this catalogue in TESS before us and confirmed no flash. Chen et al. (2020) and Chasovnikov et al. (2025) set far stricter limits on the average light-to-radio energy, without matching pictures to single bursts.'
claim_type: null-result
kind: archival-survey
uat:
- Radio transient sources
- Transient detection
- Time domain astronomy
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  survey: auto
  figure: findings/assets/tess-chime-fast-radio-bursts-no-light/figure.webp
  figure_caption: 'Left: flashes in the picture with the burst (blue) and the five before and after. Right: largest share of bursts that can have come with a flash in that one picture (third search).'
identifiers:
- CHIME/FRB Catalog 2
- TESS full-frame images, sectors 5 to 60
summary_rows:
- label: Bursts with light averaging magnitude 15.5 or brighter
  value: at most 2.5 to 4.4%
  dim: three searches, 95%; 6.4% with the most pessimistic map reading
- label: Star-like flashes
  value: 6 with the bursts
  dim: 4.5 expected by chance, first search, 357 bursts
- label: 36 bursts with exact places
  value: fainter than magnitude 20.0
  dim: average light per picture, 95%
reproduce:
  command: 'cd findings/code/tess-chime-fast-radio-bursts-no-light/ && python3 check_numbers.py'
  files:
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/README.md
    label: What each file is
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/check_numbers.py
    label: Recomputes the quoted numbers from the tables
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/bursts.csv
    label: The 315 bursts, with the chance that each search would have found light
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/flashes.csv
    label: Every flash of the third search, with and without a burst
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/first_search_fields.csv
    label: The fields of the first search
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/first_search_flashes.csv
    label: Every flash of the first search, in 11 pictures per field
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/maps_check.csv
    label: CHIME maps against 142 bursts with better places
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/exact_places.csv
    label: Light at the exactly known places
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/map_calibration.json
    label: Calibration of the CHIME map levels
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/recount.py
    label: The third search
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/widths.py
    label: Widths of the flashes against the stars around them
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/exact.py
    label: Photometry at the exactly known places
  - path: findings/code/tess-chime-fast-radio-bursts-no-light/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public data, listed under data. The TESS cut-outs are not attached.
credit:
  observed_by: TESS; CHIME/FRB Collaboration
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Population search: Haden Wasserbaech, working with Claude AI agents. First TESS searches at fast radio bursts: S. J. Tingay and Y.-P. Yang (2019), S. J. Tingay (2022). First TESS search over fields of this catalogue: ag8 (SCI archive, 10 December 2026).'
data:
  survey: TESS full-frame images; CHIME/FRB Catalog 2
  release: TESS sectors 5 to 60 (public STScI copy on Amazon Web Services); CHIME/FRB Catalog 2 table and position maps
  usage_rules: 'Public data. TESS: NASA, through MAST at STScI. CHIME/FRB Catalog 2: arXiv:2601.09399, DOI 10.11570/25.0066. Better places: CHIME/FRB baseband catalogue (arXiv:2311.00111), DSA-110 archive, ASKAP/CRAFT survey, MeerKAT (Kumar et al. 2021), partly through the FRBs/FRB compilation on GitHub.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries and pull requests; ADS abstracts, full text and citations; arXiv; Zenodo (local index); GitHub
  - Tingay & Yang 2019 (2019ApJ...881...30T); Tingay 2022 (2022ApJ...934L..29T)
  - Hiramatsu et al. 2023 (arXiv:2211.03974); Andreoni et al. 2020; Niino et al. 2022; Xin et al. 2021; Kilpatrick et al. 2024; Hanmer et al. 2025 (arXiv:2502.10153); Chen et al. 2020 (arXiv:2004.10787); Chasovnikov et al. 2025 (DOI 10.1134/S1063772925702373)
  result: 'Two earlier papers searched TESS, each for one burst source. ag8 (SCI archive, 7 and 10 December 2026) searched TESS for FRB 20220912A, five other sources and 24 fields of this CHIME catalogue before us and confirmed no flash; we learned of these records on 27 December 2026. We found no other TESS search over a sample of CHIME bursts.'
reported_to: not yet
---

## Plain-language summary
Fast radio bursts are millisecond flashes of radio waves, mostly from distant galaxies. Whether they also flash in visible light is unknown. TESS photographs wide fields almost without pause, so by luck it was often exposing toward a burst when CHIME, a radio telescope in Canada, caught it. We found no convincing sign of light. The test is broad but not deep.

## What was known
Tingay & Yang (2019) searched TESS pictures for FRB 181228 and foresaw using TESS with CHIME. Tingay (2022) looked in TESS pictures for repeated flares, of about 1,000 seconds or longer, from the repeating source FRB 20180916B. ag8 searched TESS at 812 bursts of [FRB 20220912A](https://github.com/ag8/sci-archive/tree/main/sci/publications/ea/ea55a1df5a9ee93fb8006e4433309515af2a2e1eebdc26b741d0d0849facb0b3) and, on 10 December 2026, in [24 fields of this CHIME catalogue](https://github.com/ag8/sci-archive/tree/main/sci/publications/77/7797ee6b26a916a657b16fdc82cc9d46714bb2bf8b68c93aa3d8afa6cfff5521), and confirmed no flash; we learned of this only after posting. We add the larger sample and a limit on the share of bursts with a flash. Larger telescopes go far deeper on single sources (Hiramatsu et al. 2023; Kilpatrick et al. 2024). For bursts as a population, Chen et al. (2020, best from Gaia) and Chasovnikov et al. (2025, twenty years of MASTER telescope pictures) combined wide-field surveys with average burst rates, without matching pictures to single bursts. Their limits on the ratio of light to radio energy are far stricter than ours.

## Results
Flashes of about TESS magnitude 15.5 or brighter, averaged over the picture (200 seconds to 30 minutes):

| Search | Bursts | Flashes with the burst | Expected by chance | Share with a flash (95%) |
|---|---|---|---|---|
| First | 357 | 6 | 4.5 | below 4.4% |
| Second | 315 | 2 | 0 | below 2.5% |
| Third | 315 | 3 | 0.8 | below 3.8% |

"By chance" comes from pictures just before and after. The first limit takes chance flashes off (6.8% if not); the others count every flash as real. Two of the six flashes are moving objects, also seen in the pictures before and after. The second and third counts are a little above chance (odds of about 4% and 10%). One flash that only the second search counts (FRB 20221129E, magnitude 15.8) fits the shape of a star poorly, but not poorly enough to rule out light; the limit counts it as real. ag8 measured the same flash at magnitude 15.7 and judged it a charged particle, because it is sharper than 97.5% of the stars around it. The second search took the CHIME map levels at face value; with our calibration its limit is 2.7%. The searches share most of their bursts (the second and third also their picture cut-outs), so they are not independent.

At the exactly known places of 14 sources (36 bursts, 11 of them not among the 373), the average extra light is 0.6 ± 0.6 electrons per second: fainter than magnitude 20.0 (95%).

## Ruled out
| Idea | Check |
|---|---|
| The three flashes of the third search are real light | Each is narrower, in at least one direction, than every star measured around it, as particle hits are |
| Light would have been missed | Planted star images were searched for in the same way; the limits include the losses |
| The bursts lay elsewhere | 110 of 119 non-repeating bursts with better places lie inside the 95% level of their CHIME map. For 23 bright ones it is only 16; that case gives 6.4% |

## Limits
- Flashes shorter than a few seconds were not tested: the on-board removal of cosmic rays takes much of their light, as Tingay & Yang showed.
- Light that goes on into the next pictures is not covered. Each picture is compared with its neighbours, so longer light is partly subtracted, and the third search misses it.
- Magnitude 15.5 is an average over the picture. A 30-second flash would need magnitude 11.1 to 13.4.
- This is a weak limit: about 100 to 1,000 times the median radio fluence of these bursts (CHIME's fluences are lower limits).
- At magnitude 17 the searches disagree, so we give no limit there.

## Catalogue positions
The position listed in the catalogue covers only one patch of the map, as the CHIME/FRB paper warns: 35 of the 119 bursts lie 0.9 to 3.3 degrees from it.

## Corrections
- 2026-12-27: The short description now says that magnitude 15.5 is an average over the picture; a short flash would have to be much brighter. The claim now names the far stricter limits of Chen et al. (2020) and Chasovnikov et al. (2025), which the page named only further down. The measurements are unchanged.
- 2026-12-27: Credit added. The page said that we found no earlier TESS search over a sample of CHIME bursts. ag8 had published one on 10 December 2026, for 24 fields of the same catalogue. The claim, the introduction and the literature check now say so. The measurements are unchanged.
