---
id: published-leaking-galaxies-webb-distances
name: "Webb's spectra of 16 galaxies published as leaking ionizing light: 11 distances hold, 2 claims don't stand as published, 3 stay open"
short_description: "Webb checks 16 galaxies said to leak ionizing light: 11 distances hold, 2 claims don't stand as published, 3 stay open."
claim: "Of 16 galaxies published as leaking ionizing (Lyman continuum) light that have a public JWST/NIRSpec spectrum within 0.5 arcsec, 11 keep their redshift, 2 don't stand as published, and 3 can't be told. F336W-1013 (Rivera-Thorsen et al. 2022, z = 2.98) lies at z = 1.882, where its filter F336W sees no ionizing light. CDFS 16444 (Saxena et al. 2022, z = 3.128) lies at 3.083, below the limit of 3.11 of its narrow filter, about half of which still sees ionizing light; MUSE's second catalog (Bacon et al. 2023) had this redshift first. A second measurement without names gives the same redshift for all 13 clear ones. A kept redshift doesn't show that a galaxy leaks: for no galaxy would a nearer one in front have been noticed reliably."
claim_type: measurement
kind: redshift-check-of-lyman-continuum-leakers
hunt: high-z-lyman-continuum-leakers
uat:
- Reionization
- High-redshift galaxies
- Redshift surveys
- Ultraviolet astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-27'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/published-leaking-galaxies-webb-distances/spectrum.webp
  figure_caption: "F336W-1013 in Webb's coarse spectrum. Seven peaks fit redshift 1.88. Orange: where the same lines would lie at the published 2.98. The small bump above the third orange mark is a second line of sulfur at 1.88."
identifiers:
- F336W-1013
- CDFS 16444
- F336W-1041
- zf 9775
- A2744 11806
- F336W-189
- CDFS 12448
- CDFS-6664
- z19863
- CDFS 5161
- CDFS 15718
- F336W-554
- F336W-606
- GN21231
- GN19591
- GN19913
- GOODS-N 00453
summary_rows:
- label: Redshift holds
  value: "11 of 16"
  dim: "that alone doesn't show that they leak"
- label: F336W-1013
  value: "1.882, not 2.98"
  dim: "its filter sees no ionizing light there; doesn't stand as published"
- label: CDFS 16444
  value: "3.083, not 3.128"
  dim: "about half of its filter still counts; MUSE's second catalog had 3.084 first"
- label: Can't tell
  value: "3 of 16"
  dim: "F336W-1041, zf 9775, A2744 11806"
- label: Measured again without names
  value: "13 of 13 the same"
  dim: "by a second AI agent of the same model"
reproduce:
  command: python3 findings/code/published-leaking-galaxies-webb-distances/numbers.py
  files:
  - path: findings/code/published-leaking-galaxies-webb-distances/numbers.py
    label: Applies the rule to the 16 galaxies again, measures single lines, tries all redshifts for F336W-1013, counts the tests
  - path: findings/code/published-leaking-galaxies-webb-distances/galaxies.csv
    label: The 16 galaxies with both measurements, line strengths and verdicts
  - path: findings/code/published-leaking-galaxies-webb-distances/line-windows.csv
    label: Webb's fine spectra around the lines of F336W-1013, CDFS 16444 and F336W-1041
  - path: findings/code/published-leaking-galaxies-webb-distances/spectrum-F336W-1013.csv
    label: The coarse spectrum in the picture
  - path: findings/code/published-leaking-galaxies-webb-distances/second-measurement.csv
    label: The 40 answers of the measurement without names, beside what each set was
  - path: findings/code/published-leaking-galaxies-webb-distances/test-galaxies.csv
    label: The 60 ordinary galaxies of the test, at full and dimmed light
  - path: findings/code/published-leaking-galaxies-webb-distances/finder/lines.py
    label: The program that found the redshifts, as fixed before the 16 were loaded
  - path: findings/code/published-leaking-galaxies-webb-distances/finder/read.py
    label: Reads the archive's files for it
  - path: findings/code/published-leaking-galaxies-webb-distances/README.md
    label: Columns, the rule, remarks on single galaxies, and what is not recalculated
  repo: null
  data_inputs: "53 NIRSpec spectra of the 16 galaxies and 240 of the 60 test galaxies from the DAWN JWST Archive, version 4.4 (doi 10.5281/zenodo.15472354). File names are in the tables."
credit:
  observed_by: "James Webb Space Telescope, NIRSpec (NASA, ESA, CSA), by many teams, among them JADES"
  measured_by: "Reduced spectra: DAWN JWST Archive, version 4.4. Published redshifts and ultraviolet light: the papers named in the table"
  found_by: "The claims: Naidu et al. 2017, Yuan et al. 2021, Prichard et al. 2022, Rivera-Thorsen et al. 2022, Saxena et al. 2022, Gupta et al. 2024, Kerutt et al. 2024, Y. Liu et al. 2025, X. Wang et al. 2025. The redshifts of CDFS 16444 (3.084) and F336W-606 (2.569): Bacon et al. 2023. This check: @emrgnt-cmplxty"
data:
  survey: "JWST/NIRSpec, from the DAWN JWST Archive"
  release: "Version 4.4"
  usage_rules: "Public data, with credit to the archive (de Graaff et al. 2024 and 2025, Heintz et al. 2025, Valentino et al. 2025) and the observing teams. Tables and chart are our own (CC BY 4.0)."
known_check:
  date: '2026-12-27'
  sources:
  - "arXiv: 177 titles and 20 papers on leaking galaxies"
  - "MUSE's second catalog of the Hubble Ultra Deep Field, Bacon et al. 2023"
  - "The redshift table of the DAWN JWST Archive, version 4.4"
  - "Skydex: the eight entries of the hunt high-z-lyman-continuum-leakers"
  result: "The archive's own table already lists 1.88 for F336W-1013, 2.23 for F336W-1041 and 3.083 for CDFS 16444, and we knew it before we began. We found no paper and no Skydex entry that draws the conclusion for these claims. Zhu et al. 2024 left F336W-1041 out as a possibly wrong redshift. S. Wang et al. 2026 did the same kind of check for two galaxies in another field (one refuted, one confirmed). Lists of Webb's own teams were not checked."
reported_to: "not yet"
---

## Plain-language summary

A few young galaxies are said to let out ionizing light, the energetic ultraviolet light that cleared the fog of the early universe. We checked 16 of them with public spectra from the Webb telescope. Eleven are as far away as published. Two claims don't stand as published, and for three we can't tell.

Everything hangs on the distance. Only if a galaxy is far enough does the filter show ionizing light alone. If it is nearer, the glow is ordinary starlight. F336W-1013 is much nearer than its paper says. CDFS 16444 is only a little nearer, which was known since 2023, and about half of its filter still counts.

What speaks against reading more into this: a right distance doesn't prove a leak. A faint nearer galaxy in front could still make the glow, and we would mostly have missed it.

## Results

Distances are redshifts: the larger the number, the farther the galaxy.

| Galaxy | Published as a leaker by | Paper | Webb | Verdict |
|---|---|--:|--:|---|
| **F336W-1013** | [Rivera-Thorsen 2022](https://arxiv.org/abs/2206.10799) | 2.98 | **1.882** | **doesn't stand as published** |
| **CDFS 16444** | [Saxena 2022](https://arxiv.org/abs/2109.03662) | 3.128 | **3.083** | **doesn't stand as published,** half of the filter still counts |
| F336W-1041 | Rivera-Thorsen 2022 | 3.33 | not clear | can't tell |
| zf 9775 | [Prichard 2022](https://arxiv.org/abs/2110.06945) | 4.365 | 4.375, not clear | can't tell |
| A2744 11806 | [Y. Liu 2025](https://arxiv.org/abs/2507.11045) | 3.236 | not clear | can't tell |
| F336W-189 | Rivera-Thorsen 2022, Saxena 2022, [Kerutt 2024](https://arxiv.org/abs/2312.08791) | 3.46 | 3.459 | holds |
| CDFS-6664 | Yuan 2021, Kerutt 2024 | 3.797 | 3.796 | holds |
| z19863 | [Gupta 2024](https://arxiv.org/abs/2403.13285) | 3.088 | 3.088 | holds (the paper used the same spectrum). Its glow is in doubt, see below |
| CDFS 5161 | Saxena 2022 | 3.420 | 3.427 | holds |
| CDFS 15718 | Saxena 2022 | 3.439 | 3.436 | holds |
| F336W-554 | Rivera-Thorsen 2022 | 2.87 | 2.876 | holds* |
| F336W-606 | Rivera-Thorsen 2022 | about 2.7, from colors | 2.572 | holds |
| GN21231, active black hole | [Naidu 2017](https://arxiv.org/abs/1611.07038) | 2.004 | 2.004 | holds* |
| GN19591, probably the same | Naidu 2017 | 1.998 | 2.003 | holds* |
| GN19913, active black hole | Naidu 2017 | 2.012 | 2.013 | holds* |
| GOODS-N 00453 | [X. Wang 2025](https://arxiv.org/abs/2308.09064) | 3.656 | 3.657 | holds |

**The star (\*):** at these four the filter never showed ionizing light alone. About 15 in 100 of it see ordinary light at F336W-554 and about 40 in 100 at the three of Naidu. That follows from the distances in the papers. Naidu and others knew it and estimated the ordinary light by calculation.

**Candidates.** Most of these papers call their galaxies candidates themselves. X. Wang and others don't call GOODS-N 00453 a leaker. They list it among five galaxies that show light in the ionizing range, here at 3 times the noise.

**F336W-1013.** At 1.88 its filter shows no ionizing light at all. Its discoverers counted it among their four strongest candidates. They also wrote that the colors, which gave about 2, call for caution. They kept 2.98 because the MUSE instrument on the ground saw one line that fits it. MUSE's team gave this distance the middle grade, 2 of 3, and its second catalog keeps it. The line matches no strong line at 1.88. So a second galaxy may lie behind this one, and that one may leak. Webb shows no line of it. In its paper this galaxy was the second strongest source of the sample, with a tenth of all the ionizing light.

**CDFS 16444.** Its narrow filter needs a redshift of at least 3.11. At 3.083 about half of it sees ordinary starlight. **The credit for this redshift belongs to MUSE's second catalog** (Bacon and others 2023), which gives 3.084. Webb agrees.

**The three open ones.** F336W-1041 may well be nearer, too: the second measurer calls 2.227 sure, the archive's table says 2.23, both from this one spectrum, and the colors gave about 2.2. But our own program trusted only one line, and our rule asks for both of us. At zf 9775 two lines fit the published distance, yet another distance fits nearly as well. A2744 11806 shows too little.

## What was known before

- [S. Wang and others 2026](https://arxiv.org/abs/2603.05907) did the same with Webb for two galaxies in another field: one refuted, one confirmed. [Zhu and others 2024](https://arxiv.org/abs/2409.20349) left out F336W-1041, because its light didn't fit its distance.
- [Joshua Wolk](https://skydex.org/jwst-hst-highz-lyc-leaker-null-audit) searched 3,598 Webb galaxies for leakers and showed that 15 of the 16 strong signals are no leaking star-forming galaxies. Many are nearer galaxies or wrong distances. The one that stayed is CDFS-6664. At zf 9775 Wolk's Webb pictures show a blue nearer galaxy 0.31 arcseconds beside it that makes the glow. Our check of the distance says nothing about it. The nearer distance in our known pair, GNHeII J1236+6215, was Wolk's before ours.
- [David Jimenez Alba](https://skydex.org/hst-go18004-go17730-highz-lyc-leakers-audit) measured deeper Hubble pictures of 2026. F336W-189 still glows there, at 7 times the noise. At the center of **z19863** no light is found, and nothing within 0.6 arcseconds reaches more than about 2 times the noise. A comparison at the published place of its glow, 0.29 arcseconds beside the center, is left open there. So for z19863 the distance holds, but the glow itself is in doubt.
- We found no check of the whole published list (27 December 2026).

## How we measured

- **Sample.** We looked for 51 published leakers in the DAWN JWST Archive, which collects Webb's public spectra. 16 have one within 0.5 arcseconds. For five of them there is only the coarse kind, called PRISM. We left out two fields, SSA22 and Westphal, where another Webb team studies leakers.
- **Finding a distance.** A program tries all redshifts from 0.05 to 9 with 14 strong lines. A redshift is clear only if two lines reach 5 times the noise, their combined score passes a limit, and no other redshift scores nearly as well.
- **False lines.** The fine spectra hold camera faults that look like lines. So a line counts only if the coarse spectrum shows it, too, where it should.
- **Verdict.** "Doesn't stand" needs a clear distance below the filter's limit, the same from a second measurement, and Webb's slit within 0.2 arcseconds of the published place.
- **Order.** Plan, marks and program were fixed before any of the 16 spectra was loaded. We weren't blind to the archive's own distances.

## How we tested it

| Test, on 60 ordinary galaxies unless noted | Mark set before | Outcome |
|---|---|---|
| Clear but wrong distance | at most 1 | Passed, just: 1 |
| The same with lines dimmed to a third, and to 15 in 100 | at most 1 each | Passed, just: 1 and 0 |
| Clear but wrong among galaxies too faint for a distance | at most 1 | Passed: 0 |
| Right distance where there is enough to see | 95 in 100 | Passed at full light: 55 of 57. **Not reached** when dimmed: 35 of 41 and 18 of 23 |
| True lines struck as faults | at most 5 in 100 | Passed: 3 of 354 |
| A second galaxy where there is none | at most 2 | Passed: 1 |
| Invented nearer galaxies with two lines strong enough | 85 in 100 found | Passed: 55 of 57 and 60 of 61 |
| Known pair GNHeII J1236+6215 | both distances | Passed: 2.981 and 0.751 |
| A nearer galaxy that makes the glow, with lines half as strong as usual, would have been seen (the galaxies whose distance holds) | 70 in 100, for each galaxy | **Missed by all eight** that could be tested: at most 30 |

**The unclear mark.** The plan didn't say whether "95 in 100" meant full light or dimmed light, too. The plan's reader decided for full light after seeing the results. For faint lines the program stays silent in about 1 of 7 cases where two lines could be seen. "Can't tell" may come from that.

**This is the second try.** The first program found 35 of 40 ordinary distances where we had asked for 36. **Missed.** So it stopped there, with the 16 unopened. Four of the five misses were galaxies too faint for any distance, which that mark counted as mistakes. The fifth was a false line. We changed program and marks and drew new test galaxies.

**The measurement without names.** A second AI agent of the same model got 40 numbered sets of spectra: the 16, 14 ordinary galaxies, and 10 into which we had laid an invented second galaxy. It wrote its own programs. It gave the same redshift for all 13 clear ones and for zf 9775, the archive's redshift for all 14 ordinary ones, and found 9 of the 10 invented galaxies. No astronomer has checked this.

## What speaks against it

- **One wrong distance in 60** means that about every fourth study like this one holds a wrong one. That is why no verdict rests on our program alone.
- **Nearer galaxies stay unseen.** Suppose a nearer galaxy makes just the published glow and has lines of the usual strength. We would have seen it in 2 of 3 cases at two galaxies (CDFS 15718, z19863), in fewer than 1 of 4 at the six others we could test. Galaxies without lines or outside the slit, 0.2 arcseconds wide, stay hidden, too.
- **We measured distances, not the ultraviolet light.** So we can't say whether a galaxy leaks.
- **The 16 are no fair sample.** They are the ones Webb happened to observe. The counts say nothing about other leakers.

## What would settle it

- **F336W-1013:** a sharp ultraviolet picture and a spectrum that show whether the glow and MUSE's line come from the same spot.
- **F336W-1041:** one more Webb spectrum with a second clear line. If 2.23 is right, a weak signal (2.7 times the noise) in another filter, F225W, would be ionizing light.
- **For the 11 that hold:** deeper spectra that would show a faint nearer galaxy in front.

Made with AI agents. No journal has reviewed it.
