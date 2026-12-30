# Files for the four infrared candidates

`python3 recount.py` works out the fading, the days, the color and the agreement of both readings again. It needs plain Python 3 and nothing else.

- `lightcurves.csv`: both readings on every visit of WISE, March 2014 to spring 2024, at 3.4 and 4.6 micrometers, in magnitudes. `first_reading` says whether the light was seen; "not seen, limit" means fainter than `first_mag`, and "at least as bright" means overexposed. `first_hint` is a weak trace that doesn't count as seen. `second_limit` stands where the second reader saw nothing.
- `older-stars.csv`: what older catalogs list within 12 arcseconds of the four places, with their distance and magnitudes.
- `lists.csv`: the lists we asked, the day, which of the four each could have had, and what it has.

## Limits fixed before

The plan was fixed on 23 December 2026, before any picture of the four places was opened. Its text isn't public. This is what it and its later parts asked.

- **Before opening:** with the place covered, invented stars are planted in the same pictures. At least 30 must come back. Otherwise the place stays closed.
- **Two merged stars:** at 4.6 micrometers, a fall within half a year of at least 2.5 magnitudes after subtracting the error, or within a year of at least 4.0, speaks against a merger like the known ones.
- **The slow ones against known objects:** the fall after 1, 2 and 3 years, counted from the first visit that isn't overexposed, must each lie within 0.5 magnitudes of a known object's. "Possible" if at least one fits. "Unlikely" only if the upper limit of the share is below 10 in 100. For J1809-1811 3 of 6 usable novae fit (FM Cir, V549 Vel, V5668 Sgr) and 0 of 6 young stars. For J1845-0307 no visit met the rule for a first visit.
- **Near star:** a dwarf nova would have to be nearer than about 460 light-years (J1817-1639) or 360 (J1822-1237) to look this bright. Gaia's list has no such star within 5 arcseconds.

**Second reading** (fixed on 24 December 2026, before the reader started):

- It counts only if the known nova V6594 Sgr, hidden among the pictures, comes back in at least 80 in 100 lines, and the reader's planted stars have a middle error of at most 0.25 magnitudes.
- A line holds if both values agree within 0.30 magnitudes (0.40 for very bright or faint ones), or within three joint errors but never more than 0.60. "Not seen" holds if the reader sees nothing clearly brighter than our limit.
- "Repeated" if at least 90 in 100 lines hold and the main numbers of each light hold, too. All four were repeated: J1822-1237 in 42 of 42 lines, J1817-1639 in 42 of 42, J1809-1811 in 41 of 41, J1845-0307 in 39 of 39.
- One of these marks, for J1809-1811, was changed after a test with invented readings, before the reader's pictures existed.

Data: NEOWISE and AllWISE (NASA/IPAC), from the public copy at Amazon; Kang and others 2026 from China's National Astronomical Data Center; Spitzer GLIMPSE, 2MASS and GLOSTAR through VizieR; Gaia DR3 (ESA). Our tables: CC BY 4.0.
