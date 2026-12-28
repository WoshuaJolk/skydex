# The 2016 flare of J040608-251748 in ATLAS

`uv run --with numpy python check.py` prints every number of the follow-up in a few seconds and writes `nights.csv`. `uv run --with numpy,matplotlib,pillow python make_figure.py` draws the figure.

| File | Content |
|---|---|
| `atlas_exposures.csv` | Answer of the ATLAS forced photometry server for RA 61.53504, Dec -25.29686 on difference images: 863 exposures of 30 s, MJD 57297 to 58569. Filter c (cyan) or o (orange); flux and error in microjansky (AB); `chi_n`: quality of the fit; place on the chip and image width in pixels; 5-sigma limit and sky in magnitudes; name of the exposure |
| `nights.csv` | One row per night: flux against the comparison image, its error, the light of the flare with the zero level from before the flare and from winter 2018/19, and the prediction from Gaia |
| `gaia_g.csv` | Time, G flux and error, copied from `gaia_epochs.csv` of the parent entry |
| `passbands.csv` | Gaia G (from the parent entry) and the ATLAS filters (`Misc/Atlas.cyan`, `Misc/Atlas.orange` of the SVO Filter Profile Service) on the same steps |
| `build_tables.py` | From the downloaded files to these tables |

**Cuts.** Exposures with an error above 100 microjansky (58, moon or cloud) or `chi_n` of 3 or more (2, values 10 and 37) are dropped. The two bad fits, on 2018-03-06 and 2019-03-01, read +81 and +228 microjansky while the other exposures of their nights show nothing. A night is the weighted mean of its exposures. Its error is raised where the exposures disagree, and has a floor of 3 microjansky.

**Prediction.** Gaia's added light in G on Gaia's dates, joined by straight lines in the logarithm, times the ratio of the filters for a black body of 25,000 K as seen from Earth, dimmed by Galactic dust as in the parent entry (E(B-V) 0.039).

**Errors.** Nights drawn again and again, plus the error of the zero level.

**Other cuts tried.** Errors up to 50 microjansky, only dark sky, no exposures near the edge of the chip, or errors up to 150 microjansky: the share of the predicted light stays at 0.95 to 0.96 (cyan) and 0.96 to 1.00 (orange) with the zero level from before the flare, and at 0.86 to 0.87 and 0.87 to 0.89 with the later one.

**Comparison images.** ATLAS changed them near MJD 58417 and 58882. The winter level used here (after 58417) lies within one set; the flare and the level before it lie within the set before. The later level in cyan rests on three nights.

**Acknowledgement.** This work has made use of data from the Asteroid Terrestrial-impact Last Alert System (ATLAS) project. The Asteroid Terrestrial-impact Last Alert System (ATLAS) project is primarily funded to search for near earth asteroids through NASA grants NN12AR55G, 80NSSC18K0284, and 80NSSC18K1575; byproducts of the NEO search include images and catalogs from the survey area. This work was partially funded by Kepler/K2 grant J1944/80NSSC19K0112 and HST GO-15889, and STFC grants ST/T000198/1 and ST/S006109/1. The ATLAS science products have been made possible through the contributions of the University of Hawaii Institute for Astronomy, the Queen's University Belfast, the Space Telescope Science Institute, the South African Astronomical Observatory, and The Millennium Institute of Astrophysics (MAS), Chile.

References: Tonry et al. 2018, PASP 130, 064505; Smith et al. 2020, PASP 132, 085002; Heinze et al. 2018, AJ 156, 241; Shingles et al. 2021, TNS AstroNote 2021-7. This research has made use of the SVO Filter Profile Service (Rodrigo et al. 2012; Rodrigo & Solano 2020; Rodrigo et al. 2024). Made with AI agents (Claude).
