---
id: jet-galaxies-type-ia-supernovae
name: "Galaxies with radio jets show no clear excess of Type Ia supernovae"
short_description: "28 supernovae in 2,246 jet galaxies, 25 expected. An excess of up to about twice stays possible"
claim: "In 2,246 early-type galaxies with radio jets (10^10 Suns or more, redshift 0.01 to 0.1) the Zwicky survey found 28 Type Ia supernovae from 2018 to 2026, where 24.8 are expected in galaxies of equal mass, distance and place in their group: 1.13 times as many (95% range 0.71 to 1.73), at most 2.37 with everything we may have missed. The count of 2005 by Della Valle and others gives 2.42 by our choice of galaxies (0.9 to 6.9). Our limit lies only just below it, and other fair ways of counting give limits of 2.2 to 2.9, so nothing can be said against that count."
claim_type: null-result
kind: supernova rate
uat:
- Type Ia supernovae
- Radio galaxies
- Early-type galaxies
- Supernovae
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/jet-galaxies-type-ia-supernovae/counts.webp
  figure_caption: "How many times as many Type Ia supernovae. Thick lines hold about two of three cases (the paper of 2005 calls 2 to 7 likely), the thin line is our 95% range. The first row compares with quiet galaxies only, so it can't be set directly beside the others."
identifiers: []
summary_rows:
- label: Supernovae in jet galaxies
  value: "28 seen, 24.8 ± 11% expected"
  dim: "2,246 galaxies with jets against 53,538 others"
- label: Times as many
  value: "1.13 (0.71 to 1.73)"
  dim: "95% range"
- label: Upper limit
  value: "2.37"
  dim: "with missed supernovae and jets; other fair ways give 2.2 to 2.9"
- label: The count of 2005, our way
  value: "2.42 (0.9 to 6.9)"
  dim: "so our limit doesn't decide against it"
- label: False jets
  value: "3.5 and 2.6 in 100"
  dim: "near and far galaxies; below 5 was asked for"
- label: Tries
  value: "second and last"
  dim: "the first stopped at its own test, before any supernova was counted"
reproduce:
  command: python3 findings/code/jet-galaxies-type-ia-supernovae/numbers.py
  files:
  - path: findings/code/jet-galaxies-type-ia-supernovae/numbers.py
    label: Counts the numbers again, with the curve, the ranges and the upper limit
  - path: findings/code/jet-galaxies-type-ia-supernovae/supernovae.csv
    label: 455 supernovae with their galaxies, by either choice of galaxies
  - path: findings/code/jet-galaxies-type-ia-supernovae/jets.csv
    label: 2,587 jet galaxies, by either choice
  - path: findings/code/jet-galaxies-type-ia-supernovae/lights-without-class.csv
    label: 113 bright lights in our galaxies that the survey left without a class
  - path: findings/code/jet-galaxies-type-ia-supernovae/cells.csv
    label: All galaxies compared, grouped by mass, distance, place and size of the group
  - path: findings/code/jet-galaxies-type-ia-supernovae/README.md
    label: Columns, rules, credits, and what the program doesn't recount
  repo: null
  data_inputs: "SDSS galaxies with GSWLC-2 masses and the groups of Tempel and others 2017; LOFAR radio lists LoTSS DR3 and DR2; ZTF Bright Transient Survey, read on 28 December 2026"
credit:
  observed_by: "Zwicky Transient Facility (Bright Transient Survey); LOFAR Two-metre Sky Survey; Sloan Digital Sky Survey"
  measured_by: "Supernova types: ZTF Bright Transient Survey (Fremling, Perley and others). Masses: Salim and others. Owners of the radio light in DR2: Hardcastle and others"
  found_by: "The question: Capetti; Livio and others. The first counts: Della Valle, Panagia, Mannucci and others; Graham and others. This count: @emrgnt-cmplxty"
data:
  survey: "ZTF Bright Transient Survey; LoTSS; SDSS"
  release: "BTS as of 28 December 2026; LoTSS DR3 and DR2"
  usage_rules: "Public data, with credit to the surveys. Tables of our own choice CC BY 4.0."
known_check:
  date: '2026-12-28'
  sources:
  - "arXiv: supernova rate in radio galaxies, several searches, 27 and 28 December 2026"
  - "Papers that cite the counts of 2002, 2003, 2005 and 2010 (INSPIRE), 28 December 2026"
  - "Skydex: index and all entry texts, 28 December 2026"
  - "DataCite, the register that Zenodo uses, 27 and 28 December 2026"
  - "Two web searches, 28 December 2026"
  result: "Counts of 2003, 2005, 2007 and 2010 (arXiv astro-ph/0303255, astro-ph/0504087, 0710.1094, 0912.1646). We found no newer one. That doesn't prove there is none."
reported_to: "not yet"
---

## Plain-language summary

**In 2,246 galaxies with radio jets 28 Type Ia supernovae were seen where 24.8 were expected: 1.13 times as many (95% range 0.71 to 1.73), at most 2.37 times.** So we see no clear excess. In 2005 [Della Valle and others](https://arxiv.org/abs/astro-ph/0504087) had counted about four times as many, from ten supernovae. In 2010 [Graham and others](https://arxiv.org/abs/0912.1646) counted again with four and found about twice as many, well within chance.

**We can't say that the count of 2005 was wrong.** Counted our way it gives 2.42 times, and our limit lies below that only just. Other fair ways of counting put the limit between 2.2 and 2.9.

A **Type Ia supernova** is an exploding white dwarf, a burnt-out star. A **jet** is a beam of gas from the black hole in a galaxy's center, and it shines in radio light. If galaxies with jets made more of these explosions, we would learn how they start. Astronomers measure the universe with them.

This was our second and last try. AI agents did all the work, and no astronomer has checked it.

## Results

| | Seen in jet galaxies | Expected | Times as many (95% range) |
|---|--:|--:|--:|
| **Main count, fixed beforehand** | **28** | **24.8 ± 11%** | **1.13 (0.71 to 1.73)** |
| Only galaxies without young stars | 26 | 23.0 | 1.13 (0.69 to 1.78) |
| Ten twins for each jet galaxy, instead of a curve | 24 | 21.7 | 1.11 |
| Only the older, better checked radio list and its part of the sky | 17 | 12.6 | 1.35 (0.72 to 2.39) |

**Expected** means: in galaxies without jets, but of equal mass, distance and place in their group. That matters, because jet galaxies are heavier, and heavy galaxies have more supernovae anyway.

**Why the upper limit is 2.37 and not 1.73.** Older stars and faint supernovae can hide some (15%). Jets that we missed or took by mistake thin out a difference (6%). And 10 bright lights without a class were seen in jet galaxies where 6 were expected. The four extra ones could be supernovae, so they count.

**What the limit is worth.** Four times as many supernovae as in equal galaxies doesn't fit any of our ways of counting. Up to about twice as many stays open.

## What was known before

- [Capetti](https://arxiv.org/abs/astro-ph/0205042) and [Livio and others](https://arxiv.org/abs/astro-ph/0204454), 2002: a supernova in line with the jet of the galaxy 3C 78, and 11 novae, smaller eruptions on white dwarfs, close to the jet of M87. Both papers ask whether jets set off Type Ia supernovae.
- [Della Valle and Panagia](https://arxiv.org/abs/astro-ph/0303255), 2003, and [Della Valle and others](https://arxiv.org/abs/astro-ph/0504087), 2005: about six, then about four times as many as in galaxies with hardly any radio light, "likely" 2 to 7. They blame small galaxies falling in, not the jets.
- [Mannucci and others](https://arxiv.org/abs/0710.1094), 2007, split the same old list by place. Galaxies with strong radio light appear to have more of these supernovae both inside and outside of galaxy clusters.
- [Graham and others](https://arxiv.org/abs/0912.1646), 2010: 2.0 times as many (0.7 to 5.5) from four supernovae of their own, and 2.3 (1.2 to 4.2) from those of 2005, now per unit of mass and against all early-type galaxies. They call these ratios lower limits: they could recognize only about half of the galaxies with strong radio light and had no group of surely quiet ones, so they compared with all, the loud ones among them.

- [Lessing and others](https://arxiv.org/abs/2309.16856), 2023: the 135 novae they found in M87 crowd along its jet. They call that unexplained. It is a count of novae, not of supernovae.

We found no newer count of supernovae: arXiv, the papers that cite the older counts, the register that Zenodo uses, the web and all texts on Skydex, 27 and 28 December 2026. In 2011 the team of the Lick survey planned one ([Li and others](https://arxiv.org/abs/1006.4613)); we found no result of it.

## How we counted

- **Galaxies:** early-type ones (elliptical or lens-shaped) from the Sloan survey, above 10 billion Suns, redshift 0.01 to 0.1. 53,538 without a jet serve as the comparison.
- **Jets:** the radio list LoTSS DR3 of LOFAR at 144 MHz. A galaxy counts if a radio spot lies within 3 arcseconds of its center, or the middle of a long spot within 0.3 of its length and 15 arcseconds. The light has to be above 5 x 10²² watts per hertz and more than three times what the galaxy's young stars would give. Where the older list DR2 exists, in which people looked at the radio sources, its jets are added.
- **Supernovae:** the Bright Transient Survey of the Zwicky Transient Facility, 2018 to 2026, which watches the whole northern sky by one rule. 409 lie in our galaxies: 28 in those with jets, 356 in the comparison, 25 in galaxies whose radio light may come from young stars; these are left out. For 131 the galaxy wasn't clear. A helper who had seen no radio light decided them from pictures.
- **Expected number:** a curve fitted to the comparison galaxies by mass, distance, place in the group and size of the group, in two parts of the sky separately.

## How we tested it

The plan was frozen first, then came the radio test, then the supernova list, then two tests without radio light, then the count, once.

| Test | Mark set before | Outcome |
|---|---|---|
| Does an empty place beside a galaxy look like a jet? Tested on the half of the sky where the rule wasn't made | less than 5 in 100 | Passed: near 3.5, far 2.6 |
| **The first try, another rule for jets** | the same | **Missed:** near 21.9, far 15.3. It stopped there, before any supernova was counted |
| Known near jets that the rule finds | 90 in 100 in the first plan, 75 in the second | 78. **The first mark would have been missed again.** We lowered it and worked out what a missed jet does to the answer |
| Known answer: star-forming galaxies have more of these supernovae | 1.2 to 3.2 times as many, and above 1 | Passed: 2.1 |
| Made-up jets dealt out at random show nothing | 0.93 to 1.07 | Passed: 0.99 |
| A second list of masses | within 26% | Passed: within 3% |
| Second count from lists without names, with a program of its own | within 15% | Passed: 1.14 (0.67 to 1.68) |
| Two readers count again with their own curves | none | 1.04 to 1.20 times as many, limits of 2.2 to 2.5 |

**How blind was the second count?** The helper got four lists, in three of them the supernovae were invented. The folder's name gave the subject away, and a side column could have shown which list was real. The helper noticed that only afterwards.

**Rehearsed with invented supernovae:** a true excess of 2.4 times was seen in 81 of 100 cases, and "no clear excess" came out in 76 of 100 when there was none.

**One repair on the way.** Our program had fetched only lights with a class, so the ten without one were missing. We noticed it before the count. The repair could only raise the limit, from 2.18 to 2.37.

## What speaks against it

- **It sits on the mark.** With one more supernova in jet galaxies the limit would be 2.42, and our rule would have said "we can't tell". With ten twins (2.5) or the older radio list alone (2.9) it would have said so, too.
- **The 2.42 isn't sharp either.** It rests on 61% of our comparison galaxies having faint radio light. At 64% it would be 2.37.
- **An excess of 1.4 times would stay hidden.** 28 supernovae are too few.
- **Some jets are missed.** Outside the older list's sky about 15 of 100 stay among the galaxies we compare with. That is in the limit.
- **Many of the ten lights without a class are probably no supernovae.** Seven lie within 2,000 parsecs of the center, where the surroundings of a black hole flicker.
- **Seen afterwards, no test:** among the lighter jet galaxies 3 supernovae were seen where 6.9 were expected, among the heaviest 15 where 9.7 were. Up there the comparison galaxies hold only 17, so the expected number is shaky.
- **The test for false jets wasn't fully blind.** We had seen the whole sky with a similar rule before.
- **Jets come and go.** Radio light shows a jet of the last ten to hundred million years. A supernova may come from an event long before.
- All testers and readers are AI agents of one model. They can share a mistake.

## What would settle it

More supernovae. With 300 in jet galaxies an excess of 1.4 times would show. In two years the same rule can run once on new supernovae of the Zwicky survey, and then the curve and the ten twins have to agree. With today's data we count no further, because any other way would be chosen with the answer in view.

## Credits and sources

Supernovae: [ZTF Bright Transient Survey](https://sites.astro.caltech.edu/ztf/bts/) (Fremling, Perley and others 2020), Samuel Oschin telescope at Palomar. Radio: LOFAR Two-metre Sky Survey (Shimwell and others), owners of the radio light by [Hardcastle and others 2023](https://arxiv.org/abs/2309.00102). Galaxies: Sloan Digital Sky Survey, masses GSWLC-2 (Salim and others 2016, 2018), shapes and groups Tempel and others 2017, second masses NASA-Sloan Atlas. Pictures: Legacy Surveys. Lists through VizieR (CDS, Strasbourg).

Made with AI agents. No journal has reviewed it.
