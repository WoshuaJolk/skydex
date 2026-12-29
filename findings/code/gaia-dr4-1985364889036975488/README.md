# Gaia DR4 1985364889036975488: size of its 109.4-minute wave, 2014 to 2026

`uv run --with numpy,pandas python measure.py` prints every size on the page (seconds). `steady_waves.py` tests beats of steady waves (about 10 seconds).
Sizes are half-sizes in thousandths of a magnitude (mmag). Every survey is given in its own light and must only be compared with itself: the wave is larger in green light than in red.

## Files

| File | What it is |
| --- | --- |
| `gaia.csv` | Gaia DR4 G, visit by visit. `bjd_tdb`: time at the Sun's barycentre (Gaia's TCB turned into TDB); `G`, `G_err`: magnitude and formal error; `ccds`: detectors used; `good`: 1 if at least 3 detectors and no warning flag |
| `tess.csv` | TESS, 30-minute bins. `flux_of_expected`: light of the star divided by the 239 electrons per second expected from its Gaia brightness and colour; `frames`: images in the bin |
| `asassn.csv` | ASAS-SN Sky Patrol V3, all exposures with quality 0 (release 85548276addd484b), two cameras (`bA`, `bq`), V until 2018, g since 2018 |
| `asassn_comparison.csv` | The same for three stars of similar brightness 34 to 83 arcsec away |
| `ztf.csv` | ZTF public light curves (IRSA), exposures without a warning flag. Used only as a check |
| `sizes.csv`, `numbers.json` | Output of `measure.py`: size, error, 95% limit and phase for every stretch of time |
| `steady_waves.json`, `steady_waves_100_copies.json` | Output of `steady_waves.py`; the second one from `python steady_waves.py 100 .0035 4` (about 5 minutes) |
| `wave.py` | Shared code: reading, cleaning, fitting one wave |
| `tess_photometry.py` | How `tess.csv` was made from the TESS image cubes (cut-outs of 160 MB, not attached) |
| `make_figure.py` | Draws the figure. The folded TESS points are smoothed by the 30-minute exposures (the wave looks 12% smaller there); the sizes on the left are corrected for it |

## Method

- One sine wave of 13.1617 per day (109.408 minutes) is fitted to each stretch of data, together with a constant for each camera (ASAS-SN) or a straight line in every 0.7 days (TESS). Phase: moment of least light, in cycles after BJD 2457389.0 (start of 2016).
- Gaia: visits more than 60 mmag off and single wild visits (over 4 times the usual misfit) are left out; errors grow to match the scatter. In the quiet years this removes two visits 1.8 hours apart in May 2015, 114 mmag too faint, with errors of 10 and 16 mmag (usually 1 to 2).
- In the quiet years (to June 2017) the remaining Gaia points scatter by 4.2 mmag; for 328 stars of G 14.56 to 14.96 in the same Gaia file the middle value is 2.4. The strongest rhythm in them is no stronger than in shuffled points (6 of 40 shuffles do as well).
- ASAS-SN: the two or three exposures of one visit are averaged. The sizes in `sizes.csv` are for the fixed rhythm; `measure.py` also prints them with the rhythm left free within 0.004 per day, because it drifted within the seasons of 2021, 2022, 2025 and 2026 (most in 2022: 21 instead of 10 mmag). TESS: the error is the size found by the same fit at 60 other rhythms close by; the smoothing by the 30-minute bins is divided out.
- 95% limits assume that all sizes and phases were equally likely beforehand.

## Agreement between separate analyses

Two other analyses of the same raw data, made by our agents with their own code, gave:

| | here | second | third |
| --- | --- | --- | --- |
| Gaia G, 2015.5 to 2016.5 | 0.6 ± 1.1 | 0.6 ± 1.1 | 0.6 ± 1.2 |
| Gaia G, 2019.3 to 2020.1 | 26.1 ± 1.2 | 26.1 ± 1.2 | 25.9 ± 1.1 |
| TESS, September and October 2019 | 21.9, 23.4 | 21.2, 23.0 | 22.9, 24.7 |
| TESS, September and October 2022 | 7.0, 6.4 | 7.0, 6.7 | 7.1, 7.3 |
| TESS, March and April 2024 | 0.7, 2.2 | 1.0, 2.2 | 1.3, 2.2 |
| TESS, September and October 2024 | 5.8, 7.0 | 5.9, 6.9 | 5.8, 7.1 |
| ASAS-SN g, 2019-20 | 38 ± 4 | 38 ± 3 | 46 ± 5 |
| ASAS-SN g, 2023-24 | 0 ± 5 | 0 ± 4 | not given |
| ASAS-SN g, 2025-26 and 2026 | 30 ± 5, 21 ± 4 | 31 ± 4, 21 ± 4 | 29 ± 4, 20 ± 5 |

## Beats of steady waves

`steady_waves.py` asks whether N waves of constant size, with rhythms within 0.0035 per day of each other's middle (13.1617), can make the whole record of Gaia, ASAS-SN and TESS. Each survey may see each wave with its own size and phase. The yardstick is a separate wave in each of 36 stretches of data. Copies are truly steady stars with the same noise, fitted in the same way.

| Steady waves | chi2 worse than the yardstick by | 100 copies: middle, largest |
| --- | --- | --- |
| 2 | 392 | 44, 88 |
| 3 | 264 | 28, 73 |
| 4 | 142 | 1, 34 |

A wider range (0.007 per day) gives the same for two and three. Caution: in a separate test on 66 other pulsating stars, some that Gaia calls steady also missed such fits by more than their copies did, so real stars are less tidy than copies. That is why the page speaks firmly only about two and three waves. Five or more were not excluded.

## Where the wave comes from

In the six TESS sectors where it is above 5 mmag, the wave is centred on the star within 0.15 pixel (about 3 arcsec). The nearest Gaia star is 15 arcsec away and 6 magnitudes fainter (G 21.1).
