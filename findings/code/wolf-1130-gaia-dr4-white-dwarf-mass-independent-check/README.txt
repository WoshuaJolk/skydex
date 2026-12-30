Wolf 1130: an independent fit of the Gaia DR4 photocentre orbit (checks doi:10.5281/zenodo.25782020, version 1.1)
Dimitrios Kapsoulis, 30 December 2026. Not peer reviewed.

note.pdf        the note (3 pages)
fig1.png        Figure 1
w1130fit.py     passage means, free-ellipse and physical circular-orbit fits, the 1.24 Msun test, bootstrap (300)
fig1130.py      Figure 1 (reruns the fit without the bootstrap)
w1130fit.json   all fitted numbers
mass_table.txt  white dwarf mass for red dwarfs of 0.25, 0.29, 0.35 Msun and for Gaia scales of 0.86 and 0.82

Data (not included): Gaia DR4 epoch astrometry of source 2185710338703934976, about 0.2 MB:
https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+2185710338703934976&RELEASE=Gaia+DR4&FORMAT=csv
Run: python w1130fit.py <that csv> <outdir> ; python fig1130.py <that csv> <outdir> <figdir>   (numpy, scipy, matplotlib)
Orbit period, phase and velocity amplitude are from Gaia DR4 nss_two_body_orbit (SB1) for the same source, written into w1130fit.py.
Code written and run by Claude (Anthropic) at the author's direction.
