# Gaia DR4 5279415444251353344: files

- `check_star.py`: rebuilds the quoted numbers. Run `uv run --with numpy,pandas,scipy,astropy python check_star.py` (under a minute).
- `gaia.csv`: Gaia DR4 G, BP and RP passes; `mjd` is Gaia's barycentric time (TCB). `used` = 0 marks two passes of 10 and 11 May 2015 on which the star reads 0.11 and 0.17 mag faint. The stars around it do the same (0.10 and 0.18 mag), so this is Gaia, not the star.
- `gaia_field_stars.csv`: how much 62 neighbours (G 17.5 to 19.5) read above their own usual level on those two passes and on three visits near the peak.
- `decam_measurements.csv`: DECam g, r and i measurements of the star (`star` = 0) and 69 others within 90 arcsec, from NOIRLab Source Catalog DR2: magnitude in its fixed aperture `aper2`, and position against the catalogue in milliarcseconds.
- `decam_stars.csv`: positions and magnitudes of those stars.
- `eros.csv`: EROS-2 R and B (VizieR II/390, star lm0620k5230, 0.6 arcsec away; Afonso et al. 2026).
- `check_atlas.py`: looks for a second rise in ATLAS and gives the limit. Run `uv run --with numpy,pandas python check_atlas.py` (seconds).
- `atlas_nightly.csv`: ATLAS forced photometry on difference images, averaged by night, band (o orange, c cyan) and telescope: flux against the ATLAS reference image in microjansky, its error, number of exposures.
- `make_figure.py`: draws the figure.

## The star
Gaia DR4 gives a mean G of 18.71 (the event included), BP - RP 1.18, parallax -0.07 +- 0.10 mas and a proper motion of 1.66 and 1.09 +- 0.07 mas a year (east, north). Sixty stars around it have a median motion of 1.75 and 0.87, with a scatter of 0.19. This is the colour, brightness and motion of a red giant of the Large Magellanic Cloud.

## How the measurements are made
- Gaia: passes less than a day apart are averaged; zero is the median G before April 2018.
- DECam: every exposure is compared with the stars around the target; zero is the level on the nights of November 2014, February and March 2018 and November 2019. In i the zero is a single night (November 2014), and no i night falls at the peak: the four i nights show the same rise as r, 1.04 (0.97 to 1.12) times.
- 0.005 mag is added to the error of every visit and night.
- When it is bright the star does not move: 2 mas in each direction, where other stars scatter by 13 to 15. The added light therefore comes from within about 0.2 arcsec of the star (2 sigma). The rise is also the same in apertures of 2 and 4 arcsec. So it does not come from the faint star 1.6 arcsec away (EROS-2 lm0620k22136, a candidate pulsating star in Kim et al. 2014, A&A 566, A43).
- RP is not used in the fits: five passes read 2 to 15 times too bright, probably light from neighbours. On the brightest pass BP reads 0.21 +- 0.07 and RP 0.19 +- 0.05 mag above the usual level.

## Fits
Every fit has one free usual level for each of the four series (Gaia G; DECam g, r, i). The simplest lens peaks on 24 February 2019 +- 2.5 days. Seen from the moving Earth it peaks on 16 February; the lens on part of the light and the pointed bump peak on 20 February. The pointed bump falls to 1/e of its height in 94 days before and 99 days after the peak. With part of the light unlensed, chi-square is 89 at an Einstein time of 100 days, 76 at 300 and 79 at 500, against 94 for all the light (71 days). The differences depend on the error model, so we do not rank the four shapes that fit. The gain from the Earth's motion is not a measurement of it.

Gaia reads the rise higher than DECam: 0.149 +- 0.009 mag on 26 December 2018 against 0.104 +- 0.013 (g) and 0.101 +- 0.011 (r) five hours later. With one more free number, the factor by which Gaia reads the rise higher, the four shapes that fit all want about 1.2, chi-square drops by 7 to 12, and the peak moves to between 9 and 20 February.

A second analysis, by an AI agent that was not given these numbers (it knew that a lens was suspected), gave a peak between 25 February and 1 March, 0.17 to 0.19 mag and no colour change. It also planted 400 rises of 0.17 mag in the EROS-2 data and got 380 back. It noted that EROS-2 B alone reads 0.2 to 0.4 mag faint on four nights in November and December 1997, with a poor image fit and normal R: most likely an image fault.

## EROS-2
The shape and height of the simplest lens are tried every 10 days where 6 or more nights lie within 60 days: 150 dates in R and 179 in B, all excluded at 5 sigma. Not tested in either band, for lack of nights: 1997.3 to 1997.7, 1998.3 to 1998.8 and 1999.2 to 1999.5.

## ATLAS, 2022 to 2026
3,116 exposures of 30 s at the place of the star, 21 January 2022 to 26 December 2026, from the telescopes in South Africa and Chile. Exposures with an error of 60 microjansky or more or a poor fit (chi/N of 3 or more) are left out, and so are single exposures more than 4 errors from the median of their night; 2,944 are left, on 680 nights.

The star's usual light is 91 microjansky in c and 139 in o, taken from its DECam magnitudes (c halfway between g and r, o halfway between r and i). A rise like that of 2019 (0.171 mag) would add 15 and 24. Averages over 60 days scatter by 2.1 (c) and 2.4 (o), no more than their errors, so the star was steady.

`check_atlas.py` tries the shape of the simplest lens and that of the pointed bump every 10 days, 180 peak dates from 22 January 2022 to 17 December 2026, with a free zero level for each band and telescope and all errors multiplied by 1.15. The best height is never above 0.17 (lens) or 0.18 (bump) of that of 2019, both within 1.6 errors of zero. A rise as high as in 2019 is excluded at every date, by 7.3 and 6.5 sigma at the worst one (June 2022, few nights) and by 13 and 12 usually. At 3 sigma the highest rise allowed is 0.09 and 0.10 mag at the worst date and usually 0.05. A change so slow that it lasts for years would be missed, because the zero level is free.

## Control
8,845 ordinary stars toward the Magellanic Clouds went through the same search; none passes. Of 267 stars there with a lens probability from Gaia, this one passes. It misses the strictest grade only because that asks for 0.3 mag.
