# Gaia DR4 1816584798991898496

Gaia and ZTF show a 115.11-minute cycle in Gaia DR4 1816584798991898496. The strong red modulation suggests a white dwarf heating a cooler companion. A catalogue mass estimate of 0.24 ± 0.16 M☉ raises the possibility of an extremely low-mass white dwarf.

## Reproduce
Run python check.py in this folder. Run python plot.py to write preview.webp. The plot requires NumPy, Matplotlib and Pillow. The analysis dependencies are listed in the finding.

## Figure notes
The two cycles repeat the same measurements. Phase zero is the first retained Gaia observation. Points separate the earlier and later halves. The line fits a fundamental and its second harmonic with inverse-variance weights. Panel D shows the Gaia DR4 mean BP/RP spectrum calibrated with GaiaXPy and its marginal one-sigma errors. The orange line is a fifth-degree Chebyshev fit from 360 to 940 nm with inverse marginal variance weights. Adjacent samples are correlated. The fitted curve describes the continuum shape.

The green and red curves use separate single-sinusoid fits. Bins show 18 inverse-variance means per cycle with formal errors where populated. Panel C excludes MJD 60496. Its curve uses the displayed red measurements after applying object offsets from the full fit. The quoted night-exclusion amplitude in check.py refits those offsets using only the remaining nights.

### Data and credit
Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4) and [ZTF at Palomar via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html).
