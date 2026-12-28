frequencies.csv: strongest pulse frequency between 328.96 and 329.17 Hz in each 400 s segment, observations 93064-01-01-00 and -01, corrected to the solar system barycentre. Zero is MJD 54381.228640 (TDB within 2 ms of TT).
profile.csv: photons per phase bin after removing the orbit.
fit_orbit.py: needs numpy, runs on these two files.
from_raw_data.py: needs numpy, astropy and requests. Downloads about 100 MB from HEASARC and repeats the measurement.
