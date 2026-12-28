# Files

| File | What it is |
|---|---|
| `check.py` | Recomputes the numbers of the page (about a minute) and writes `numbers.json` |
| `blind.py` | Searches periods from 0.85 to 30 h without using the star (leaving out those tied to Fermi's orbit or to the day), and does the same on copies with shuffled weights (about half a minute each); writes `blind.json` |
| `photons.csv` | 10,982 Fermi LAT photons within 3 degrees of the star: arrival time at the Solar System's centre (MJD, TDB), weight (chance that the photon comes from 4FGL J1904.7-0708), energy, distance from the star, event type (3 = sharpest images). Kept: weight above 0.08, and every photon above 1 GeV within 0.35 degrees |
| `exposure.csv` | Fermi's exposure of the star's position in 200 steps of the 5.47-hour orbit, average 1; phase 0 is mid-eclipse |
| `gaia.csv` | Gaia DR4 passes over the field: time (MJD, TDB, at the Solar System's centre), G and its error; empty when a neighbour 1.7, 3.3 or 3.4 arcseconds away was measured but the star was not |
| `make_figure.py` | Draws the figure |
| `prepare.py` | How the three tables were cut from the raw data |
| `photon_weights.py` | The model of the sky behind the weights (needs the files named in it) |

The ZTF measurements are the parent entry's own table, `findings/code/psr-j1904-0708-black-widow-counterpart/ztf_spider.csv`.

# How it was done

Photons: Pass 8 (P8R3) SOURCE class, 100 MeV and above, zenith angle up to 105 degrees, mission weeks 9 to 968 (4 August 2008 to 24 December 2026). Weights: spectra of the 4FGL-DR4 catalogue (gll_psc_v35), instrument response P8R3_SOURCE_V2 by event type, Galactic model gll_iem_v07 and the isotropic tables; own code, not the Fermitools. On seven pulsars of the third Fermi pulsar catalogue the same code gives weights that agree with the official ones (correlation 0.96 to 1.00).

Two other versions, each with its own code for photons, weights, exposure and search, give the same eclipse. One of them was made without knowing the first result.

| Photon list | Period (days) | Width in minutes: best (95% range) | Flux in the eclipse, 95% limit |
|---|---|---|---|
| This one, all weights above 0.02 | 0.22806185 ± 0.00000005 | 25.8 (21.2 to 27.1) | below 0.15 |
| Second | 0.22806186 ± 0.00000006 | 25.8 (21.8 to 27.4) | below 0.11 |
| Third (zenith angle below 90 degrees) | 0.22806185 ± 0.00000005 | 25.8 (21.3 to 27.1) | below 0.13 |

Each 95% range is the wider of two ways of setting it: score within 1.92 of the best (as in `check.py`), or the middle 95% when all fits are averaged by their likelihood. The first way alone starts at 22.3 to 23.0 minutes and asks for a companion of 0.18 to 0.2 solar masses, the second at 21.2 to 21.8 minutes and 0.15 to 0.16.

12 other sources within 8 degrees, each with its own weights, were tested at the same period, phase and width. None goes dark.
