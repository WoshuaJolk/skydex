# Peyton-R38 to Peyton-R77: files

- `catalog.csv`: the 40 finds, one row each. `ra_deg` and `dec_deg` (J2000) are those of the likely home galaxy, or of the middle of the light for Peyton-R52 and R65. `what` says what was seen, `seen_by` which telescopes show it, `listed_before` what others had listed, `evidence` how sure we are that the light and its shape are real (`strong` or `fair`), `first_report` and `first_report_link` who had it first. `size` is in arcminutes, `size_kpc` the length in kiloparsecs for H0 = 70 km/s/Mpc and a matter density of 0.3, `radio_144_MHz` and `radio_1400_MHz` the light, and `spectral_index` the slope between the two.
- `spectra.csv`: the light of Peyton-R66 and R65 in four surveys, from fits of LOFAR's picture of the glow to the other maps. The errors are the scatter of 200 copies laid on other places, and 10 percent for LOFAR.
- `slopes.py`: the slopes from these numbers. It prints -1.79 +/- 0.09 for Peyton-R66. The paper has the same slope with +/- 0.08.

Everything else (measurements, second check, list of the 762 patches, pictures, programs) is in the folder `data_release_6` of https://github.com/ogienet/peyton-survey. Our tables and texts are under CC BY 4.0. LOFAR's pictures of the finds are under CC BY-SA 4.0 and are only there.
