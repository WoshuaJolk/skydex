# Gaia DR4 6153492553711905152

To our knowledge, we are the first to detect a 115.67-second brightness cycle in Gaia DR4 6153492553711905152. This discovery identifies the star as a rapidly pulsating hot subdwarf candidate.

## Reproduce
Run python check.py in this folder. Run python plot.py to write preview.webp. The plot requires NumPy, Matplotlib and Pillow. The analysis dependencies are listed in the finding.

## Figure notes
The two cycles repeat the same measurements. Phase zero is the first retained Gaia observation. Points separate the earlier and later halves. The line fits a fundamental and its second harmonic with inverse-variance weights. Panel D shows the Gaia DR4 mean BP/RP spectrum calibrated with GaiaXPy and its marginal one-sigma errors. The orange line is a fifth-degree Chebyshev fit from 360 to 940 nm with inverse marginal variance weights. Adjacent samples are correlated. The fitted curve describes the continuum shape.

Panel B groups detector samples by the sign of the slope predicted from Gaia transit means, retaining absolute normalized slopes above 0.45. Each visit has its weighted mean removed. Bins are 4.5 seconds wide. Panel C uses the archive time grid and a local comparison to nearby frequencies in TESS sector 101. The outlined pixel nearest the target has a local amplitude signal-to-noise ratio of 1.79. The two Gaia analyses use the same visits.

### Reproduction notes
Gaia G times use BJD TDB converted from JD TCB (offset 2455197.5). Positive G fluxes with positive errors were deduplicated by transit. Relative brightness is 2500 log10(flux/median flux) in mmag, with a 3 mmag uncertainty floor added in quadrature. CCD fluxes and errors are divided by the sample median flux and grouped by anonymous transit index. Times in the derived tables have 2459000 subtracted. The script maximizes the fraction of weighted variance explained by a floating offset and one sinusoid in windows of ±0.002 cycles/day around the listed trial frequencies. Eight contiguous delete-block jackknife estimates measure local period precision. They exclude alias choice and timing systematics. The data points are individual transit means. 

Xinghang Yu, Tianjin University. Analysis of [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4) epoch photometry. 



### Period history
Culpan et al. listed this object as a hot subdwarf candidate. Gaia flags variability. We found no independent earlier report of the 115.67 s period under Gaia 6153492553711905152, TIC 998349419 or the nearby GALEX designation J123934.0−381159. Our own [preliminary candidate table](https://github.com/bestdo77/skydex/blob/3ec8098c6e6ccc4bd6ba345d17f99c3d477ad6a3/findings/code/gaia-dreams-142-period-checks/catalog.csv) lists this period. The identification here concerns rapid variability.
