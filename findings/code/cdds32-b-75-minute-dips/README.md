# CDDS32-B photometry and period tests

Xinghang Yu, Tianjin University. Run `python verify.py` in this directory with Python 3.10+, NumPy, SciPy, Astropy, Matplotlib 3.6+ and Pillow. The included data suffice. The script prints the independent period estimates and writes folds.webp to the corresponding assets folder.

* gaia.csv contains 74 retained G measurements from ESA Gaia DR4 EpochPhotometry, source 3619552318263484416, partition EpochPhotometry_610_001_010. Time is elapsed days from the first retained epoch, magnitude and uncertainty are in mag. The search uses these selected transits.
* ztf.csv contains derived ZTF g and r light curves from [IRSA](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20209.30479711356%20-6.98715718324%200.00065&FORMAT=csv). Keep catflags = 0 and magerr below 0.2 mag. Columns are object ID, heliocentric Julian date, magnitude, magnitude error and filter. Each row corresponds to a distinct observing time within its filter.
* Catalogue position from Gaia DR3. Spectral classification from [Baxter et al. 2014](https://doi.org/10.1093/mnras/stu464).

## Search and phase convention

For Gaia, scan 4 to just below 288 cycles per day in steps of 0.0001. Bin phases into 64 equal bins and try circular boxes of 2 to 8 bins containing at least three points and less than 45 percent of the weight. Use inverse variance weights with quoted errors capped at 0.15 mag before adding 0.05 mag in quadrature, matching the discovery screen. Rank dimmings by weighted variance explained. No false alarm probability is inferred here.

For each ZTF band and their union, subtract each band's median and run an unweighted floating-mean Lomb–Scargle search from 0.04 to 288 cycles per day, six samples per peak. Refine the highest peak within 0.0002 cycles per day. Printed digits help replication and do not represent timing uncertainties.

Use the pooled ZTF period for all panels. The circular mean phase of the faintest tenth of points sets phase 0.25 separately in each band. The ZTF time offset of 2455197.5 days is arbitrary. The plots test shape only. Compare the median within 0.06 cycle of the dip to the median more than 0.20 cycle away. At twice the period, compare medians within 0.033 cycle of phases 0.25 and 0.75. Interchanging the two groups does not change the interpretation. The windows are descriptive and do not measure contact times.
