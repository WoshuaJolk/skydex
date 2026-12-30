# Rules of the test

**Question.** Which plates of the Astrographic Catalogue (the measured part of the Carte du Ciel, 1891 to 1950) are listed under a wrong date in the versions that can be downloaded?

- **AC 2000.2** (Urban et al. 2001, VizieR I/275): 4,621,751 stars of the whole sky. It gives the mean date of a star's plates, not the plates.
- **Roeser 1990** (VizieR I/154): the zones -2 to +31 degrees, star by star and plate by plate, with the date of each plate to 0.01 year.
- **Strasbourg** (Lacroute and Valbousquet 1974 to 1981, VizieR I/21A and I/22A): the older version of the same zones. Only its dates are used here, to see where an error comes from.

Dates are decimal years: 1905.573 is a day in late July 1905.

**The clock.** The stars move. Gaia DR3 knows their motions to better than 0.1 mas a year, so the place of a star on an old plate tells when it was taken. For every plate the
residuals (old place minus Gaia's place at the listed date) are compared with the motions: the slope is the true minus the listed date in years. Fitted along with it: an offset and, from 8 stars on, a
linear distortion (for each strip of 2.4 degrees, if the plate is wider), from 30 stars on also a term with the brightness of the stars. Stars far off are weighted down (Tukey, 5.5 times the scatter, which is taken as
at least 80 mas). A star that moves faster than 60 mas a year doesn't weigh more than one that moves by 60, so that no single star decides. Ten stars are the minimum.

**Plates.** In Roeser's files a plate has a number. (It counts the plates of a zone and isn't the observatory's own number.) In AC 2000.2 a plate is known by the stars that are on no other plate: they carry
its date to 0.001 year. Stars on two plates have a mean date f T1 + (1 - f) T2; if one of the two dates is wrong by E, they show f E or (1 - f) E. The two plates are found by their dates (0.3 < f < 0.7) and places
(the middle between them within about a degree of the stars); where that isn't clear, the stars aren't used. Stars on three and more plates aren't used, nor groups of fewer than 12 stars. No group counts as better than
0.4 years. About 400 of the 16,957 entries of the AC tables are second pieces of a plate, so there are about 16,500 plates.

**Wrong** is a date that differs from that of the stars by at least 5 times its uncertainty. In AC 2000.2 at least 100 stars are asked for as well, because a plate can be mistaken
there; this leaves out two cases with 10 and 45 stars, and it means that only 11,020 entries can be judged, outside Roeser's zones 8,276 for 16,431 plates. The two wrong plates of Bordeaux have only 51 and 25 stars of
their own in AC 2000.2. They are found in Roeser's files, and AC 2000.2 gives those stars the same date.

**Control.** The same with the motions turned by 90 degrees where the slope is looked for. No wrong date can cause a slope then. `controls.csv` has the counts. In Roeser's files no plate reaches 4 times its uncertainty. In
AC 2000.2 eight do and one is beyond 5, with 12 stars; with 100 stars or more the largest is 4.9.

**Second witnesses.** (1) The other versions of the catalogue. (2) Nights: did the same telescope take other plates nearby (within 3.5 degrees in declination and 20 along it) on the listed night, or on the same day in the year that
the stars point to? For Bordeaux and Uccle, a random plate meets such a night in 6% of cases after a shift by 3 to 6 years. That the plates found are of the same telescope follows from their zones and
years. (3) Tycho-2 took the old places of its stars partly from the same plates. If a plate's date is wrong, its motions
are too large or too small in that field by a common factor (`tycho2_slope`: 0 = right, 0.05 = 5% too large). (4) Printed volumes, as far as they are online (`printed.csv`).
(5) A second typing. The volumes were typed for AC 2000.2 at the US Naval Observatory (Uccle, Tacubaya) and in Strasbourg (Algiers to Oxford), and once more, all of them, in Moscow from 1987 to 1994. The Tycho Reference Catalogue (Hog et al. 1998,
VizieR I/250) drew its motions from that version and the places of 1991.25 alone. If Moscow had a wrong date as well, the motions of the plate's stars are off there by a share that follows from the dates of all their plates (`expected_effect`, by least
squares). `moscow.py` measures how much of it is seen: 1 = same wrong date, 0 = right date. It does so against Gaia's motions and, in a second way, after taking out the error of each star's old place as AC 2000.2 has it, because both typings start from the
same measurements. Means of the five plates that are wrong in AC 2000.2: 0.90 ± 0.16 and 0.94 ± 0.12; of the three of Toulouse and Paris: -0.10 ± 0.11 and -0.18 ± 0.08. The plate of Oxford seems to have the wrong date in Moscow, too (1.0 ± 0.5 and 1.3 ± 0.3),
that of Algiers can't be told. In 1,906 other fields such slopes scatter as the errors say (68% within 0.95 times the error, the largest 4.0). A single plate is seldom clear; the means are.

**When the rules were made.** After first looks at the data on 29 December 2026: the brightness term, the limit of 60 mas a year and the 100 stars were added when the control
or a comparison of both versions showed false cases. The limit of 5 times the uncertainty was chosen with the control in view. Witnesses 2, 4 and 5 were looked up at the end, for the plates already found. A second AI agent, which
hadn't seen the work before, then dated the ten plates again from the raw files with its own programs, found them all wrong by 6 to 22 times the uncertainty, and asked for changes of the text. Witness 5 came after that and wasn't part of its check.

**Open.** Two neighbours in Roeser's files, Toulouse +5 nos. 61 and 62 (listed 1903.15 and 1899.15), are 3.5 and 3.7 years off, which is 4.1 and 3.9 times their uncertainty. They aren't counted.

# The tables

- `wrong_dates.csv`: the ten plates. `date_if_only_the_year_is_wrong`: the same day in the year that the stars point to. The last two columns name other plates of AC 2000.2 taken nearby within a day of the
  listed date and of that date, with their right ascension in degrees.
- `stars.csv`: the stars of the ten plates with their residuals and motions, for a check by hand (`verify.py` does one). For the plates of Uccle and Tacubaya, `group` separates the stars on no other plate (share 1) from those on two
  plates, which show only a share of the error.
- `moscow.csv`, `moscow_stars.csv`: witness 5, plate by plate and star by star. `right_date` is that of AC 2000.2 where it is right, else that of the stars.
- `printed.csv`: five other plates on which the versions differ, with the date in the printed volume.
- `differences.csv`: all plates for which AC 2000.2 and Roeser's files give different dates (by more than 0.015 year), and which of them the stars support, where they can tell.
- `plates_roeser.csv`, `plates_ac2000_north.csv`, `plates_ac2000_south.csv`: the result for every plate.
- `controls.csv`: what the control finds.
- `chart.csv`: the data of the chart: every seventh plate of Roeser's files whose date can be told to better than 1.5 years and is right within 4 times the uncertainty, and the ten wrong ones.
