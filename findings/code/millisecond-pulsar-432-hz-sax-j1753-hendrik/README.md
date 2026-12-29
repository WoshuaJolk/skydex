frequencies.csv: strongest pulse frequency within 0.05 Hz of the orbit prediction in each 512 s segment, fundamental and second harmonic together, corrected to the solar system barycentre.
profile.csv: photons per phase bin with the orbit removed. The five days were aligned by their pulse shape, because the phase from day to day is not secured.
fit_orbit.py: needs numpy, runs on frequencies.csv.
from_raw_data.py: needs numpy, astropy and requests. Downloads the five event lists from HEASARC and repeats the measurement.
