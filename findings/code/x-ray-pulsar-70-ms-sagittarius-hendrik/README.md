arrival_times_*.txt: photon arrival times in seconds, corrected to the center of the solar system (JPL ephemeris built into astropy, spacecraft position from the orbit file), 3 to 40 keV, within 40 arcsec of the position, one file per NuSTAR module. Time zero is the first photon.
ring_*.txt: the same for a ring from 90 to 240 arcsec, as a check.
analyze.py: needs numpy, prints the numbers used in the entry.
