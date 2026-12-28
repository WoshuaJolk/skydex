# Magnetic white dwarfs whose lines change between single SDSS exposures

Run `python check.py` (numpy, scipy): it prints every number on the page from the tables here.

- `magnetic_stars.csv`: the 212 magnetic white dwarfs. `sn`: signal-to-noise ratio of the summed spectrum. `exposures`: number used. `spectrographs`: 1 = SDSS-I/II, 2 = BOSS, 3 = both. `contrast`: log10 of the strength of the line pattern relative to the noise at equal signal-to-noise. `chi2`, `dof`, `p`: scatter of the line strength between exposures of the same file, and the chance of it. `p_within_nights`: the same, comparing only exposures of one night. `changes`: 1 if p < 0.001. `earlier_report`: what we found for the 40 stars that change; empty means that we found none, not that none exists.
- `exposures.csv`: `change` is the strength of the star's own line pattern in that exposure relative to the average of the file (+0.10 = 10% stronger), with its error. `spectrum` is plate-MJD-fibre in SDSS DR17.
- `other_stars_1.csv`, `other_stars_2.csv`: all other usable white dwarfs, same columns.
- `stand_ins.csv`: steady stand-ins. The exposures of a neighbour on the same plate are divided by its own average and multiplied by the average of the magnetic star, with noise added up to the magnetic star's level. Neighbours with at least 0.7 of the star's signal-to-noise ratio exist for 187 of the 212 stars.
- `measure.py`, `stand_ins.py`: the measurement, for SDSS files you download yourself.
- `example_spectra.csv`, `make_figure.py`: the figure.

Sample: list of SDSS spectra in Gentile Fusillo et al. 2021, signal-to-noise 10 or better, white dwarf classes, without cataclysmic variables and stars classed with a red companion. Used if a file has three or more exposures, the line pattern is over 10 sigma and the middle error per exposure is below 15%. Magnetic: class DAH, DBH, DZH and similar, or MWD, in any of the star's rows.

Errors include a floor of 0.7% (SDSS-I/II) and 0.4% (BOSS), set so that ordinary hydrogen white dwarfs of 0.5 to 0.7 solar masses show the scatter that chance predicts.

Second program with stricter rules (page, last row of the table): other line measure, chance below 1.8 in 100, then five vetting rules, among them that two or more lines change together and that neighbours on the plate do not. It left out stars that were on earlier lists of variables, and possible pairs. Its count (14 of 164, 18 of 9,095) is the one fixed in advance; a later test for stray light added to the spectrum would remove stars from both groups.

One of the 212, WDJ183131.64+420220.33, has the class MWD in the source list but is a cataclysmic variable in VSX. It does not change here. Without it the count is 40 of 211.

SDSS: www.sdss.org. Made with AI agents (Claude).
