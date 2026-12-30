# Webb looks at the moving stars of this page

`python3 recount.py` works out the numbers of the follow-up from the files here (plain Python, no packages). "The page" is `roman-hst-cosmos-faint-proper-motion-candidates` (@pmcao, Anna Cao, Alex Cao). All motions are in thousandths of an arcsecond a year (mas/yr), RA along the sky.

## How the places were measured
Webb's places come from the source lists of programs 1727 (COSMOS-Web) and 1837 (PRIMER) at 1.15, 1.5 and 2.8 micrometers. The nearest 15 to 60 small galaxies within 60 arcsec tie each Webb picture to Hubble's list, as on the page. Each color counts once: first the mean of its pictures, then the mean of the colors.

## Test 1: Webb to Roman
- The motion between Webb (2023/2024) and Roman (2026) is compared with the listed one and with standing still. Hubble's place of the star cancels.
- Error per axis: 8.5, 7.7 or 7.4 thousandths of an arcsecond with one, two or three colors, divided by the years between, plus the page's own error (1 mas/yr in the wide channel).
- c1 is the squared distance from the listed motion, c0 from standing still, both in units of the error. **Moves as listed:** c1 below 11.8 and c0 at least 9 larger. **Stands still:** the other way round. Everything else: **cannot tell**.
- The limits were set with one half of the catalog's other stars (`part` = practice) and tried once on the other half (exam). The 76 stars of the page's table and the rest of its classes WD, FAST and UCD came last (asked).

| Mark, fixed beforehand | Asked | Result |
|---|---|---|
| exam stars listed with 11 or more (214) | at least 80 in 100 move as listed, at most 4 stand still | 93.9 and 0.9 |
| exam stars of F814W 23 or fainter, listed with 8 or more (24) | at least 50 and at most 5 | 91.7 and 0 |
| made-up wrong pairs that pass (standing stars, given the motion of a moving one) | at most 2.5 in 100 | 2.3 |
| slope against Gaia DR3, RA and Dec (153 stars) | 0.9 to 1.1 | 0.999 and 1.006 |

For the ten unverified stars that move, a standing star would pass this test in 1 to 5 of 100 cases (`recount.py`, section 3 has the number for each). That comes from 139 standing stars, most of them brighter than the ten. For the 35 fainter than F814W = 22 it is 0 to 11 in 100. Either way fewer than one of all 16 would pass if all stood still.

**A badly measured center** (the page's worry about small galaxies) can't imitate a steady motion. If Hubble's center is wrong, Webb to Roman shows none; if Roman's is wrong, it shows 6.3 to 6.4 times the listed motion, because 22.6 years shrink to 3.6. Both fail the test for all ten.

**Webb's own flag for extended sources doesn't help with that worry.** It calls all ten and all 34 candidates point-like, but it also caught none of ten galaxies, known by their spectra (Hasinger and others 2018), that Hubble's list calls stars and that look about as small as these. (This check came last and isn't in `recount.py`.)

We also tried to tell white dwarfs by Webb's colors. That missed its own mark: one of two known white dwarfs was called an ordinary star. So nothing is said about kinds.

## Test 2: the place of 2004
Only for stars that moved at least 0.25 arcsec. Asked in this order:
1. **Star left behind:** Webb has a source within 0.10 arcsec of the place of 2004.
2. **At Roman's place:** the old place is empty, but the source is more than 1.09 times as far along as it should be.
3. **On its way:** a source within 0.06 arcsec of the expected place.
4. **Open:** the rest.

This test was made later, for the list of 658 stars named below, when the answers of test 1 were known. Its limits were set with the practice and exam stars, not with the 76. Of 44 made-up close pairs (two sources 0.25 to 0.65 arcsec apart that both stand still) 36 were called "star left behind", one "on its way". So if none of 27 candidates left a star behind, at most about 13 in 100 can be wrong pairs (95%): 1 in 8. For 590 stars of the catalog it is 1 in 160. Ten more have no Webb source near either place, probably because they lie at the edge of a picture; we didn't look. The 128 stars brighter than F814W = 17.5 were left out. Most of the 44 pairs are faint, but only 169 of the 590 stars are fainter than F814W = 22, so for bright stars the number is less sure. No Webb source lies closer than 0.158 arcsec to any of the 590 old places.

## The three fast candidates that we count by judgment
| Star | from the expected place | from the place of 2004 |
|---|--:|--:|
| J100000.94+023101.1 | 0.089 | 0.233 (a source two magnitudes fainter; the star itself is 2.1 away) |
| J100012.68+021143.6 | 0.061 | nothing within 1 |
| J100022.54+021635.8 | 0.063 | 0.938 (the star itself) |

All numbers in arcseconds. Their listed motions are off by 2.4 to 4.0 mas/yr in at least one direction, and in 19 to 20 years that adds up to the 0.06 to 0.09. So we count them as moving. That was decided after the look. Brian Jordan's list has two of them, with motions that put J100000.94+023101.1 and J100022.54+021635.8 within 0.03 arcsec of Webb's place: on their way by the same rule. J100012.68+021143.6 isn't in that list. Its closest color misses the limit by 0.001.

## Eight stars of the catalog that Webb puts at Roman's place
None of them is among the 76. They look as if they had stopped between Webb and Roman. Gaia DR4 has four of them. For three (J095912.24+021051.0, J095936.39+015330.6, J095953.36+015903.1) it agrees with the page, so there Webb's place is off. For the fourth, J095956.78+023508.3, it gives (0.08, -4.68), but the page lists (-12.51, -0.19); its Gaia DR3 value in the page's catalog says the same. The star is bright (F814W 17.5). The other four:
- **J095928.38+021637.3 and J095934.61+021838.8: the page's motion may be off.** The page has (+1.1, -12.3) and (-10.4, -9.7), Webb (-0.8, -15.1) and (-12.4, -11.4), Brian Jordan's list (-2.3, -15.8) and (-13.1, -11.1). With that list's motions both pass our second test.
- J100026.52+020055.4 and J100112.62+015044.9: we can't say what is off.

## New motions
- **Not a replacement for the catalog.** For 57 of the 2,408 stars of the default channel, Webb and the page differ by more than 2 mas/yr. Gaia DR3 has 22 of them and is closer to the page for 21. Gaia's 22 are all brighter than F814W = 20.2, so for faint stars this is only likely. `color_spread` above 1 marks only 19 of the 57. The largest difference, 15 for J100011.97+022930.8, is surely a mistake on Webb's side.
- `webb_pmra` and `webb_pmdec` in `stars.csv` (`hubble_to_webb_` in `catalog.csv`) run from Hubble's place, on the day of its picture, to Webb's. `color_spread` says how far the colors lie apart; be careful where it is large.
- Webb minus page, stars of the default channel fainter than F814W = 18: between -0.07 and +0.02 in all ranges of brightness, scatter about 0.4. For brighter ones there is a small shift in RA: -0.08 +- 0.05 from 17.5 to 18, -0.18 +- 0.06 from 16.5 to 17.5. Webb minus Gaia DR3 for 330 stars of F814W 17.5 to 19: +0.02 +- 0.04 and -0.07 +- 0.04.
- Both the page's motions and these start from Hubble's place, which is the larger error for faint stars. So the page's errors for the default channel hold here, too.
- Five of the ten fast stars are also in the list of 658 stars by Brian Jordan (`hst-roman-22yr-cosmos-proper-motions-halo-wds-bds`), which ties fast stars to nearby galaxies, too. That list differs from Webb by 0.9 per axis there, the page by 2.4.

## The page's own rules for candidates
The last change of the page's rules (A9) asks for one independent date: COSMOS2020 on the track, for stars that moved 0.3 arcsec or more, or a second Hubble visit. All ten moved less than 0.3 and have no second visit. Rule 4 names JWST (Webb) among the possible dates for fast stars. So a third way for Webb would be a new change of the rules, and only the authors can make it. `known_check` on the page says that objects with any Gaia source are listed as known; that is why we leave out J100059.14+020647.5 (Gaia DR3 3836069591114176000).

## Files
- `stars.csv`: the 76 stars of the page's table. 31 of them are also in the list of 658 (`name_in_list_of_658`, with its motion).
- `catalog.csv`: the 2,431 stars of the catalog and the wide channel that are on a Webb picture; 2,418 have a new motion. `expected_place_arcsec` and `old_place_arcsec` are the distances of the closest Webb source, `along` is 1 at the expected place.
- `measurements.json`: every Webb picture of the 76 stars and of the 44 close pairs. First test: color, year, program, number of galaxies, place minus Hubble's (thousandths of an arcsecond, RA and Dec). Second test: color, year, program, distance from the expected place, from the old place (arcseconds), place minus Hubble's.
- `gaia-dr4.csv`: seven stars from ESA's archive, asked on 30 December 2026.
- The programs that measured the places are the same as in the follow-up `webb-fourth-look` on the page of the 658 stars: `load.py`, `acs.py`, `webb.py`, `place.py`.

## Sources
Webb: NASA, ESA, CSA, STScI, programs 1727 and 1837. Hubble's list: Leauthaud and others 2007. Spectra: Hasinger and others 2018 (DEIMOS 10K). Gaia DR3 and DR4 (ESA). The two Skydex tables, under CC BY 4.0.
