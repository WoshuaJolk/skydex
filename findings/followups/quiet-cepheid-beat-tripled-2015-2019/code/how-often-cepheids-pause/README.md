# How often Cepheids pause: the files

| File | What it holds |
|---|---|
| `check.py` | counts the numbers of the page again (plain Python 3, no packages, about ten seconds): `python3 check.py` |
| `stars.csv` | 3,245 overtone Cepheids of the count and 500 ground-tone Cepheids for comparison: beat in days, middle brightness in OGLE's light (I) and Gaia's (G) |
| `years-ogle-2001-2009.csv`, `years-ogle-2010-2019.csv`, `years-gaia.csv` | overtone stars, one line a star, one column a year (`O2005`: OGLE in 2005, `G2017`: Gaia in 2017) |
| `years-control.csv` | the same for the ground-tone Cepheids |
| `years-macho-red.csv`, `years-macho-blue.csv` | the 1990s: MACHO's years 1993 to 1999 in red and in blue light, 1,806 counted stars and 4 left out |
| `sleepers-1993-1999.csv` | the sleepers in MACHO's light, year by year |
| `sleepers.csv` | the 20 stars the first rule calls asleep, year by year, by both rules ("frozen" is the rule fixed before the count), with ATLAS's years for five of them. Magnitudes of OGLE's light |

A cell holds height / error / spread in millionths of a magnitude of the telescope's own light. Height: one wave fitted to the year, full height, its period free within a third of a turn over the year. Spread: how far the light of that year scatters in all, put as the height of a wave. Years with fewer than 25 nights (Gaia: 8 visits) or a gap of more than 0.15 of the beat (Gaia: 0.35) are left out. `LMC-3588` stands for OGLE-LMC-CEP-3588.

## The rule
1. Gaia's heights are divided by 1.46 to bring them to OGLE's light. Gaia's years count only if its mean light fits OGLE's within 0.4 magnitudes of the usual difference.
2. R is the star's full height, at least 0.04 magnitudes.
3. A year is good if its error is at most R/12.
4. A good year is asleep if its height plus two errors is at most R/3, and the light spreads at most half as much as in the star's strong years.
5. A star is left out if in a year watched by both telescopes one says asleep and the other sees more than half of R.

**First rule, fixed before the count:** R is the second strongest of all usable years. **Repaired rule, made after the count:** R is the second strongest of the good years, repeated until R stays.

**Ranges:** whole stars are drawn again with all their years (95 of 100 draws lie inside). They move a little from drawing to drawing, so the page rounds them. Our plan said not to join OGLE's and Gaia's years, because the rule is stricter with Gaia's fewer visits. We joined them only to see how wide the answer is.

## The 1990s in MACHO's light
The repaired rule was fixed in a plan of its own on 1 January 2027, before the light of these stars was loaded, and counted once. (Our loading program had skipped half of the entries. We repaired that before any light of the count was measured.) In the two MACHO tables a cell holds height / error / spread in hundred-thousandths of a magnitude, already brought to OGLE's light (usual ratios 1.164 for red, 1.698 for blue, from the practice stars). `full_height` and `usual_spread` are in millionths: the star's full height from all telescopes and the middle spread of its strong years.

**What is unchanged:** every mark of the repaired rule (25 nights, gap 0.15, R/12, R/3, half the spread). **What had to be added for MACHO,** also fixed before the count: the two ratios; a year counts if at least one color is good, and is asleep if every good color is; which entry is the star; what happens to stars that never beat in MACHO's light.

MACHO's table has several entries near some stars. Entries count only if their brightness fits OGLE's within 0.4 magnitudes. Of several that fit, those with a strong beat are taken, because a wrong entry can only look asleep, never awake. Eight stars never reach half of their full height in MACHO's light, so their beat can't prove that the entry is the star. Four of them have a neighbor of like brightness (within 1 magnitude) within 5 arcseconds in Gaia's list. They are left out (`use` says so): OGLE-LMC-CEP-1775, 3371, OGLE-SMC-CEP-1055, 2305. The other four count, among them OGLE-LMC-CEP-3588.

**Is MACHO's entry OGLE-LMC-CEP-3588?** It lies 0.5 arcseconds from OGLE's place. Its red brightness is within 0.05 magnitudes of what OGLE's foretells. Its color is 0.14 magnitudes bluer than foretold, as much as the bluest of ten other Cepheids in that field. The two other entries within 3 arcseconds are more than 3 magnitudes fainter, and so are all of Gaia's stars within 5 arcseconds. To press the beat down to 7 percent, a steady neighbor would have to be 13 times as bright as the star, and then the brightness wouldn't fit. The light follows no other rhythm between 0.2 and 20 days either: no wave there has more than 6 percent of the full height.

Tests before the count: of 300 sleeps planted in one year 95 percent were found (90 needed), in all seven years 86 percent (80 needed). None of 11,317 full and 11,317 half beats was called asleep, and no ground-tone Cepheid in 1,781 good years. A beat cut to a quarter is found in 257 of 300, one cut to 30 percent in 163.

"Fits" was fixed as a share between 1 in 2,100 and 1 in 525. Would it come out anyway? At the true share of 1 in 1,050 in 73 of 100 cases, at half of it in 39, at a quarter in 15, at twice the share in about half.

(Another way to work it out, from the later sleepers of all stars, gives 77, 42, 16 and 51.)

Three other agents counted again with programs of their own, from a table of all years: 7 of 11,511 and twice 7 of 11,504. One of them also counted from the tables here, working out the full heights again: 7 of 11,492. All found the same seven years. The small differences come from rounding and from one star that our program leaves out.

| Other settings for the 1990s (not planned) | Share |
|---|--:|
| as on the page | 1 in 1,642 |
| asleep means at most half, at most a quarter of the full height | 1 in 1,045, 1 in 2,298 |
| MACHO's heights 15 percent lower, 15 percent higher | 1 in 888, 1 in 1,915 |
| blue light alone, red light alone | 1 in 1,226, 1 in 2,596 |
| at least 40 nights and a gap of at most 0.10 | 1 in 2,644 |
| errors up to R/8, up to R/16 | 1 in 1,663, 1 in 1,611 |
| the four stars left out are counted by the rule like all others | 1 in 1,280 |

For the middle star MACHO's heights are 1 percent higher than OGLE's of later years, and for nine in ten stars between 11 percent lower and 8 percent higher.

## Other settings (repaired rule, all years joined; not planned)

| Setting | Share |
|---|--:|
| as on the page | 1 in 1,050 |
| asleep means at most half of the full height | 1 in 550 |
| at most a quarter | 1 in 2,430 |
| without OGLE-SMC-CEP-2046 | 1 in 1,360 |
| every star counts the same, however many years it has | 1 in 950 |
| Gaia's heights divided by 1.3, by 1.65 | 1 in 1,020, 1 in 1,020 |
| errors up to R/8 | 1 in 1,055 |
| full height from the strongest, the third strongest good year | 1 in 850, 1 in 2,000 |

## What check.py doesn't count again
- **The 1990s:** which entry of MACHO is the star, which stars are left out, and the planted sleeps. A second program, other stars drawn, found 286 of 300 sleeps planted in one year, 290 of 300 in all seven (without the choice of the entry), 242 cut to a quarter and 93 cut to 30 percent of the full height. None of 600 full and half beats was called asleep.
- **The sleeping years of the 1990s from the raw light.** A second fit gives the same heights within the errors, also with every night in. OGLE-SMC-CEP-0782 in 1997 is the closest call: 0.22 ± 0.02 of the full height in red, 0.28 ± 0.02 in blue, and the line is at a third, errors included.
- **Planted sleeps.** 300 stars, one strong year each, beat cut to 5 to 20 percent, 90 percent needed. Found by the first rule: 297 (OGLE) and 298 (Gaia), by the repaired rule 299 and 297. A second program, other stars drawn, repaired rule: 298 and 295. With the leftover light enlarged for what the fit itself swallows: 297 and 283. Beats cut to half or left full: none of 600 each called asleep, by both programs.
- **Shallow sleeps are often missed.** By the second program a beat cut to a quarter is called asleep in 284 of 300 (OGLE) and 207 of 300 (Gaia), one cut to 30 percent in 133 and 60. So between a fifth and a third of the full height the share is too low.
- **The 14 stars from the raw light.** The second program got the same heights within the errors, except for OGLE-SMC-CEP-4685 in 2016.
- **OGLE-SMC-CEP-4685 wasn't asleep.** In 2016 17 of Gaia's 18 visits fell on the faint half of the beat. The one bright visit (magnitude 17.97, the others 18.39 to 18.63) was thrown out by our fit as a stray point. With it the beat has about four fifths of its full height.
- **OGLE-LMC-CEP-3588 in ATLAS's pictures:** 0.010 ± 0.004 for 2022 to 2026 together, 0.002 to 0.022 in single years, each ± 0.008 to 0.010. Test before it: 7 of 8 planted beats came back within 0.015 magnitudes, 8 in 10 were needed. The plan asked for ten steady stars, only one lay in the pictures. Instead we used 24 from an earlier measurement, all within 15 percent.
- **The practice stars.** A tenth of the overtone stars (332) served to set the rule and isn't in the count. In their years the first rule calls one asleep, the repaired rule none.

- **Two steady beats that cancel each other?** Two beats of fixed height that drift in and out of step were fitted to the yearly heights of the 13 real sleepers (four free numbers, a test made after the count). By chance alone so poor a fit comes up in 3 of 10 cases for OGLE-SMC-CEP-3043 (4 of 1,000 with ATLAS's years), and in fewer than 1 of 1,000 for each of the others. OGLE-LMC-CEP-3354 has only six years for it.
- **OGLE-SMC-CEP-3043 in ATLAS's pictures:** at most 0.013 magnitudes for 2022 to 2026 together, a quarter of its full height. Single years are too rough to call.

## Six stars that only the first rule calls asleep
OGLE-LMC-CEP-1638, 1775, 4204 and OGLE-SMC-CEP-2949 have a low, fairly even beat in OGLE's light, and their full height came from rough Gaia years. OGLE-LMC-CEP-1275 really swells and sinks, from 0.20 to 0.056 magnitudes, and now ends up just above the line. OGLE-LMC-CEP-0748 has only two good years left. In 2015 OGLE sees it beat and Gaia doesn't, so they may not see the same star.

## Credit
This work utilizes public domain data obtained by the MACHO Project, jointly funded by the US Department of Energy through the University of California, Lawrence Livermore National Laboratory under contract No. W-7405-Eng-48, by the National Science Foundation through the Center for Particle Astrophysics of the University of California under cooperative agreement AST-8809616, and by the Mount Stromlo and Siding Spring Observatory, part of the Australian National University. OGLE Collection of Variable Stars (Soszynski and others 2015, 2017; Udalski and others 2015). This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). This work has made use of data from the Asteroid Terrestrial-impact Last Alert System (ATLAS) project (Tonry and others 2018), which is primarily funded to search for near earth asteroids through NASA grants NN12AR55G, 80NSSC18K0284, and 80NSSC18K1575; byproducts of the NEO search include images and catalogs from the survey area. The ATLAS science products have been made possible through the contributions of the University of Hawaii Institute for Astronomy, the Queen's University Belfast, the Space Telescope Science Institute, the South African Astronomical Observatory, and The Millennium Institute of Astrophysics (MAS), Chile. ATLAS's pictures come from the Small Bodies Node of NASA's Planetary Data System at the University of Maryland.
Our text, tables and picture: CC BY 4.0. Our program: Apache 2.0.
