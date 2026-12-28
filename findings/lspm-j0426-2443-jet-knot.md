---
id: lspm-j0426-2443-jet-knot
name: 'LSPM J0426+2443 = NLTT 13268: this fast-moving "star" is a knot in the jet HH 300'
short_description: A fast-moving "star" in two catalogues is a glowing knot in a gas jet from a newborn star in Taurus
claim: 'LSPM J0426+2443 (NLTT 13268, LP 358-251), listed as a star of high proper motion, is the jet knot HH 300D of the protostar IRAS 04239+2436. Images from 1950 to 2020 show it moving straight away from the protostar at 0.41 to 0.49 arcsec a year, depending on which part of the knot is followed. That is about 250 to 300 km/s across the sky at 129 parsecs. Both catalogues already gave this motion for the "star".'
claim_type: new identification (a catalogued high-proper-motion star is a jet knot)
kind: Herbig-Haro object (jet knot) catalogued as a star
uat:
- Herbig-Haro objects
- Stellar jets
- Proper motions
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: findings/assets/lspm-j0426-2443-jet-knot/figure.webp
  figure_caption: 'Top: distance of the knot from the protostar. Blue dots: our measurement of the centre of light in seven images, with the straight line fitted to them. Orange squares: places published by others, not used in the fit. Bottom: the knot in 2002 and 2019 (circles). Crosses: the protostar (orange) and the place of the knot in 1950 (blue).'
coords:
  ra_deg: 66.743683
  dec_deg: 24.732185
  epoch_mjd: 51544.5
identifiers:
- LSPM J0426+2443
- NLTT 13268
- LP 358-251
- HH 300D
summary_rows:
- label: Motion
  value: 0.41 to 0.49 arcsec a year
  dim: toward position angle 60 to 61 degrees
- label: Speed across the sky
  value: about 250 to 300 km/s
  dim: at 129 parsecs (Galli et al. 2019)
- label: Source
  value: protostar IRAS 04239+2436
  dim: the line of motion passes 1.2 to 1.7 arcsec from it
reproduce:
  command: 'cd findings/code/lspm-j0426-2443-jet-knot/ && uv run --with numpy,pandas python fit_motion.py'
  files:
  - path: findings/code/lspm-j0426-2443-jet-knot/README.md
    label: What each file is, and how the places were measured
  - path: findings/code/lspm-j0426-2443-jet-knot/positions.csv
    label: Place of the knot in each image
  - path: findings/code/lspm-j0426-2443-jet-knot/second_measurement.csv
    label: The same images measured again with separate code
  - path: findings/code/lspm-j0426-2443-jet-knot/published_places.csv
    label: Five places of the knot published by others
  - path: findings/code/lspm-j0426-2443-jet-knot/fit_motion.py
    label: Speeds, directions, the 1950 prediction and the checks
  - path: findings/code/lspm-j0426-2443-jet-knot/make_figure.py
    label: Draws the figure (needs two public images)
  repo: null
  data_inputs: Public images, listed under data. The images are not attached.
credit:
  observed_by: Palomar sky surveys (Digitized Sky Survey); SDSS; DECam; Pan-STARRS1
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The moving object: W. J. Luyten (NLTT) and Lépine & Shara 2005 (LSPM). The jet HH 300 and its knot D: Reipurth, Bally & Devine 1997, and for the knot also Gómez, Whitney & Kenyon 1997. That the two are the same object: Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: Digitized Sky Survey; SDSS; DECam; Pan-STARRS1; Gaia DR3 and DR4; 2MASS; SuperCOSMOS Science Archive; Guide Star Catalog 2.3
  release: Palomar plates of 1950, 1989 and 1994 (DSS); SDSS run 3512, 2002-12-06, and its DR16 catalogue; DECam VR images of 2019-12-23 and 2020-11-23 (NOIRLab Astro Data Archive); Gaia for the reference stars; 2MASS J04265629+2443353 for the place of the protostar; catalogue places from SuperCOSMOS, GSC 2.3, Pan-STARRS1 DR1 and López et al. 2021
  usage_rules: 'Public data. The Digitized Sky Survey was produced at the Space Telescope Science Institute under U.S. Government grant NAG W-2166, from plates of the Palomar Observatory Sky Survey and the Second Palomar Observatory Sky Survey (California Institute of Technology). SDSS (www.sdss.org). DECam: Dark Energy Camera, Cerro Tololo Inter-American Observatory, NSF NOIRLab. Pan-STARRS1: Chambers et al. 2016, Flewelling et al. 2020. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). 2MASS: University of Massachusetts and IPAC/Caltech, funded by NASA and NSF. SuperCOSMOS Science Archive: Wide-Field Astronomy Unit, University of Edinburgh. Guide Star Catalog 2.3: Lasker et al. 2008. VizieR catalogue access tool, CDS, Strasbourg.'
known_check:
  date: '2026-12-26'
  sources:
  - SIMBAD (TAP service of the Harvard mirror), for the star, for HH 300 and for the titles of the papers on the protostar; AAVSO VSX
  - Skydex entries and pull requests; ADS full text for each name of the object and for HH 300D; arXiv, Crossref, GitHub code and web searches; a local index of Zenodo records
  - Luyten's own remarks to the NLTT (VizieR I/98A); the catalogue of Herbig-Haro objects and its note on HH 300 (VizieR V/104); the extended catalogue of Chen & Wu 2026 (arXiv 2605.30782)
  - Papers searched for HH 300 and its motion - Reipurth, Bally & Devine 1997, Gómez, Whitney & Kenyon 1997, Kenyon et al. 1998, Arce & Goodman 2001, McGroarty et al. 2007, Kenyon, Gómez & Whitney 2008, Bally et al. 2012, López et al. 2021
  result: 'We found nothing that connects the two objects and no published motion across the sky for HH 300. SIMBAD lists LP 358-251 as a high-proper-motion star, 36 arcsec from the protostar, with two references: the NLTT and the LSPM. It has no entry for knot D. Arce & Goodman 2001 wrote that no such study had been done. The two papers that found the knot, Reipurth, Bally & Devine 1997 and Gómez, Whitney & Kenyon 1997, do not mention Luyten and give no such motion for it. Lépine & Shara 2005 announced a paper on moving nebulae; we did not find it, and it may name this object.'
reported_to: not yet
---

## Plain-language summary
Two catalogues of fast-moving stars list a faint star in Taurus. It is not a star. It is a glowing knot in a jet of gas from a newborn star, and it crosses the sky at about 250 to 300 km/s.

## Introduction
Newborn stars shoot out jets, and where the gas collides it glows in knots called Herbig-Haro objects. On old plates a compact knot can look like a star. Luyten's catalogue contains two known cases, NLTT 13414 and NLTT 13424, which are HH 28 and HH 29 (Cudworth & Herbig 1979). The LSPM catalogue left those two out as moving nebulae (Lépine & Shara 2005) but kept LSPM J0426+2443, and SIMBAD lists it as a star too. Luyten also measured a motion for HH 319 (Magakian et al. 2002, cited by Duan et al. 2023).

## Methods
We measured the object in seven red or blue images from 1950 to 2020, tied to Gaia stars, twice with separately written code. As a check we used five places published by others, three of them from the same plates or images.

## Results

| What was followed | Motion (arcsec a year) |
|---|---|
| Centre of light, 1950 to 2020 | 0.433 ± 0.005; second measurement 0.436 ± 0.009 |
| Brightest point, 1950 to 2020 | 0.485 ± 0.009; second measurement 0.470 ± 0.008 |
| Ellipse fitted to the knot, 1950 to 2020 | 0.407 ± 0.008 |
| Five places published by others, 1950 to 2016 | 0.465 ± 0.013 |
| Luyten (NLTT) | 0.438 |
| Lépine & Shara (LSPM) | 0.412 |

- **Direction.** All our fits point to position angle 60 to 61 degrees, counted from north through east (LSPM 61, Luyten 65). Traced back, the line passes within 2 arcsec of the protostar IRAS 04239+2436.
- **Place.** López et al. (2021) list HH 300D at 04 26 59.2 +24 43 59 in images of November 2016. Our line for the brightest point, fitted without their value, passes 0.7 arcsec from it. Gómez et al. (1997) saw two knots in November 1993; the outer one is 2.2 arcsec from our line for the centre of light, about their stated error.
- **Shape.** In 2002 its image is stretched, not round like a star's. In 2019 it is split in two, as López et al. saw it in 2016 in the light of sulphur.
- **Age.** At constant speed it left the protostar between about 1910 and 1925.

## Ruled out

| Other explanation | Why not |
|---|---|
| A star | SDSS lists it as extended and 1.1 magnitudes brighter in r, the filter that holds the red hydrogen and sulphur lines, than in i. Gaia DR3 and the main table of DR4 have no source within 30 arcsec of its path |
| Another fast star nearby | No star with a motion in Gaia DR3 within 5 arcmin moves faster than 0.07 arcsec a year |
| Different objects at different dates | The images of 1989 to 2020 alone predict its 1950 place to 1.2 arcsec, in both measurements |

## Limits
- The knot changes shape, so the speed depends on which part is followed. The errors in the table do not include that. The motion is that of the glowing knot; the gas passing through it may move at another speed.
- The seven images cover six dates and were taken through different filters.
- We did not measure the motion toward or away from us. Reipurth et al. (1997) found about 55 km/s toward us, so the knot moves mostly across the sky.
- IRAS 04239+2436 is itself a close pair of protostars, very likely a group of three (Lee et al. 2023, arXiv 2306.06572). Our images cannot show which of them drives the jet; Reipurth et al. (2000), cited there, trace its inner part to the brighter one.
- Luyten's own 1950 place is 18 arcsec off. NLTT 13268 is tied to the knot through the LSPM catalogue, which lists it under that number.
