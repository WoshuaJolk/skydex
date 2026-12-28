# Which star will be the brightest in the night sky?

`python3 4_sky.py` repeats the timeline from `all.csv` with the central measured values. `python3 final.py` repeats it 600 times with varied measurements. Both need numpy and pandas and take less than a minute.

| File | What it is |
| :--- | :--- |
| `brightest-stars.csv` | The result: every title-holder from 5 million years ago to 5 million years ahead |
| `4_sky.py` | The simulation, with the measured values changed by hand (`FIX`) and one rejected star (`BAD`) |
| `final.py` | 600 repeats with varied measurements; writes `timeline.csv` and `passes.csv` |
| `tests.py` | One assumption changed at a time |
| `hd102928.py` | What happens at each published distance of the double star HD 102928 |
| `missing.py` | How many title-holders could hide among stars with no measured speed (needs the `raw` files) |
| `output.txt` | What the scripts print |
| `all.csv` | Distance, motion, speed and brightness of the stars that could get bright |
| `evolve.py`, `d/eks_n.tsv`, `d/eks_r.tsv` | How stars change with age: models of Ekström et al. 2012, VizieR J/A+A/537/A146 |
| `galaxy.py` | The pull of the Milky Way |
| `figure.py` | Draws the graph |
| `fetch.sh`, `archive.py`, `lib.py`, `1_gaia.py`, `2_cones.py`, `3_merge.py` | Rebuild `all.csv` from the public archives |

## Choices that matter

- **Distances and motions:** Gaia DR4 where it is better, otherwise Hipparcos. Motions of bright stars come from the Hipparcos-Gaia catalogue of accelerations (Brandt 2021), because a star's own companion can bend the short Gaia track.
- **Speeds:** Gaia DR4, then XHIP, Gontcharov 2006 and CRVAD-2. Vega's is -13.9 km/s, from modern spectra, not the -20.6 in some catalogues; with -20.6 it takes over about 35,000 years sooner.
- **Changed by hand:** Alpha Centauri (Akeson et al. 2021, arXiv 2104.10086), the speed of Sirius (-7.69 km/s in arXiv 1809.01240), Betelgeuse's distance, Rho Orionis (Gaia DR4 orbit), HIP 85661 (Gaia DR4 acceleration fit), Gamma Scuti, and HD 35317 (HIP 25240), whose older speed of 55 km/s is used because Gaia's 80.7 comes from an unlikely orbit. With Gaia's value it would hold the title for about 50,000 years, 0.6 million years ago.
- **Rejected:** HIP 83105, whose catalogue speed of -588 km/s is not real.
- **Best chance:** the highest share of the repeats in which the star holds the title at one moment. It is low for Gliese 710 because its date is uncertain by more than its short reign; it took the title in every repeat.
- **Not counted:** supernovae, stars with no measured speed (about 0.14 title-holders expected among Hipparcos stars), and stars not yet born.
