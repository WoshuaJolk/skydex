# Files

- `check.py`: the numbers on the page, from the tables below. Needs no download.
- `build.py`: makes the tables from the public catalogues: `python build.py DR1_Table2.csv DR2_Table2.csv monaci_dgc_ids.csv OUT REDSHIFT_FOLDER`.
- `lines.py`: the search, used by both.
- `make_figure.py`: draws the figure: `python make_figure.py figure.webp` (needs matplotlib and pillow).

| Table | Content |
| :--- | :--- |
| `dropped.csv` | the 1,551 DR1 entries without a DR2 source within 3 arcmin and 150 km/s. `monaci`: one of the 70 candidates of Monaci et al. 2026. `dr2_within_6arcmin_300kms`: DR2 has a source a little further away. `strip`: in one of three strips of sky with a known fault (two with displaced DR1 positions, see the parent entry; one at Dec 30.4 to 31.4, RA 210 to 236, where DR2 also lacks known ALFALFA galaxies). `redshift_coverage`: at least 60 galaxy redshifts within 1 degree. `galaxy_at_velocity`: a galaxy within 3 arcmin and 100 km/s |
| `kept_by_frequency.csv` | per 0.05 MHz (`mhz` = lower edge), candidates left out: DR1 entries that DR2 lists (`kept`; with and without a galaxy where redshifts are plenty), summed drop chance of all DR1 entries (`chance_all`; `chance_strict` without moved entries and strips), and DR2 entries that DR1 did not have |
| `returned_candidates.csv` | the ten candidates that DR2 lists |
| `build.json` | totals; false-alarm rates of the search |

# Inputs

- FASHI DR1 Table 2 (41,741 entries) and DR2 Table 2 (156,411): links on https://zcp521.github.io/fashi
- `monaci_dgc_ids.csv`: in the code folder of the parent entry
- Galaxy redshifts, saved as csv files with the columns ra, dec, z in one folder, from https://datalab.noirlab.edu : `SELECT ra,dec,z FROM sdss_dr17.specobj WHERE z>0.001 AND z<0.09 AND zwarning=0 AND class='GALAXY'` and `SELECT mean_fiber_ra AS ra,mean_fiber_dec AS dec,z FROM desi_dr1.zpix WHERE z>0.001 AND z<0.09 AND zwarn=0 AND spectype='GALAXY'`

# How the search works

A window of 0.4 MHz moves in steps of 0.05 MHz. The expected number is the summed drop chance of all DR1 entries in the window, scaled to the drops really seen 0.5 to 4 MHz away. The drop chance is a smooth logistic model of signal-to-noise ratio, width, flux and frequency. A pile-up is kept when its Poisson probability is below 1e-5.

A first version took only the share of dropped entries beside the window as the expectation and a limit of 1e-4. It also flagged 1305.85, 1360.15 and 1369.75 MHz, but gave about 0.6 false pile-ups per search on matched sets of kept entries, because weak entries are not spread evenly in frequency. The final version gives 0.002 to 0.02 (`build.json`). The blind second analysis used other windows and its own model, and found 1323.5, 1328.9, 1346.6, 1375.1, 1398.1, 1402.0 and 1415.2 MHz, and more weakly 1369.7 MHz.

`check.py` prints a few more tests than the page quotes. The excess at the seven frequencies is 136 of 1,491 entries (9%), 126 of 1,189 (11%) without moved entries and strips; the blind analysis has 165 of 1,491 (11%) in wider windows. Test 4 finds the frequencies in nine tenths of the scan tracks and counts in the last tenth: 94 of 1,491 (6%). Test 6: entries with a galaxy at their velocity were also dropped more often at the seven frequencies (10 of 611) than beside them (24 of 6,162). Test 7 asks whether new DR2 entries at the seven frequencies lack galaxies more often: 1.21 times the expected number, against 1.01 +- 0.13 for a moved list, so this stays open. In test 8, dropped entries near any interference line printed by Shu et al. 2026 are 1.22 times the expected number, against 1.00 +- 0.13 for moved lists (6% as high), so the match of three single lines is no proof of a cause.
