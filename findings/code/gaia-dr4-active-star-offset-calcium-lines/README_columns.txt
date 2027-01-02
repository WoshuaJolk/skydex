stars.csv (one row per star, speeds in km/s)
half: explore = used to build the method, confirm = locked test. group: active = Gaia activityindex >= 0.05, inactive < 0.03.
survey: the comparison survey. teff_survey: temperature from that survey (K). teff_template: temperature of Gaia's template spectrum (rv_template_teff).
grvs_mag: brightness in Gaia's spectrometer. vsini_galah: rotation from GALAH DR4, where available. vsini_fit: rotation step chosen by spectra.py.
rv_gaia: Gaia DR4 radial_velocity. rv_survey: APOGEE DR17 or GALAH DR4 velocity. survey_flag: GALAH flag_sp (0 = no warning); for APOGEE, the flag column of the parent entry.
shift_full, shift_core_cut, shift_ca_cut: leftover shift in Gaia's rest frame from spectra.py, using the full spectrum, with 0.06 nm cut each side of the calcium lines, and with 0.8 nm cut. A positive value means Gaia's speed is too negative. shift_ca_cut_error: formal error of the last one.
shift2_*: the same from the second program: calcium cut, nothing cut, and calcium cut using only wavelengths below or above 856.5 nm.
catalogue.csv: the sample of the entry gaia-dr4-active-dwarf-velocity-bias with Gaia's template temperature added. A star in both surveys has two rows.
templates.csv: average spectra of 3 to 8 bright slow dwarfs per template temperature, scaled to a median of 1. Vacuum wavelengths.
gagne_table.csv: offset by template temperature from Gagne 2026, https://doi.org/10.5281/zenodo.25456198, CC BY 4.0, unchanged.
halpha_stars.csv: low_halpha 1 = lowest 1% of GALAH H-alpha at its temperature, 0 = matched star from the middle of the range. gaia_minus_galah and shift_ca_cut in km/s. Gaia's index was not collected for the comparison stars, so it is blank there.
