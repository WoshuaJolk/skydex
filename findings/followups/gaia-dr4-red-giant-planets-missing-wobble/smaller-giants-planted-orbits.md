---
parent: gaia-dr4-red-giant-planets-missing-wobble
id: smaller-giants-planted-orbits
title: "57 smaller giants tested against planted orbits: Gaia DR4 can't tell how many of their planets are real"
kind: follow-up
author: Prashanth BN (@praz88)
date: '2026-12-28'
summary: "Same Gaia DR4 data as the parent, tested with orbits planted in quiet giants of like size. The best estimate is that 47 in 100 planets claimed for 57 smaller giants are real (95 % range 29 to 66): can't tell. This does not contradict the parent's 0.31 for 42 of them."
evidence:
- label: Data checked
  value: Gaia DR4 epoch astrometry of the 57 smaller giants (under 21 solar radii) whose claimed planet is marked as the main one in the parent's table, which holds 66 planets of 63 such stars; 51 real companions; and 452 pairs of a claimed star with a quiet giant
- label: Share of claimed planets that are real
  value: 0.47 (95 % range 0.29 to 0.66); the 51 real companions, treated alike, give 0.85 (0.72 to 0.94)
- label: Star by star
  value: 8 clear (score over +3), 6 score against the wobble (under -3), as do 6 of the 51 real companions, 43 undecided; no single planet is refuted
- label: The parent's own scores for the same 57
  value: 0.40 (0.23 to 0.59), can't tell either (worked out after looking)
- label: What the test can notice
  value: with real star noise, 87 of 100 groups at a true share of 0.17, but only 30 of 100 at 0.31
reproduce:
  command: python3 findings/followups/gaia-dr4-red-giant-planets-missing-wobble/code/smaller-giants-planted-orbits/reproduce.py
  files:
  - path: findings/followups/gaia-dr4-red-giant-planets-missing-wobble/code/smaller-giants-planted-orbits/reproduce.py
    label: Recounts the shares and the star counts from the table
  - path: findings/followups/gaia-dr4-red-giant-planets-missing-wobble/code/smaller-giants-planted-orbits/scores.csv
    label: Score of each of the 57 claimed planets and the 51 comparison stars, with the parent's own score beside it
  - path: findings/followups/gaia-dr4-red-giant-planets-missing-wobble/code/smaller-giants-planted-orbits/other-fits.csv
    label: Fits of the 57 planets to the same Gaia positions by others, as far as I found them
  data_inputs: "Gaia DR4 EPOCH_ASTROMETRY (ESA DataLink); orbits and required wobbles from the parent's planets.csv; SB9"
plot:
  mode: scatter
  x_label: 'Expected strength of the signal (transits x (wobble / noise) squared)'
  y_label: 'Score: above 0 speaks for the wobble, below 0 against (cut at -20 and +40)'
  x_log: true
  y_ref: 0
  series:
  - label: Claimed planets of 57 smaller giants
    color: '#e8a33d'
    style: points
    points: [[9.9, -1.0], [116.0, 3.8], [23.6, 0.8], [49.0, -3.5], [16.3, -0.7], [1.6, 0.1], [9.0, -0.7], [14.0, -2.8], [28.9, -2.9], [93.0, -5.2], [51.4, -0.5], [60.9, 1.5], [18.6, 2.5], [74.9, 2.0], [26.4, -2.7], [821.3, 40], [17.9, 4.9], [130.4, 21.1], [317.8, 6.3], [8.8, 2.0], [114.0, 40], [18.8, 0.3], [16.5, -0.5], [1.7, -0.3], [8.7, 1.9], [34.1, -3.7], [45.1, -5.3], [56.5, -2.4], [11.8, 1.7], [10.6, -1.2], [7.6, 1.6], [22.1, -1.4], [70.8, -3.7], [4.9, -0.5], [24.4, -0.5], [55.8, 5.8], [17.5, -1.9], [4.9, 0.9], [51.3, 1.0], [12.5, -0.4], [59.7, -2.2], [8.2, -1.2], [27.3, -2.5], [198.3, -12.9], [50.3, 0.8], [38.2, -2.9], [172.7, 1.2], [95.5, 40], [8.6, -0.2], [5.8, 0.4], [11.5, -1.1], [1.1, -0.0], [51.6, -1.6], [32.2, 0.5], [2.9, 1.7], [28.6, -0.0], [5.3, -0.4]]
  - label: 51 real companions of bright stars
    color: '#2a78d6'
    style: points
    points: [[320.8, 18.8], [61.4, 7.7], [170.1, 27.5], [168.0, 6.0], [55.2, 7.3], [165.7, 39.9], [24.7, 15.1], [84.9, 5.9], [86.2, -3.9], [43.5, 20.5], [30.9, 11.1], [44.4, -4.1], [510.5, 15.0], [47.2, 0.9], [23.9, 36.1], [118.3, 13.9], [84.9, 14.3], [6.0, -0.1], [66.6, 8.9], [324.2, 40], [116.7, 4.0], [251.2, 40], [7.8, -0.7], [140.2, 4.7], [191.4, 12.5], [489.9, 19.5], [130.0, 14.7], [21.4, 2.3], [155.1, -3.2], [62.5, 10.1], [8.6, -1.1], [142.8, 40], [879.4, -20], [328.3, 40], [16.2, 40], [267.2, -9.1], [11.1, 3.5], [178.6, 40], [85.3, -4.1], [1.3, -0.2], [178.0, 40], [417.2, 6.7], [422.3, 0.8], [5.0, -0.3], [480.3, 40], [8.3, 40], [1.4, 0.0], [23.2, 1.6], [126.1, 9.1], [5.1, 29.1], [8.2, -0.2]]
---

## Findings

- **What was done.** Ruturaj Bhosale's entry (24 December 2026) gives the first group count, including 0.31 (68 % range 0.21 to 0.43) for 42 smaller giants, and notes that the smaller giants were not tested with planted orbits. I did that part, for the 57 smaller giants whose claimed planet is marked as the main one in the table. The other nine planets there (75 Cet b and c, 7 CMa b and c, HD 33844 c, HD 102329 b, HD 200964 b and c, nu Oct A b), of six more stars, were not tested. It uses the same Gaia data, so it checks the method and is not independent evidence. I knew the published result before I began; the rules were written before any star's positions were read by me, and the 57 were opened once.
- **Controls.** Published orbits planted in quiet giants of like brightness and size come back (share 0.97), and the same giants without a planted orbit show almost none (0.07). In between the method reads a little high: 0.24 for a true 0.17 and 0.37 for a true 0.31, so 0.47 may lean high too. The 51 real companions give 0.85.
- **Result.** The best estimate for the 57 is that 47 in 100 of the claimed planets are real, and it could be 29 to 66. My rule needed the whole range on one side of 50, so the answer is "can't tell". Stars brighter than G 6 give 0.51 (0.25 to 0.76), the fainter ones 0.45 (0.23 to 0.69). With the parent's own scores the same 57 give 40 in 100 (23 to 59). At a true share of 0.31 my test would call the planets missing in only 30 of 100 groups, so this does not contradict the parent and could rarely have confirmed it.
- **Star by star.** The marks at +3 and -3 are for reading, not part of the rule, and a score past them does not by itself settle a star. Under -3 lie 6 of the 57, but also 6 of the 51 real companions. Over +3 lie 8 of the 57, but also 11 of the 452 pairs with no orbit planted.
- **Size.** All 57 together show 0.57 (95 % range 0.49 to 0.65) of the wobble the velocities require; the real companions show 0.92. This is a mix and not half a wobble in every star: counted after looking, the 8 clear ones alone give 1.02, the other 49 give 0.28. These sizes come from the fits themselves and cannot be worked out from the attached table.
- **Against real companions.** The claimed planets score lower than the 51 (chance 0.9995; the rule asked for 0.975), but only 9 of those are giants. Against these 9 alone, a comparison made after looking, the share is 0.79 (0.43 to 0.97) and the chance is 0.94, so it is not shown against giants.
- **The parent's 18 large giants stayed unopened.** On paper only 1 of the 18 can show a miss by itself, and the group test notices a true share of 0.17 in 39 to 43 of 100 made-up groups, where I asked for 80.

## What this does not show

- No single planet is refuted.
- Not only the parent had fitted these planets to the same positions before me: as far as I found up to 28 December 2026, others had published such fits for 56 of the 57, all but HD 126105 b. The table other-fits.csv lists them planet by planet. Besides the parent's I found no count of these giants as a group.
- Seven of the 8 clear ones, all but HD 126105 b, already had an orbit from this data in ESA's tables of 2 December 2026. For four of the seven, HD 125390, HD 139357, HD 180314 and HIP 97233, ESA's planet paper (arXiv:2612.15775, 9 December 2026) gives orbits from Gaia alone near the published periods (Table C.1). Zhang et al. (arXiv:2612.36627, 22 December 2026) fit velocities, Hipparcos and Gaia together and give HD 1605 c 2,069 days, a tilt of 129 ± 4 degrees and 5.6 ± 0.4 Jupiter masses. They also fit HD 4732 b, HD 94890 b, gam Lib c, iot Dra b and nu Oph b. Two papers had fitted nu Oph b before that: Lammers, Espinoza-Retamal & Winn (arXiv:2612.06296, 3 December 2026; the star is named only inside a figure) and Kalinowski & Albrecht (arXiv:2612.15394, 9 December 2026). Liu, Hu & Zhu (arXiv:2612.39291, 23 December 2026) kept the published orbit of HD 10442 b and fitted its tilt to the Gaia positions; in their figure the tilt stays open over a wide range.
- ESA's paper had also pointed out the small wobble of HIP 65891, which has the lowest score here. ESA's own Gaia DR4 tables of fits tied to published velocities cover 51 of the 57 stars, 49 of them at a period within 6 % of the claimed one (HD 11977 and HIP 8541 are fitted at other periods). A third ESA table (gaiadr4.rv_combined_orbital_solutions) fits velocities and positions together, a different fit, and holds 11 of the 57: 11 Com, 18 Del, 6 Lyn, 81 Cet, HD 5608, HD 104985, HD 120084, HD 139357, HD 180314, HD 192699 and HD 210702. ESA's general tables also give a drift with no orbit for eight of the 57: HD 126105, HD 1605, HD 95089, HIP 74890 and HIP 8541 in the main one, HD 120084, HD 59686 and nu Oph in the supplementary one. Sean Russell's audits (first public on 7 December 2026; version 1.1.0 of 9 December is linked here) go through the velocity-tied rows: 41 of the 57 in the single-planet table (doi:10.5281/zenodo.25017552) and the other ten in the multi-planet table (doi:10.5281/zenodo.25017464).
- Richard Atkinson's Skydex entry gaia-dr4-known-planet-hosts-census (15 December 2026) fits five of the six stars that ESA's tables lack and gives 95 % upper limits on their planets' masses: HD 112987 b (10.25 Jupiter masses), HD 125136 b (2.84), HIP 18606 b (1.12), HIP 63242 b (11.44) and gam Psc b (3.14).
- Public fits outside papers: MV2, Munim Inc. (doi:10.5281/zenodo.24857870 and github.com/munimtechnologies/gaia-dr4-planet-yield, 5 and 8 December 2026) fitted the published orbits of 12 of the 57 (HD 94890 b together with the star's planet c, and only c was graded); its authors call the whole set UNVALIDATED, because a control failed, and claim no mass. A screen of 1,274 stars (github.com/phillippro/Gaia-DR4, 25 December 2026) fits velocities and Gaia together for 25 of the 57, 21 of them near the claimed period; for HIP 65891 the orbit makes the Gaia fit worse there too. A study of tau Ceti in the same place (26 December 2026) fits the published orbits of 4 UMa b, 91 Aqr b and HD 203387 b as a check; none of the three clearly predicts the positions better. Jack Wallner (doi:10.5281/zenodo.24774007, 3 December 2026) fitted the published orbit of gam Cep b: not detected by the rule set there, whose calibration check failed. Finnegan Norris (github.com/12fn/hr8799-gaia-dr4-companion-test, 20 December 2026) used HD 139357 b and HIP 97233 b as controls, and both passed. github.com/TheWingTheWong/wobble (7 December 2026) refits ESA's four: it agrees for three and marks HD 139357 as a trend. For those three (HD 125390, HD 180314, HIP 97233) Hendrik Baacke (doi:10.5281/zenodo.25721739, 28 December 2026) finds ESA's orbit in no conflict with the star's motion since Hipparcos.
- Three searches of the same positions include stars of the 57 without fitting the claimed planet, so they are not in the table. One looks for a single orbit of 5 to 50 years in Hipparcos and Gaia (github.com/phillippro/Gaia-DR4, HipDR4, 23 December 2026): HD 120084, HD 1605, HD 59686, HD 95089, HIP 8541 and HIP 74890 stay unresolved there, and HD 126105 falls outside its range. Joseph Reilly's search of 20,464 stars (doi:10.5281/zenodo.24798450, 3 December 2026) includes 16 of the 57 and finds a signal in five (gam Cep, iot Dra, nu Oph, omi UMa, eps Tau), none near the claimed period. The third is Arman Ghavami's search within 50 parsecs (doi:10.5281/zenodo.25138179, 13 December 2026), which reports no orbit for HD 167042, HD 29399 and HIP 18606.
- Two more searches of the same positions hold many of these stars, but neither names a result for any of them, as far as I found up to 28 December 2026. Shawn Pereira (doi:10.5281/zenodo.25696695, 27 December 2026) searched Gaia and velocities together; ten of the 57 are in the star lists, and by its own description known planets were fitted and removed first. Judah Van Zandt's blind search (github.com/jvanzand/dr4_sensitivity, branch completeness-maps, 9 December 2026) looks for any orbit first and compares it with the published one afterwards. It covers 722 known companions of 584 stars: 137 found as orbits, 93 as a drift, 492 missed. A first run of 2 December covered 357 systems and found 95 of their known companions. Of the 57, 49 are in its star list, HD 126105 among them. Its picture marks each companion as found or missed without naming it, and a miss in a blind search is no evidence against a weak planet.
- A ledger of sealed predictions (github.com/zakhardavydov/fidelity-ledger, 18 December 2026) holds an orbit of HD 59686 A of at least 2,000 days (best value 6,000) from Gaia positions and velocities, marked as a stellar partner. It is not the claimed planet of 299 days.
- The four in ESA's paper may be brown dwarfs: its Table C.1 gives them 21.9, 17.0, 30.9 and 34.0 Jupiter masses, above the usual line of 13. Without the four the share is 0.38 (0.20 to 0.58), still "can't tell". This was counted after looking. Wentao Li's entry on Skydex (24 December 2026) also lists HD 125390, HD 180314 and HIP 97233 as that heavy.
- Which stars count as clear depends on whether a star's path may bend, which my fits allowed for 12 of the 57 (marked in scores.csv). A second check of this work, also made with Claude and after looking, fitted all 57 both ways; I did not repeat it. With straight paths HD 126105 b falls from +4.9 to +0.3, while HD 120084 b (+12.8), HD 95089 c (+6.9) and HIP 8541 b (+12.7) pass +3, which makes 10 clear ones and not 8. The group share hardly moves: 0.47 (0.30 to 0.65) with all paths straight, 0.46 (0.28 to 0.65) with all allowed to bend.
- Another of the 8, HD 126105, may have a further outer companion (Joshua Wolk on Skydex, 15 December 2026).
- Teklu, Han & Tal-Or (doi:10.5281/zenodo.20555743) have new velocities for three of the 57: mu Leo, a likely refutation in the record's description (the poster itself says only "partial or poor agreement") and undecided here (score +1.7), and HD 111591 and HD 11755, ambiguous there. Without mu Leo the share is 0.46 (0.28 to 0.65).
- 18 Del b, HD 1605 c and HD 120084 b score higher here than in the parent's table, and these three make the whole step from 0.40 to 0.47. The last two have orbits longer than Gaia's watch. Siam Siraji (hd-22781-b-and-six-gaia-dr4-true-masses on Skydex, 15 December 2026) also saw a strong signal for HD 1605 c; it failed a check there, so it is not in that entry's main list and is kept as a provisional candidate.
- New velocities of the six lowest (HIP 65891, HD 29399, HD 111591, HD 69123, HD 222076, 6 Lyn), or Gaia's next release, could decide more.

Claude (Anthropic) was used, at my direction, for the analysis and to draft this text. Licence CC BY 4.0.
