# Gaia DR4 5826156706494075520

We independently recover the Gaia catalogue period of 88.0035 minutes for J1559−6326 (Gaia DR4 5826156706494075520) in two TESS sectors. The unusually strong red modulation and the weaker signal in later observations motivate a test for magnetic accretion.

Run python check.py for the numerical results and python plot.py for preview.webp. Python 3 with numpy, scipy, astropy, matplotlib and pillow is sufficient for the offline analysis. All paths are relative to the scripts.

Gaia DR4 source 5826156706494075520 and neighbour 5826156710792010112. Time is JD(TCB) minus 2455197.5. Fluxes are electrons/s. Magnitude contrasts use separate per-band S/N cuts and G transit phases. Pairing tolerance is 0.0004 d. The Gaia vari_classifier_feature hybrid_frequency is 16.362988 d^-1. The classifier score comes from vari_classifier_result.

For an optional independent extraction, install pandas and requests and run python extract.py with network access. It downloads 9 by 9 TESSCut cutouts for the six sectors to cutouts/ and writes new CSVs there. The default check uses bundled CSVs. We kept finite quality-zero exposures, approximated the barycentric correction using Earth's position and converted TDB to TCB. We subtracted the median pixel levels, an outer background and a running median. We clipped outliers before extraction. The weighted column uses Gaussian weights of width 0.72 pixel for the period search. The aperture column sums within 1.8 pixels for contrasts. Both are differential count rates. Images show mean bright minus faint flux per pixel with zero-based positions (4.37,4.04) and (4.06,4.16). One TESS pixel cannot resolve the Gaia pair.

check.py uses a Lomb-Scargle grid with 12 samples per peak. It refines each maximum locally. The daily mean contrast requires at least 25 points in each window. The intervals resample days 3000 times at a fixed ephemeris and omit phase and aperture systematics. A small later contrast does not establish a change in accretion rate.

Xinghang Yu, Tianjin University. Credit to ESA Gaia / DPAC and NASA TESS. Survey links are in the finding.
