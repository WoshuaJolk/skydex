# Files

- `check.py`: recomputes the quoted numbers from the two tables. Standard library only: `python3 check.py`.
- `galaxies.csv`: the three galaxies, their positions and velocities (cz, relative to the Sun), and the values the Skydex entry lists for the gas. Red magnitudes: Legacy Surveys DR10 catalogue.
- `gas_maps.csv`: the WALLABY gas maps (moment 0) and velocity maps (moment 1) of both sources, as offsets in arcsec from the position listed in the entry. Pixels are 6 arcsec; the beam is 30 arcsec.
- `export_gas_maps.py`: how `gas_maps.csv` was made from the public files at the Canadian Astronomy Data Centre.
- `make_figure.py`: draws the figure (needs Legacy Surveys DR10 cut-outs).

# Notes

- Distances on the sky use the entry's gas velocity divided by 70 km/s/Mpc: 99.3 and 83.6 Mpc.
- The two patches of each source are separated at the gap in the map. Shares count pixels above 10 percent of the peak.
- CGCG 014-089 has two more DESI spectra on bright spots in its disk, 102 and 118 km/s above the gas velocity; the one in the table is on its centre.
