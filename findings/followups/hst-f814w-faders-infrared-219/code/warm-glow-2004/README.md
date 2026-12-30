# Files for the follow-up on the warm glow of 2004 in Messier 74

`python3 check.py` counts the numbers of the text again from the tables here (plain Python, no network, about two seconds). Light is in microjansky everywhere.

| File | What it holds |
|---|---|
| `spitzer_visits.csv` | The light at the spot in Spitzer's 29 visits at 3.6 and 4.5 micrometers, above the mean of the 23 visits of 2014 to 2019 |
| `empty_places.csv` | The same measurement at 2,612 empty places with background light like this one. Last column: 1 if any later visit lies more than 3 errors above half the light of July 2004 |
| `planted_stars.csv` | 100 made-up stars of 2, 4 and 8 microjansky and what came back |
| `spitzer_files.csv` | Names, dates, programs and addresses of the 58 Spitzer pictures |
| `spitzer_again.py` | Second program for the glow: light in a circle instead of a fitted star shape (numpy, scipy, astropy, half a minute, needs the 58 pictures) |
| `light_2003.csv` | UKIRT in August and November 2003, in every way we measured it, and Hubble in November and December |
| `hidden_supernovae.csv`, `hidden_supernovae.py` | Second count: 1,170 ways to hide a supernova so that it looks like Hubble's four values, and the program that made them (numpy, needs the models of Vincenzi and others 2019) |
| `supernovae_at_that_age.csv` | Absolute magnitudes at 4.5 micrometers of supernovae 190 to 310 days old, from Szalai and others 2019 |
| `mergers_at_3.6_micrometers.csv` | Light of merged stars and similar eruptions at 3.6 micrometers (Spitzer) and 3.4 (WISE), from Reguitti and others 2026 and Blagorodnova and others 2020 |
| `second_measurement.csv` | The second agent's twelve cases without names, with the true values |
| `cuts.csv`, `figure.py` | Numbers of the picture and the program that draws it (numpy, matplotlib, Pillow) |

## Marks, fixed on 30 December 2026 before the look

| Test | Mark | Outcome |
|---|---|---|
| Spitzer: made-up stars come back | mean within 15 in 100, 85 of 100 single ones within 2.5 errors | within 7 in 100, 92 and 94 of 100 |
| Spitzer: empty places that pass as a glow | at most 1 in 100 | 2 of 2,612 |
| The same among places that look flagged like this one | at most 5 in 100 | 2 of 207 |
| Supernova 2003gd in the same pictures | within 15 in 100 or 2.5 errors of the published light | 1.6 and 1.4 errors |
| A glow | mean of July 2004 and January 2005 above 3.5 errors at both wavelengths, middle within 0.5 arcseconds of Hubble's point, no later visit back above half of it | passed: 7.3 ± 1.0 and 12.3 ± 1.2, 0.3 arcseconds |
| UKIRT: made-up stars come back | mean within 10 in 100 | passed, but it couldn't show our mistake |
| Second agent | 19 of 22 known values at Spitzer's wavelengths and 28 of 33 at UKIRT's within 2.5 errors, and the spot within 2.5 joint errors | 22, 33, at most 1.0 |

This spot was picked for the list of 219 because Spitzer had flagged a change near it. That's why the empty places that look flagged were counted, too.

**After the look:** the repair of UKIRT's brightness, the count of hidden supernovae against August 2003, everything under "What doesn't fit", the search for a home galaxy, Webb, the second Spitzer program, the count of 16 type II supernovae.

## Method

- **Spitzer.** Each visit of 2004 to 2008 less the mean of 23 visits from 2014 to 2019, after that mean was brought to the visit's sharpness with a free 9 × 9 kernel. Then a star shape made from the field is fitted at Hubble's place. The scale includes the handbook's correction for light outside the shape (1.055). Without the kernel everything at 3.6 micrometers comes out 3 to 4 microjansky too high, because the cold and the warm mission blur stars differently. The second program gives at 3.6 and 4.5 micrometers: July 2004 11.5 and 17.5, January 2005 4.8 and 8.1, August 2006 0.4 and 1.3 (scatter at like places 1.2 to 2.2). One later value stands out, 5.6 ± 0.9 at 3.6 micrometers on 12 April 2017: particles hit the camera beside the spot in two of the seven exposures, the other five show nothing.
- **Place.** Hubble's point: 24.204658, +15.769885 degrees. At 4.5 micrometers in January 2005 alone the weak light lies about 0.9 arcseconds away, in July 2004 0.3.
- **Warmth.** From the two colors as a black body, 743 kelvin. If the dust shines less at longer waves (in step with 1 over wavelength), about 610.
- **UKIRT, 15 November 2003.** All 18 pictures of each color, circles of 1.4 arcseconds: 185 ± 15 at 2.2 micrometers. Only the four pictures that also show a star of the 2MASS catalog 32 arcseconds north (24.202790, +15.778710 degrees, magnitude 14.319 at 2.2 micrometers), straight against it: 165 ± 8, and ± 15 with the star's own error of 8 in 100. The second agent, with those four: 164 ± 14. We don't know which is best, so the text gives 165 to 185. August: 9 and 15 August added, less Hubble's infrared picture of 2025, blurred.
- **What a star would give.** One body of 3,500 to 15,000 kelvin behind as much dust as Hubble's three colors ask for: 20 to 24 microjansky at 2.2 micrometers. The rest as glowing dust has 860 to 970 kelvin and gives 480 (290 to 850) or 710 (500 to 1,040) at 3.6 micrometers, 41 or 61 times the light of July 2004. `check.py` does this in a simpler way (star of 5,500 kelvin) and gets 39 to 56 times (25 to 77).
- **Hidden supernovae.** The first count has 306 models of 22 supernovae, behind 0 to 5.5 magnitudes of dust. 305 were brighter in August than on 20 November at 0.8 micrometers. UKIRT's colors are longer: where the models reach them, 99 of 100 lie above 6 microjansky in August. The second count takes finer steps and has 1,170 ways with 19 supernovae. The 20 that weren't brighter in August: 14 like SN 1994I, but two to three magnitudes weaker, 9 days before or 69 to 87 days after its best, 4 like SN 2009dd and 2 like SN 2014G, both about 10 days before their best. Weak kinds like SN 2008ha are in neither count.
- **Supernovae far behind.** From 23 measurements of 16 supernovae of type II, 190 to 310 days old. They are put where our light had Hubble's 14.8 microjansky at 0.8 micrometers with an absolute magnitude of −16.8, a usual value for the first three months or so. Then the brightest reaches 6.2. If the light had already sunk to −15.6, the brightest would reach our 18. Ten of them are of type II-P, those that we had compared before the look: at most 3.2. One supernova of type Ib (SN 2014C, running into old gas) would reach 8.6, the brightest of type IIn 117.
- **Merged stars and dusty eruptions.** The colors and the fall of Hubble's yellow light were held against 14 mergers and 5 dusty eruptions with published light curves. Both kinds fit. With UKIRT's values none of our kinds fits well. Before the look the test called 7 of 100 real mergers and 30 of 100 dusty eruptions impossible, so by our plan it never rules out either.
- **Webb, 2023** (three errors): 1.3 microjansky at 5.6 micrometers, 3.9 at 10, 13 at 12.8, 60 at 21.
- **ESO's pictures of 23 July 2004.** 59 of 100 made-up stars in yellow light came back within the planned error, 85 were needed. First run: useless comparison picture. By our plan that ends it, and the spot stayed closed.

## What can't be counted again from here

The first Spitzer program (a fitted star shape) isn't here; `spitzer_again.py` repeats its result in another way. Also missing: the comparison of colors with mergers and dusty eruptions, the first count of hidden supernovae, the glow's place and its test with 60 made-up stars, the pictures of Gemini, UKIRT, Webb and Hubble after 2003, the search for a home galaxy, the particle hits of April 2017 and the test on ESO's pictures. `check.py` takes the two values of SN 2003gd as given.

## Where we asked for earlier reports (30 December 2026)

Skydex: only this page, and Will DePue's page on another spot in Messier 74, 63 arcseconds away. SIMBAD: glowing gas clouds, the nearest 1 arcsecond away, and a planetary nebula 10 arcseconds away. VizieR (386 tables, not its largest lists): nothing within 1.5 arcseconds. A copy of the Transient Name Server's list: nothing within 10 arcseconds. arXiv and three web searches: supernovae of the galaxy and AT 2019krl, but not this light. Papers without a word on it in title or summary could exist.

## Sources and thanks

- The outburst, its fall in yellow light and the three kinds it could be: Will DePue, https://skydex.org/hst-f814w-faders-infrared-219 and its report.
- **Spitzer:** programs of Robert Kennicutt (SINGS), Peter Meikle, Ben Sugerman, Margaret Meixner, Mansi Kasliwal (SPIRITS), Ori Fox and David Sanders. This work is based in part on observations made with the Spitzer Space Telescope, which was operated by the Jet Propulsion Laboratory, California Institute of Technology under a contract with NASA. This research has made use of the NASA/IPAC Infrared Science Archive, which is funded by the National Aeronautics and Space Administration and operated by the California Institute of Technology.
- **Hubble:** programs 9796 (Jon Miller), 10402 (Rupali Chandar) and later ones. **Webb:** program 2666. Based on observations made with the NASA/ESA Hubble Space Telescope and the NASA/ESA/CSA James Webb Space Telescope, obtained from the data archive at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contracts NAS 5-26555 and NAS 5-03127.
- **UKIRT:** observer Martin Ward, program U/03B/35. The United Kingdom Infrared Telescope was operated by the Joint Astronomy Centre on behalf of the Science and Technology Facilities Council of the U.K.
- **Gemini North:** GN-2001B-SV-102. Based on observations obtained at the international Gemini Observatory. UKIRT's and Gemini's pictures come from the Canadian Astronomy Data Centre, operated by the National Research Council of Canada with the support of the Canadian Space Agency.
- **ESO:** the test used pictures collected at the European Southern Observatory under ESO programme 073.D-0670, from the ESO Science Archive Facility.
- **2MASS:** This publication makes use of data products from the Two Micron All Sky Survey, which is a joint project of the University of Massachusetts and the Infrared Processing and Analysis Center/California Institute of Technology, funded by the National Aeronautics and Space Administration and the National Science Foundation.
- **Supernovae and mergers:** W. P. S. Meikle and others 2007 (SN 2003gd). T. Szalai and others 2019, ApJS 241, 38. M. Vincenzi and others 2019, MNRAS 489, 5802. A. Reguitti and others 2026, A&A 706, A154. N. Blagorodnova and others 2020 (M31LRN 2015). Tables read through VizieR, CDS, Strasbourg, https://doi.org/10.26093/cds/vizier . Their numbers belong to these papers.

AI agents of one model made and checked this. No astronomer has checked it.
