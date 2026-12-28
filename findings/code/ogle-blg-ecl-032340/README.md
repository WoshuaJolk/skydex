# OGLE-BLG-ECL-032340: files and method

| File | What it holds |
|---|---|
| `dip_lengths.py`, `dips.csv` | Downloads the OGLE I light curve and measures every dip. `dips.csv`: the 25 dips with both sides seen and no gap over 7 days at either side |
| `colour.py`, `decam_nights.csv` | Light left in the dip, the neighbour, red (r) against near-infrared (z), and dip lengths from DECam |
| `other_telescopes.py`, `gaia_g.csv`, `vista_ks.csv` | Gaia against OGLE; the light between dips. With the word `stars` it also downloads eleven other stars of the same OGLE detector and counts the images near mid-dip on which this star is missing |
| `fit_images.py`, `gaia_stars.csv`, `combine.py`, `frames.csv` | Program 4: from DECam images to brightness. Image names in `frames.csv` are those of the NOIRLab archive (`ooi` files, one detector each) |
| `make_figure.py`, `pictures.csv` | The figure |

## Dip lengths
Light is divided by the light outside the dip of the same year. Outside means more than 17.5 days from mid-dip; there the light also follows a wave with two maxima per cycle, which is taken out. The dip starts and ends where half of that light is left. Between two nights the place is interpolated, so the gap between them (in `dips.csv`) sets the error.

OGLE's zero point is too low for this star, because of its close neighbour: DECam and Gaia, which separate the two, show light left where OGLE shows almost none. The amount to add is 0.10 to 0.16 of OGLE's unit (I = 16.85); we use 0.16. `length_min` and `length_max` give the length for shifts between 0 and 0.22. The shift moves all lengths the same way, by -1.3 to +3.4 days, and does not remove the change. Nor does the choice of half light: at 40, 60 and 70 % of the light the dips of 2010-11 last 6 to 8, 12 to 14 and 15 to 17 days, those of 2017 last 20 to 25, 24 to 29 and 27 to 31. (The dips of 2010-11 were also less deep: about a third of the light was left, against at most about a fifth in 2019. Near mid-dip OGLE has no measurement of the star in 2017 and 2018, and in 2019 only on 8 of 32 images, most likely because it was too faint.)

Two other agents measured the lengths with their own programs. One, who knew our numbers, agrees with `dips.csv` within 1.2 days in every dip we have in common. The other did not know them and measured at 40 % of the light, where dips are shorter: 7 to 11 days in 2010-11 and 21 to 26 in 2017.

## DECam
The same public images were measured by four separate programs, written by separate AI agents (`program` 1 to 4 in `decam_nights.csv`; one, number 3, worked without knowing earlier results). All fit the star, its neighbour and all other stars nearby at once at their Gaia places. Units: the neighbour's median light. Left out: images with seeing over 1.8 arcsec and images where the neighbour is off by more than 8 % (cloud, bad fits): 11 r and 8 z images of program 1, 2 and 6 of program 2, none of 3 and 4, whose lists had been cleaned before.

| Program | Light left in mid-dip, z | r | Loss in r / loss in z, going | coming back | Neighbour, mid-dip against outside |
|---|---|---|---|---|---|
| 1 | 11.2 % | 9.8 % | 1.06 +- 0.04 | 1.29 +- 0.04 | +3.2 % z, +1.9 % r |
| 2 | 10.2 % | 5.1 % | 1.15 +- 0.02 | 1.39 +- 0.03 | +1.0 %, +2.6 % |
| 3 | 8.8 % | 1.0 % | 1.21 +- 0.02 | 1.52 +- 0.05 | -1.7 %, -0.3 % |
| 4 | 9.7 % | 5.2 % | 1.19 +- 0.03 | 1.44 +- 0.03 | -0.1 %, -0.7 % |
| 4, without the faint star | 10.6 % | 10.3 % | 1.09 +- 0.02 | 1.35 +- 0.04 | +0.2 %, -0.4 % |

Mid-dip here means within about 4 days of the middle; single nights range from 6 to 17 % in z. The red value differs between the programs because little light is left there and because of a faint star 0.9 arcsec south that Gaia does not list: programs 3 and 4 fit it, 1 and 2 do not. Treat it as "at most about a tenth".

The colour ratio uses nights with 20 to 85 % of the z light left. Ordinary interstellar dust gives 1.7 to 1.9 in these two filters (laws of Fitzpatrick 1999, Cardelli et al. 1989 and Gordon et al. 2023, for the usual R_V of 2.5 to 3.1); dust with larger grains (R_V = 5.5) gives 1.45 to 1.77, depending on the law. Light that is never covered pulls the ratio towards 1. The ratio is larger on the way back in all four programs; in programs 3 and 4, where we tried it, also when the light outside the dip is taken as flat.

## What we tried and do not claim
- **A disc edge that moves steadily, as in KH 15D.** A straight edge at a different height each year describes the data, but so does a cloud that gets thicker and thinner. The lengths jump from one dip to the next.
- **A forecast.** The middle of the dip wanders by a few days against any fixed clock. OGLE's published period did as well as or better than ours.
- **The infrared depth.** VISTA sees shallower dips in Ks. Too few nights to say why.
