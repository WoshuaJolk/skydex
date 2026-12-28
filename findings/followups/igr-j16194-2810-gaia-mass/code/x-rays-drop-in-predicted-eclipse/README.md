# IGR J16194-2810: X-ray flux in the predicted eclipse window

Quick check, about a minute, numpy only: `uv run --with numpy python check.py`. It prints the measured numbers and writes `results.json`. With a file name (`check.py profile.csv`) it also writes the points of the figure.

| File | What it is |
| --- | --- |
| `bat_bins.csv` | Swift/BAT, bins of 1.04 days that start anew in each orbit. Rates and errors in 1e-5 counts per second, as given in the survey files |
| `maxi_box_bins.csv` | MAXI, same bins: exposure (relative), counts in the source box minus scaled side boxes, and their variance, at 4-10 and 2-4 keV |
| `maxi_fit_chunks.csv` | MAXI, 4-10 keV, one row per 2 days: counts in the field (stands for the exposure), fitted source counts, error |
| `bat_controls.csv` | The source (J1619.4-2808) and eleven neighbours, from the single snapshots. `ratio` = inside / outside; `sets_as_low` = random sets of windows with a ratio as low |
| `maxi_blanks.csv` | Empty places, in units of the source's flux outside the window. Place B is not quite empty: faint emission about 1.5 degrees away |
| `bat_zero.csv` | Zero level of BAT, from IGR J16418-4532 inside its known eclipses, for the whole eclipse and its middle 80% and 60% |
| `profile.csv`, `make_figure.py` | The figure |

Each ratio has two errors: counting noise alone, and the scatter between orbits. The page quotes the second.

Times are MJD (UTC to within a minute or two). Two traps. One BAT snapshot (MJD 57028.52) has an error thousands of times too small and must be left out. MAXI event files before MJD 55130 flag quality in another way and are not used.

Two numbers on the page lean on our first BAT run, which cut noisy snapshots differently and is not in these tables. With the orbit of Nagarajan et al. it gave 0.52 to 0.55 (here 0.64), hence "0.5 to 0.6". With Mathur's orbit at 14-195 keV, random windows were as low in 15 of 100,000 sets (here 4 of 100,000); doubled for the two orbits tried, that is the page's 3 of 10,000.

## From the public files

1. BAT: `BAT_157m_eight_band_snapshot_SWIFT_J1619.4-2808.lc.gz` and the neighbours' files from https://swift.gsfc.nasa.gov/bat_survey/bs157mon/8band_snapshot_lc/ , then `bat_tables.py . FILE [FILE ...]` (needs astropy). `bat_zero.py bat_zero.csv FILE` does the zero level, with the file of SWIFT_J1641.9-4531.
2. MAXI: `maxi_download.py EVENTS 581`, the same for 550 (and 549 for two of the empty places); about 25 minutes each. Then `maxi_transits.py EVENTS target.npz 244.8889 -28.1278 581 550`, `maxi_image_fit.py EVENTS fit.npz` (needs healpy) and `maxi_tables.py . target.npz fit.npz`.
3. Empty places: `maxi_blanks.py maxi_blanks.csv fit.npz target.npz A.npz ...`, positions in `maxi_transits.py`.

Orbit: Mathur 2026, version 2 (doi:10.5281/zenodo.25161156), period 192.588 days, giant in front at MJD 59748.7.
