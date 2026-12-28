# Files

Star: Gaia DR4 5751661843066024576, RA 127.969727, Dec -10.671619. All times are BJD(TDB) - 2457000.

| File | What it is |
| --- | --- |
| `clock.py` | Prints every measured number of the follow-up and writes `results.json`. Three to six minutes on one processor; needs numpy and scipy |
| `gaia_ztf.csv` | Gaia DR4 G visits (three or more CCDs, no transit flag 0xF800, no bad CCD flag) and ZTF points with good quality flags, one `set` per ZTF object ID |
| `tess_s34.csv` ... `tess_s99.csv` | Light of the star's pixels in each exposure (600 s in sector 34, 200 s in the others), slow changes taken out, in units of its scatter; brighter is positive |
| `ps1.csv` | Pan-STARRS1 DR2 detections; `obsTime` read as TAI |
| `make_inputs.py` | How the tables were made from the public files (listed at its top) |
| `make_figure.py` | Draws the figure from `results.json` |

How to read the output: "gains" are drops in chi-square against no wave at all. "late" is in seconds; negative means the pulse comes early. Periods and rates carry errors from resampling the nights.

The range of the rate (1.3 to 1.8 ms a year): 1.3 from the two periods divided by the time between them; 1.5 to 1.6 from the fits here, which count cycles across all the data; 1.8 from a separate agent's own code with other weights, not attached. That code also gave the 90 s quoted for TESS; the attached fit gives 50, 1, 69 and 25 s.

Not used: TESS sector 8, whose 30-minute exposures are longer than one pulse.
