# Files

- `check.py`: recomputes the quoted numbers from the two tables. Standard library only: `python3 check.py`.
- `galaxies.csv`: ESO 576-G030, its position and velocities (cz, relative to the Sun), and the values the Skydex entry lists for J131854-183512.
- `gas_map.csv`: the WALLABY gas map (moment 0) and velocity map (moment 1) of WALLABY J131859-183522, team release NGC 5044 TR3, as offsets in arcsec from the position listed in the entry for J131854-183512 (RA 199.72329, Dec -18.59368). Pixels are 6 arcsec; the beam is 30 arcsec.
- `export_gas_maps.py`: how `gas_map.csv` was made from the public files at the Canadian Astronomy Data Centre.
- `make_figure.py`: draws the figure (needs a Legacy Surveys DR10 cut-out).

# Notes

- The distance on the sky uses the entry's distance for the cloud, 34.9 Mpc.
- The headers of the public maps list the observations used: the TR3 map has two more (34166 and 34275) than the TR2 map.
- WALLABY's catalogue position for J131854-183512 (RA 199.72701, Dec -18.58668) is 28 arcsec from the one listed in the entry, which is the brightest point of the TR2 map.
