# Twin red dwarfs: how the pass was worked out

- `reproduce.py` prints every number in the entry, from the files here. Needs numpy, takes a few seconds.
- `output.txt` is what it prints.
- `galaxy.py` follows a star and the Sun through a model of the Milky Way. Run on its own, it tests itself on Gliese 710.
- `visits.csv` has Gaia's position of each star at each visit, from the raw DR4 epoch astrometry.
- `fetch.py` rebuilds `visits.csv` from the public Gaia archive.

Choices that matter: star B holds half the mass, because it gives 0.502 of the light. The error on that share is set to 0.02, a judgement and not a measurement. The line-of-sight speed is -51.8 +- 3 km/s, from two Gaia values that differ by 5 km/s and one GALAH value that agrees with their middle.
