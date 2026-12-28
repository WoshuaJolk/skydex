# UCAC4 237-008148: how the pass was worked out

- `reproduce.py` prints every number in the entry, from the files here. Needs numpy, takes about half a minute on 8 cores.
- `output.txt` is what it prints.
- `galaxy.py` follows a star and the Sun through a model of the Milky Way. Run on its own, it tests itself on Gliese 710.
- `visits.csv` has Gaia's position of each star at each visit, from the raw DR4 epoch astrometry.
- `draws.csv` has 2,000 draws from the fit: motions, closest pass, and the hidden body.
- `fetch.py` rebuilds `visits.csv` from the public Gaia archive.

Choices that matter: masses of 0.71 Suns for the bright star and 0.40 for the companion, from brightness and colour. Periods of 1 to 100 years are allowed for the hidden orbit. Three visits of the companion are left out because the bright star sat within 600 mas along the scan; this cut was made after seeing that they fitted badly.
