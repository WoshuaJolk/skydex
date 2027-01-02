# Data and script for the 0.394 s X-ray pulsar RX J0043.1+4112

`python3 analyze.py` (Python 3 and numpy, about ten seconds) reads the tables below, prints every number of the entry and writes `spin_history.csv`, the table behind the chart.

| File | Content |
|---|---|
| `xmm_photons_a.csv`, `xmm_photons_b.csv` | Photons of 49 XMM-Newton visits, EPIC pn camera only (MOS is too slow for this beat), 0.2 to 12 keV, kept where the weight is at least 0.05 |
| `chandra_photons.csv` | Photons of 59 Chandra visits within 8 arcsec of the source |
| `nustar_photons.csv` | Photons of 5 NuSTAR visits within 30 arcsec of the source, 3 to 12 keV, all with weight 1 |
| `visits.csv` | Observation number, date, zero time (MJD, Terrestrial Time), length and lead scientist of each visit |
| `orbit_clock.csv` | Arrival time of the orbit in groups of visits, from the beat and from the dips, against a constant orbit of 6432.9196 s |
| `spin_history.csv` | Written by the script: time for one turn, visit by visit |

Columns of the photon tables: `visit` (see `visits.csv`), `seconds` after the zero time of that visit, moved to the centre of the Solar System, and `weight`, the chance that the photon comes from this source and not from its neighbours or the background.

Not in these tables: the raw event files. They are public at HEASARC (XMM-Newton, Chandra, NuSTAR) under the observation numbers in `visits.csv`. `orbit_clock.csv` comes from our full analysis of the same photons and is not rebuilt by the script.
