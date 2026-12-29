# Tables and program

`python3 recount.py` counts everything again from the tables here (plain Python, no packages, about ten seconds). Shares come out exactly as in the entry. The ranges in brackets are drawn again at random and can differ by a few tenths.

## The sign of a second star

We took the brightest source of Gaia's fourth release within 2 arcseconds of the star's place in mid-2017. The sign is "yes" if at least one of these holds:

- `second star`: Gaia lists another source within 1.2 arcseconds, at most 5 magnitudes fainter
- `two peaks`: 10 in 100 or more of its pictures show several peaks (`ipd_frac_multi_peak`)
- `path does not fit`: the path fits a single star badly (`ruwe` 5 or more)
- `no path`: there is no `ruwe`, although Gaia fitted neither an orbit nor a bent path

The four limits were picked on practice stars: 355 known doubles, 1,065 ordinary stars and 513 pairs with known orbits. No report was among them. Orbits and bent paths alone aren't part of the sign, because many ordinary stars have them, too: 19.9 in 100 at the reports without the sign, 20.1 at ordinary stars.

## reports.csv: 1,023 reports

| Column | Meaning |
|---|---|
| `name`, `wds` | Number and place name in the Washington Double Star Catalog |
| `ra`, `dec` | Place in mid-2017, degrees |
| `tycho2`, `gaia_dr4` | Numbers in Tycho-2 and in Gaia's fourth release |
| `magnitude`, `color` | V and B minus V as Tycho-2 measures them |
| `year` | First year in the catalog; see the note below |
| `listed_arcsec` | Distance in the catalog. 0.0 and 0.1 are probably often stand-ins |
| `second_star_fainter_by_report` | How much fainter the observer's second star is, magnitudes |
| `full_measurements` | Number of full measurements the catalog counts |
| `timed_by` | How the star was timed at the Moon in that year, from the archive VI/132C. `light meter` goes before `video`, and both before `eye`. It needn't be the timing that showed the step |
| `sign`, `why` | The sign and which parts of it hold. Empty: no source in Gaia's list |
| `second_star_arcsec`, `second_star_fainter_by` | Gaia's second source, if it belongs to the sign |
| `two_peaks_percent`, `ruwe` | Gaia's values |
| `ordinary`, `ordinary_with_sign`, `ordinary_with_second_star` | This report's own comparison stars |
| `timed`, `timed_with_sign` | The same for the second comparison |

**The year isn't always the year of the report.** Numbers up to 1027 belong to years before 2000. Ten of them carry a later year, and all ten have one full measurement. So the catalog seems to give the year of that measurement. Numbers from 9000 on tell no year. In the same way OCC 537 stands under 1998 among numbers of 1977.

**One place is unsure.** OCC 1061 is called 10481-0218, but the catalog's place for it is at +02 17. We used the place.

The archive ends in early 2022, so 9 reports with a later year can't have a timing there.

## second-stars.csv: 32 reports for which Gaia lists a second star

A choice of columns from the same table. For years before 2000 such a neighbor means little, because ordinary stars have one as often. A listed neighbor needn't be the star that the observer saw, and it can be a chance star in front or behind.

## known-pairs.csv: 868 known doubles

Name, kind, distance and sign. The 160 of 174 are pairs measured five times or more, the 35 of 46 are pairs with known orbits. Among pairs with known orbits at 0.1 to 0.3 arcseconds the sign finds 415 of 455.

## How the comparison stars were chosen

- **Ordinary stars:** up to five Tycho-2 stars for each report, equal in brightness and color (within 0.15 magnitudes, up to 0.6 where there were too few). They come from the same 45 degrees along the Sun's yearly path and the same zone of distance from the Milky Way's plane. None has a listed close pair. 5,001 stars, 64 without a source.
- **Stars timed at the Moon:** the same, but timed at least three times in at least two years and never called double. 4,824 stars, 46 without a source. About half of the stars of the two groups are shared.

Both groups agree with the reports in distance, motion and number of Gaia's visits. On average a report has a higher value than 48.6 to 50.3 in 100 of its ordinary stars, and than 48.5 to 49.5 in 100 of its timed stars. 50 would mean equal, and 45 to 55 was allowed.

## The plan and its answer

The plan was fixed on 29 December 2026 at 08:40 UTC, before any report or comparison star was looked up in Gaia. The count ran once, at 09:08 UTC. The plan had three answers:

- "many are double", if the lower end of the range is 10 in 100 or more
- "no excess that Gaia can see", if the upper end is below 5, counted for reports listed at 0.1 arcseconds or wider
- otherwise the number alone

The ends are 1.5 and 5.7 for those reports, and 2.0 and 6.5 with the second comparison. So the number alone is the answer.

## Other groups fixed before the count, without a mark

| Reports | Excess, in 100 |
|---|---|
| Red stars (color above 1.3), 275 | -0.9 (-2.6 to 1.1) |
| Bluer stars, 725 | 5.3 (3.0 to 7.7) |
| Listed at 0.0 or without a distance, 222 | 3.5 (0.4 to 7.1) |
| Listed at 0.1 arcseconds, 654 | 2.4 (0.3 to 4.6) |
| Listed at 0.2 arcseconds or wider, 124 | 9.9 (3.5 to 16.9) |
| Only comparison stars within 0.15 magnitudes, 750 | 4.6 (2.5 to 6.8) |

We didn't ask why these groups differ. 28 reports with two or more full measurements aren't in the count. At 16 of them the sign appears.

## What the program doesn't calculate again

It takes sign and timing method as they stand in the tables. The choice of comparison stars, the 200 invented lists of the rehearsal, the search in the timing archive and these other groups need the big catalogs named below.

## Data

- Washington Double Star Catalog, maintained at the U.S. Naval Observatory (VizieR B/wds)
- Gaia's fourth release (ESA, processed by DPAC)
- Tycho-2 (VizieR I/259), XZ80Q (I/291)
- Timings of stars at the Moon: D. Herald and D. Gault (VizieR VI/132C), from the observers of the International Occultation Timing Association and those before them. Only the method is given here, not the timings
- Pairs with known orbits: Malkov and others 2012 (VizieR J/A+A/546/A69)

Tables and text: CC BY 4.0. Program: Apache 2.0.
