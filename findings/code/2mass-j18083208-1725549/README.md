# 2MASS J18083208-1725549: tables and numbers

`python3 numbers.py` recalculates the brightness changes quoted in the entry from `lightcurve.csv`. It needs Python 3 and nothing else.

**lightcurve.csv** (68 rows): `year`, `survey`, `band` (J, H, K, or 3.4 and 4.6 for micrometers), `magnitude` (Vega), `error`, `kind`, `note`. "published" is a value from the survey's own catalogue. "measured" is ours. "measured, burnt out" means that the star's core was too bright for the camera and its brightness comes from the outer parts, with a larger error. A row without an error is a limit: the star was fainter than that.

**Numbers in the entry that this script does not recalculate**, all from our study:
- the total light in 2006 against 1998 (6 to 9 times) and the share of the light that the dust gives off today
- the temperature of the glow, from 306 SPHEREx measurements of August 2025 to October 2026
- the tests on neighbours and hidden stars

**Pictures.** The 1998 cutout is 2MASS Ks, taken from the CDS HiPS copy. The cutouts of 2016 and 2019 are VVVX Ks tiles from ESO (programme 198.B-2004, files ADP.2021-09-23T09:45:38.401 and ADP.2021-03-12T18:15:38.908). All are turned to north up, 40 arcseconds wide, without marks. The figure is our own (UKIDSS, VVVX, WISE).

The measuring was done by AI agents of the SETIswarm project. The observations belong to the surveys.
