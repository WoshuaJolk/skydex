# Gaia DR4 1816584798991898496

The [ZTF SCoPe III catalogue](https://doi.org/10.3847/1538-4365/ad33c6) includes this source in [field 592](https://zenodo.org/records/18891510). The row for Gaia EDR3 1816584798991898496 lists an automated period of 0.07994075575161487 days (115.114688 minutes). This record predates the eclipse and reflection classification below.
The record was created on 6 March 2026. In field_592.csv look for Gaia_EDR3___id = 1816584798991898496 and _id = 10592361054116. Read both IDs as integers or text. The period field is in days. The classification below is credited separately.

Jan van Roestel's [31 March 2026 table](https://github.com/janvanroestel/eclipsingWD-explorer/blob/38fd2da2365337b9fe11635955832221f52b7b7d/data.js) lists ZTFJ2019+2007 with a period of 115.114750 minutes and the tags `eclipsing` and `reflection`. See also the [ZTF catalogue of eclipsing white dwarfs](https://doi.org/10.5281/zenodo.15007293).

The entry in data.js is at zero-based index 1083 in the parallel arrays. Multiply the period in days by 1440 for minutes. Our contribution is an independent measurement of the colour contrast, the peak phases and the sensitivity to sampling.

## Reproduce
Run python check.py in this folder. Run python plot.py to write preview.webp. The plot requires NumPy, Matplotlib and Pillow. The analysis dependencies are listed in the finding.

The ratio uses the peak-to-peak amplitudes in magnitudes. After removing the densely sampled MJD 60496, the script omits each of the remaining 44 red observing days (integer MJD) in turn. Each fit uses the Gaia frequency, refits the per-object offsets and compares with the original green amplitude. The range measures sensitivity to individual dates. Of those days, 37 have a single point. The chronological check splits the 44 distinct integer dates into groups of 22 (27 and 25 points respectively), refits the object offsets for each group and uses the same full g fit for both ratios. The two estimates therefore share uncertainty.

## Figure notes
The two cycles repeat the same measurements. Phase zero is the first retained Gaia observation. Points separate the earlier and later halves. The line fits a fundamental and its second harmonic with inverse-variance weights. Panel D shows the Gaia DR4 mean BP/RP spectrum calibrated with GaiaXPy and its marginal one-sigma errors. The orange line is a fifth-degree Chebyshev fit from 360 to 940 nm with inverse marginal variance weights. Adjacent samples are correlated. The fitted curve describes the continuum shape.

The green and red curves use separate single-sinusoid fits. Bins show 18 inverse-variance means per cycle with formal errors where populated. Panel C excludes MJD 60496. Its curve uses the displayed red measurements after applying object offsets from the full fit. The quoted night-exclusion amplitude in check.py refits those offsets using only the remaining nights.

### Data and credit
Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4) and [ZTF at Palomar via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html).
