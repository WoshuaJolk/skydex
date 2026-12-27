# TESS pictures taken during CHIME fast radio bursts

`python3 check_numbers.py` recomputes the numbers on the page from the tables here (standard library only).

Magnitudes are TESS magnitudes, 20.44 - 2.5 log10(electrons per second), averaged over the picture. "Moment" counts pictures from the one being exposed when the burst arrived (0), using the arrival time without the radio delay.

| File | Content |
|---|---|
| bursts.csv | 315 bursts of the second and third search. `inside`: chance that the burst lies in the pixels read and inside the 95% level of its map (`_worst`: calibration from 23 bright bursts). `found_15.5`: chance that a flash of magnitude 15.5, confined to that one picture, would have been found, `inside` included. Columns `second_...`: the second search, which took the CHIME levels at face value |
| flashes.csv | Flashes of the third search, signal-to-noise 6 or more, at moments -2 to 2. The page counts those with `shape` 0.90 or more and at least 3/4 of the light of the tested magnitude. Widths (Gaussian sigma, pixels) were measured for those counted at magnitude 17; `narrow` = 1 when narrower than every star measured in the same cut-out in at least one direction |
| first_search_fields.csv | 429 fields (357 bursts with a usable flash test, `flash_test` = 1). Multiply `p_...` by `found_...` for the chance of finding light |
| first_search_flashes.csv | Flashes of the first search at moments -5 to 5 |
| map_calibration.json | Share of bursts with better places inside each level (0.0001, 0.25, 0.5, 0.68, 0.9, 0.95, 0.99, 1) of the CHIME maps |
| maps_check.csv | The bursts behind that calibration. FRB 20190606B is left out because its name appears twice in the baseband table |
| exact_places.csv | Light at exactly known places, picture by picture (electrons per second) |
| recount.py, widths.py, exact.py | Third search, width test and photometry at exact places. They need TESS cut-outs and CHIME maps, which are public but not attached. Run widths.py in the folder of recount.py |
| make_figure.py | Draws the figure |

The code of the first and second search is not attached; their results per burst are.

The noise estimate and one detail of the map weighting in recount.py were corrected after its first run, which had lost flashes in the pictures without a burst. The cuts were not changed. The width test was added after the flashes had been seen; the limits do not use it.
