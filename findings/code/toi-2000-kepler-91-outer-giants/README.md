# Outer giants of TOI-2000 and Kepler-91

`orbit.py` needs only the CSV files here plus numpy, scipy, pandas and emcee (dynesty for `spots`). It is a clean rewrite of the
code used for the numbers on the page; short test runs of both agree. Licence: MIT.

    python3 orbit.py drift toi2000        # long-term drift, one night left out at a time
    python3 orbit.py gaia toi2000         # velocity orbits against Gaia's positions, with noise and shuffle trials
    python3 orbit.py joint toi2000        # joint orbit fit, about 20 minutes on 4 cores
    python3 orbit.py spots 0 1 900        # star spots, no planet, with Gaia
    python3 orbit.py spots 1 1 900        # star spots and a planet, with Gaia

| File | What it holds |
|---|---|
| toi2000_velocities.csv | 102 velocities: HARPS pipeline products (ESO archive), CHIRON and FEROS from Sha et al. 2023 |
| kepler91_velocities.csv | 70 velocities: HARPS-N pipeline products (TNG archive), Subaru HDS from Sato et al. 2015, HET from Barclay et al. 2015 |
| *_gaia_transits.csv | Gaia DR4 EPOCH_ASTROMETRY, averaged to one position per passage with gaiamock (reduce_transit) |
| *_velocity_only_draws.csv | 1,500 orbits allowed by the velocities alone |
| toi2000_nights.csv | nightly means with the known planets removed, and one good orbit (the chart) |
| toi2000_gaia_brightness.csv | Gaia DR4 G-band brightness at each visit |
| neighbour_test.csv | the Gaia test repeated on comparison stars |
| harps_quiet_stars.csv | velocity change of quiet stars on HARPS, 2021 to early 2024 |
| host_search.csv, control_search.csv | the search over 193 planet hosts and 240 ordinary stars (search.py) |

Velocities have the median of each telescope removed. The two known planets of TOI-2000 and the known planet of Kepler-91 are
fitted together with the outer orbit. HARPS zero points before and after June 2015 were tied by +13 to +17 m/s (5 m/s
uncertainty) in the search; this affects neither star here.
