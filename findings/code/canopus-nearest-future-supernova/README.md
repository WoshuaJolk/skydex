# Which star will give Earth its nearest supernova?

`python3 simulate.py` repeats the forecast from `stars.csv`. It needs numpy and pandas and takes a minute or two.

| File | What it is |
| :--- | :--- |
| `forecast.csv` | The result: 427 stars with at least a 20% chance of exploding, with the time and distance of each explosion |
| `simulate.py` | The simulation, with the measured values used for the leading stars |
| `output.txt` | What `simulate.py`, `3_stress_tests.py` and `4_quiet_spot.py` print |
| `stars.csv` | Temperature, brightness, distance, motion and speed of the 793 stars with some chance of exploding |
| `d/eks.tsv` | Star models of Ekström et al. 2012, from VizieR (J/A+A/537/A146) |
| `tracks.py` | From temperature and brightness to mass and remaining life |
| `galaxy.py`, `path.py` | Path of a star and the Sun through the Milky Way |
| `3_stress_tests.py` | Repeats the simulation with one assumption changed at a time |
| `4_quiet_spot.py` | Counts explosions around the Sun and around random spots nearby that move with it |
| `figure.py` | Draws the graph |
| `fetch.sh`, `archive.py`, `1_star_list.py`, `2_first_run.py` | Rebuild `stars.csv` from the public archives |
| `run.sh` | Runs everything from the start |

## Choices that matter

- **Stars:** Hipparcos stars brighter than magnitude 8.5 whose spectral type is O to B3, or a bright giant or supergiant of any type. 2,406 have a usable distance. Distances come from Gaia DR4 where Gaia is better, otherwise from Hipparcos. The brightest stars, Canopus included, are too bright for Gaia.
- **Which stars explode:** those above a minimum mass. Each of the 2,000 simulated futures draws one minimum for all stars, 8.5 ± 1.0 Suns.
- **Star models:** half with rotation, half without. All are for single stars.
- **Galaxy:** bulge, disc and dark halo, with a second version as a check.
- **Time limit:** 10 million years. Later explosions are in the table but are much less certain.

## Published values used

| Star | Source |
| :--- | :--- |
| Canopus | Domiciano de Souza et al. 2021, arXiv 2109.07153 |
| Spica | Tkachenko et al. 2016, arXiv 1601.08069 |
| Beta Crucis | Cotton et al. 2022, arXiv 2205.11679 |
| Beta Centauri | Pigulski et al. 2016, arXiv 1602.02806 |
| Acrux | arXiv 2603.11194 |
| Lambda Scorpii | Tango et al. 2006, arXiv astro-ph/0605311 |
| Kappa Scorpii | Harmanec et al. 2004, A&A 422, 1013, and later interferometry |
| Zeta Ophiuchi, speed | Zehe et al. 2018, arXiv 1801.06409 |
| Chi Ophiuchi, speed | Jilinski et al. 2006, arXiv astro-ph/0601643 |
| Antares | Ohnaka et al. 2013, arXiv 1304.4800 |
| Betelgeuse | Joyce et al. 2020, arXiv 2006.09837; Harper et al. 2017, arXiv 1706.06020 |

## Checks

- Canopus stays first with the second Galaxy, looser temperatures, star models with or without rotation, another random seed, old catalogue speeds for three stars, and a minimum exploding mass of 8.0 or 9.5 Suns. At 10.5 Suns Spica is first.
- The model gives 34 explosions per million years within 1,000 parsecs. A 2025 census (arXiv 2503.08286) gives 15 to 30, so ours may be slightly high.
- All six candidates within 125 parsecs in Quintana 2026 are in the list.
- The whole run was repeated from the public archives on 27 December 2026 and gave the same forecast.

## Left out

- White dwarfs that may explode, such as IK Pegasi.
- Stars made by mergers. Nunki (Sigma Sagittarii) needs one, in about 25 million years.
- Stars not born yet, and mass passed between the stars of a close pair. Spica is one.
- Rasalgethi and Delta-2 Lyrae. Their brightness suggests heavy stars, but published masses are too low to explode. Other cool giants of low brightness were left out for the same reason.
- The true speed of Kappa Scorpii was not found, so the speed of its birth group was used.
