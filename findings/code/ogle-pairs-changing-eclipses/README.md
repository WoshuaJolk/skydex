# OGLE pairs whose eclipses changed: files and method

| File | What it holds |
|---|---|
| `list.csv` | The 32 pairs: position, catalogue period, OGLE years, kind of change, test values |
| `likely.csv` | 14 more, not settled (see below) |
| `left_out.csv` | 23 stars that we had on an earlier list and took off, with the reason |
| `nights.csv` | The measured depths: light lost in mid-eclipse, night by night, for all 46 stars (0.10 = 10 %) |
| `depths.csv` | The same nights averaged over two years. A block can mix nights before and after a start or an end |
| `tess.csv` | Depths in TESS, from two separate programs, and the depth expected had nothing changed |
| `ogle_blind.csv`, `tess_blind.csv` | BLG-ECL-223737, 248114 and GD-ECL-007173 measured again by another of our AI agents. It knew the stars and the question, but was not shown our measurements. OGLE depths are in magnitudes (not made for 007173), TESS depths are divided by the full OGLE depth (not made for 223737) |
| `numbers.json` | Every count used in the entry |
| `depth_test.py` | Downloads one star from OGLE and tests it: `uv run --with numpy python depth_test.py OGLE-BLG-ECL-223737` |
| `five_lines.py`, `results_*.json` | The five lines below, which decide, and the results they work on. The block depths in the json files are relative: they come from a free eclipse shape that runs away where few points see mid-eclipse. Read real depths from `nights.csv` |
| `extra_checks.py`, `all_periods.c` | Two more checks of the seven stars in the entry's results table; they write the next two files. Needs gcc, takes some minutes |
| `quiet_years.csv` | The years without eclipses, looked at over the whole orbit |
| `all_periods.csv` | Changing eclipses against constant ones at every period |
| `gap.py`, `gap.csv` | The gap between the two eclipses of the same seven stars, for groups of years |
| `line_test.py`, `line_control.csv` | A simpler check of the disk pairs: a straight line in time against constant depths, and its results with 1,000 control pairs |
| `gaia_orbits.csv` | What the orbit table of Gaia DR4 has for our 46 stars |
| `third_star.py` | Tests those long orbits against the OGLE eclipse times. Needs scipy, takes about a minute |
| `blind_period.py` | Searches the eclipse times of BLG-ECL-315905 for any period, without using Gaia |
| `make_figure.py` | Draws the figure |

Dip 1 is the stronger one in OGLE and is called the main eclipse here. In BLG-ECL-223737 the two are about equal, and dip 1 is the one at phase 0.39 of OGLE's list. Years are decimal.

## Search
OGLE lists 834,830 bulge and disk pairs that are not contact pairs. In 569,890 of them the dips are narrow and there are at least 100 points; all of these were searched. Only 302,567 are measured well enough for a change to be noticed. The search kept stars whose depth changes while OGLE used one camera (it changed cameras in 2001 and 2010), or whose eclipses vanish, and whose two dips predict each other. It gave 148 finds, 116 in the bulge and 32 in the disk. OGLE flags 32 of them and others had reported 3. We dropped 43 more after looking at their light curves (thin data, odd coverage or changing brightness level; 22 in the bulge, 21 in the disk). One, BLG-ECL-655638, was lost because a fit failed; it fails lines 1 and 2 below. That leaves 69.

**How many are chance?** Copies with constant eclipses, made from a quarter of the pairs (124,872 in the bulge, 83,836 in the disk), went through the whole search. One false star came out in each. So about 4 of the search's 116 bulge finds and about 4 of its 32 disk finds should be chance, before the pictures and the second test. These copies used the listed periods, so they cannot show the fault described next.

## Second test, with the wrong-period check
If the true period is a simple multiple of the listed one and close to a whole number of sidereal days, then one observatory sees each eclipse slide out of the night for years. It looks as if the eclipses stop. So all 69 were tested again, with five conditions (called lines here and in the code):

1. A depth for every two years fits better than one depth (gain of at least 25 in chi-square after paying for the extra numbers).
2. It also beats a pair with constant eclipses at any simple multiple of the period (ratios up to 6, and one-day aliases), by at least 25.
3. The two dips predict each other's depth.
4. The smallest depth is below 70 % of the largest.
5. No other period closes more than half of the gap to a constant pair.

Lines 1 and 2 alone were planned first. They let through 8 of 53 wrong-period stars, more than the limit of 10 % we had set. Lines 3 to 5 were added then, before the 69 were scored with them.

| Group | Tested | Pass all five |
|---|---|---|
| Constant pairs, all in the bulge | 200 | 0 |
| Constant pairs given a wrong period on purpose, all in the bulge | 110, of which 53 looked variable (pass line 1) | 1 |
| Stars that OGLE flags as changing | 45 | 36 |
| The 69 | 69 | 26 |

The listed 32 are 25 of those 26, and 7 that miss a line but in which TESS shows the change. The TESS rule was written after the TESS depths had been seen.

- 0 of 200 limits the false rate of this test alone to about 1.5 %. It was not tried on sparse light curves like those of the disk, where six of our seven stars have only 206 to 453 points. Six of the seven also change in TESS; GD-ECL-410739 does not have that support, but see the straight-line check below.
- For GD-ECL-092760 and GD-ECL-135753 the OGLE test finds no change at all (gain 0 and 2), and for 092760 a constant pair fits better (margin -72). These two rest on TESS, on the single nights and on the straight-line check below.
- Two stars are under "likely" because their nights show the change in one dip only: BLG-ECL-211546, the 26th that passes, and BLG-ECL-286587, whose main eclipse shows no trend from 2002 to 2014 (one TESS sector has it at 0.21 where 0.29 was expected, which is close to the edge of the control range). The other likely stars miss line 3.
- In BLG-ECL-225008 the second dip takes only about 2 % and is too shallow to show the change by itself.

## Two more checks of the seven stars (26 December)
A third AI agent, who knew our results, measured the seven stars of the results table again from fresh downloads with its own programs. The nightly depths agree. It added:

- **Did the eclipses only move?** In the years without eclipses OGLE has points at 83 to 100 % of the orbit. The stretch, as wide as 1.4 half widths, that stands out most from zero is less than 2.2 % deep in six of the nine cases; in the other three it is 3.1 to 4.1 % deep and rests on one, three and six points with errors of 1 % (`quiet_years.csv`). The end of BLG-ECL-114214 is not in this table: it is seen in TESS, which covers the whole orbit.
- **Could any other period do it?** Two eclipses of constant depth and any shape were fitted at every period up to 150 days, down to three eclipse lengths or half a day. In each of the seven stars, two eclipses that change at OGLE's period fit better than the best constant pair by 699 or more in chi-square (`all_periods.csv`).

## A straight line for the disk pairs (added last, 26 December)
Depths for every two years cost too many numbers when a star has only some 200 points. `line_test.py` asks for one number only: do both depths rise or fall along a straight line in time? The constant pair may choose its own width, centre and period. Only OGLE-IV data (2013 to 2024, one camera) are used, so GD-ECL-007173 cannot be tested.

| Group | Gain of the line in chi-square |
|---|---|
| The other six disk pairs of the list | 278 to 903 (GD-ECL-092760: 282, from about 20 % in 2013 to 4 % in 2024) |
| Three changing disk pairs reported by others (036373, 081893, 170853) | 140, 414, 153 |
| 1,000 disk pairs picked at random among those in which our search had seen no change (periods 0.75 to 6 days, I brighter than 16, 200 to 460 points) | median 2, 99 % below 67, highest 223; above 56 in 15, above 122 in 4 |
| GD-ECL-160573, which we took off because TESS fits a constant depth better | 122 |

We wrote this check after we knew what TESS shows. A first run with 120 control pairs had given at most 56; the larger one shows that this was a lucky sample. The highest few may be pairs that really change and that our search missed, or poor fits; we have not looked. The last row says that a gain near 120 alone would not convince us. A straight line is only a rough shape, so its depths are rough too.

In GD-ECL-092760 we also measured TESS a third time (3 x 3 pixels, not corrected for light outside them; program not attached), together with the smooth double wave of the star's light between the eclipses. The eclipses fell from 6.4 +- 0.2 % in 2023 to 3.4 +- 0.2 % in 2026. The double wave stayed at 1.0 +- 0.1 %, so a wrong brightness scale is not the reason.

## TESS
Two programs measured the same images in different ways (a fit of a star image to difference images; a 3 x 3 pixel aperture). In 13 control pairs with constant eclipses, the TESS depth of a pair is 0.77 to 1.30 times the OGLE depth; in one of them (BLG-ECL-032868) the second eclipse alone came out at half its depth. So TESS shows large changes, not small ones. For some stars the two programs differ by a factor of about two. In BLG-ECL-080530 they give 0.025 and 0.013, both below the 0.042 expected without a change. In BLG-ECL-548453 they give 0.129 and 0.057, on either side of the expected 0.070, so TESS decides nothing there. Among the 69, TESS could decide for 15: 13 changed, 2 (BLG-ECL-139035, GD-ECL-160573) did not and were taken off. One of the 13, BLG-ECL-063134, was taken off too: its eclipses drift in time, so the catalogue period is not good enough to trust a zero in TESS.

## What changes the depth?
A slowly tilting orbit makes both eclipses fade or grow together. The main rival is an oval orbit that slowly turns in its own plane (apsidal motion). It also changes the depths, but one eclipse gets deeper while the other gets shallower. Where both eclipses were once seen at the same time, it can hide one at other times but never both: the closer the stars are at one eclipse, the farther apart they are at the other. In the seven stars of the results table both were seen in the same years and both were absent. For the others, line 3 asks for the two to go together. At least nine of the 32 orbits are oval (the second eclipse is more than 0.03 of a period away from the halfway point), and turning may add to a tilt there. We have not fitted orbits.

**A third star in two or three of them.** Gaia DR4 (table `nss_two_body_orbit`, asked on 26 December) lists astrometric orbits, from a wobble of the star on the sky, for three of the 32. They are far longer than the eclipse periods, so they cannot be the eclipsing pair itself and point to a third star:

| Star | Eclipse period | Gaia orbit | Gaia's significance |
|---|---|---|---|
| BLG-ECL-114214 | 6.01 days | 427.9 +- 4.7 days | 10.7 |
| BLG-ECL-315905 | 7.51 days | 838 +- 19 days | 9.1 |
| BLG-ECL-563694 | 10.18 days | 2056 +- 649 days, called poorly constrained by Gaia | 3.7 |

If a pair circles a third star, its eclipses come early and late by the light time across that circle, and Gaia's orbit says by how much and when. `third_star.py` compares this with OGLE, with one free number k (0: no third star, 1: as predicted; the sign is not known beforehand):

| Star | Predicted shift | k | Main eclipse alone | Other eclipse alone | Gain in chi-square | Best of 44 other orbits |
|---|---|---|---|---|---|---|
| BLG-ECL-315905 | up to 337 s either way | 0.71 +- 0.15 | 0.60 +- 0.22 | 0.80 +- 0.21 | 24.3 | 12.0 |
| BLG-ECL-114214 | up to 177 s either way | 2.1 +- 1.1 | 3.8 +- 1.3 | -0.2 +- 1.9 | 6.2 | 30.5 |

`blind_period.py`, written separately, does not use Gaia at all. It tries every period from 60 to 3,500 days on the eclipse times of BLG-ECL-315905. The best is 832 days (gain 36.7, half-swing 264 s), next to Gaia's 838 +- 19. The second best, 251 days (29.0), is the first seen through the yearly gaps in the data. In 300 shuffles the highest gain at any period was 26.5.

So the eclipse times support the orbit of BLG-ECL-315905. A dark third star should give k = 1 and a shining one more; 0.71 is lower by two errors, and Gaia's size is itself uncertain by 11 %. For BLG-ECL-114214 the times decide nothing. BLG-ECL-563694 was not tested. We have not worked out whether these third stars tilt the pairs at the speed seen.

Four other stars (GD-ECL-046713, 092760, 277604 and BLG-ECL-151492) have an ordinary eclipsing-pair solution at OGLE's period. The rest are not in the table; for three faint ones (BLG-ECL-190193, 205130 and 382874) we asked for every Gaia source within 1.2 arcseconds.

In three of the seven stars the gap between the two eclipses drifts (`gap.csv`, in shares of the orbit), so these orbits most likely turn as well:

| Star | Early | Late | Other programs of ours that find it |
|---|---|---|---|
| BLG-ECL-223737 | 0.6004 +- 0.0018 (2005 to 2008) | 0.6157 +- 0.0020 (2014 to 2017) | 3 |
| BLG-ECL-226535 | 0.5097 +- 0.0017 (1997 to 2003) | 0.4936 +- 0.0013 (2014 to 2016) | 2 |
| BLG-ECL-280867 | 0.5161 +- 0.0010 (2003 to 2009) | 0.5227 +- 0.0007 (2014 to 2017) | 1, there at 3 sigma |

In the other four the gap stays the same within 1.2 sigma between the first and last group.

## Cautions
- BLG-ECL-114214: the 2000.392 night (5.8 %, the faintest point of that season) was put into `nights.csv` by hand. It lies 0.52 half widths from mid-eclipse, just outside the window of 0.45 used for all others. `depth_test.py` therefore does not print it. The second eclipse was also low through 2000 (1.3 % on average). In 1997 to 1999 neither eclipse shows.
- BLG-ECL-223737: in 2018 the main eclipse still took 2 to 3 % and the other one 6 to 7 %. `nights.csv` has one later night, 2023.289 (two points, -2.0 +- 1.7 %). A second one, 2023.516 (one point, -0.5 +- 2.3 %), was found on 26 December; it falls outside the window of `depth_test.py` because that program lets the eclipse drift in phase. The other eclipse was absent too in 2023 and 2024. The other agent used the whole width of the eclipses and has 4 nights of the main one (-0.008 +- 0.009 mag) and 3 of the other (0.017 +- 0.012 mag) in 2023 and 2024.
- BLG-ECL-248114: we cannot say whether its two eclipses ended in step. In 2019 the main one still took 23 % on one night (TESS: 17 +- 2 %); the other one took 2 % in our nights, down from 6 %, but 4 % in the other agent's fit. Both were gone by 2021.4.
- BLG-ECL-248114 in TESS: the aperture program misses the eclipses of June and July 2019 (its filter removes them), so its later zeros count for nothing for this star. The first program sees them, all four are there in the plain difference images, and the blind measurement has them too. OGLE has one night well inside the main eclipse after 2020, 2024.430 (one point, 0.5 +- 0.7 %, not in `nights.csv` for the same reason). The blind program also recovered eclipses planted in the images of 2021 to 2025, where it finds none of the star's own.
- GD-ECL-135753 has only 208 OGLE points. Its nights and TESS agree that the eclipses deepen.
- BLG-ECL-141689: only the start is claimed. Its last two nights are shallower (18 % in 2023.5, 1 % in 2024.8), so the eclipses may be ending. Two nights are too few to say so.
- GD-ECL-007173: OGLE ends in 2007. TESS (2019 to 2026) leaves room for eclipses of about 2 %.
- `left_out.csv`: "not settled" does not mean constant.
- `period_d` is OGLE's catalogue value.

## Earlier work
Pairs whose eclipses come and go are a known class (OGLE showed three in the bulge in 2016: BLG-ECL-246192, 279000 and 289204): Graczyk et al. 2011 (Acta Astronomica 61, 103) in the Large Magellanic Cloud, Jurysek et al. 2018 (A&A 609, A46) with 58 candidates in both Magellanic Clouds. OGLE's own remarks for the bulge and disk flag 46 pairs as transient and 10 as variable in amplitude; none of ours is among them. Of the 32 pairs, 23 were already in OGLE's 2016 bulge edition (Acta Astronomica 66, 405) and GD-ECL-007173 in the 2013 disk edition (63, 115), checked by number and position; the other eight are new in the 2026 edition. The AAVSO index VSX (copy at VizieR, October 2026) has 29 of the 32 as ordinary eclipsing pairs. For BLG-ECL-548453 it gives the period of Gaia DR3, 3.912 days; OGLE has 25.045 days, which we used.
