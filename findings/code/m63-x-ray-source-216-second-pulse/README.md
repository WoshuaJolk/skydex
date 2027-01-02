# Data and script for the 216-second X-ray pulse of NGC 5055 ULX2 in M63

`python3 analyze.py` (Python 3 and numpy, about ten seconds) reads the tables below, prints every number of the table in the entry and writes `folded_pulse.csv`, the table behind the chart. `python3 analyze.py 500` makes fewer scrambled copies and is quicker.

| File | Content |
|---|---|
| `photons_2021.csv` | Photons of the XMM-Newton visit of 6 December 2021, 0.2 to 12 keV |
| `photons_2025.csv` | Photons of the three XMM-Newton visits of 8, 10 and 11 June 2025, 0.2 to 12 keV |
| `on_times.csv` | When each camera was looking, in seconds after the zero time of the visit |
| `visits.csv` | Observation number, date, zero time (MJD, Terrestrial Time), length, photons and lead scientist of each visit |
| `folded_pulse.csv` | Written by the script: brightness through one pulse, June 2025 and December 2021 |

Columns of the photon tables: `visit` (see `visits.csv`), `camera` (0 = pn, 1 = MOS1, 2 = MOS2), `seconds` after the zero time of that visit, moved to the centre of the Solar System, and `weight`, the chance that the photon comes from this source and not from its neighbours or the background.

Not in these tables: the raw event files, which are public at HEASARC under the observation numbers in `visits.csv`, and the 571 other sources of these visits that served as a control.
