# Files

Tables
- `exposures.csv`: the 27 DESI DR1 exposures taken at least partly during the two lunar eclipses, and eight from the same nights outside the shadow. Umbral magnitude: how much of the Moon's diameter is inside the dark shadow (above 1: all of it; negative: only the faint outer shadow).
- `expected.csv`: model values for each exposure (`model.py`).
- `eclipse_dips.csv`: measured dips at 600 nm, per petal (tenth of the focal plane) and dark sky.
- `ordinary_pairs.csv`: the same measurement on 17 full-Moon nights without an eclipse (Moon above 15 degrees and at least 35 degrees from the field, at least 300 s, transparency above 0.7 or not measured), each exposure against the one with the highest Moon.
- `ordinary_ozone_curve.csv`: change of the moonlight per unit of Moon air mass on those nights, by wavelength, and the ozone cross-section.
- `dark_sky_changes.csv`: eclipse moonlight planted on the fourth of four moonless exposures in a row (30 nights), with the first three as dark sky.
- `line_shifts.csv`: Doppler shifts, median over petals, minus the Moon's own velocity. Ordinary nights: petals 0 and 5 only.
- `lamp_lines.csv`: mercury and sodium lamp lines on 2021-11-19.
- `moonless_exposures.csv`: the 120 random moonless exposures.

Scripts
- `check_numbers.py`: every number on the page, from the tables.
- `measure.py`: dips straight from DESI's public files (14 files for the eclipse, more for an ordinary night). Gives the table values, and the 05:28 UT dip with two coarser recipes.
- `line_shift.py`: the shifts of 2021-11-19 for one petal, from the public files.
- `model.py`, `make_figure.py`.

# History of the analysis

- Four AI agents measured the ozone separately. The first (all wavelengths fitted together) found a dip of 2.3 % at 05:28 UT; one that was told only the question found 2.4 % and 1.9 % with two dark skies; a sceptic fitted the ozone column with its own code; the last made these tables. None calls it a detection.
- The choice of dark sky and the way of subtracting it were changed after first results had been seen. An earlier version of this measurement subtracted band medians instead of pixels, which is not exact, and gave about 3.8 % on petal 0.
- The Doppler shift was fitted in three ways. With a solar atlas as template, whole exposures wander by 0.7 to 0.9 km/s within ordinary nights; with the night's own moonlight as template, as here, by about 0.4 km/s. Shifts of 1 km/s planted in moonless skies come back as 0.9 to 1.1 km/s.
- The oxygen band at 687 nm was looked at in one petal and gave nothing usable.
- The model uses rounded standard values for air density, Rayleigh scattering and the darkening of the Sun's edge. Two models written separately agree: 0.67 and 0.74 % for the ozone dip at 05:28 UT, 8.1 and 8.2 % at 04:49 UT. They were not compared with published eclipse spectra.
- The light at 06:37 UT (exposure 134922) is 1.3 times the level expected. The cause was not decided (thin cloud or stray light).
