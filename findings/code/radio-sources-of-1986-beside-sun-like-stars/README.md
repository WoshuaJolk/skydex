# How the radio sources of 1986 were tested

`python3 check.py` counts the main numbers again from `stars.csv` and `places.csv`: plain Python, no packages, no network, under a second.

## The rule

- **Old place:** NVSS (1993 to 1997), south of -40 degrees SUMSS (1997 to 2007). **New place:** RACS-mid (January 2021).
- **The star's step:** its motion in Gaia's list times the years between.
- **Errors in each direction:** those of the lists, plus 0.7″ for one map against another, plus 1″ for a possible path around the star.
- **"Stays":** within 3 errors of standing still and more than 5 from the star's step. **"Travels":** the other way round. If the light isn't 0.7 to 1.5 times what the old list lets expect: "can't tell".
- The rule was fixed before any radio list was asked about the four stars. The pairs called "later" came after the first results and had no mark, except HD 21899: its rule was written before the picture was opened.

## All steps

"Errors": how many errors the source lies from standing still, and from having gone with the star. In brackets: for any year in which the old list may have seen it.

| Star | Lists | Planned? | Star | Source | Errors from still | Errors from going along |
|---|---|---|--:|--:|--:|--:|
| HD 100623 | NVSS, RACS-mid | yes | 27.6″ | 1.7″ | 1.2 | 20.8 (19.2 to 21.8) |
| HD 100623 | NVSS, RACS-low | later | 26.8″ | 1.6″ | 1.2 | 19.6 (18.0 to 20.6) |
| HD 100623 | Texas, RACS-low | later | 43.7″ | 3.3″ | 2.3 | 29.3 (26.4 to 32.9) |
| HD 187691 | NVSS, RACS-mid | yes | 7.2″ | 2.3″ | 1.7 | 6.5 (6.0 to 6.7) |
| HD 187691 | NVSS, RACS-low | later | 7.1″ | 0.3″ | 0.2 | 5.3 (4.8 to 5.5) |
| HD 187691 | Texas, RACS-low | later | 11.5″ | 0.7″ | 0.5 | 7.9 (7.1 to 8.9) |
| HD 21899 | SUMSS, RACS-mid | yes: can't tell | 3.3″ | 1.7″ | 0.9 | 2.1 (1.7 to 2.5) |
| HD 21899, southern part | ATPMN, RACS-low | later | 4.6″ | 1.3″ | 1.0 | 4.5 (4.3 to 4.7) |
| HD 187923 | NVSS, RACS-mid | later | 12.5″ | 7.2″ | 5.3 | 13.5 (12.8 to 13.9) |
| Pulsar B1133+16 | NVSS, RACS-mid | check: can't tell | 9.8″ | 10.7″ | 7.4 | 0.9 (0.6 to 1.3) |

- **HD 187691: about half of the 2.3″ is the map.** Around this star RACS-mid lies 1.2″ too far north (median of 26 single sources within 1.5 degrees, scatter 0.7″). With that taken out the source moved 1.2″, 0.9 errors from still and 5.7 from the star's step. Counted fully as an error instead, it leaves 4.6 to 4.9, just under the 5 our rule asks for. Around HD 100623 the shift is 0.3″ (28 sources).
- **HD 100623 in the Texas Survey:** that list itself fits the source as two spots 20″ apart and warns of its surroundings. This may explain the 3.3″.
- **HD 21899:** RACS-low splits the source into two parts 17.6″ apart. The southern one is compared with the sharp place in ATPMN. A fit to the RACS-mid picture gave nearly the same before: 0.7 errors from still and 4.3 from the step.
- **HD 187923:** by the plan this star stayed open. Its source lies 134″ from the star's place of 1973, and our circle was 130″. From the star's place of 1950 it is 126″. NVSS and RACS-mid put the middle of this wide source 7.2″ apart, on the side away from the star's motion. RACS-low and TGSS shift the same way.
- **Sharp pictures (VLA Sky Survey).** Between July 2019 and September 2024 HD 100623 moved 5.5″ and its source 0.6″. In 2019 nothing above 0.6 mJy (a unit of radio brightness) stands where the source would be if it had gone along since 1995. The source itself has about 100 mJy at its brightest point. For HD 187691 the time was too short (2017 to 2023, star 1.5″).
- **At the stars themselves** these pictures show no light above 0.6 mJy (HD 100623) and 0.4 mJy (HD 187691).
- **The galaxy at HD 187923's source:** the small radio spot between the jets lies about 1″ from the galaxy 2MASX J19521243+1137334, redshift 0.0849 (Macri and others 2019).

## Are they the sources of 1986?

Arkhipov's paper of 1988 cites the Molonglo Reference Catalogue (408 MHz, about 1973). Its brightness fits today's lists. "Expected" lies between TGSS (150 MHz) and RACS-low (887.5 MHz).

| Beside | Expected at 408 MHz | Molonglo list |
|---|--:|--:|
| HD 100623 (two sources together) | 842 mJy | 860 mJy |
| HD 187691 | 837 mJy | 850 mJy |
| HD 21899 | 1,473 mJy | 1,640 mJy |
| HD 187923 | 1,874 mJy | 2,020 mJy |

Beside HD 100623 the Molonglo place is 20″ off. That survey saw two sources 121″ apart as one, and the middle of both lies 2″ from its place, north to south. The Molonglo places are too rough to decide any of the stars by motion.

The later claim about a fifth star, HD 64606 (source GR 0752-01), can't be tested this way: no source above 100 mJy stands within 10 minutes of arc, so nobody can say which one was meant.

## Tests of the method

| Test | Mark | Outcome |
|---|---|---|
| 20 strong single sources beside slow stars: "stays" | 19 of 20 | passed, 20 |
| The same 20, moved by 10″ on paper: "travels" | 19 of 20 | passed, 20 |
| Pulsar B1133+16: "travels" | yes | **missed**, "can't tell": twice as bright as in NVSS |

HD 187691 moved by only 7.2″. With that step the same 20 sources give 19 times "stays" and 16 times "travels" (added after the result, by a second program). The largest difference of these 20 between NVSS and RACS-mid is 1.8″.

The plan calls the pulsar "a check, not a test", but also says that without a passed exam only pictures and distances count. Read strictly, HD 100623 would then be open: nothing visible stands within 2″ of its source. We tell both readings.

## Could part of the light still travel?

If a share of the light had gone along, the middle of the source would have moved by the same share of the star's step. For HD 100623 this share is 0.03 +- 0.03 (Texas, RACS-low) and 0.02 +- 0.05 (NVSS, RACS-low), for HD 187691 0.06 +- 0.12 and 0.02 +- 0.19. So up to about a tenth and a third of the light aren't excluded (2 errors).

## Chance

- Stars: 2,803 from Gaia and Hipparcos within 50 parsecs (163 light-years), a fifth to five times as bright as the Sun, at least 3 degrees from the Milky Way's middle line, between -85 and +18.5 degrees.
- Sources: the Molonglo Reference Catalogue, from 0.7 Jy. Radius 130″, as in the lists of the claim of 1986.
- 6 stars have one. 100 places by lot beside each star give 5.5, a second program with its own 60 places 5.2, the plain sum in `check.py` 5.4. With 5.5 expected, 13 would have been needed for "more than chance" (odds of 1 in 100).
- With the stars at their places of 1950 it is 7, and all four of Arkhipov's are in. Still as many as chance gives (about 3 times in 10).
- Within 25 parsecs (82 light-years): 2 of 313, chance 0.6 (odds about 1 in 8).
- With fainter sources (10 to 100 mJy in NVSS): 225 of 3,531 stars, chance 207 to 209. 242 would have been needed.
- We don't know which stars Arkhipov looked through, so the odds of 1988 can't be repeated exactly.

## What check.py doesn't count again

The 20 sources of the exam, the shift of the map from neighboring sources, the sharp pictures, the search for galaxies, and the places by lot. The star list and the Molonglo list aren't attached. The second is at https://heasarc.gsfc.nasa.gov/W3Browse/radio-catalog/mrc.html.

## Where the numbers come from

- MRC: M. I. Large and others 1981. Texas Survey: J. N. Douglas and others 1996 (https://doi.org/10.1086/117932). NVSS: J. J. Condon and others 1998. SUMSS: T. Mauch and others 2003. ATPMN: D. McConnell and others 2012. TGSS: H. T. Intema and others 2017. Read from NASA's HEASARC and from VizieR (CDS, Strasbourg).
- RACS-low: C. L. Hale and others 2021 (https://doi.org/10.1017/pasa.2021.47). RACS-mid: CSIRO ASKAP Science Data Archive, S. W. Duchesne and others 2024. Both CC BY 4.0. ASKAP stands on the land of the Wajarri Yamaji.
- VLA Sky Survey: NRAO/AUI/NSF, from the Canadian Astronomy Data Centre.
- Stars: ESA/Gaia/DPAC, data release 3. The pulsar's motion: W. F. Brisken and others 2002.

In `places.csv`, the NVSS places come from the printed hours, minutes and seconds. `year_first` and `year_last` say when the list may have seen the source. An error of 0.0 means below 0.05″. TGSS and the Molonglo places are only used to compare brightness.
