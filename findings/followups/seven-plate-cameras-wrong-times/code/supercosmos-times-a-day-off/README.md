# Right times for the SuperCOSMOS photographs: files

Our own are the times of Siding Spring and ESO, 3,291 photographs. The days of the first Palomar survey are Donal Hill's, the times of the second Thomas Coffy's.

`python3 numbers.py` counts the numbers of the follow-up again. `python3 numbers.py eso 4699` gives the right time of one photograph (`siding-spring`, `eso`, `palomar-first` or `palomar-second`, then the plate's number). It needs Python 3, nothing else.

**The four tables of times**, one row for each plate in the archive's table Plate.
- `survey`, `plateID`, `plate`, `field`: as in the archive. `plateID` is the best key: two plate numbers stand on two photographs each, and 60 photographs of the first Palomar survey stand in the archive twice, north and south.
- `archive_day` (utDateObs), `star_time` (lstObs, at the start), `exposure_minutes` (expLength), `archive_mjd` (mjd): the archive's own columns.
- `right_mjd`, `right_middle_UT`: middle of the exposure, Universal Time. Empty if we can't tell.
- `archive_is_early_by_days`: right minus archive. An added day is 0.9973 days, 3.9 minutes less than 24 hours, because the hours come from a clock that follows the stars. In the first three tables it is given as 1.
- `where_from`: whose day it is. "Hill" is Donal Hill's list, with Hill's word for the source in brackets.
- Only in `palomar-second.csv`: `ra_degrees`, the center of the field; `stsci_plate` and `start_UT_coffy`, name and start in Thomas Coffy's list; `day_agrees`, whether Coffy's day is the archive's; `how_sure`, Coffy's word. The middle is Coffy's start plus half the archive's exposure.
- 25 plates of the infrared Palomar survey were taken at Siding Spring and stand in `siding-spring.csv`. For three of them the archive worked with Palomar's place on Earth, so they are six hours off.

**Rules.** Siding Spring: archive's day and star time, hours brought into 0 to 24. ESO: the same, plus a day if the exposure began between 0 and 12 h. First Palomar survey: archive's hour, Hill's day. Second: Coffy's start. No time is given if the Sun stood less than 9 degrees below the horizon at any moment of the exposure (five plates), or if the day itself is in doubt.

**wrong-dates.csv**: 69 photographs in 71 rows. `probably_wrong`: the archive's day, its decimal year (`archive_epoch`), both, or cannot tell. `picture_header`: date in the header or list of the Digitized Sky Survey, often the evening's. `year_by_the_stars`: from the drift of the stars. `found`: by the first search, with Coffy's list, or what the first search had said.

**coffy-asteroids.csv**: the 92 plates of Coffy's `asteroid_checks.csv` that stand in the archive's table, too, with the day that the asteroid's trail gives.

**Not recounted here:** the asteroids of Siding Spring and ESO, the comparison with the observatories' lists, the height of the Sun, the drift of the stars, the 7,437 of 7,706 plates in the Wide-Field Plate Database, and the repeats without names.

**Credits.** SuperCOSMOS Science Archive, Wide Field Astronomy Unit, University of Edinburgh. Days of the first Palomar survey: Donal Hill, https://doi.org/10.5281/zenodo.23677262, CC BY 4.0. Times of the second: Thomas Coffy, https://skydex.org/poss2-plate-dates-and-times, CC BY 4.0. Our text and tables CC BY 4.0, program Apache 2.0.
