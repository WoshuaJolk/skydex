---
parent: four-distant-worlds-roman-1400-orbits
id: orbits-d026-d044-and-check
title: "Orbits for D026 (a 115.5 au), D044 (a 62.0 au) and three more candidates, and a second check of five published ones"
kind: follow-up
author: "@lbillings-pixel with Claude (Anthropic)"
date: "2026-12-30"
summary: "A separate search of DECam images of 2024 to 2026 gives five more candidates an orbit and finds five of the main page's again, with semi-major axes within 0.01 au. D026 is the least certain: it passes only the looser of two limits. D026 and S126 have no test in 2023."
images:
  figure: findings/followups/four-distant-worlds-roman-1400-orbits/assets/orbits-d026-d044-and-check/stacks.webp
  figure_caption: "The five new orbits. Top: DECam signal-to-noise maps of both seasons added along each orbit. Bottom: the same images along a path 20 arcsec further east. Each panel is 12 arcsec wide; north is up, east is left. The orbits were fitted to these images, so the pictures are not a separate test."
evidence:
- label: New orbits (semi-major axis)
  value: "D026 115.5 au, D032 41.75 au, D044 62.03 au, S126 42.29 au, S146 40.53 au"
- label: Orbits of the main page checked
  value: "D021, D030, D031, S117 and S140: semi-major axes within 0.01 au. D021 differs by more than our formal errors, by 0.5 arcsec at most in the images."
- label: Chance
  value: "At most 0.04 false links expected over all 23 candidates (95 per cent limit). 7 of 110 chance searches reach the score of D044's first match in 2025."
- label: Test in a third season (2023)
  value: "D032, D044 and S146 were seen again within 1.0 arcsec of the predicted place: scores 10.5, 13.4 and 6.2; the highest of 90 shifted paths 3.7, 3.1 and 3.7. D026 and S126 have no images then."
- label: Two limits
  value: "D026 and D031 pass only the looser one (9.4, after a change of rule, A17); the other 8 also pass the one from the shifts first planned (10.0). Both were fixed before the own path in 2024 of any of the 23 candidates was scored."
- label: Known objects
  value: "None of the 10 is in the Minor Planet Center's orbit files (29 December 2026) or its Isolated Tracklet File (30 December 2026)."
reproduce:
  command: python3 findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/verify.py findings/followups/four-distant-worlds-roman-1400-orbits/orbits-d026-d044-and-check.md
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive; public Roman WFI program 1400 detector catalogues from MAST; JPL Horizons vectors; Minor Planet Center files of 29 December 2026 and 30 December 2026; orbits.csv and the image tables of the parent page"
  files:
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/verify.py
    label: "Recomputes the links, limits, orbits and this page's numbers from the tables (Python 3, no packages)"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/orbits.csv
    label: "Our 10 orbits and S084's: state vectors with covariance"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/ranges.csv
    label: "Ranges of a, e, i and q from the fit and from test objects"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/nights.csv
    label: "The orbits with one night left out at a time"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/parent_compare.json
    label: "Our orbits against those of the parent page"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/searches.csv
    label: "Every chance search with its best score in 2025"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/peaks.csv
    label: "The ten paths of each candidate, and every chance path that reaches 8.0 in 2024"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/test2023.csv
    label: "The 2023 test: own, shifted and planted scores"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/reversed.csv
    label: "The search turned round for D026, D044 and S126: 2024 first, then 2025"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/verdicts.json
    label: "Verdict for each of the 17 tested candidates under both limits"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/prereg.md
    label: "Plan written before the search, with all later amendments and notes"
---

## Credit and what is new
James Guillochon (@guillochon) published the orbits on the main page first, that of S084 after Wentao Li (@VictorLiwentao). We searched the same public archive with our own code, from the Roman positions alone, for the 23 candidates of [our first list](https://skydex.org/roman-1400-xmm-lss-tnos) brighter than AB 25, besides S084; 17 had enough images. All our 2025 paths were committed on 28 December, 23:31 UTC, before the first DECam orbit of S117 or S140 was merged here (#4964, 29 December, 00:57 UTC). The analysis read the main page only when all its results were committed.

## Five new orbits
Each object is too faint for single images. We added the images along every orbit that the Roman positions allow, first in June 2025 to February 2026. The ten best paths were then tested in images of June 2024 to February 2025, which had no part in finding them.

| Object | AB | Distance (au) | a (au) | e | i (deg) | q (au) | Score 2025, 2024 | 2023 |
|---|---|---|---|---|---|---|---|---|
| D026 † | 24.6 | 41.60 | 115.5 [113.9-116.2] | 0.674 [0.668-0.676] | 24.7 | 37.7 [37.7-37.8] | 7.5, 9.9 | no images |
| D032 | 24.6 | 44.01 | 41.75 [41.74-41.76] | 0.086 [0.083-0.088] | 27.4 | 38.2 [38.1-38.3] | 8.7, 12.5 | seen again in 2023 |
| D044 | 24.9 | 43.01 | 62.03 [61.80-62.25] | 0.588 [0.586-0.590] | 19.3 | 25.5 [25.5-25.6] | 7.1, 14.0 | seen again in 2023 |
| S126 | 24.8 | 38.26 | 42.29 [42.28-42.30] | 0.115 [0.114-0.116] | 26.1 | 37.4 [37.4-37.5] | 10.6, 12.4 | no images |
| S146 | 24.7 | 37.21 | 40.53 [40.53-40.55] | 0.082 [0.082-0.082] | 18.8 | 37.2 [37.2-37.2] | 7.6, 12.2 | seen again in 2023 |

Barycentric, for 26 December 2026. The score is the added signal divided by its noise, on the final orbit. † Passes only the looser of our two limits (below). The ranges in brackets cover the fit's own 95 per cent, every fit with one night left out, and the errors found with test objects (only 5 for D044). **They say how well the orbit is fixed if the link is right, not whether it is.**

- **D026 is the least certain.** It passes only the looser limit, has no 2023 test, and its 2025 score barely beats the best of 110 chance searches (7.5 against 7.4). @devanshi-s04 searched images of September 2025 to February 2026 and [did not find it](https://skydex.org/roman-xmm-lss-nine-distant#followup-rxl0204-12-year-orbit) (#5671). That page is about another object, RXL0204, which was 3.4 degrees away in December 2026; its orbit happens to be almost the same size (115.8 au). Its search for D026 expected r near 25.3, where few test objects come back, but recovers most at r 25.0. We measure about r 24.9, so it should usually have found D026. This counts somewhat against our link.
- **D044** has the weakest match of 2025: 7 of 110 chance searches score as high as its first match (7.3), 9 as high as its final orbit; for the other four none does. But it was seen again in 2023, at 13.4 against 3.1 on the best shifted path. It was brighter then (2.3 times what Roman's brightness suggests, 1.7 in 2024 and 2025); we don't know why.
- **S126** has no 2023 test either, but passes both limits.
- **D032, D044 and S146** were seen again in 2023, on orbits fixed before any 2023 image was opened. They score 10.5, 13.4 and 6.2, where their earlier brightness predicts 9.5, 9.7 and 6.2.
- **Turned round** (a check made after the results, for D026, D044 and S126 only): searching 2024 first gives the same orbit for all three, within 0.11 arcsec. They score at least 9.9 there and then 7.1 in 2025; 40 shifted paths each reach at most 6.6 and 3.8. We left out D032 and S146, which have the 2023 test, to save time.

By the limits of Gladman et al. (2008), on today's orbits without a long integration, D032 and S146 are in the main classical belt. S126 has such an orbit too, but may be in the 3:5 resonance: the two differ by 0.02 au, less than the uncertainty in the resonance's place. D026 is scattering or detached; we can't tell which. D044 comes inside Neptune's distance, so it is scattering, or protected by a resonance. Taking 30.07 au for Neptune, no range of a holds the exact place of the six resonances we tested (2:3, 3:5, 4:7, 1:2, 2:5 and 1:3), but resonances have a width and some are close (S126 0.02 au from 3:5, D044 0.52 au from 1:3, D032 0.52 au from 3:5). D026's range holds the weaker 2:15 (115.2 au).

## Check of five orbits of the main page

| Object | a, ours (au) | a, main page (au) | Score 2025, 2024 | Apart in our images | Apart before June 2024 |
|---|---|---|---|---|---|
| D021 | 37.96 [37.95-37.97] | 37.95 | 11.7, 14.5 | 0.51 | 10.5 |
| D030 | 40.50 [40.49-40.51] | 40.50 | 7.4, 16.3 | 0.05 | 1.6 |
| D031 † | 239.0 [238.3-239.5] | 239.0 | 9.5, 9.7 | 0.08 | 5.1 |
| S117 | 47.14 [47.10-47.18] | 47.13 | 12.5, 13.3 | 0.11 | 2.7 |
| S140 | 49.78 [49.77-49.80] | 49.79 | 14.5, 15.2 | 0.07 | 1.6 |
| S084 (control) | 46.24 | 46.24 | 14.0, 15.7 | 0.14 | 0.2 |

Last two columns in arcsec: the largest distance between the two orbits, and the median distance of our prediction from the main page's places in older images. parent_compare.json has the other elements.

- **D030, D031, S117 and S140** agree with the main page within our formal errors.
- **D021** is the same object, but the orbits differ by more than our formal errors (chi-squared 41 for six parameters). The likely cause is our cap on what one night may count, which 4 of its 7 nights of 2025 exceed: without our caps the main page's orbit fits our own images better. It is the better orbit, with an arc of 13 years, and lies inside our ranges.
- **D031** passes only our looser limit. From our images alone it would stay a candidate; the main page's images back to 2014 are the stronger evidence. @AMongolNamedFrank also has it in [single images of September 2014](https://skydex.org/dso0764-extreme-orbit-r1400-d031-2014), sent to the Minor Planet Center.
- **What the agreement tests.** 81 to 96 per cent of our exposures of the five are also in the main page's lists, so it tests the searches and fits, not the sky twice. Our orbits also predict its places of 2013 to 2018, which we never used, within about 1.5 of our standard errors (4 to 12 arcsec that far back).
- **S084** is a side fit: it was one of our two controls, and its link was already published.
- **S068 was seen but fell below our limit.** Our best path is the main page's object, within 1.8 arcsec in every image. It scores 12.9 in 2025 but 8.8 in 2024, where we asked for 9.4, so we do not count it as found.
- **D042 and S067** had images on fewer than 5 nights in one of our seasons.

## How sure the links are
- **Chance.** Each limit is by construction the lowest that no false link passes in 1,530 searches along shifted paths. A separate test, 340 searches with the 2025 nights in shuffled order, gives no false link either. Together they allow at most 0.04 over all 23 candidates. The shuffled searches alone allow 0.20. The searches share images, so they are not fully independent.
- **A19: beating chance in 2025 too.** Without this rule 8 of the shuffled searches count as false links and the limit is 0.18. All end within 5 arcsec of the target's own path in 2024: a meaningless 2025 path is often drawn to the real object.
- **Test objects.** Of 1,360 put into the images, 45 came back on their own orbit and 0 on a wrong one (65 and 3 without A19). At the brightness Roman suggests, D026, D044, S126 and S146 came back in 0 of 40 cases and D032 in 1. The search finds such objects only if they are brighter, as these links are (1.3 to 1.7 times), so a missing link means little.
- **Controls.** S084 and 2025 VG39, found from the Roman positions alone, lie within 0.21 arcsec (median) of the places published by @VictorLiwentao.
- **Repeats.** Weak 2025 paths differ a little from run to run; we used the ones committed first.

## What changed after images were opened
The rules were written first; prereg.md has every change with its reason. These came before any target's own path in 2024 was scored.
- **A4:** all ten 2025 paths go on to 2024, not only those above a minimum. A6 to A8 made it easier for the controls to pass.
- **A17, the looser limit:** shifts below 40 arcsec were replaced, because a slightly shifted path can meet the object itself, as a high score of D030 (9.91) suggested. The limit fell from 10.0 to 9.4; D026 and D031 depend on it. D031's own signal very probably sets it: only its shifted paths pass above 8, up to 9.38. So D030 and D031 were partly seen before their test.
- **A19,** the stricter rule above, was added after a test object came back on a wrong orbit.
- **Not blind to everything.** A17 and A19 date from 29 and 30 December, after the main page appeared. The analysis had not read it, but our separate [follow-up on D031](https://skydex.org/four-distant-worlds-roman-1400-orbits#followup-d031-billion-years) had used its orbit on 29 December.

## Left out
- **Older images.** The main page follows its objects back to between 2013 and 2015. We did not try this for the five new orbits. *Added 31 December:* James Guillochon [has now done it](https://skydex.org/four-distant-worlds-roman-1400-orbits#followup-five-orbits-older-images). D032, D044, S126 and S146 are seen where our orbits predict, back to between 2013 and 2015; S126 is the weakest. For D026 the older images are too shallow to tell, but a separate search of 2024-25 finds it again on our orbit, in images of the same seasons as ours.
- **Not claimed.** S054 is possible: its 2024 match passes, but its 2025 match is no better than chance often gives. S019 fell just short, like S068: its best path scores 9.9 in 2025, above all 110 chance searches, and 8.8 in 2024, where we asked for 9.4. We do not claim it. D014, S013, S041 and S056 were not found, and are not excluded.
- **No positions for single nights.** The signals are sums over many nights. We sent nothing to the Minor Planet Center.
- **Known objects.** We compared 9,216 orbits beyond 25 au and 9.0 million isolated positions. The control 2025 VG39 was found only by a second rule, added because its published orbit rests on 38 days (A25). Three distant orbits within 3 degrees rest on one opposition each; none fits ours on its own dates. Isolated positions were tested with made-up entries only.
- **Earlier claims** (31 December 2026, UTC). For the five new orbits we found no earlier one on Skydex (pages, follow-ups and pull requests, also closed ones, among them #4964, #5008, #5671 and DSO0764), in JPL's database, SkyBoT or arXiv, or in public lists on Zenodo, Hugging Face and GitHub. One restricted Zenodo list of 78 Roman objects in this field can't be seen. Positions published without an orbit were compared only in Skydex's own tables.

Commit hashes quoted in prereg.md are those of our private copy.

Code and history: https://github.com/lbillings-pixel/skydex/tree/2739e52c64e490f3c6838419c3a0e6d7ce8ea11b/analysis/roman-1400-tno-decam-orbits
