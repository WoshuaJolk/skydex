# Files

`python check.py` (numpy, pandas; under a minute) prints the measured numbers on the page from the tables. The count of planets larger than 8 Earth radii uses published stellar radii, which are not in the tables.

- `planets.csv`: 466 planets. `group`: `tess` = the 228 TESS-dependent planets of Han et al. 2025 (table 3), `tessfree` and `kepler` = their two comparison groups, `control` = 179 planets found by ground surveys (WASP, HATNet, HATSouth, KELT and others) with a radius ratio published before July 2018, hosts known to have been observed by Kepler or K2 left out. `rp_tglc` is their TGLC planet-to-star radius ratio, `rp_published` the published one (for their planets: their table, TGLC x (1 - f)). Period, transit time, impact parameter and duration: NASA Exoplanet Archive; the transit time with the smallest error in late 2016 was used. `neighbour_light`: summed light of all other Gaia stars within 63 arcsec (3 TESS pixels) over the light of the host. `u1`, `u2`: limb darkening for each band (Claret 2017, 2019).
- `visits.csv`: every Gaia visit between first and last contact. `loss`: 1 - flux / median flux outside transit; `error`: the larger of the quoted error and the star's own scatter outside transit.
- `sectors.csv`: `raw` = transit depth in SPOC SAP_FLUX (2-minute data averaged to the TGLC exposures), `tglc` = depth in TGLC `aperture_flux`, both divided by the published depth. `at_cutout_edge`: the NEAREDGE flag of TGLC. `tglc_level`, `real_level`: median TGLC flux, and SPOC flux corrected for aperture and crowding, both over 15000 x 10^(-0.4 (T - 10)) electrons a second. `han`: (TGLC / published radius ratio)^2 of Han et al. for that sector.
- `zero_test.csv`: the Gaia fit with all transits moved to random other times, 300 times.
- `collect_gaia.py`, `collect_tess.py`: how the last three tables were made; they need the light curves. `transit.py`: light lost in a transit (agrees with the `batman` package to 0.002% of the depth). `make_figure.py`: the figure.

# Rules and changes

The main cuts (G 6 to 15, depth over 0.2%, transit time known to a quarter of the transit, scatter under half the depth, visits beyond 3 sigma count less) were written down before the first Gaia light curve of these stars was opened. Ten visits outside transit and no grazing transits were added for this version. One flag rule was dropped after a first look: it removed every star brighter than G 12. That first look, with 29 planets, gave 1.02 +- 0.03 (published) and 0.93 +- 0.05 (TGLC).

The Gaia part was done five times with separate code and partly different planet values. Published: 0.999, 1.005, 1.014, 1.020, 1.007. TGLC: 0.905, 0.908, 0.921, 0.930, 0.909. Control: 0.996, 0.992, 0.995, 0.993, 0.988. They used 82, 84, 151, 167 and 86 planets; the last is the one here.

# What is weak

- Two visits of TOI-1181 b lose 36% of the light, which no planet does. With no limit on such visits the error grows to 0.11 and Gaia decides nothing.
- If the planets count more evenly (each error with a common extra scatter added), Gaia gives 1.01 +- 0.02 (published), 0.92 +- 0.02 (TGLC) and 0.97 +- 0.01 (control). The TGLC radii then miss the control by 2.3 sigma instead of about 3. Single planets scatter by 16% beyond their errors (controls 12%), unexplained.
- TOI-4329 b (1.23 times the published depth) and TOI-2109 b (1.21) have Gaia dips deeper than either set of radii predicts. Without them: 0.99 +- 0.01 (published) and 0.89 +- 0.01 (TGLC). TOI-2803 A b alone has 32% of the weight; without it: 1.02 +- 0.02 and 0.92 +- 0.02.
- With under 3% neighbour light (30 planets) Gaia gives 1.05 +- 0.03 (published) and 0.93 +- 0.03 (TGLC); the control on such stars gives 0.97 +- 0.02.
- The TESS part takes stars with a raw depth known to 5%. With neighbour light up to 3% (34 planets) TGLC over raw is 1.15 +- 0.01.
- The TESS part holds for `aperture_flux` only, the column that matches the fits of Han et al. The same fit to `psf_flux`, on the same 57 sectors of 21 planets, gives 0.99 +- 0.06 of the raw depth, but single sectors run from 0.68 to 1.52. These values are not in `sectors.csv`; put `psf_flux` for `aperture_flux` in `collect_tess.py` to get them.
- The published depths mostly come from TESS data too, so raw TESS pixels agreeing with them is no independent proof of the published sizes. Gaia is.
- Why TGLC agrees with Kepler for Kepler planets, but not here, is not explained.
