# Wrong times in the plate archive APPLAUSE: files

`python3 numbers.py` counts every number of the entry that comes from these tables. It needs Python 3, nothing else.

**corrected.csv**, 967 exposures on 853 plates:
- `archive_id`, `plate_id`, `plate_number`, `exposure_number`, `exposure_id`: as in APPLAUSE DR4. 102 is Hamburg's large Schmidt telescope, 110 its small one, 5 Potsdam's Ross camera.
- `recorded_ut`, `recorded_jd`: start of the exposure as the archive listed it on 27 December 2026.
- `corrected_ut`, `corrected_jd`: start as we work it out, in Universal Time.
- `corrected_east_longitude`, `corrected_latitude`: where the telescope stood. It differs from the archive only for 110.
- `uncertainty`, `evidence`: how exact, and what shows it.
- `impossible_as_recorded`: 1 if the Sun stood more than 1 degree above the horizon or the field more than 1 degree below it in the middle of the exposure.
- `fits_as_recorded`, `fits_corrected`: 1 if the Sun stood at least 10 degrees below the horizon and the field at least 15 above it.
- `status`: **C**, checked (the hunt's word is "confirmed"): the star time in brackets on the same envelope agrees with the middle of the corrected exposure to one minute (452 plates with a single exposure). **P**, provisional: all others. All corrected times are worked out from the written ones, none is measured on the picture.

Nine exposures don't fit the night even at the corrected time (`fits_corrected` = 0). Eight show Comet Kohoutek, low or in twilight. The ninth, KSB0840, lies in daylight and stays unexplained.

**left_out.csv:** 81 exposures from Hamburg and 6 from Potsdam of the same runs that we don't correct, and what the envelope says.

**archives_checked.csv:** for each of the archive's parts how many exposures we could judge, how many are impossible as listed and how many still are after all known corrections. A part without impossible exposures can still hold errors of one hour or wrong years.

**still_impossible.csv:** the 181 exposures that stay impossible, with the heights of Sun and field in degrees.

**Not counted here:** the tests with invented errors, the nameless groups and the two readers of the envelopes.

**Credits.** APPLAUSE DR4, doi:10.17876/plate/dr.4, CC0. Errors named first by others: C. Bucher, Damian Faye, Anthony Mercer, Jeffrey Valle. Text and tables CC BY 4.0, program Apache 2.0.
