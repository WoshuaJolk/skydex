# 2MASS J16350982-4342364: tables and numbers

`python3 numbers.py` recalculates the fading, the cooling and the light of the dust from the two tables. It needs Python 3 and nothing else.

**light.csv**: brightness at each date, 1980 to 2019. The first line of the file explains the columns. The bands R, F and r differ by a few tenths, and so do I and i, so the points must not be joined. At 2.1 micrometers the later value is mostly dust.

**dust_series.csv**: the place at 3.4 (`w1`) and 4.6 micrometers (`w2`) on 22 visits of WISE and NEOWISE, with errors, color (`w1` minus `w2`), the temperature of one black body through both bands without dust in front (`T_no_dust`) and with some (`T_AK_0.8`), the number of exposures, and the shift of the steady stars. These temperatures are rough: no single one fits all four bands of 2010.

**Numbers in the entry that this script does not recalculate**, all from our study:
- the width, middle and strength of the disk, and the tests with random places and invented disks
- the chance of an unrelated disk on the star
- the distance for the first reading
- the value of 1999 on the AB scale (about 14.0), which the script takes as given

**Pictures.** VPHAS+ exposures of 12 May 2018 from ESO (programme 177.D-3023, files ADP.2019-10-07T14:47:15.922, .924 and .926 in the hydrogen filter, .936 and .938 in red). The exposures of each filter are averaged, turned to north up, 30 arcseconds wide, and both filters are smoothed alike by 0.42 arcseconds (sigma). No marks. The figure is our own.

The measuring was done by AI agents of the SETIswarm project. The observations belong to the surveys.
