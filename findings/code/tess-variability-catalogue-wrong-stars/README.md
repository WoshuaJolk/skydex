# Which star does the rhythm belong to?

Run `python check.py` (numpy, pandas; no network): it prints the counts and shares on the page from the tables here. Two numbers come from the full tables and are not printed: the 37% of signals without a contamination ratio, and the 131 signals that need more than all of the neighbour's light.

| File | What it is |
|---|---|
| `wrong_star_signals.csv` | The list: 1,380 signals up to 5 days whose rhythm is that of another star |
| `short_signals.csv` | All 4,889 signals of 0.1 to 0.3 d in the catalogue: verdict from Gaia, VSX neighbour with the same rhythm |
| `counts.csv`, `counts_fine.csv` | Signals tested and found per period class, with the five sets of borrowed periods |
| `listed_star_check.csv` | Does Gaia see the rhythm on the listed star itself? The 323 cases of the list where it would show at 5 sigma or more |
| `pixel_check.csv` | 58 random cases in the TESS pixels |
| `sky_check.csv` | The pipeline's sky level in 12 upside-down and 8 in-step cases |
| `gaia_test.py`, `examples.csv` | The Gaia test, on three listed stars and their neighbours |
| `vsx_check.py` | The second route from the raw public tables, for the whole catalogue |
| `make_figure.py` | Draws the figure |

## Columns of the list
`fit`: 1sin, 2sin-1, 2sin-2 or acf, the table and signal in the catalogue. `P_listed`, `eP`, `T0` (time of maximum, BJD - 2457000): from the catalogue. `semi_amp_ppm`: listed amplitude (half of it for acf, where the catalogue gives peak to peak). `ra`, `dec`: listed star at epoch 2017.5. `amp_gaia`: semi-amplitude of the neighbour in Gaia G (fraction). `L`: strength of the rhythm, -(n-3)/2 log10(1-p), p = share of the scatter explained by the sine. `phase`: maximum of the neighbour minus listed maximum, in cycles. `sense`: in step (within 0.15), upside down (over 0.35) or unclear. `listed_star_gaia_snr`: how strongly Gaia would show the listed amplitude on the listed star itself; `listed_star_L`: its strongest peak within 0.6 of the listed frequency error, four times the difference allowed for neighbours; for a fair test use `listed_star_check.csv`. `vsx...`: VSX entry at the neighbour.

`short_signals.csv`: `gaia` is the verdict from the light curves (neighbour, listed star, undecided, not tested), `gaia_snr` how strongly Gaia would show the listed amplitude on the listed star. `vsx_neighbour`, `vsx_P`, `vsx_sep_arcsec`: VSX star 3 to 126 arcsec away with 1 or 2 times the period. `vsx_own`: 1 if VSX has the listed star itself (within 3 arcsec of its place in 2000 or 2016) with that rhythm.

`listed_star_check.csv`: the light curve of the listed star, tested like a neighbour (`gaia_test.py`). `expected_sigma`: how strongly the listed amplitude would show. `L`, `amplitude_ratio` (to the listed amplitude) and `phase` (as in the list): the best sine at the listed period. `shifted_...`: the same at up to 22 frequencies at least 0.022 per day away, and how many of them gave L above 3 and above 4.

## Rules
- Catalogue: TESS-SVC v1.0 (doi:10.17909/f8pz-vj63). Tested: 75,250 of 94,933 signals. The other fifth lies in sky regions kept closed for another project's final test; they were chosen without regard to TESS.
- Neighbours: every Gaia DR4 source with a light curve, 2 to 126 arcsec away (six TESS pixels).
- Sine at the listed frequency, within 0.15 of its listed error or 0.0007 per day, whichever is larger. L above 10. The frequency must be the neighbour's own strongest one between 0.02 and 25 per day, or a ratio of small numbers to it.
- Light: the amplitude and brightness of the neighbour must be able to make the signal with 0.3% to 150% of its light. In 131 cases of the list more than 100% is needed. The two bands differ, but some of these may be wrong.
- Chance: the same rules, with the period of another listed star of the same kind, five times. Matches are counted under the period that was tested.
- Several rules (frequency window, strongest rhythm, 2 to 126 arcsec, the limits of the cool group) were set after a first look at the matches. The borrowed periods went through the same rules.
- 3,848 artificial steady waves put into neighbours' light curves: 97% came back.
- A second program, written separately, repeated the search from the raw light curves for 160 random signals of 0.1 to 0.3 d. It named the same star in all 34 cases of the list, three more where the list has none, and found nothing at 20 shifted periods per star.

## Weak points
- Signals over 5 d: 22 matches against 15 by chance. They are not in the list.
- Signals of 2 to 5 d: 43 matches against 3 by chance.
- Under 0.1 d, 8 of 39 neighbours are neither in step nor upside down. We do not know why.
- TIC 279918206 is probably a chance match (see `note`).
- For a single row of the list, the listed star may vary too: only 159 listed stars are tested by Gaia at 10 sigma or more, and at 5 to 10 sigma a single case is not decisive.
- VSX route: VSX gives positions for the year 2000, so 27 fast-moving listed stars (such as AW UMa) first matched themselves; they are now left out. In 7 of the 788 matches in the tested sky Gaia finds the rhythm on the listed star.
- VSX route: a match must agree within 0.3 of the listed frequency error (typically 0.0045 per day). A stricter limit of 0.0007 per day cuts through the real matches and gives 43% for the cool group instead of 64%.
- Pixels: 60 cases were drawn at random before the 126 arcsec limit was set; 58 lie inside it. A first analysis with a model of the star image put 54 on the neighbour and called 4 too weak; the simpler second one in the table finds 56 clear.
- Pixels, reverse test: of 25 random cases that Gaia puts on the listed star, the first analysis put 17 there, called one too weak and put 7 elsewhere. Two of the 7 are on the listed star when read by eye; the other five have periods over 0.7 d, where drifts in the images disturb the test.
- Sky level: 12 upside-down and 8 in-step cases drawn at random (periods under 1 d, listed star fainter than T = 8). `sky_snr` and `sky_phase` are our two measurements in the SPOC 2-minute files (SAP_BKG, SAP_FLUX), with the trend removed in different ways. Phases are against the neighbour in Gaia.
- HIP 71348, listed with the 3.47 hours of the contact binary EN Octantis, 67 arcsec away: magnitude 6.82 and type M4III from the Hipparcos catalogue. Gaia is far too coarse to see 310 ppm in this star itself.

Data: TESS-SVC (Fetherolf et al. 2023), Gaia DR4 (ESA/Gaia/DPAC, CC BY-NC 3.0 IGO), VSX (AAVSO, version of 2026-11-16), TESS images and SPOC light curves (NASA, MAST).
