# AT 2026acwm: files

- `alerts.csv`: the 715 exposures in which ZTF raised a "brighter than the comparison image" alert within 1.5 arcsec of the star (739 alerts in ALeRCE's table service, asked on 2026-12-28; 24 exposures were in the table twice). Start of the exposure (MJD, UTC), band, difference-image magnitude and its error, alert number.
- `catalogue.csv`: the 337 red (r) and near-infrared (i) magnitudes of the ZTF data releases, from the SNAD mirror (asked on 2026-12-28; last point July 2025). Times are already corrected to the Sun. These are brightnesses of the whole star, not differences.
- `period.py`: finds the period, runs every control and writes `numbers.json`. The method is described at the top.
- `make_figure.py`: draws the figure.

## Results worth knowing
- `numbers.json` was made by `python period.py`, which uses a fixed random seed, so a second run gives the same file.
- 2023 alone does not pass: its best period is the right one, but shuffled copies of it reach a higher power.
- In 2024 alone half the period (46.6 minutes) fits almost as well (power 0.40 against 0.43), because the two humps are then nearly alike. All years together decide for 93.2 minutes (0.36 against 0.26).

## Controls in `period.py`
- Magnitudes mixed within each band and month, 100 times per data set.
- Whole nights moved by a random time up to 90 minutes, 100 times per data set. This keeps every night as it was and destroys only the clock between nights.
- Each season predicted from the other data, with a period found without it.
- The same search on the catalogue magnitudes. They come from the same telescope and mostly the same exposures, so this is a check on the photometry, not a second telescope.

An alert exists only when the star is well above the comparison image, so the faint parts of some cycles are missing from `alerts.csv`.

Running time: `period.py` makes hundreds of shuffled searches and needs 10 to 25 minutes on an ordinary computer.
