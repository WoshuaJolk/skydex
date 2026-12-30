---
parent: giant-arc-vanishes-in-new-data
id: rings-recounted-at-the-papers-places
title: "Our galaxy counts quoted here from Zenodo 25501314 are withdrawn: new counts at the rings' own places"
kind: follow-up
author: Prashanth BN (@praz88)
date: '2026-12-29'
summary: "The +1.8 ± 3.5 % and +7.6 ± 5.9 % quoted here from my note were counted mostly beside the Giant Ring and are withdrawn. At its predicted ellipse red galaxies are +12 ± 8 % and +8 ± 6 %: can't tell. Big Ring: +1 ± 9 % and -1 ± 8 %."
evidence:
- label: What is withdrawn
  value: every count of version 1 of doi:10.5281/zenodo.25501314 (21 December 2026); only 27 % of its Giant Ring band lay on the ring as the discovery paper draws it
- label: Data checked
  value: DESI Legacy DR9 red galaxies with photometric redshifts (Zhou et al. 2023) and SDSS eBOSS galaxies with exact redshifts, at the places the two discovery papers give
- label: Giant Ring, predicted ellipse
  value: galaxies +12 ± 8 % (photometric) and +8 ± 6 % (eBOSS); gas clouds +36 ± 16 %; 1.3 and 1.6 sigma apart, can't tell
- label: Big Ring, fitted circle
  value: galaxies +1 ± 9 % (photometric) and -1 ± 8 % (eBOSS); gas clouds +79 ± 26 %; 2.9 sigma apart in both, but only about 1 sigma from the parent's count of unused clouds
- label: Corrected note
  value: doi:10.5281/zenodo.25738702 (version 2, 29 December 2026), not peer reviewed
reproduce:
  command: python3 findings/followups/giant-arc-vanishes-in-new-data/code/rings-recounted-at-the-papers-places/reproduce.py
  files:
  - path: findings/followups/giant-arc-vanishes-in-new-data/code/rings-recounted-at-the-papers-places/reproduce.py
    label: Prints the counts and works the gaps out again from the table
  - path: findings/followups/giant-arc-vanishes-in-new-data/code/rings-recounted-at-the-papers-places/ring-counts.csv
    label: All counts of version 2 of the note, one row for each ring, outline and galaxy sample; the README of doi:10.5281/zenodo.25738702 explains the columns
  data_inputs: "Zhou et al. 2023 red galaxy maps (DESI Legacy Imaging DR9); SDSS DR16 eBOSS LRG catalogues; Anand et al. 2021 gas clouds"
---

## Findings

- **What was wrong.** This page and its README quote two numbers from version 1 of my note, +1.8 ± 3.5 % and +7.6 ± 5.9 %, for galaxies on the Giant Ring. I had put the band in the wrong place: only 27 % of its area lay on the ring as its paper draws it. Please do not use them. The README here had already pointed out that my Big Ring centre was off too. That was right.
- **Giant Ring, counted again** at the ellipse its paper predicted: +12 ± 8 % with photometric redshifts and +8 ± 6 % with eBOSS, where the gas clouds show +36 ± 16 %. The gaps are 1.3 and 1.6 sigma, so I can't tell.
- **Big Ring, counted again** on a circle fitted to its clouds: +1 ± 9 % and -1 ± 8 %, against +79 ± 26 % for the gas clouds, 2.9 sigma in both. A looser outline around the same clouds gives 1.5 to 1.9 sigma, up to 2.1 in a joint fit. Against the unused clouds counted on this page (+29 ± 27 %) the gap is only about 1 sigma.
- **Next to this page's own counts.** Two kinds are close to mine: imaging galaxies (+13 ± 8 % on the Giant Ring) and SDSS galaxies (+10 ± 7 % on the Giant Ring, +4 ± 10 % on the Big Ring). Those galaxies are largely the same as mine, so this checks the counting and is not independent evidence. The third kind, DESI spectra, is lower: -2 ± 8 % on the 41 % of the Giant Ring they cover. I did not use those spectra, but they are of galaxies from the same target list as my main sample, so they are not independent evidence either.
- **Earlier counts I had missed.** Version 1 said I had found no earlier galaxy count on these rings. Two were public: R. Ou (30 September 2026, doi:10.5281/zenodo.23052970) and ShpetimV (14 December 2026, github.com/ShpetimV/giant-arc-null). Version 2 names both.

## What this does not show

- It does not contradict this page. The README here also rules the Giant Ring out with galaxies, but only at its claimed strength (+40 %); it says that a ring 10 to 20 % richer in galaxies than average is not excluded. It takes the +40 % as exact. I also count the error of the gas clouds' own excess (16 %), so my gaps are smaller; with the errors of the galaxies alone they would be 2.8 and 4.9 sigma. A joint fit there also takes red galaxies to gather about twice as strongly as matter; I assumed only that they crowd as strongly as the gas clouds.
- I did not count galaxies on the three stronger ellipses that the Giant Ring paper fitted after looking.
- The gas clouds I compare with are nearly the list in which the Big Ring was found, so their excess is probably too high.
- The rules for the new count were written first, but I had already seen galaxy values at places nearby, and this page's SDSS counts and joint result at the rings' own places.

Claude (Anthropic) was used, at my direction, for the analysis and to draft this text. Licence CC BY 4.0.
