# Partners without light on round orbits of weeks: files

Run `uv run --with numpy python verify.py` to recount the planted test, the shares, the period steps, the orbit ratios, the list, the period test and the TESS eclipse count. Nothing to download. Numbers that need data not attached here are marked "not in the tables". `make_figure.py` draws the figure (needs `matplotlib` and `pillow` too).

- `white_dwarf_partners.csv`: the 180 candidates (12-100 days, eccentricity below 0.1).
- `orbits_round.csv`: 3,205 orbits with eccentricity below 0.15, 8-100 days, smallest partner mass 0.45-0.8 Suns, with the evidence of each analysis.
- `orbits_stretched_1.csv` (12-35 days), `orbits_stretched_2.csv` (35-100 days): 9,296 stretched orbits.
- `planted_first.csv`, `planted_second.csv`, `planted_blind_light.csv`, `planted_positions.csv`: planted pairs for each measure. One line is one real stretched pair (`ordinary_`) and its dark twin (`dark_`), with the evidence and the measured radius of both.
- `gaia_tables_ordinary.csv`: Gaia's own light ratio and white dwarf mark for 146 round pairs with ordinary light (first analysis, chance of a dark partner below 0.2, 12-100 days, orbit ratio known to 0.08).
- `period_test.csv`: the wrong-period test for 60 dark stars drawn at random before the test. `chi2_gain_over_other`: how much worse the best other period (0.3-200 days) fits Gaia's single velocities than the published one.
- `eclipse_count_tess.csv`: the TESS eclipse count, one line per star (see "Eclipse counts").
- `orbits_per_period.csv`: number of orbits of any shape in each period step, for each analysis (A first, B second, C blind).

## Sample
Gaia DR4 single-lined velocity orbits (alone or combined with positions), BP-RP 0.8-1.7, G brighter than 13.5, star of 0.6-2 solar radii and 0.6-1.7 solar masses (Gaia FLAME), velocity amplitude above 10 times its error, period error below 1 %, clean 2MASS match. The three analyses made these cuts separately, so their star counts differ a little. The tables use one period, shape and mass per star, so up to two stars fall on the other side of a limit.

"Smallest partner mass" is the mass if the orbit is seen edge-on. The true mass is larger, and known only where Gaia's positions give the tilt.

## The three analyses
All use the same Gaia and 2MASS data, so they test the method, not the data.
1. **First:** one light index from absolute brightness, G-Ks, J-Ks and Ks-W1 at fixed BP-RP. What an ordinary partner adds was learned from stretched orbits. The place of the dark group was fitted to the round stars themselves.
2. **Second:** made to test the first, with its own index, trained only on single stars and stretched pairs.
3. **Blind:** made without seeing the first two, from the question alone. Colour excess in G-Ks, brightness for stars that have not evolved, and the size of the orbit on the sky where Gaia gives one. Only orbits of 16-100 days and partners above 0.45 Suns.

## Planted test and correction
The share of dark partners first came out as 45, 58 and 66 % (first, second, blind), with a very steep fall with the radius of the star. Two things made part of that fall:
- The comparison stars were not matched in radius. A large, evolved single star is brighter than a small one of the same colour, and so looks like a star with a shining partner.
- Gaia's radius comes from brightness, partner included. The light of an ordinary partner makes the radius 8 to 9 % larger (median), which moves ordinary pairs to the "large" side.

**Planted pairs.** For every real stretched pair we computed the light of a main-sequence partner of its mass (Pecaut & Mamajek table), took it away, and looked for a real single star that matches what is left. That star is the dark twin. Each twin and each pair went through the same measure as the real stars. We then mixed them with one dark share for all sizes and counted. `verify.py` prints the answer for a share of 60 %.

**Correction.** Each star is compared only with planted pairs of the same step of measured radius (0.6-1.05, 1.05-1.2, 1.2-2.01 Suns). Then the pairs counted as ordinary are moved to the radius their star has without the partner's light. Matching colour and distance too, or a partner light 1.5 times stronger, moves the shares by at most about 5 points (not in the tables).

The blind analysis' light and position evidence are shown separately on the page. Before the correction it had combined them.

## Columns
`star_mass`, `star_radius`: from Gaia FLAME, in Suns, as measured. `partner_min_mass`, `partner_mass`: smallest and, where known, true partner mass in Suns. `chance_dark`: chance of a partner without light, all corrected evidence together. `A_lnLR`, `C_lnLR_light`, `C_lnLR_position`: ln(likelihood without light / with ordinary light) before the correction, first and blind analysis. `B_index`: light index of the second analysis, larger = more extra light. `A_p_dark`: chance in the first analysis before the correction; it only sorts the groups of the position test. `orbit_ratio`: size of the orbit on the sky divided by the size from velocities; 1 = the partner gives no light. `orbit_ratio_if_ordinary`: value for one ordinary star of that mass; `orbit_ratio_if_two`: for two of half the mass each. `gaia_light_ratio` (`_low`, `_high`): light of the partner divided by light of the star, from Gaia's table `nss_masses`. `gaia_white_dwarf_mark`: 1 = Gaia calls the partner a white dwarf candidate, 0 = it does not (table `nss_orbital_alternative_validation_criteria_k1_a0`). Empty = not measured.

## The candidate list
`A_p_dark` above 0.8 gives 191 stars. Five were removed because the second or the blind analysis finds ordinary light more likely (2013271383199581184, 2015269230187016448, 2217280135035676800, 3470182770276719360, 921609654265587968). Two more were removed because of a possible dip: 6652318099949931776 (one 3 % dip in TESS) and 4944283514122581632 (in the eclipse candidate table of S. A. A. Elbehidy, Zenodo 25501289). Four more fall below even odds after the correction (2263837752319379456, 1966486927221855360, 3583107910143681536, 1848401371258951296). 180 are left.

- `chance_dark` uses the mean of the light evidence plus the evidence from positions. By these chances 5 of the 180 are wrong, 3 of them among the 15 stars above 1.2 solar radii. By one analysis alone it is 5 to 9.
- The list is not complete: 23 more round orbits have a corrected chance of at least 0.8.
- For three listed stars Gaia's own light ratio has a lower limit above 0.03: 4543563683883031040, 5353814864933399040 and 4810752259336323968.
- 6701356795283141376 has a third body on an orbit of 1,878 days, listed in the Skydex entry tyc-4192-01243-1 (Advait Paliwal, @advaitpaliwal).
- 6307363571022853248 has the far-ultraviolet light of a white dwarf and a corrected chance of 0.88. The first analysis left it undecided, so it is not in the list.
- Stars at 8-12 days are left out: few partners are dark there, so mistakes weigh more.

## Periods
Per factor of ten in period, dark partners are 3.7, 3.9 and 3.3 times as common at 16-25 days as at 25-50 days (each +- 0.9 to 1.0), ordinary pairs on round orbits 2.0, 2.0 and 2.2 times (+- 0.2 to 0.3), pairs of any shape 1.05 times. The difference between dark and ordinary round pairs is not significant, and from 10 days both are about 4 times as common, so the page makes no claim about periods.

## Checks not on the page
- By smallest partner mass between 0.45 and 0.8 Suns the corrected share shows no clear trend.
- Stretched orbits: the blind analysis with light only gives 1.0 +- 0.3 % for smallest masses below 0.75 Suns and 36 +- 8 % for 0.75-0.8 (392 stars). The second number is wrong: 67 of those pairs have a size of the orbit on the sky good to 0.05, and only 2 reach 0.94 of the size from velocities (median 0.68; 1 = dark). Most of these pairs give an evidence near zero, so this light measure cannot tell the two kinds apart at such masses. Among the round stars of the main table 18 of 320 are that heavy; without them the shares are 53, 56 and 63 %, from positions 57 %. The other measures use stretched pairs as the model of an ordinary pair, so they cannot give a share for them.
- Far-ultraviolet light (not in the tables): GALEX source within 2 arcseconds, detected at 3 sigma, absolute far-ultraviolet magnitude below 12 after dust correction, star with dust-corrected BP-RP above 0.75, periods 12-100 days. Found for 5 of 479 pairs with eccentricity below 0.1, 0 of 84 at 0.10-0.15 and 3 of 1,599 above 0.15. "Covered" means a GALEX source of any colour within 5 arcseconds in an image with far-ultraviolet exposure.
- The three stretched pairs with such light: 4919007081829398400 (53.3 days, eccentricity 0.594 +- 0.017), 3575407239942346368 (61.4 days, 0.25 +- 0.06), 4772885864852238336 (21.0 days, 0.445 +- 0.026). The first analysis finds ordinary light in all three (`A_lnLR` -3.4, -4.7, -4.2); the blind one agrees for the first two and is undecided for the third. For the second star the GAMS catalogue has an orbit from positions with the same period: its size is 0.62 +- 0.04 of the size from velocities (not in the tables), so the partner on that orbit shines and the ultraviolet source should be something else. Gaia DR3 lists no other source within 8 arcseconds of any of the three; a faint one very close to the star could be missed. That star is also in the table `other_masses.csv` of our Skydex entry gaia-dr4-spin-white-dwarf-age, which left it out of its result.
- Position test: 1.007 +- 0.003 for all 92 dark stars, weighted (plain mean 1.014 +- 0.008, median 1.018). One star has 0.449; its partner shines, and it is not in the list. The 77 listed stars give 1.016 +- 0.004. Partners of 0.05-0.2 Suns, which give almost no light, have 0.995 +- 0.003 (not in the tables), so the zero point is good to about 0.02, not to the small errors above.
- Gaia's light ratio (median 0.00 for 150 candidates, 0.07 for 146 ordinary round pairs) compares the orbit on the sky with the velocity orbit, as our position test does. Gaia's white dwarf mark (39 of 41 judged candidates, 0 of 19 ordinary pairs) rests on the brightness of the star against single stars of the same colour and on the partner mass from the orbit on the sky (Gaia Collaboration, Segransan et al. 2026, arXiv:2612.06171), so it overlaps our light test. Neither is independent evidence.
- The GAMS catalogue holds 158 of the 180 with the same period. Its own colour excess, from other colours, agrees: 79 % of 146 listed stars have none, against 4 % of 246 round pairs with ordinary light (not in the tables).
- Eclipses by Appointment (Michelle Morawski, @Snowstar38; 4,934 eclipsing systems) contains one listed star, the known eclipsed white dwarf TOI-5761. It contains 18 of the 928 round pairs that we call ordinary (chance below 0.2, not in the tables).
- Metals: among stars within 0.25 dex of the Sun the share is 56 +- 6, 61 +- 7 and 69 +- 10 %, from positions 57 +- 9 % (not in the tables).
- Type of orbit (not in the tables): velocities only 41 +- 5, 45 +- 6 and 51 +- 8 %; combined with positions 63 +- 6, 68 +- 6 and 70 +- 8 %, from positions 56 +- 5 %. A dark partner moves the light centre more, so Gaia finds such an orbit on the sky more easily.
- Precision (not in the tables): for a velocity amplitude of 10-20 times its error the fall with star size is 37 +- 16, 10 +- 18 and 5 +- 21 points, from positions 41 +- 30. For 20-40 times it is 33 to 78 points.
- Weaker orbits, 5-10 times (second analysis, not in the tables): 21 +- 9 % of 60 stars with eccentricity below 0.1 are dark, against 27 to 33 % for better orbits. Their eccentricities are uncertain by about 0.10.
- Gaia's spectroscopic log g cannot test the trend with radius: the median radii of its steps differ too little.

## Eclipse counts
Made on 2026-12-23 and 24, before the light test. Class: periods of 12-100 days, smallest partner mass 0.45-0.65 Suns; round = eccentricity below 0.05, or below 0.1 and within 2 sigma of 0; stretched = above 0.15. The number expected if every partner is ordinary comes from the geometry of each orbit and the times that were observed.

| Count | Round: seen / expected | Stretched: seen / expected | Ratio |
|---|---|---|---|
| TESS, automatic rule | 83.2 / 51.9 (1,104 stars) | 82.5 / 49.9 (855 stars) | 0.97 +- 0.17 |
| TESS, the same flags judged by eye | 40 / 51.9 | 62 / 49.9 | 0.62 +- 0.13 |
| Gaia's brightness visits (not in the tables) | 23.8 / 40.0 (1,280 stars) | 135.4 / 106.9 (4,906 stars) | 0.47 +- 0.12 |

- False flags, estimated from shifted times, are subtracted in the automatic counts. The automatic TESS rule still finds 1.6 times more eclipses than geometry allows in both groups, so false ones remain; they pull the ratio towards 1.
- Fixed in advance for TESS: the dip rule, the class, an expected ratio of 0.50 +- 0.12, "confirmed" below 0.75, "the Gaia result was a fluke or a fault" above 0.85. The outcome was the second.
- Judging by eye was decided after a first automatic result (0.83 +- 0.14 on 73 % of the data, false flags not subtracted). The sheets did not show which group a star belongs to. With all doubtful sheets kept the ratio is 0.68 +- 0.13. In the first 73 % of the data it was 0.47 +- 0.12, in the rest 1.02 +- 0.35.
- For Gaia's visits the dip rule was fixed before any count, the mass range after a first look at other masses. With stretched stars from all files the ratio is 0.54 +- 0.13. 1,104 of the 1,280 round stars are also in the TESS count, so luck in their tilts is shared.
- What the shares on the page predict: `verify.py` weights the chance of a dark partner of each round star by its chance to eclipse. The mean is 0.24 for the 659 stars that are in our tables, a ratio of 0.76. The first and second analysis alone, with steps of period, give 0.73 to 0.78 for the stars they cover or for all 1,104, positions alone 0.75 for all at 16-100 days, the blind analysis 0.63 for its 387 stars there (not in the tables). So the automatic count is 1.3 sigma above the prediction; a share of one half for every star of the class would be 2.8 sigma away. This prediction was worked out on 2026-12-26, after the counts.
- Cut down to the round orbits of the page's main table (16-100 days, eccentricity below 0.05, BP-RP 0.8-1.7), the automatic ratio is 0.60 +- 0.24 and the predicted one 0.55. This rests on about 9 eclipses and was looked at after the fact, so the page does not use it (not in the tables).

Columns of `eclipse_count_tess.csv`: `round` 1 or 0; `eclipses_expected` chance of a visible eclipse at the times observed; `flagged` automatic rule; `false_flags_expected` share of four shifted sets of times that were flagged; `eclipse_by_eye` flagged and judged an eclipse.

## Older lists
Garbutt et al. 2024 took their 206 systems from the lists of Parsons et al. 2016, Rebassa-Mansergas et al. 2017 and Ren et al. 2020. We compared the listed stars with these three lists by position (5 arcseconds, with proper motion). One is there: 4790614940094627328 = TYC 7592-466-1 (Ren et al. 2020). The same comparison finds about 240 matches among all 358,902 stars we looked at, so it works. The copy of the Ren list we got (mirror vizier.china-vo.org) had lost the minus signs of its declinations; we took the sign from the Gaia numbers. The table of Garbutt et al. 2026 was not available to us.
