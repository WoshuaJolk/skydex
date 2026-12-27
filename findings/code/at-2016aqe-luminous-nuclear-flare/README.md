# Files

Run `uv run --with numpy python measure.py`; it needs a second and writes `numbers.json`. `make_figure.py` also needs matplotlib and pillow.

| File | Content |
|---|---|
| `gaia_epochs.csv` | Gaia DR4 epoch photometry of source 3529124221388465152, all 52 passes; times are barycentric days since 2010-01-01, fluxes are electrons per second |
| `gaia_passbands.csv` | Gaia DR4 passbands G, BP, RP (ESA, version 3.5), 1 nm steps |
| `asassn15lh_gaia_epochs.csv` | Gaia DR4 G fluxes of ASASSN-15lh (source 6408878249799922304) up to April 2016, for the comparison |
| `history.csv` | The galaxy's light in other years: Pan-STARRS nights (single detections), ZTF 60-day means, WISE and NEOWISE visits. The WISE source is blended with two neighbouring galaxies |
| `host_position.csv` | Centre of the galaxy on images taken before the flare minus the Gaia place of the flare. Field stars were moved to the date of the images with Gaia proper motions, and their median offset was taken out |
| `measure.py`, `numbers.json` | The measurements and their output |
| `make_figure.py` | Draws the figure |

# Temperature of the added light, three ways

Black bodies dimmed by Galactic dust, E(B-V) 0.049, and moved to the galaxy's frame with redshift 0.367. The ranges are 1 sigma. The spectrum fits were made by two AI agents with separate code; the second had not been told the result of the first. They need the raw Gaia spectra and are not in this folder. We estimate 4,000 K of further error on them; the page adds it to the range of the two fits.

| Visit | Three Gaia colours (`measure.py`) | Gaia spectra, fit 1 | Gaia spectra, fit 2 |
|---|---|---|---|
| 10 Feb 2016 | 28,000 K (22,000 to 40,000) | with 19 Feb: 31,000 K (28,900 to 33,300) | 32,000 K (28,000 to 36,600) |
| 19 Feb 2016 | 29,000 K (23,000 to 43,000) | see above | 26,200 K (25,300 to 28,000) |
| 20 May 2016 | 31,000 K (22,000 to 56,000) | with 30 May: 25,700 K (24,100 to 27,600) | 25,300 K (23,700 to 27,000) |
| 30 May 2016 | 46,000 K (above 27,000) | see above | 33,100 K (28,900 to 37,800) |
| 19-20 Aug 2016 | 18,000 K (13,000 to 30,000) | 18,200 K (16,800 to 19,800) | 22,100 K (20,000 to 25,300) |

Averaging the February passes in another way, with the errors used in our first round, the three colours gave 22,000 K (18,500 to 28,200) for 19 February.

The visit of 4 January 2016 (one pass) and the visits from November 2016 on do not constrain the temperature.

The u magnitude of 13 March 2016 falls in a gap between Gaia visits. With a straight line between the two visits the colour u-G gives 37,000 K in our frame; if the flare went on rising to 1,200 electrons per second it gives 20,000 K. It confirms a hot source and no more. We measured u = 17.56 (AB) on the public VST image against 28 SDSS stars; the VST ATLAS DR4 catalogue has 17.57. On 30 January 2022 the same telescope saw nothing brighter than u = 21.0 (3 sigma).

# Rough mass of the black hole

The galaxy's light (Legacy Surveys DR10) means about 0.8 to 2.4 × 10^11 Suns in stars. Three published relations for elliptical galaxies turn that into a black hole of 2 × 10^8 to 3 × 10^9 Suns (`measure.py`, part 7). This is an estimate, not a measurement: a relation fitted to nearby active galaxies (Reines and Volonteri 2015) would give below 10^8. A black hole that does not spin swallows a Sun-like star whole above about 10^8 Suns (Leloudas et al. 2016, who found the same difficulty for ASASSN-15lh, with 3 to 8 × 10^8 Suns).

# Notes

- Three wild BP or RP readings (2016-02-19 and 2016-08-20) are left out by the rule in `measure.py`.
- The quiet G level differs from pass to pass (21.0 to 22.0) because the galaxy is larger than Gaia's window and is cut differently at each scan angle.
- The position of this galaxy in the Legacy Surveys DR10 catalogue is copied from Gaia DR3 and is no independent centre.
- Broad H-alpha was searched for in Gaia's red spectra at 13 redshifts from 0.28 to 0.46. In the 23 passes of February to August 2016 nothing exceeds 2.0 sigma. In the 21 quiet passes the highest is 3.0 sigma, at redshift 0.385, and the lowest -2.6 sigma, at 0.325. We take these as noise, but a faint quasar line in the quiet galaxy is not excluded.
