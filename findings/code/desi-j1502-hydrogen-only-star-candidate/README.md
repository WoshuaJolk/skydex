# Near-pristine stars from DESI DR1, four of them measured with public Keck spectra

`python3 keck_lines.py` repeats the Keck measurements of the entry in about three seconds. It needs only numpy and the files in this folder.
`python3 measure.py` downloads the 26 public DESI spectra and repeats the first selection. It needs numpy, pandas, scipy, astropy, fsspec and aiohttp.

| File | What it is |
|---|---|
| `keck_lines.py` | Measures iron, carbon, calcium and magnesium in the four summed Keck spectra |
| `keck_j1502.csv`, `keck_j1222.csv`, `keck_j0838.csv`, `keck_j0443.csv` | The summed spectra, 3850 to 5400 A, divided by a smooth curve. Values and errors times 1,000. Row i (from 0) has the vacuum wavelength 3850 exp(2.6 i / 299792.458), corrected to the Sun's motion. Empty rows: no data |
| `keck_exposures.csv` | The 30 exposures with their Keck Observatory Archive numbers |
| `keck_templates.csv` | Where the models have iron and CH lines and how deep they are |
| `keck_profiles.csv` | Model shapes of the strongest calcium, magnesium and iron lines at eight abundances |
| `keck_models.jl` | How those models were computed |
| `stars.csv` | The 26 stars: ids, positions, DESI measurements, Keck results |
| `measure.py`, `calcium_curves.csv`, `model_spectra.jl` | The DESI part |

## Who observed what

Adam Burgasser's team observed the four stars with HIRES on the Keck I telescope: J0443-0735 and J0838+7241 on 2 November 2024 (programme U278), J1222+4525 and J1502+3505 on 2 and 3 May 2025 (programme U277). The title of both programmes is "Chemical Compositions of Ultra Metal-Poor Stars from DESI". The team chose the stars before we did. We only used the public archive.

## Keck reduction

- PypeIt 3.0.1, spectrograph `keck_hires`, decker C5, 2x2 binning, with `add_missed_orders = False` and `add_predict = pca`. False orders were removed and the overlapping blue orders added by hand.
- Each exposure was extracted on its own. The speed scale of each exposure was set with the oxygen bands of our own atmosphere (6870 and 7600 A), good to about 0.1 km/s.
- Lines were measured on all exposures together, each with its own smooth curve. The files here are weighted sums on a fixed 2.6 km/s grid, without interpolation, and give the same answers within the errors.

## How the numbers were made

- Model spectra: Korg.jl 1.3, one-dimensional MARCS atmospheres, LTE. Solar scale: C 8.51, Mg 7.58, Ca 6.35, Fe 7.51.
- Temperatures and gravities: Gaia DR4 photometry, parallaxes and spectra, checked with the hydrogen lines.

| Star | Temperature (K) | log g | Effect of +100 K |
|---|---|---|---|
| J1502+3505 | 6,400 +/- 100 | 4.1 +/- 0.3 | [Fe/H] +0.08, [Ca/H] +0.08, [C/H] +0.16 |
| J1222+4525 | 6,280 +/- 80 | 4.5 | [Fe/H] +0.08, [Mg/H] +0.07 |
| J0838+7241 | 6,420 +/- 60 | 4.4 | [Fe/H] +0.08, [Mg/H] +0.06 |
| J0443-0735 | 5,460 +/- 90 | 4.7 | [Fe/H] +0.10, [Mg/H] +0.07 |

- Iron and carbon: a matched filter with every line of the model at once. The error is the scatter of the same filter at 94 wrong speeds between 40 and 600 km/s away. The 3 sigma limits on iron include the temperature error.
- J1222+4525, iron: all lines at once give 0.34 +/- 0.30 of the model at -5, a limit of -4.9. The strongest lines alone show a hint of 2 to 2.5 sigma and allow up to -4.7. The entry quotes the looser value.
- Calcium, magnesium, and iron in J0838+7241 and J0443-0735: full line shapes. For those two stars the iron in the table is the mean of fits to the separate exposures and to the sum (-4.27 and -4.28; -4.09 and -4.00). The all-lines number that the script also prints assumes that lines grow in step with abundance, which is only roughly true there.
- The script gives calcium K of J1502+3505 at 17 sigma from the line shape. The fitted strength alone, 115 +/- 5 mA, is 23 sigma.
- Speed of J1502+3505: -286.7 +/- 0.2 km/s from hydrogen, -288.0 +/- 0.3 km/s from calcium and CH. We quote -287 +/- 1. DESI gave -279.8 +/- 1.7 in 2022. For the other three stars DESI minus Keck is -0.7, +1.5 and +4.1 km/s, so part of the difference is DESI's own scale and we claim no companion.

3 sigma limits for J1502+3505 on elements that are not in the entry's table: [Al/H] < -4.0, [Na/H] < -4.0, [Si/H] < -3.8, [Ti/H] < -3.5, [Cr/H] < -3.9, [Mn/H] < -3.8, [Sr/H] < -4.3, [Ba/H] < -3.3, A(Li) < 1.6.
For J1222+4525: [Al/H] < -3.7, [Si/H] < -3.8, [Ti/H] < -3.5, [Cr/H] < -3.9, [Mn/H] < -3.7, [Sr/H] < -4.1. Lithium 9.5 +/- 4.1 mA, not significant.

## Checks

- For J1502+3505 the line list, speed, line width and noise rule were written down before we looked, with models at 6,270 K. None of the six iron lines named there is seen (all below 2 sigma). The measurement of all lines together, the line-shape fits and the 6,400 K temperature came later.
- Fake iron lines put into the raw two-dimensional images of J1502+3505 and J1222+4525 came back at 99% of their strength. Fake iron, carbon and magnesium lines in the extracted spectra of J1222+4525 came back at 99 to 103%.
- A second analysis with its own code, given three spectra without names, found [Fe/H] < -5.15 and < -4.9, [Ca/H] = -4.76 and [Mg/H] = -3.38 for J1502+3505 and J1222+4525 (at temperatures 130 and 60 K cooler). In the third spectrum it found hidden fake iron at -4.80 (true value -4.80) and magnesium at -4.35 (true value -4.40).
- Published stars from the same telescope and set-up (6 December 2023, programme U123): G64-12 gives [Fe/H] = -3.26 and [C/H] = -2.46 (published -3.29 and -2.22, arXiv:1609.00679). Its magnesium and calcium reach the edge of our models (-3.0), so they are no test. J0815+4729 gives [Ca/H] = -4.53, [Mg/H] = -3.56, [C/H] = -0.87 and no iron (published -4.74, -3.83, -1.0 and [Fe/H] = -5.49 for a slightly cooler model, arXiv:2001.07257).
- Better physics: with three-dimensional, non-equilibrium models iron rises by about 0.6 (J1502+3505, J1222+4525), 0.5 (J0838+7241) and 0.25 (J0443-0735). The published stars below 1/100,000 shift in the same way, so compare like with like.
- J1222+4525, calcium K: the star's own line overlaps gas at -21 and -39 km/s. Fits with one to three gas clouds give [Ca/H] from -5.5 to -5.0. A cloud at the star's own speed cannot be excluded, so the entry gives the 3 sigma limit for the case that all absorption near -51 km/s is the star's.

## Limits for every element (`keck_element_limits.csv`)

Values are [X/H] on the Asplund et al. (2021) scale, A(Li) for lithium, for 6,400 K and gravity 4.1. Limits are 3 sigma and come from a fit of the line shapes of all strong lines of one element at once. The shifts come from published tables or routines at the temperature and gravity of the star; an empty cell means that no shift was worked out.

## The eight published stars below 1/100,000 of the Sun's iron

SMSS J0313-6708, SMSS J1605-1443, HE 1327-2326, HE 0107-5240, SDSS J0023+0307, SDSS J0815+4729, SDSS J1035+0641 and DESI 1917 (values or limits below [Fe/H] = -5.0 in one-dimensional LTE).

## How the 26 were chosen from DESI

1. From the DESI DR1 Milky Way Survey catalogue: stars with blue signal-to-noise above 5 and a pipeline [Fe/H] below -2.5 (RVS) or -2.7 (SP). That gives 64,687 spectra, all downloaded.
2. A model fit to each spectrum between 3820 and 5400 A, with temperature, gravity, [Fe/H] and [C/H] free. Gaia and Legacy Survey colours and Gaia parallaxes remove white dwarfs and hot subdwarfs. 882 stars remained for a finer fit.
3. The calcium K line on its own. A star is kept if its strength plus 3 sigma is still below the model for [Fe/H] = -3.5 (log g = 4.3), the temperature is above 5250 K and the blue signal-to-noise is above 9.

## Columns of stars.csv that need a word

- `teff_K` comes from the full DESI fit, with a prior of 150 K around the Gaia colour temperature.
- `feh_best` is empty where the line is too weak for a two-sided value.
- `feh_upper_97p5` and `feh_upper_3sigma` are the DESI limits. They include noise, a 120 K temperature error and any gravity between subgiant and dwarf, and assume [Ca/Fe] = +0.4, the usual value in the halo. For [Ca/H], add 0.4.
- `calcium_line_from` says whose calcium line DESI saw, from its speed: the star's, or gas between the stars. `feh_upper_97p5_without_gas` is the limit after a separate fit of the two.
- The curves stop at 5500 K. For the two cooler stars this makes the limits looser, not tighter.
- `carbon_over_h` is given only where the DESI spectrum shows the CH band. For J0443-0735 the DESI limit (-4.0) is too low: Keck finds -3.7.
- Columns starting with `keck_` are the results of this update.

## Checks of the DESI part

- Repeat fits of J1502+3505 with the dark-time and bright-time spectra separately, with the temperature shifted by up to 300 K, and with calcium masked all stay below [Fe/H] = -4.2.
- 300 simulated spectra per case with the noise of J1502+3505: a star with [Fe/H] = -4.0 never looks as extreme, one with -4.5 does in 2 of 300, one with -5.0 in 73 of 300. For J0028-0151: 0 of 300 at -3.5, 7 of 300 at -4.0, 95 of 300 at -4.5.

## Acknowledgements

This research has made use of the Keck Observatory Archive (KOA), which is operated by the W. M. Keck Observatory and the NASA Exoplanet Science Institute (NExScI), under contract with the National Aeronautics and Space Administration. Some of the data presented herein were obtained at Keck Observatory, which is a private 501(c)3 non-profit organization operated as a scientific partnership among the California Institute of Technology, the University of California, and the National Aeronautics and Space Administration. The Observatory was made possible by the generous financial support of the W. M. Keck Foundation. We recognize and acknowledge the very significant cultural role and reverence that the summit of Maunakea has always had within the Native Hawaiian community.

The solar spectrum in the moving picture is from R. L. Kurucz (2005), http://kurucz.harvard.edu/sun.html.

DESI DR1 is used under CC BY 4.0 (DESI Collaboration, https://data.desi.lbl.gov/doc/acknowledgments/). This work uses data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. Software: PypeIt, Korg.jl, numpy, scipy, astropy.
