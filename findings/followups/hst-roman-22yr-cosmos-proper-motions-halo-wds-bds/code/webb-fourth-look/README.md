# Webb looks at the 658 moving stars

`python3 recount.py` works out the numbers of the follow-up from the files here (plain Python, no packages). "The list" is the table of 658 stars on the page that this follows up (Brian Jordan). "The first list" is the catalog of `roman-hst-cosmos-faint-proper-motion-candidates` (@pmcao, Anna Cao, Alex Cao). All motions are in thousandths of an arcsecond a year (mas/yr), `pmra` along the sky.

## The test
Webb's places come from the source lists of programs 1727 (COSMOS-Web) and 1837 (PRIMER) at 1.15, 1.5 and 2.8 micrometers. The nearest 15 to 60 small galaxies within 60 arcsec tie each Webb picture to Hubble's list. Each star gets one answer, asked in this order:
1. **Star left behind:** Webb has a source within 0.10 arcsec of the place of 2004.
2. **At Roman's place:** the old place is empty, but the source is more than 1.09 times as far along as a moving star would be.
3. **On its way:** a source within 0.06 arcsec of the expected place.
4. **No source:** the rest.

The rule and four marks were fixed before the list was opened, and all four were met:

| Made-up or known cases | Number | Result | Asked |
|---|--:|---|---|
| real moving stars | 183 | 92.9% on their way, none with a star left behind | at least 88%, at most 2% |
| wrong pairs of two standing sources, stars or galaxies | 497 | 87.3% star left behind, one on its way | at least 75%, at most 2% |
| close wrong pairs, 0.25 to 0.65 arcsec | 44 | 36 star left behind, one on its way | at least 50%, at most 10% |
| standing stars with an invented empty old place, with a source of Webb's near | 368 | 24.5% on their way | at most 35% |

So a wrong pair would mostly have shown itself, and none did. If 82 in 100 show themselves, none among 322 means at most about 1 in 90 (95%), and none among the 130 new ones at most about 1 in 35. Most of the 44 close pairs are fainter than I814 = 22, but 202 of the 322 stars are brighter. For those the test itself is thinner; Gaia has 63 of them. A source of 2004 that was never real is harder to notice; two stars at Roman's place allow at most about 3 in 100.

## The 16 that the rule didn't pass
- **Fourteen have no source in Webb's lists.** We looked at the pictures after the count. Ten show a star at the expected place, seven of them only roughly, because too few galaxies lie near the edge of a picture to tie it. Four stars lie outside the pictures. `look_at_the_picture` in `stars.csv` says which.
- **Two were called "at Roman's place", and Webb's lists disagree about them.** 179_6405 stands at the expected place in all three colors of program 1727, but 0.08 to 0.09 arcsec farther in program 1837. 429_1167 is bright, and its places at 1.15 and 2.8 micrometers lie 0.08 arcsec apart. In the 1.5-micrometer picture both stand at the expected place. We leave them open.

## New motions
`stars.csv` holds 312 motions from Hubble to Webb: the 310 on their way and the two open ones. The other ten of the 322 are those without a source in Webb's lists.

- **Years.** The list uses 2004.35 for all Hubble pictures; they were taken between 2003.8 and 2005.3. We use the true day for 288 of the 312, known from the first list for each Hubble picture. For the other 24 (`hubble_year` empty) 2004.35 is used, so their motions can be off by up to 5%.
- **Errors.** 165 of the page's comparison stars have Webb pictures. Webb minus Gaia DR4: +0.01 +- 0.06 in RA and -0.04 +- 0.04 in Dec. With Gaia's own errors taken off, one motion is good to about 0.5 in RA and 0.3 in Dec. These stars are brighter than G = 21.3. For fainter ones there is only the comparison with the first list: 62 stars fainter than I814 = 22 scatter by 0.3 and show no shift. Both start from Hubble's places, so an error of Hubble's wouldn't show. The first list gives its own errors for such faint stars as 0.6 to 1.2; take the same for ours.
- `webb_spread` says how far the single pictures of a star lie apart. The middle is 0.7, for nine stars it is more than 3. Be careful with those.
- Where the first list has the star, too (181 of the 312), its motion is as good as ours.

## Where the shift in `pmra` comes from
Found after the count, so without a mark of its own.

- **Not in Gaia:** Webb's motions and the first list's show no shift against Gaia (+0.01 +- 0.06 and +0.05 +- 0.05 for the same 104 stars; the list -0.43 +- 0.08).
- **Not in the galaxies:** after the tie, both lists put Hubble's stars at the same place (RA -0.4 +- 0.6 thousandths of an arcsecond, Dec +1.6 +- 0.5; 455 stars in both).
- **In the RA that the list gives for Roman:** it differs from the first list's by -12.2 +- 0.5 thousandths of an arcsecond, the Dec by -0.7 +- 0.2, for the same Roman pictures. For stars fainter than I814 = 22 the RA scatters by 21, the Dec by 1.9.
- **It grows with the list's own `rom_rms_mas`**, the distance of a star's Roman detections from their average. The table in the text shows it against Webb and the first list; Gaia's stars agree: -0.07 +- 0.10 below 11 (85 stars), +0.48 +- 0.05 from 11 to 18 (225 stars). For the 333 stars brighter than I814 = 22 in both lists, the shift of Roman's RA is the square root of (`rom_rms_mas` squared minus 7.5 squared), to within 3 thousandths of an arcsecond. So the single detections seem fine, and their average lies beside them.
- **Brighter than I814 = 22 it goes one way, for fainter stars either way.** That speaks against a shift between Roman's pictures, which would move bright and faint stars alike. 211 of the 255 fainter stars of the list have a `rom_rms_mas` of 11 or more.
- **The number of detections goes along with it**, but explains less: for bright stars +0.54 with 8 or 9, +0.24 with 10 or 11, +1.53 with 12 or more (against the first list).
- **The repair in the text** takes 7.5 from the first list. Against Webb (197 stars) the shift goes from +0.80 +- 0.08 to -0.01 +- 0.04, against Gaia (315 stars) from +0.38 +- 0.05 to -0.07 +- 0.04. Where `rom_rms_mas` is below 7.5, nothing is added. For the fainter stars it doesn't work, because the direction isn't known.
- **Our guess: rounding while RA was averaged.** In single precision an RA near 150 degrees moves in steps of 55 thousandths of an arcsecond, a Dec near 2 degrees in steps of 0.9. The page's own galaxies fit that: they scatter more in RA (1.084) than in Dec (0.786), which is 17 thousandths of an arcsecond more. The program that averaged Roman's places isn't on the page, so we couldn't check. A plain average of rounded RAs is ruled out: the shift would then differ from star to star. Rounded weights, or a rounded sum of them, would fit better: bright stars often get equal weights.

## Files
- `stars.csv`: the 624 stars with a jump of at least 0.25 arcsec: the list's values, Webb's motion, the first list's motion.
- `comparison-stars.csv`: the page's 315 Gaia stars. `roman-places.csv`: 455 stars in both lists, the list minus the first list.
- `measurements.json`, `test-cases.json`: every Webb picture of every star, and of the known and made-up cases (P1 to P4 are the four rows of the table above; P3 has two halves). The order of the values is explained in `recount.py`.
- `tables.py` makes the three tables from the public ones and `measurements.json`.
- `load.py`, `acs.py`, `webb.py`, `place.py`, `prule.py`: how the measurements were made (numpy; they download Webb's source lists).

## Sources
Webb: NASA, ESA, CSA, STScI, programs 1727 and 1837. Hubble's list: Leauthaud and others 2007. Gaia DR4 (ESA), as given on the page. The two Skydex tables, under CC BY 4.0.
