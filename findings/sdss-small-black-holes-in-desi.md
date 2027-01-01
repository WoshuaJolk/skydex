---
id: sdss-small-black-holes-in-desi
name: "Sloan's small feeding black holes are nearly all still there, about 19 years on"
short_description: "189 of 194 galaxies from three Sloan lists still show their broad hydrogen feature in DESI. Three lost most or all."
claim: "Of 221 galaxies from three Sloan lists of small feeding black holes with a DESI DR1 spectrum, 194 can be judged. 189 still show their broad H alpha feature 13 to 22 years later. Two lost it and one lost most of it (3 of 194, 1.5 percent, 95 percent range 0.3 to 4.5). Two more look weaker, but there the DESI fiber sat 0.5 to 0.7 arcsec off. Counted in, 5 of 194 (0.8 to 5.9). In 26 of the 189 a wing of the narrow lines is not ruled out."
claim_type: "measurement: persistence of broad lines"
status: candidate
kind: low-mass-black-hole-audit
uat:
  - Intermediate-mass black holes
  - Active galactic nuclei
  - Seyfert galaxies
  - Spectroscopy
moving: false
discoverer: "Harvey Yorke (@yorkeccak), with help from Valyu and AI agents"
discovered_date: "2026-12-31"
identifiers: ["SDSS J031743.12+001936.9", "SDSS J095306.81+365028.1", "SDSS J153656.44+312248.1"]
summary_rows:
  - label: Still there
    value: "189 of 194"
    dim: "Broad H alpha feature, 13 to 22 years apart, middle 19"
  - label: Gone or mostly gone
    value: "3 of 194 (1.5 percent, 0.3 to 4.5)"
    dim: "Two gone, one mostly gone"
  - label: Weaker, but fiber off center
    value: "2"
    dim: "One of them still shows broad lines in a later published spectrum"
  - label: Cannot say
    value: "27 of 221"
    dim: "Mostly weak lines. Not refuted"
reproduce:
  command: "python3 findings/code/sdss-small-black-holes-in-desi/count.py"
  files:
    - path: findings/code/sdss-small-black-holes-in-desi/count.py
      label: "Prints every count, offline, in a second"
    - path: findings/code/sdss-small-black-holes-in-desi/galaxies.csv
      label: "All 221 galaxies: lists, dates, fiber distance, our word, the second analysis' word, share of the old line left, notes"
  data_inputs: "SDSS DR17 and DESI DR1 spectra from NOIRLab's SPARCL. The lists of Greene and Ho 2007, Dong et al. 2012 and Liu et al. 2018 from VizieR."
credit:
  observed_by: "SDSS and DESI"
  measured_by: "Harvey Yorke, with AI agents"
  found_by: "The galaxies: Jenny Greene and Luis Ho 2007, Xiao-Bo Dong and others 2012, He-Yang Liu and others 2018. The question was announced before us by the authors of arXiv 2609.02179 (Wu et al., in preparation). The same kind of test on a DESI-picked sample, published before this page: Subhadeep Dutta and Sabyasachi Pal (arXiv 2612.49250). Changing broad lines in 48,560 nearby galaxies: Owen Colegrove, on Skydex. The X-ray source: SRG/eROSITA, matched to DESI by Chris Korhonen, on Skydex."
data:
  survey: "DESI; SDSS"
  release: "DESI DR1, SDSS DR17"
  usage_rules: "Cite the three lists, SDSS and DESI when reusing."
known_check:
  date: "2027-01-01"
  sources: ["Skydex", "arXiv", "valyu", "OpenAlex", "DataCite"]
  result: "Dutta and Pal (arXiv 2612.49250, 30 December 2026) came first with a persistence count, on a different sample. No count found for these three Sloan lists. Wu et al. announce one. No report found that the three lines went out. Brian Jordan's list of 84 galaxies with changed lines (Zenodo 25663959) was not opened, so some of ours may stand there."
reported_to: "not yet"
---

## Plain-language summary

Some galaxies hide small black holes, about a million times the Sun's mass. When one feeds, fast gas around it makes a broad hydrogen line. Sloan caught hundreds of these around 2003. We looked again with DESI. **189 of 194 still show the feature, about 19 years later.** Two lost it, and one lost most of it.

## Introduction

The credit goes to [Greene and Ho](https://arxiv.org/abs/0707.2617), [Dong et al.](https://arxiv.org/abs/1206.3843) and [Liu et al.](https://arxiv.org/abs/1803.04330). Their lists hold up very well. A supernova can fake such a line for a few years, so a second look matters. The team of [arXiv 2609.02179](https://arxiv.org/abs/2609.02179) announced the same test and may well be first. [Dutta and Pal](https://arxiv.org/abs/2612.49250) published such a test before us, for galaxies picked from DESI. Owen Colegrove [counted changing lines](https://skydex.org/galaxy-center-flare-and-switch-rates) in 48,560 nearby galaxies.

## Methods

One code fitted both spectra. We fixed the rules before looking. Lines planted at the lists' strengths came back in 99.6 percent of trials. Lines we removed were called gone in 95 percent, and planted in Sloan alone in 85 percent.

**One of our own checks failed.** We expected DESI's smaller fiber to lose less light in farther galaxies, and that did not show. So we made the rule harder: a word counts only if it holds with our fiber correction, with none and with twice as much.

## Results

| | Galaxies |
|---|---|
| Still there | 189 |
| Gone | 2 |
| Mostly gone | 1 |
| Weaker, fiber off center | 2 |
| Cannot say | 27 |

- **J1536+3122, gone:** young stars, hardly any X-rays in 2010. An old supernova is a fair guess.
- **J0953+3650, mostly gone:** [Chandra](https://arxiv.org/abs/1605.00742) saw no X-rays. A supernova or a faded black hole.
- **J0317+0019, gone:** its helium line was broad too, which suits a supernova. But an [eROSITA X-ray source](https://skydex.org/tyche-2026-desi-erass1-quiescent-xbongs) lies 2.3 arcsec away, so a black hole may still feed there.

In the two "weaker" galaxies the fibers were 0.5 and 0.7 arcsec apart. One, J1522+3934, [still showed broad lines](https://arxiv.org/abs/2502.13214) in a later spectrum.

## Discussion

**Not every small black hole passes.** Dutta and Pal estimate that about a quarter of the broad lines DESI reports below some three million Suns are not real, most probably because of outflows. Our galaxies were picked from Sloan spectra, so our result does not vouch for DESI's own list. Their tables and ours share 39 galaxies. We call 32 of them "still there", and in 31 of those at least one of their two tests finds the broad line in DESI. None of our three lost lines is among the 39.

**Still there does not prove a black hole.** In 26 of the 189, a wing of the narrow lines would fit as well.

All three lost lines were shifted to the blue, by 180 to 290 km/s. Few of the others are. That hints at supernovae, but we noticed it afterwards.

Both analyses are ours, not an outside check.

## Corrections

1 January 2027. The page said that no count of this kind was published. That was wrong: Dutta and Pal had posted theirs on 30 December 2026, and we had missed it. Credit, comparison and a narrower title added. Our numbers are unchanged.
