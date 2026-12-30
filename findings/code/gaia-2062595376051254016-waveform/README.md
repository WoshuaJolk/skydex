# Gaia DR4 2062595376051254016

Gaia and ZTF trace the same 494.59-second cycle in three filters. Its large amplitude and asymmetric shape make this star a candidate high-gravity blue large-amplitude pulsator (HG-BLAP).

## Reproduce
Run python check.py in this folder. Run python plot.py to write preview.webp. The plot requires NumPy, Matplotlib and Pillow. The analysis dependencies are listed in the finding.

## Figure notes
The two cycles repeat the same measurements. Phase zero is the first retained Gaia observation. Points separate the earlier and later halves. The line fits a fundamental and its second harmonic with inverse-variance weights. Panel D shows the Gaia DR4 mean BP/RP spectrum calibrated with GaiaXPy and its marginal one-sigma errors. The orange line is a fifth-degree Chebyshev fit from 360 to 940 nm with inverse marginal variance weights. Adjacent samples are correlated. The fitted curve describes the continuum shape.

ZTF g and r points show inverse-variance means in 18 phase bins. Bars give formal errors. Both ZTF panels use HJD 2459000 as their origin. The Gaia plot uses a separate origin.

### Measurement notes
Gaia G uses TCB archive days, positive transit fluxes converted to mmag above the median and a half-median error floor. ZTF uses HJD minus 2459000, median minus magnitude in mmag, zero catflags, one point per exposure, errors below 0.18 mag plus a 10 mmag floor in quadrature and clipping beyond the larger of 200 mmag and seven scaled MADs. We used the most populated nearby g and r light curves (729111400058714, 729211400066108). Time origins are separate. The figure compares shapes.

### Data and credit
Xinghang Yu, Tianjin University. This work uses data from [ESA Gaia / DPAC](https://gaia.aip.de/files/cms/data/gdr4/) and [ZTF at Palomar via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html).


Run `python clock_check.py` with NumPy, pandas, SciPy and Astropy in this directory. This script uses measurements.csv and the selected IRSA rows in ztf_positions.csv. It reports sky offsets, an independent weighted period search in each band and the rising fraction of each fitted waveform. For the period searches, Gaia TCB is converted to TDB and ZTF HJD is assumed to be UTC with a solar displacement correction. Compare the shapes using separate phase origins.
