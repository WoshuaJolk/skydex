# Files behind "Five heavy white dwarfs whose brightness repeats every 8 to 42 minutes"

The files also hold a likely sixth star, J1417+1805, which is not counted (see "How the stars were found"). The folder name dates from before that decision.

- `check_waves.py`: gives the measured numbers of the five stars and J1417+1805 in under a minute (numpy). With a star's name it searches that star blindly, 20 to 720 cycles a day: Gaia alone, ZTF alone, both, and both after shuffling (numpy, finufft; a few minutes, about 2 GB of memory).
- `stars.csv`: the stars, catalogue values (Gentile Fusillo et al. 2021, hydrogen atmospheres), periods, a time of maximum, whether the star is counted, the rule passed, the control with other stars' Gaia data, and what an earlier public table holds.
- `epochs.csv`: Gaia G and ZTF g, r, the data that gave the periods. One row per Gaia transit or ZTF exposure.
- `unused.csv`: ZTF i (`i1`, `i2`) and Pan-STARRS g, r, i, z, y (`Pg` to `Py`), never used in the search.
- `neighbours.csv`: Gaia G of two neighbouring stars.
- `ztf_best_frequencies.csv`: the best ZTF frequency, 20 to 720 cycles a day, of the 304 stars where its gain in chi-square exceeds 45. Many are false or unchecked, so the star names are left out.
- `wrong_pairs.csv`: the control with Gaia data of one star and ZTF data of another.
- `make_figure.py`: draws the figure (numpy, matplotlib, pillow).

Magnitudes are relative to the median of each light curve (one filter, field and chip). Times are MJD, TDB, at the barycentre of the solar system. We dropped flagged Gaia transits, Gaia transits with fewer than three CCD measurements, Pan-STARRS detections with less than 85% of the image usable, and points more than 4.5 robust standard deviations from the median.

## How the stars were found
15,000 white dwarfs with a high catalogue mass, a high temperature or known magnetism, a small group of very light ones, and hot carbon stars with comparison stars; most are brighter than G 19.3. 14,001 have enough Gaia and ZTF data. Periods from 2 to 72 minutes. The rules were written before any light curve was opened:

- **Joint rule.** One wave is fitted to Gaia G and ZTF g, r together. Its gain in chi-square must exceed 46 and beat every other period by 10. Then the Gaia data are replaced by those of about 150 other stars, and after that the ZTF data. In both cases the gain must be out of reach of chance: extrapolated probability below e^-13.4, about 1 in 660,000.
- **ZTF-first rule.** The best period in ZTF alone must beat what scrambled ZTF nights reach once in the whole list. Gaia, asked only at that period, must show the wave (chance below 1%) with its maximum within 0.12 cycle, and both halves of the ZTF data must show it too.

Both rules also excluded, beforehand, waves within 0.012 cycles a day of a whole number (solar or sidereal days), or 0.031 to 0.040 from one, unless the gain in ZTF exceeds 200. ZTF makes false periods there: of the 304 stars whose best ZTF period gains more than 45, 65 lie within 0.012 of a whole number of cycles per solar day, where about 6 would be expected.

J1651-0307 and J1142+2936 pass both rules, J2219-1654 and J0632-1734 the joint rule only. J1417+1805, at 31.992 a day with a ZTF gain of about 70, falls under the exclusion and is not counted; apart from that it would pass both rules. Gaia turns once in six hours, so 32 a day could be a special frequency for Gaia too; but its visits to this star are no more regular at 32.0 a day than at random frequencies (length of the mean unit vector 0.10, median at random frequencies 0.11).

J1728+4256 passes only the ZTF-first rule; in the joint test its weaker direction reaches e^-12.5. Four more unlisted stars passed only a weaker version of the joint rule and are not claimed. Known periods, short-period pulsating stars and a possible close pair from the same search are not part of this page.

## Controls
- **Wrong pairs.** Gaia data of one star joined with ZTF data of another, 3 x 14,001 pairs, went through the joint rule. 144 passed the first threshold (`wrong_pairs.csv`). None passed the rule (the whole-number exclusion was not applied to them, which could only have removed some); two passed the weaker version; one had only two replacement stars and stays undecided.
- **Other stars' Gaia data.** For each of the five and J1417+1805, ZTF alone fixes the period and the moment. We then asked the Gaia light curves of 15,021 other stars for the same wave. Columns `other_stars_gain` and `other_stars_gain_and_moment` in `stars.csv` count those that gain as much, and those that also have the maximum within 0.1 cycle.
- **Second analysis.** All were measured again from the survey files with separately written code. The periods agree within their errors. The numbers here come from that second analysis; the rules were applied in the first.

## Earlier reports
Brian Jordan (26 December 2026, doi:10.5281/zenodo.25669278) published J1142+2936 with a period of 39.49089 minutes from ZTF, in a search of 91,681 white dwarfs. We found it after our own search was finished. The report names none of the other stars here.

Luis Bustabad Alonso (2026, doi:10.5281/zenodo.25558495), file `c012_full_48k_metrics.csv`, a ZTF search of 48,487 white dwarfs. Columns `earlier_table_days` and `earlier_table_note` give his period and class for each star. Version 1.1 of 26 December 2026 (doi:10.5281/zenodo.25679795) holds the same values.

## Gaia DR4's own flags
`phot_variable_flag` in `gaia_source` is VARIABLE for J1651-0307, J1142+2936 and J2219-1654, POSSIBLE for J1728+4256 and NON_VARIABLE for J1417+1805 and J0632-1734. `vari_classifier_result` gives J2219-1654 the class WD (variable white dwarf, probability 0.999) and the others none. `vari_classifier_feature` lists `ls_frequency` 13.367, 8.731 and 1.132 a day for J1651-0307, J1142+2936 and J2219-1654; the waves here are at 163.591, 36.464 and 174.761 a day.
