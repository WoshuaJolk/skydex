---
id: contact-binary-timing-cycles-gaia-dr4
name: "Timing cycles of contact binaries, tested with Gaia DR4 positions"
short_description: "Many touching star pairs seem to lack a suspected third star's wobble, but this is not settled"
claim: "Of 61 contact binaries whose eclipse-timing cycles of 5.5-60 yr, read as third stars, should move the pair measurably in Gaia DR4, 36 (59 %, 95 % interval 46-71 %) show no motion, against 0 of 35 real spectroscopic orbits. Corrected on 1 January 2027: this does not settle that, as a group, many of these cycles are not third stars. In the range in which real orbits test the method 8 of 14 pairs show no motion (95 % interval 29-82 %) against 0 of 42 real orbits; 15 pairs had been required, in a rule written before this count but after the results of the pairs were known, so no excess is claimed there. Cycles over 20 yr are undecided; no single claim is refuted."
claim_type: measurement
kind: "contact binaries: eclipse-timing cycles against Gaia astrometry"
uat:
- W Ursae Majoris variable stars
- Eclipsing binary minima timing method
- Astrometry
- Trinary stars
moving: false
discoverer: "Prashanth BN (@praz88)"
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  figure: findings/assets/contact-binary-timing-cycles-gaia-dr4/figure.webp
  figure_caption: "Motion score over detection limit. Left: 61 pairs, 36 below the line; RZ Tau is a miscounted cycle. Right: 35 real orbits, none below."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- doi:10.5281/zenodo.25855980
summary_rows:
- label: New pairs without motion
  value: 36 of 61
  dim: rules fixed before the test
- label: Real orbits without motion
  value: 0 of 35
  dim: SB9, treated alike
- label: Where real orbits test the method
  value: 8 of 14 pairs
  dim: 0 of 42 real orbits; 15 pairs were required, so no excess is claimed
- label: Fairer choice of stars, made afterwards
  value: 36 of 53 pairs
  dim: 0 of 47 real orbits, 7 of 29 Kepler triples; 28 of the 36 lie where hardly any real orbit tests
- label: Against Kepler triples over 3 yr
  value: 4 of 10 missed
  dim: against 36 of 53 pairs, one-sided p = 0.09; no clear difference
reproduce:
  command: python3 findings/code/contact-binary-timing-cycles-gaia-dr4/counts.py
  files:
  - path: findings/code/contact-binary-timing-cycles-gaia-dr4/counts.py
    label: Recounts the pairs, orbits and triples from the tables below (needs scipy). It does not print the 95 % intervals, the 6 of 12 without ET Leo and VZ Psc, the 3 of 9 with passed counts and without ET Leo, or the share of the 16 from one compilation
  - path: findings/code/contact-binary-timing-cycles-gaia-dr4/second-sample-and-real-orbits.csv
    label: New pairs and real orbits, star by star
  - path: findings/code/contact-binary-timing-cycles-gaia-dr4/counts-with-20000-orbits.csv
    label: The fairer choice again with 20,000 planted orbits per star, and with other orbits
  - path: findings/code/contact-binary-timing-cycles-gaia-dr4/new-real-orbits.csv
    label: 183 real orbits added on 31 December, star by star
  - path: findings/code/contact-binary-timing-cycles-gaia-dr4/orbits-planted-in-neighbours.csv
    label: Orbits planted into the real positions of ordinary neighbour stars
  - path: findings/code/contact-binary-timing-cycles-gaia-dr4/kepler-triples.csv
    label: Triples published from Kepler eclipse timing
  - path: findings/code/contact-binary-timing-cycles-gaia-dr4/first-sample-claims.csv
    label: Published third-star solutions, first sample
  - path: findings/code/contact-binary-timing-cycles-gaia-dr4/first-sample-real-orbits.csv
    label: Real orbits, control of the first sample
  - path: findings/code/contact-binary-timing-cycles-gaia-dr4/old-positions-test.csv
    label: A weaker second test, against positions since about 1900 (see the preprint)
  repo: https://doi.org/10.5281/zenodo.25855980
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive); cycles from Table D3 of Awiphan et al. 2026 (doi:10.1093/mnras/stag2441); SB9; Borkovits et al. 2016. Programs, dated rules and column notes are in the Zenodo record."
credit:
  observed_by: "ESA Gaia Mission; eclipse timings by Awiphan et al. 2026 and the authors of the published claims"
  measured_by: "Prashanth BN, with AI agents (Claude, Anthropic) that wrote the programs, ran the analysis and drafted the text"
  found_by: "Prashanth BN (@praz88)"
data:
  survey: "Gaia"
  release: "Gaia DR4 epoch astrometry"
  usage_rules: "Public ESA/Gaia/DPAC data; derived tables only, CC BY 4.0"
known_check:
  date: '2026-12-31'
  sources:
  - "Zenodo and DataCite, by summaries"
  - "arXiv, GitHub, Hugging Face"
  - "Skydex, open and closed requests included"
  - "NASA ADS (last searched 25 December 2026)"
  result: "No earlier count of this kind for contact binaries found. Two earlier works that use eclipse timing were missing on this page until 29 December: ag8 (SCI archive, 8 December, exploratory; an orbit in 51 of 83 known or candidate quadruple stars, none of them ours) and Oddo (GitHub, doddo15/gaia-tess-eb-atlas, 14-18 December; searched 3,836 eclipsing binaries for outer orbits, 25 of our 61 pairs among them with both eclipse times and the same Gaia positions; tests no published cycle). Tests of claims around white-dwarf and other pairs that came before ours are named in the preprint. An hour after our preprint, Wasserbaech (Skydex, eclipse-clocks-third-stars-gaia-dr4) tested 141 published timing orbits, most of them shorter than ours: 72 are seen, and 20 do not fit if the third star gives little light. Related: Mathur (doi:10.5281/zenodo.25104052, timing of 4,560 stars; already cautions that a timing signal alone is not a companion and that contact binaries suffer most from timing noise), Rayfield (doi:10.5281/zenodo.25615191, starts from Gaia motion), Dos Santos (doi:10.5281/zenodo.25668012, 20 of 31 other eclipsing pairs with a timing signal have a DR4 solution, 25 with excess scatter counted too), Schultz (doi:10.5281/zenodo.25311246, compared published timing orbits of 50 eclipsing binaries with DR4; four have an astrometric orbit there, and only AS Cam agrees in period), Badul (doi:10.5281/zenodo.25307550, V2874 Cyg, where timing and Gaia agree). Newer: Swanson (Skydex, ty-pup-third-star-absent-gaia-dr4, 31 December: the contact pair TY Pup, in neither of our samples, shows no motion where its published third star, 3.62 yr, needs it), Badgujar (doi:10.5281/zenodo.25821626, 371 eclipsing binaries whose Gaia orbits are compared with eclipse times) and Pate (doi:10.5281/zenodo.25825693, 53,996 eclipsing binaries); none counts published timing cycles without motion for contact pairs."
reported_to: "Public preprint, not peer reviewed: version 3, doi:10.5281/zenodo.25855980 (2027-01-01), which corrects the main statement; version 2, doi:10.5281/zenodo.25748171 (2026-12-29); version 1, doi:10.5281/zenodo.25704062 (2026-12-28)"
---

## Plain-language summary
Many pairs of touching stars have eclipses that run early and late in a slow cycle, and this is often read as the pull of a hidden third star, which should also make the pair wobble on the sky. In Gaia's new positions 36 of 61 such pairs show no wobble, while all 35 comparison stars, whose orbits are known from their spectra, do. That suggests that many of these cycles are not the pull of a third star, but it is not settled: where the comparison stars really test the method there are only 14 pairs, fewer than the 15 I had asked for before this count (but when the pairs' results were already known). The test cannot settle any single pair.

## Introduction
Cyclic eclipse timing is a common argument for third stars around contact binaries, while magnetic activity in the pair can produce similar cycles without moving it. Awiphan et al. (2026) measured such cycles in 138 systems, do not claim a third star for each, and conclude, without astrometry, that the variations of contact binaries appear to be dominated by changes within the binary, while the cyclic signals are plausibly a mixture of magnetic activity and third bodies; the test here is of the third-star reading, not of their paper.

## Methods
For each pair, 200 orbits of the implied size were planted into its own Gaia DR4 positions, and only pairs in which at least 99 % of them are detected are counted. The thresholds were set on the Kepler triples, and a first sample of published claims was tested, not fully blind; the new pairs then repeated the test with sample, thresholds, control and verdict written down before the survey's table was opened. Real spectroscopic orbits (SB9), stripped of what timing would not know, went through the same test as the control.

## Results
36 of 61 new pairs show no motion, against 0 of 35 real orbits (one-sided p = 3e-10); one of the 36, RZ Tau, has a miscounted cycle, and without it the count is 35 of 60. Moving stars passed the 99 % rule more easily than still ones, so a fairer choice was made after that result was known: 32 of 47 pairs, against 0 of 23 real orbits and 7 of 33 triples published from Kepler timing. With 20,000 planted orbits per star and 24 more real orbits it is 36 of 53, against 0 of 47 and 7 of 29. In the range in which real orbits test the method (cycles up to 20 yr, expected motion at least 4.51 times the detectable size) 8 of 14 pairs show no motion (95 % interval 29-82 %), against 0 of 42 real orbits. Even there most real orbits are easier to see: 35 of the 42 have an expected motion of at least 10 times the detectable size, but only 7 of the 14 pairs. Two of the 8, ET Leo and VZ Psc, have doubtful eclipse counts (ET Leo passes the counting check in the table, but still looks miscounted); without them it is 6 of 12. The counts of three more, EK Com, V1848 Ori and V2612 Oph, could not be tested by that check; a later blind recount, not in these files, agrees with the survey for V1848 Ori and V2612 Oph. With only the pairs that pass the check, and without ET Leo, it is 3 of 9. Among the contact pairs of the first sample 16 of 27 show no motion, or 14 of 19 with the fairer choice; half of the 16 come through one compilation of earlier claims. One of the 16, BS Cas, has a suspect eclipse count in the survey's timings; without it the counts are 15 of 26 and 13 of 18. The other eclipsing pairs of that sample (4 of 17 without motion) do not clearly exceed the misses among Kepler triples.

## Discussion
Correction of 1 January 2027: this page said that, as a group, many of these cycles are not third stars on orbits of the implied size. That was too strong. Four further tests were made on 31 December 2026, when the results of the pairs were already known; their requirements were written before the tests, and one is missed: at least 15 pairs in the range in which real orbits test the method, where there are 14. By those rules no excess is claimed there, and the result for the group is not settled. Of the 36 pairs without motion 28 lie closer to the detection limit, where hardly any real orbit vouches for the test. Cycles longer than 20 yr are not decided, at half the implied size the excess is weaker, and a third star whose light balances its mass would hide the motion. Against the Kepler triples with orbits over 3 yr, the fairest comparison in length, there is no clear difference (4 of 10 missed against 36 of 53 pairs, p = 0.09; this page first gave 4 of 14 and p = 0.01). Third stars found by eclipse timing on 6-30 yr orbits and confirmed by radial velocities or images would show how often this test misses them; only one that meets the rules was found, CF Tau, where at least 12 were asked for. Correction of 29 December 2026: this page first said that four suitable ones were found; the other three do not meet the rules or are borderline, and no count of pairs changes.
