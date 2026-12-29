---
parent: roman-1054-bulge-ir-variables-wfi02-05
id: thirteen-stars-with-a-brighter-neighbour
title: "At four of 13 crowded places the changing light sits on the star, not its brighter neighbour; for nine we cannot tell"
kind: follow-up
author: Prashanth BN (@praz88)
date: 2026-12-28
summary: "At WFI04 27246 and WFI05 11164, 14214 and 17071 the changing light sits on the star, not on its brighter neighbour, in the same 35 Roman pictures. The other nine stay undecided. We have not confirmed the changes in other pictures."
reproduce:
  files:
    - path: findings/followups/roman-1054-bulge-ir-variables-wfi02-05/code/thirteen-stars-with-a-brighter-neighbour/thirteen-stars.csv
      label: Table of the 13 stars, with positions, control counts and answers
  data_inputs: "Public Roman program 1054 F146 images and source tables, 35 exposures of 2026-09-29/30; for the checks also VIRAC2 light curves (ESO) and VIVACE (J/MNRAS/509/2566)"
images:
  figure: findings/followups/roman-1054-bulge-ir-variables-wfi02-05/assets/thirteen-stars-with-a-brighter-neighbour/light-of-star-and-neighbour.png
  figure_caption: Figure 1. Light of the four stars (blue) and their brighter neighbours (orange) in ten groups of pictures over 5 hours
evidence:
  - label: Data checked
    value: Roman WFI F146, program 1054, the same 35 exposures as the parent entry (5.0 h, 2026-09-29/30)
  - label: Key measurement
    value: Changing light within 0.018 arcsec of the star at 4 places (strength 26.6 to 36.6 sigma)
  - label: Undecided
    value: 9 of 13, not opened
---

## Question
Ruturaj Bhosale's two entries (this one and `roman-1054-bulge-ir-variables-wfi06-18`) left out 13 stars, among others, because a neighbour more than 3 times brighter within 2 arcsec could not be tested. Which star changes?

## Findings
- **At 4 of the 13 the star itself changes.** We fitted all listed stars at fixed places and asked where one point of light that follows the star's light curve fits best.

| Star | Strength (sigma) | Distance from the star (arcsec) | Star, highest minus lowest | Neighbours over 3 times brighter within 2 arcsec, highest minus lowest |
|---|---|---|---|---|
| WFI04-27246 | 26.6 | 0.018 | 20.9 % | 1.8 % |
| WFI05-11164 | 28.2 | 0.004 | 16.3 % | 2.2 % |
| WFI05-14214 | 36.6 | 0.008 | 21.8 % | 1.6 % |
| WFI05-17071 | 31.1 | 0.005 | 25.3 % | 1.4 / 1.3 / 1.1 % |

- **For 9 of the 13 we cannot tell, and we did not open them.** Changes planted at each place had to be named rightly at least 8 times in 10, on the star and on the neighbour. Eight places failed on the neighbour. At WFI04 25716 our star list has no neighbour that bright, so nothing could be tested.

| Star | Planted on the star, named rightly | Planted on the neighbour, named rightly |
|---|---|---|
| WFI04-25716 | not testable | not testable |
| WFI04-25834 | 12 of 12 | 0 of 12 |
| WFI07-11161 | 12 of 12 | 0 of 12 |
| WFI09-16527 | 12 of 12 | 0 of 12 |
| WFI10-26122 | 12 of 12 | 0 of 12 |
| WFI11-27242 | 12 of 12 | 7 of 12 |
| WFI11-32216 | 12 of 12 | 7 of 12 |
| WFI13-31876 | 12 of 12 | 1 of 12 |
| WFI18-11110 | 12 of 12 | 0 of 12 |

- **One of the 13 is in the VIVACE list of variables.** WFI05 11164 lies 0.07 arcsec from VIVACE 428480, an automatic classification as RR Lyrae (RRab, probability 0.78, below that paper's high-confidence line of 0.9). That list rests on VVV pictures (2010 to 2019), so for WFI05 11164 other pictures already hint at a varying star, unconfirmed. We compared WFI05 11164 with its period on paper only, after looking: the size of the change fits, but the faintest moment comes about 0.3 of a turn away from where the period puts it. So that confirms nothing.

## Limits
- These are the same pictures as in the parent entry. This says which star changes, not that the change is confirmed.
- "The star itself" means not one of the listed neighbours. An unseen second star closer than about 0.05 arcsec, or a detector fault on the star, would look the same.
- **We loosened our rule before opening.** The first rule asked that planted changes on neighbours be named rightly 8 times in 10 over all places together. They were not: 132 of 312 in a test on 13 similar stars, 51 of 156 in pairs of other steady stars round the 13. By that rule all 13 would be undecided. After the first practice, and before any of the 13 was opened, the rule became: open only places whose own planted changes pass. No planted change was blamed on the wrong star (0 of 288 round 12 of the 13).
- WFI05 11164 is the weakest of the four: the middle of its neighbour is overexposed in 31 % of the pictures.
- **Pictures of 15 September 2026 decided nothing, because our controls failed.** Three of the four stars are in five usable F146 pictures of that night; WFI05 17071 is in none. Steady stars like ours typically seem to differ by 4 to 7 % between the two dates, and 1 in 100 by more than 18 %. So planted changes of 10 and 20 % were recognised too seldom. The other failed control was 19 of Bhosale's claimed stars: 7 had to differ from 29/30 September by more than each star's own line (18 to 26 %), and 4 did (WFI02 19958, WFI05 2196, WFI06 2213, WFI10 17687). This is no verdict on any of the 19. We did not read the four stars there. Bhosale's first entry also found that night worse calibrated.
- We have not looked at the programme's public pictures in other filters (September and October 2026), though some of them cover the four stars.
- **Public VVV light curves (VIRAC2, Ks, 2010 to 2019) decided nothing either, because our controls failed.** We planted changes of 16 to 25 % with periods of 0.3 to 2 days, weakened to 0.80 of their size because VVV blends star and neighbour. They were recognised in 47 of 200 steady stars like WFI05 14214 and in 13 of 200 like WFI05 17071; 160 were needed. So we did not read the two stars there. A second control, on 30 known VIVACE variables, says little: 22 came back and 24 were needed, but for seven of the 8 missed our program leaves out half the listed period (about 0.9945 day, too close to one day), where such a pair of stars shows most clearly, and the eighth has only 20 measurements. We saw this only afterwards. WFI04 27246 has no VIRAC2 source within 1 arcsec.
- VSX has none of the four within 5 arcsec and Gaia DR3 none within 1.5 arcsec. SIMBAD did not answer on 28 December 2026 and is not checked.

## Others who used the same pictures
None of these reports one of the four stars as a variable.

- SkyDex, by pmcao, Anna Cao and Alex Cao (12 to 18 December 2026): `roman-program-1054-bulge-variable-recovery-census`, `roman-program-1054-bulge-rr-lyrae-search`, `roman-program-1054-bulge-cepheid-feasibility-limits`, `roman-program-1054-bulge-eclipsing-binary-template-search`, `roman-program-1054-bulge-new-variable-candidates`, `roman-commissioning-m13-bulge-eclipse-bls-search-limits`, `roman-short-occultation-dip-search-limits`, `roman-bulge-colour-change-search` and `roman-commissioning-galactic-bulge-m13-orion-nulls` (it holds a search for single brightenings and one for small transits).
- A search by pmcao for stars that changed by 0.25 mag or more between 15 and 29/30 September (SkyDex `roman-j174700-285411-microlensing-candidate`, 11 December 2026; also Zenodo 25146629 by Anna, Alex and Phuong Cao, 13 December 2026). It followed its one candidate through the same 35 exposures, and names a search for events of 0.5 to 2 hours within a night that found nothing. None of the 13 stars is in its tables.
- Ten eclipsing binaries by W. C. W. Fung (SkyDex `roman-1054-gc-ebs`, 17 December 2026; Zenodo 25378307, 18 December 2026).
- A sweep by SinatrasC (SkyDex `roman-wfi-bulge-lmc-nir-variables`, 13 December 2026). The bulge star it reports lies in another part of the programme's field, but the sweep also met the known variable VIVACE 403809 (Bhosale's WFI18 1366), which lies in the field used here.
- The Roman GBTDS Commissioning Catalog by Terry et al. (arXiv 2612.19240, 11 December 2026; Zenodo 24993197). Its F146 footprints cover all 13 places. It gives mean brightness per star and no variability; we did not match our stars to it.

## How this was made
Claude (Anthropic) was used, at my direction, to write the analysis code, analyze the data, make the figures, search the literature, and draft this text. I reviewed the text and take responsibility for it. Code is available on request.
