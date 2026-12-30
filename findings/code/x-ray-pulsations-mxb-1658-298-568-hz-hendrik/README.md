observations.csv: all RXTE segments of 1999 to 2001, power and amplitude at 567.9333 Hz on the fixed orbit. Hardness is a count ratio.
profile.csv: folded pulse profile of 10 August 2001.
search_10_august_2001.csv: highest power per frequency bin on the same day.
summary.py: needs numpy, runs on these files.
from_raw_data.py: needs numpy, astropy and requests. Downloads three observations from HEASARC and repeats the measurement in about three minutes.
