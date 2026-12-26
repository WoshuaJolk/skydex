# Makemake's moon: files

`uv run --with numpy,scipy python check_moon.py` computes the orbit, the shift, the moon's mass and its size from the tables here. `uv run --with numpy,scipy python other_causes.py` tests other causes of the shift. Each takes under a minute.

- `moon_places.csv`: the moon in 15 Hubble visits (WFC3, F350LP, about 12 exposures each). East and north of Makemake in mas, brightness ratio, strength of the brightest spot and of the next one, whether the visit was used, the time the light left (TDB), mas per km, and the east and north directions on the sky. Makemake's glare was taken out with an image profile built from all visits, with the moon's own place left out of the profile. Used: more than 300 mas away and at least 1.3 times stronger than the next spot. In `idmg02`, `idmg04` and `idmg07` the spot is in the glare and need not be the moon.
- `gaia_makemake.csv`: Gaia DR4 `sso_observation`, averaged over each of the 71 passes: residual along the scan against Gaia's own orbit of Makemake, its error, the scan direction, mas per km, the effect of six changes of Makemake's orbit round the Sun (`p1` to `p6`, any scale), the scan angle (north through east), the phase angle, and Gaia's magnitudes (G at unit distances; BP and RP as observed). Six passes have no brightness.
- `other_bodies.csv`: the same fit (the moon's period, plane and size of orbit, 24 starting phases) on Gaia's rows of 72 other distant bodies: the phase with the largest shift, in units of its error. 13 of them have a known or claimed moon and are marked. The Gaia rows of these bodies are not attached.
- `sun_to_makemake.csv`: direction from the Sun, for the year in which the orbit is seen edge-on. Two-body motion.
- `make_figure.py`: the figure.

Errors: the scripts print the formal error of the moon's share, 0.00012. The entry quotes 0.0002, because parts of the data differ by 1.7 to 1.9 times their combined formal error: the two fields of view (0.00150 and 0.00193) and, in a separate check not in the scripts, the first four and the last detectors of each pass (0.00157 and 0.00190).

The share of 0.014 for Eris in the entry comes from a separate check, not in the scripts: the same fit on Gaia's 73 passes of Eris (Gaia DR4 -4283605306), with the orbit of its moon from Holler et al. (2021) held fixed, gives 0.0144 ± 0.0003.

`check_moon.py` also repeats the Gaia fit with the orbit of Wentao Li (Skydex `makemake-mk2-orbit`, `parameters.csv`), measured from the same Hubble visits.
