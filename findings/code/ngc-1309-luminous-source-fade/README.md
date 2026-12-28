# The fading source in NGC 1309: what each file is

Source: RA 50.527596, Dec -15.410719 (ICRS), Hubble Source Catalog v3 MatchID 56917819.

| file | content |
|---|---|
| `check_numbers.py` | works out the quoted magnitudes, changes, limits and fractions from the tables |
| `make_figure.py`, `stamps.json`, `ground_stamps.json` | the figure, its Hubble cut-outs (north up, east left, 0.04 arcsec per pixel) and its ground-based ones (rows run north, columns run east, 0.2 arcsec per pixel) |
| `hubble_visits.csv` | light of the source on each usable Hubble visit in microjansky (whole star), three measurements, with the name of the archive product |
| `neighbours.csv` | 317 neighbours (measurement 2): offset from the source along the image axes (x grows to the west) and mean light in 2005, February 2019 and October 2025 |
| `leftover_2025.csv` | light in a circle of 0.15 arcsec radius in October 2025 and the scatter at about 2,050 blank places nearby (measurement 3) |
| `hubble_2010.csv` | the source on 24 July 2010 in F555W, F814W and F160W (1.6 micron), in microjansky; the first two on the scale of measurement 1, F160W on the scale of `stars_2010.csv` |
| `stars_2010.csv` | the source (first row) and the stars around it: offset to the east and north, light in 2005 and 2019 (measurement 2) and at 1.6 micron in 2010; empty where a star is seen only in the infrared |
| `ground.csv` | changes of light in r, i and z between dates, three measurements, and how much of planted stars came back; not corrected for that loss |
| `ground_direct.csv` | measurement 4: light of the source on each of 86 ground-based images, in microjansky, with the scatter at 300 other stars and 300 empty places |
| `ground_controls.json` | measurement 4: the values at those 600 places on each image, from which the errors of the means are made |
| `ground_frames.csv` | the ground-based images |
| `m2_*.py`, `m3_*.py`, `m4_*.py`, `year_2010.py` | programs of measurements 2, 3 and 4 and of the images of 2010; they need the raw images |

Run `python check_numbers.py` with numpy and pandas; `python make_figure.py` also needs matplotlib and pillow.

## The measurements
All were written by AI agents, separately. 1 to 3 cover Hubble and the ground-based images, 4 the ground-based images only.
1. Circles of 0.15 arcsec radius on the pipeline images of single visits (Hubble Advanced Products), tied by common stars, zero point from up to 80 neighbours. This is the measurement of the search that found the source. Its programs are part of a larger search and are not attached.
2. Fits of star images to the source and all its neighbours together. The agent was given the position and the epochs, not the earlier results.
3. Circles again, with separate code, written to try to break the result.
4. Made on 26 December 2026 to settle the disagreement of 1 to 3 in z. The Hubble images of October 2025 (F555W and F814W, the source taken out) are blurred to the star shape of each ground-based image and fitted to it. What is left at the place of the source is its whole light on that night, on the scale of Hubble. No older ground-based image and no value interpolated between Hubble dates enters.

A fifth program, written on the same day by the agent of measurement 4, measured the Hubble images once more. It agrees with measurement 1 within 0.06 mag for 2005, 2016 and 2019 and in F814W for 2025. Its limits for October 2025 from 2,000 blank places are 26.63 (F435W) and 26.39 (F555W), its light at 1.6 micron in July 2010 is 0.70 +- 0.05 microjansky. It is not attached.

Measurement 2 gives whole-star magnitudes about 0.2 mag brighter than 1 and 3 throughout. The difference lies in the correction from the measured part to the whole star, so the page gives ranges; changes do not depend on it.

AB magnitudes are given for brightness, Vega magnitudes for colours and absolute magnitudes.

WFC3 images of 2013 and 2014 were measured only once (measurement 1), with a slightly different filter curve. They show the source 0.3 mag fainter in F555W in mid-2013 than in January 2013. Four visits from 8 to 12 February 2019 show a rise of 0.15 to 0.20 mag in F435W and F555W and 0.07 to 0.10 in F814W. Most neighbours stay within 0.05 mag on the same visits, a few reach 0.13 to 0.14, so this is possible but not established.

Left out of the table: 10802 visit 8b (its stars could not be matched), 13757 visit 05 and the F555W and F814W images of 13757 visit 01 (faulty: all stars are 0.5 to 1 mag too faint), and the F625W images of 2013 and 2014. Other gaps: not used by that measurement. Programme 11570 (July 2010) has its own section.

## July 2010 (programme 11570, visit 20)
The first version of this work left this visit out, because its F555W and F814W images are single exposures of 375 and 355 seconds full of cosmic rays, and our program could not match their stars. At the places of the known stars both images do show light, with no shift, and both show the source.
- F555W 23.84 +- 0.06 and F814W 23.67 +- 0.11 (AB, scale of measurement 1), 0.70 and 0.75 times the light of January 2013. This lies on the rise, at the same colour (F555W-F814W 0.59, Vega). The place agrees with the neighbours within 7 thousandths of an arcsecond. A cosmic ray could sit there by chance in 2.5% (F555W) and 3.3% (F814W) of places, so hardly in both.
- F160W (6,991 seconds, a clean image): 0.65 microjansky from a fit of all stars together, 0.86 if the place is left free, 0.71 in a circle of 0.4 arcsec with the neighbours removed; error 0.06 from 858 places without a star, none of which is as bright.
- What this says about a second, red star at the same place: 17 neighbours redder than F555W-F814W = 2.0 are 2.0 times as bright at 1.6 micron as in F814W (1.45 to 2.8). A star like the point of October 2025 would so give 1.1 microjansky (0.8 to 1.5), and the rest of the light of 2010 about 1.0 more (0.4 to 1.4, from 10 yellow neighbours). Even the two lowest values add up to 1.2. A red star that was 1 mag or more fainter in 2010 and brightened later is not excluded.
- A background quasar would normally be as bright or brighter at 1.6 micron than at 0.8 (in microjansky; general knowledge, not tested here). The source was fainter there by a factor of 1.5 to 2.

## October 2025
- F814W is certain (15 to 20 sigma). In F555W and F435W there is a trace of light at 2.4 and 1.6 sigma, and 3% and 9% of blank places are as bright, so the page gives limits. With the F555W limit the colour F555W-F814W is redder than about 2.0 (Vega); 2.7 if the trace is real. Measurement 2 quotes smaller errors (F555W 26.77 +- 0.07, F435W 27.34 +- 0.13), which are errors of the fit and leave out the confusion with faint unseen stars.
- Place in F814W, October 2025 minus February 2019, in thousandths of an arcsecond: 2.3 and 1.8 (measurement 1), 0.7 and 1.5 (2), -2.0 and 1.1 (3). Neighbours scatter by 3 to 5. 2005 minus 2019: within 2.5.
- 0.005 arcsec is about 0.8 parsec at 32 Mpc, so a companion or a neighbour in a small group also fits the place. The point has an absolute magnitude of -8.3 to -8.5 in F814W, like an ordinary red supergiant.
- Colour argument against a red star that was always there: with its light of 2025 taken away, the source of 2005 would have F435W-F555W of 0.34 to 0.43 and F555W-F814W of -0.12 to -0.14, which no single star has. This works only if the red star was as bright in 2005 as in 2025: if it was 0.5 or 1 mag fainter, F555W-F814W becomes 0.22 or 0.40, and at 1 mag that is a normal star. The page therefore uses the image of 2010.
- Width in F814W: 0.106 to 0.111 arcsec, neighbours 0.106 to 0.108.

## From the ground
- r of 5 August 2021: the change against the DECam images of 2014 to 2018, plus the light Hubble gives for those years (straight lines in time and wavelength between the F555W and F814W measurements). This step is indirect: Hubble has no image of the field between January 2016 and July 2018, and the source varied unevenly. In measurement 1 the ground-based change of 2014 to 2018 (2.21 +- 0.32) is larger than all the light Hubble gives (1.77), so r may be up to about 0.3 mag too bright there. A comparison with a CFHT image of December 2005 gives the same r (22.4).
- r of 16 December 2022: 4 to 21% of the light of August 2021 was left; the 2 sigma upper limits are 23, 32 and 31%.
- z: if the colour had stayed as in 2019, z of 5 August 2021 would have been about 4.4 to 5.0 microjansky. On 29 August 2022 the three measurements give 0.9 to 1.6 (+- 0.6 to 0.9), on 16 December 2022 2.5 to 3.3 (+- 0.5 to 0.7). The two nights differ by about 2 sigma. If December is right, the source had turned red by then but was still fairly bright in z. The page therefore dates the fade by r alone.
- i and z after the drop in r from measurements 1, 2, 3 (Hubble F814W level of 2014 to 2018 plus the change from the ground): i in 2023 1.40 +- 0.39, 1.63 +- 0.29, 1.85 +- 0.39; z 1.91 +- 0.50 and 2.47 +- 0.33 (December 2022 to October 2023) and 1.63 +- 0.44 (August to October 2023). In 2014 to 2018 the level was 2.0 to 2.5.
- r of 15 August 2022 cannot be used (planted stars do not come back), i of that night is too weak. Measurement 4 does not use that night.

### Measurement 4, light of the source in microjansky
| band | 1 December 2005 | 2014 to 2018 | 5 August 2021 | 29 August 2022 | 16 December 2022 | 2023 |
|---|---|---|---|---|---|---|
| r | 0.85 +- 0.13 | 1.81 +- 0.16 | 3.49 +- 0.18 | | 0.73 +- 0.32 | 0.52 +- 0.43 |
| i | | 1.69 +- 0.16 | | | | 1.49 +- 0.34 |
| z | | 1.82 +- 0.26 | | 1.46 +- 0.35 | 2.21 +- 0.43 | 2.12 +- 0.30 |

- Test against Hubble: measurements 1, 2 and 3 of the Hubble images give 0.78, 0.95 and 0.78 for r in 2005 and 1.77, 2.11 and 1.79 for r in 2014 to 2018.
- r fell by 2.76 +- 0.32 from August 2021 to December 2022, 79% of the light of August 2021 (2 sigma: at least 61%).
- z from August 2022 to October 2023, 18 images: 1.98 +- 0.23, and none of 300 empty places is as bright. The change against 2014 to 2018 is +0.16 +- 0.29. In the stacked image the source is a clear point at the Hubble place (see the figure; the wide patch 4.5 arcsec to the east is there in r on both dates, so it is not part of the change). October 2023 alone gives 3.02 +- 0.51, August 2023 1.69 +- 0.33.
- So the source turned red between August 2021 and December 2022 and was still there in z in October 2023. Hubble gives 0.46 to 0.55 in F814W in October 2025. For i, which is close to F814W, that is a further fade at about 3 sigma. For z the filters differ too much for a clean comparison. The DECam archive lists no i or z image of the field after October 2023.
- Blue filters after Hubble's last visit: DECam M490 on 18 October 2025 0.19 +- 0.37, M517 on 20 October 2025 -0.02 +- 0.31, M464 on 19 December 2025 0.01 +- 0.25 (single images). In g the same method gives 1.22, 1.34, 1.49 and 1.68 (+- 0.3) from 2015 to 2018. The source had not come back in blue light.

## Further checks, each measured once
- Hubble ultraviolet (F275W, 23 August 2022): no source; 3 sigma limit 25.94 AB, 95% limit 26.33 (programme 16741). This is close to what the source would have shown at its light of 2021, so it adds little.
- CFHT H-alpha image, 5 August 2021: 6.5 +- 1.6 microjansky in the narrow filter against about 4.8 in r on the same scale. No strong emission line.
- NEOWISE, four visits from mid-2022 to January 2024 minus 2014 to 2020: +6 +- 5 microjansky at 3.4 micron and +13 +- 11 at 4.6 micron. The 3 sigma limits, about 35 and 47 microjansky after a rough correction of the scale, are each about a million Suns at 32 Mpc.
- ZTF: the nights on which stars within an arcminute were measured show no data from 22 November 2021 to 13 February 2022 and from 19 February to 14 August 2022. No alert within 11 arcsec. Alerts reach about magnitude 20.5. Not checked: ATLAS, and supernova surveys that may have watched this galaxy, such as IMSNG (Im et al. 2019, JKAS 52, 11), which lists NGC 1309 as a target.
- Dust: a plain screen would need A_V of about 5 to turn the light of 2019 into the measured values of 2025, and a star about 1 mag brighter than in 2019 behind it. With the F555W limit, A_V of about 3 is enough and the star need not have brightened.

## Earlier work
- Hubble Catalog of Variables (Bonanos et al. 2019, A&A 630, A92; images up to 2016): the source (MatchID 56917819) is a variable candidate, automatic class 1 (variable in one filter), not classified by an expert. F814W is flagged as variable (10 points, middle spread 0.41 mag); F435W (6 points) and F555W (19 points) are not.
- Reynolds, Fraser and Gilmore 2015 (MNRAS 453, 2885) searched Hubble images of 15 galaxies for vanished massive stars. NGC 1309 is not mentioned.
- McCully et al. 2022 (ApJ 925, 138) and Schwab et al. 2025 (arXiv:2504.01063) use images of the same field for SN 2012Z and do not mention the source. The October 2025 images were taken for programme 17907, led by M. Schwab.

## How many were searched
Star lists of 167 galaxies were compared; 149 had candidates, which were checked in the images. The strict class holds stars seen well on two dates at least a year apart and missing, or fainter by more than 2 mag, at least 2 years later. This is its one member that we could not explain.

## Distance
If the source belongs to NGC 1309, which rests on its position only: Distance modulus 32.54 +- 0.06 (Cepheids, Riess et al. 2022). Dust of the Milky Way 0.12 mag in V; no dust in NGC 1309 assumed.

## ATLAS (added 27 December 2026)
`atlas_nights.csv` holds ATLAS forced photometry on difference images at the place of the source, joined by night; `atlas_check.py` prints how deep it goes and whether any night stands out. The difference images are made against a template from the ATLAS survey itself, so only changes show, and the host galaxy could leave small residuals. No blank place in the galaxy was measured for comparison.
