# WDJ180551.47+123914.40 · Gaia DR4 4495636311329739648

Run `python3 findings/code/j1805-108-minute-eclipse/verify.py` from the repository root with Python 3, NumPy, pandas, SciPy and Astropy. Add `--plot` with Matplotlib and Pillow to regenerate the figure. The checks use the supplied tables offline.

## Measurements

- [Gaia Archive](https://gea.esac.esa.int/archive/), ESA/Gaia/DPAC. Select DR4 epoch photometry for source 4495636311329739648. G transit times were converted from TCB to TDB. The approximate magnitude errors are 1.086 times the fractional flux errors. For each dip, ingress.csv lists the transit ID, sky-mapper time in Gaia days from JD 2455197.5 and individual AF fluxes and errors divided by the median for each detector over all visits. Blank detector entries are missing measurements.
- [ZTF DR24 via SNAD](https://db.ztf.snad.space/api/v3/data/dr24/circle/full/json?ra=271.464471&dec=12.653932&radius_arcsec=3). Keep light curves with centers inside one arcsecond. Treat the returned mjd as HJD UTC minus 2400000.5, convert to TDB and add the light travel correction from the Sun to the barycenter along this sightline. This convention is an assumption for timing comparisons. The ZTF data are credited to the Zwicky Transient Facility and its partners.
- In photometry.csv, t is the approximate barycentric MJD TDB, dm is magnitude minus the median per Gaia band or ZTF object ID, err is the magnitude error, and oid is the ZTF identifier. Positive dm means fainter. The times and periods carry extra digits to reproduce phase folds.
- [Gentile Fusillo et al. (2021)](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/508/3877) supply the catalog name and white dwarf probability. The probability concerns stellar identity alone.

## Period and missing detections

The search uses Astropy LombScargle from 0.05 to 100 cycles per day with five samples per peak and local refinement. The error-weighted Gaia period is 108.5817629 minutes. T0 = 58521.69617 MJD TDB marks a Gaia visit during fading, not mid-eclipse. The unweighted ZTF r result agrees. Weighting all r points gives a stronger peak near one sidereal day. With absolute dm below 0.5 mag the weighted peak returns to 108.58165 minutes. ZTF g has weak modulation outside the gap. A separate check of TESS sector 80 did not clearly recover the dip.

For epochs.csv use the same SNAD service with a 15 arcsec radius. Use field 537, detector channel 38, and target IDs 537110300001504 (g) and 537210300032854 (r). Use the other object IDs as comparison sources without imposing a brightness cut. Merge control detections within three seconds, then match the target within three seconds in that filter. An absent detection supplies neither flux nor an upper limit.

The randomization preserves groups within integer MJD days. The test statistic is the longest run of missing detections ordered by phase around a circle, allowing the gap to start anywhere. It tests a fixed period and does not account for selecting a target from a survey. The 93 opportunities use a freely placed interval, unlike the tabulated 80 in the seven-minute window.

## Cycle counts

Divide the measured interval between the two Gaia dips by each trial integer. Apply the original seven-minute test from the same reference time. The 315-cycle estimate (108.581727 min) differs slightly from the fit to all visits (108.581763 min). They give 79 and 80 opportunities respectively. These trials illustrate sensitivity to cycle count and do not exhaust all possible aliases. The same Gaia observations enter both analyses. The frequency in gaiadr4.spurious_signal for this source also comes from Gaia, so it adds no independent time series.
