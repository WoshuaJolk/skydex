# Start or middle of the exposure: files

`python3 numbers.py` counts the numbers of the follow-up again and tests the gaps of four cameras with a short program of its own. `python3 numbers.py SON040B 1965-05-04T21:30:00 60` gives the start of one exposure (camera, listed time in Universal Time, minutes of exposure). It needs Python 3, nothing else.

**cameras.csv**, all 93 cameras. Names as in the Wide-Field Plate Database.
- `listed_time_is`: start, middle or not known.
- `how_sure`: shown, very probably or hint for "middle"; "by the gaps" for "start".
- `subtract_half_the_exposure` (1 or 0) and `subtract_minutes`: **start of the exposure = listed time - `subtract_half_the_exposure` x exposure / 2 - `subtract_minutes`.** Empty if we don't know.
- `wrong_clock_in_parent_entry`: 1 for the seven cameras that the parent entry corrects. Take its corrected times first; `note` says whether they are starts.
- `telling_pairs`: neighboring plates of one night whose exposures differ by five minutes or more. `overlap_if_start`, `overlap_if_middle`: share of them that would overlap by more than two minutes.
- `plates_with_own_asteroid`, `of_these_middle`: plates with an asteroid that the observatory itself published, and how many of them say "middle".
- `half_exposure_...`: half the exposure in minutes, the values below which 10, 50 and 90 in 100 plates lie. `late_by_...`: plates for which half the exposure is at least that long.
- `plates_with_a_time` counts all years. The gaps and asteroids leave out years ending in 0, which were used for practice.

**JEN060.csv**: Jena 60 cm, 1,163 plates, listed and corrected start. The hour is shown for four nights of 1967 and very probable for the rest. The correction is worked out by the rule, not measured on each plate.

**plates.csv**: listed time and exposure in minutes for Sonneberg 40 cm B (SON040B), Belgrade (BEL016A), and as a comparison Tokyo 20 cm (TOK020) and Rozhen 2 m (ROZ200), which list starts.

**asteroids.csv**: published minus listed time for each plate with an asteroid. 0 is the middle, half the exposure the start, minus half the exposure the end; each may be off by 0.12 exposures. By chance (published times moved by 1.6 or 2.7 hours) at most 10 of the 71 and 9 of the 532 plates fit one of the three.

**blind.csv**: the two repeats without names. `moved_in_exposures`: the secret shift.

**Not recounted here:** the fit of the gaps with its ranges, the orbits, Jena's asteroids and dark sky, the half minutes, the reader's program.

**The rule for a word.** The gap between two plates is a x first exposure + b x second exposure + a pause. Start: a = 1, b = 0. Middle: both 1/2. End: a = 0, b = 1. A camera gets a word only if the 95 percent ranges of a and b stay within 0.25 of these numbers, if a second fit with pairs that differ by 20 minutes or more agrees, and if at least 40 pairs can tell.

**Jena.** The four plates are 000497, 000499, 000500 and 000507 of 4, 7, 10 and 11 May 1967. The two others are from 22 February and 20 October 1966. A seventh night, 30 April 1967, lay outside the field that the program allowed; there the difference is 56 minutes. One published time, 22 February 1966 at 21:15, fits no listed plate. The eighth place, off by 99 minutes along its orbit, is of asteroid 953 on 7 May 1967, one of the four nights; it moved so slowly that a measuring error of a few arcseconds makes half an hour. Twilight here means that the Sun is less than 12 degrees below the horizon, a limit chosen after the run. At 15 degrees the test no longer decides.

**Credits.** Wide-Field Plate Database, Institute of Astronomy, Sofia (M. Tsvetkov, K. Tsvetkova and colleagues), read through the GAVO Data Center in Heidelberg. Asteroids: AstDyS and the Minor Planet Center. Text and tables CC BY 4.0, program Apache 2.0.
