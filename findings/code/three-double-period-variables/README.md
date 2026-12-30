Three candidates with two short cycles
=======================================

Run python check.py from this directory with NumPy, SciPy, pandas and Astropy.
The default prints the results.csv table. Use --quick to skip blind searches.
Run python plot.py with Matplotlib and Pillow to regenerate figure.webp.
The scripts use only the attached reduced measurements. The catalogue contains
joint two-sinusoid fits to Gaia G (local least-squares refinement around the two
peaks). Digits allow the folds to be reproduced and do not give uncertainties.

Each series starts with the first four digits of its Gaia ID. Time is in days.
_G is Gaia DR4 epoch photometry from ESA Gaia/DPAC in the archive time system,
with magnitude errors of 1.085736 divided by flux over error. _zg, _zr and _zi
are ZTF magnitudes. All folds use each series' own mean time as phase zero.
The panels do not test absolute phase agreement between observatories.

For 4607 and 8588 I used the most sampled ZTF DR24 light curve per band within
3 arcsec from SNAD, with positive errors under 0.12 mag and deviations under
0.30 mag from the median. I applied a barycentric correction to the UTC MJD
from Palomar. The g and r OIDs are 682110200016049 and 682210200013461 for
4607, and 819108400003106 and 819208400003896 for 8588. The i OID for 8588
is 819308400011978. For 4567 I include earlier reduced ZTF series in JD as
a check on the limits of the ground-based evidence. These do not validate
the second period. Some ZTF observations overlap earlier studies.
https://db.ztf.snad.space/
https://irsa.ipac.caltech.edu/Missions/ztf.html

TESS measurements use the time column of the MAST TESSCut files, background
subtraction and detrending. Values are relative aperture flux with unit
weights. The two 4567 sectors in tess.csv enter the blind search. In
centroid.csv, separation is the distance in pixels between each amplitude
centroid and that of the primary. The first two rows per sector are the
two modes under test. The third tests the longer catalogue period.
The 4607s and 8588s labels denote three more sectors for each target.
The earlier script skipped blind searches on these six series because
their labels contain no underscore. The default now searches every series
and retains the fixed-frequency checks, including weak or negative results.
For the three 4607 sectors the regression test checks that the residual
peak lies within 1/span of the reference secondary frequency. This check
does not define the search grid or account for target selection. I summed pixels within 1.4 pixels of the target on
7 by 7 cutouts with good quality flags and removed an 18-hour rolling
median per pixel. For 8588, adding the secondary frequency worsens held-out
predictions in all three apertures. Treat the reduced TESS series as
a check of the frequencies. The pixel centroids are supplied summaries
and cannot be reconstructed from aperture sums alone.
https://mast.stsci.edu/tesscut/

For each blind search I used a grid spacing of 1/(7 times the time span)
from 0.2 to 100 cycles per day (70 in TESS sector 52), then refined each
peak locally. The first and residual powers refer to different input series.
The second search follows subtraction of just one sinusoid and a constant.
The reported gain instead tests the Gaia secondary frequency after fitting
the first four harmonics of half the primary frequency, plus one and two
cycles per sidereal day for ZTF. odd_gain tests the odd harmonics given
both signals and the first harmonic of the primary. gain73 tests the
73.77552 min signal in the two-frequency model with that first harmonic.

Forward and reverse give fractional reductions in held-out weighted squared
error. I fit one temporal half and predict the other, then switch halves.
For 4567 I include the longer catalogue frequency in both prediction models.
These are conditional on the Gaia frequencies. Gaia itself was used for
selection. The three selected cases cannot establish a survey false positive
rate. See g3st, g3osc and g3params for the Gaia DR3 rows for 4567 from
vari_short_timescale, vari_ms_oscillator and astrophysical_parameters, respectively.

Gaia DR3 and DR4 via ESA Gaia/DPAC, ZTF at Palomar and NASA TESS via MAST.
https://gea.esac.esa.int/archive/
https://doi.org/10.1093/mnras/stad2120
https://zenodo.org/records/21980866
https://www.aavso.org/vsx/index.php?view=detail.top&oid=6279487

Optional check from original TESS pixels
----------------------------------------
Run python verify_cutouts.py DIRECTORY with Astropy and the dependencies
above. Obtain 7 by 7 pixel FITS cutouts from MAST TESSCut. Use centres
(RA, Dec in degrees) of (267.076812, 34.326106) for 4607 sectors 53, 79,
80 and (176.040792, 60.508611) for 8588 sectors 41, 48, 75. Save each as
SERIES.fits, for example 4607s53.fits. The script uses the aperture HDU
WCS, the fainter half of outer pixels for the background, an outlier
screen on aperture flux and sky, and an 18-hour median at each pixel.
It compares each time and flux to the corresponding reduced series
at the stored precision. This optional test excludes the separate
4567 aperture and centroid measurements. The centroid separations for
its first two frequencies are 0.113 and 0.033 pixels in sectors 52 and 79.
