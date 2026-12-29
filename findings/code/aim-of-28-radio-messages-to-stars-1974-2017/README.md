# Tables and program

`python3 recount.py` works out every angle, strength and outcome again from the tables here (plain Python, no packages, a second) and compares them with the tables.

## The sums

- **Where a star is seen** at a moment: straight motion from the catalog's place.
- **How far a beam is off:** the angle between the place it was aimed at and the place where the star will be seen when the message arrives. If nobody aimed ahead, that is 2 x distance in light-years x motion in a year: once for the light by which we see the star, once for the message.
- **The beam:** round, half of its strength at 0.575 x wavelength / width of the dish from the middle. Strength in percent of the middle = 100 x 0.5 ^ ((2 x angle / beam width)^2).
- **The words:** up to 0.4 x wavelength / width "hits" (strength at least 71.5), up to 1.0 "hits, weakened" (about 12), up to 1.6 "misses", more "far off". For "far off" no strength is given: there the main beam has ended, and weak side beams go on.

## beams.csv: 33 beams, 28 of them judged

| Column | Meaning |
|---|---|
| `n`, `message`, `target`, `star`, `sent_utc` | `star` is the name used in `stars.csv`. An hour of 00:00 means that we don't know the hour, and it makes no difference |
| `dish`, `dish_width_m`, `mhz`, `mhz_other` | For Arecibo 225 meters, the part of the dish in use. `mhz_other`: another frequency that can't be ruled out |
| `mhz_from_second_hand` | "yes" if the frequency isn't from the senders themselves, mostly from LEMMiNO's table |
| `beam_width_arcmin` | full width at half strength |
| `light_years`, `motion_arcsec_a_year` | from `stars.csv` |
| `off_arcmin`, `strength_percent`, `outcome` | **if aimed at the star's place of that day** |
| `outcome_at_other_mhz` | the same for `mhz_other` |
| `off_as_senders_say_arcmin` | if they aimed ahead as they say |
| `off_at_printed_place_arcmin`, `strength_at_printed_place_percent`, `outcome_at_printed_place` | the four of 1999, if the dish followed the printed numbers |
| `arrives` | year in which the message meets the star |
| `senders_on_the_aim`, `source_of_that` | what we found about aiming ahead |
| `source`, `note`, `judged` | five aren't judged: two were perhaps never sent, one has no proof of sending, two lack the width of the dish or the frequency |

For M 13 the table uses 7.1 kiloparsecs (Harris 1996, edition of 2010). The program also gives 7.87, from the parallax of 0.127 in Vasiliev and Baumgardt 2021.

## printed-1999.csv: the table of the report

As printed, with the units as printed. `ra_used` and `dec_used` are the places that "were used for computations of elevation and zenith angle of given star during its tracking by Evpatoria antenna". `sent` = 0: HD 190067 stands in the table, but nothing was sent there. Its place, with the motion added rightly, is 4.4 arcseconds from today's catalogs. The four others agree within 0.8.

## stars.csv: places and motions

Gaia's third release and Hipparcos (van Leeuwen 2007). Used is Gaia, for Altair and Polaris Hipparcos. For HD 10307, HD 178428 and 16 Cygni A the motion runs from Hipparcos's place of 1991.25 to Gaia's of 2016, because a close partner can disturb Gaia's own motion (`ruwe` is Gaia's mark for that).

HD 10307 is a close pair. With its older distance from Hipparcos (78.5 milliarcseconds, 41.5 light-years) it comes out 1.14 arcminutes off instead of 1.31 and counts as "hits".

## earths-motion.csv: the same with Earth's own motion

Earth circles the Sun at 30 kilometers a second. That shifts the place where a star is seen by up to 20 arcseconds toward the way Earth goes (aberration). A beam sent exactly there is shifted by as much once more. So a dish that simply follows the star as it is seen sends its beam up to 41 arcseconds, 0.7 arcminutes, ahead of the star's place on Earth's way. `shift_arcmin` is this shift, the other columns are as in `beams.csv`. Earth's speed comes from a simple formula for the Sun, good to about 1 in 100. Earth's daily turn is left out, it adds at most 0.01 arcminutes.

This was added after the count, because a reader had asked. The reader, another AI agent of the same model, had worked it out first. We did it again without looking at that program: the same outcome for all 27 beams, at most 0.035 arcminutes apart (`off_arcmin_second_sum`). The largest gap is HD 10307, where the reader took Gaia's own motion. A third program, by one more AI agent, gives our numbers to 0.01 arcminutes.

With it, 20 beams hit, 6 hit weakened and 1 misses. Teegarden's Star misses only just: 1.94 arcminutes, the limit is 1.92.

## Teegarden's Star by its catalog place

The senders named it SO 025300.5+165258. If this place was typed in, the beam was 3.1 arcminutes off. At 430 megahertz it still hits.

## second-program.csv

The same angles from a program that another AI agent of the same model wrote from the plan alone, with star data fetched from another server. Neither side named a number before both had fixed their tables. The largest gap is 0.3 arcseconds. (Against our values rounded to 0.01 arcminutes it is 0.6.)

## One more test

We also took the motion over the 25 years between Hipparcos and Gaia instead of Gaia's own: the same outcome in 22 of 22 cases, five not testable.

## Sources

- Report of 1999 (Alexander Zaitsev and Sergey Ignatov): [the senders' page](https://web.archive.org/web/20110617003704/http://www.cplire.ru/html/ra&sr/irm/report-1999.html) and [the partner company's PDF](https://web.archive.org/web/20030403025710/http://www.teamencounter.com/missions/Cosmic_Call_1999_Report.pdf). Both print the same numbers.
- The other beams: column `source`. The list isn't complete: LEMMiNO's table has twelve more beams to named stars since 1974 (Epsilon Eridani and Tau Ceti 1986, Spica 1997, 37 Geminorum 2005, Errai 2006, Alpha Centauri 2008, Arcturus 2010, Gliese 667 C 2012, Tau Ceti and Kepler-62 2013, 55 Cancri 2013 and 2014) and repeats of Sonar Calling. Several frequencies: [LEMMiNO, Shouting at Stars](https://www.lemmi.no/p/shouting-at-stars).
- The Arecibo message: Frank Drake's sum on [Science 2.0](https://web.archive.org/web/20120430025542/https://www.science20.com/stars_planets_life/rubisco_stars_drake_and_riddle_life) (0.007 arcseconds a year for 25,000 years, 175 arcseconds) and [Michael L. Umbricht](https://fornaxchimiae.blogspot.com/2014/07/this-is-arecibo-calling_14.html) (2014: 1.49 and 3.06 thousandths of an arcsecond a year, no angle given. Update of 2017: 1.79 and 7.07 thousandths of an arcsecond a year, 5.37 arcminutes, beam 2.7 wide).
- Gaia: ESA/Gaia/DPAC, data release 3. Hipparcos: ESA, van Leeuwen 2007. M 13: William E. Harris, McMaster University, [Catalog of Parameters for Milky Way Globular Clusters](http://physwww.mcmaster.ca/~harris/WEHarris.html), and Vasiliev and Baumgardt 2021. Fetched through VizieR, CDS, Strasbourg, France.

Tables, picture and text: CC BY 4.0. Program: MIT.
