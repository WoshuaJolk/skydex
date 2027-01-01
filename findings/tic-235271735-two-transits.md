---
id: tic-235271735-two-transits
name: "TIC 235271735, two transits 427.9 days apart"
short_description: "Possible planet about 4.3 times as wide as Earth, seen twice by TESS in front of the orange dwarf TIC 235271735"
claim: "M. Faschian reported the dip of 9 November 2023 as a single-transit planet candidate on ExoFOP on 12 December 2026 and judged a later dip (10 January 2025) as not matching. We find that the two dips agree in depth and length, which limits the orbit to six periods between 42.8 and 427.9 days. Both dips are about 0.25% deep and last about 6.1 hours; one planet of about 4.3 Earth radii would explain them. The calculated chance that the cause is something else than a planet of this star is 4.8% for the worst of the six orbits, and up to 14% in single runs of that calculation. Main doubts: there are only two dips, the second is the shallower one in every light curve and is followed by one bright hour, and a strict noise model leaves only 3.5 and 5.8 sigma for them. The mass is unknown and the planet is not confirmed."
claim_type: archival candidate
kind: exoplanet-candidate
uat:
- Exoplanet astronomy
- Transit photometry
- Mini Neptunes
moving: false
discoverer: "Nickolas Oberg (@obergnick)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 103.058024
  dec_deg: 11.028088
  epoch_mjd: null
identifiers:
- TIC 235271735
- TYC 751-1355-1
- UCAC4 506-032312
- 2MASS J06521391+1101418
- WISE J065213.92+110141.3
- Gaia DR4 3159097674851147008
- Gaia DR3 3159097674851147008
summary_rows:
- label: period
  value: "42.79, 85.57, 106.96, 142.62, 213.93 or 427.86 d"
  dim: "all other periods above 5 d are ruled out"
- label: size
  value: "about 4.3 Earth radii"
  dim: "4.05 to 4.57, for a star of 0.84 solar radii"
- label: light received
  value: "0.43 to 9.2 times that of Earth"
  dim: "depends on the period"
- label: mass
  value: "not measured"
  dim: "below 20 to 41 Jupiter masses (3 sigma, Gaia speeds)"
- label: evidence
  value: "2 TESS transits"
  dim: "9 November 2023 and 10 January 2025"
- label: main doubt
  value: "only two dips, the second one shallower"
  dim: "chance of something else 4.8% for the worst orbit, single runs up to 14%"
- label: next test
  value: "7 January 2027, 11:12 UT, ± 16 min"
  dim: "if the period is 42.79 d"
- label: distance
  value: "125 pc (about 409 light-years)"
  dim: "Gaia parallax"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-235271735-two-transits/graph.csv", "x": "hours_from_middle", "y": ["dip_november_2023", "dip_january_2025"], "line": ["transit_model"], "err": "error"}
    mode: phase
    x_label: "Hours from the middle of each dip"
    y_label: "Relative flux"
    series:
      - label: "Dip of 9 November 2023"
        style: points
        points:
          [[-11.83, 0.999798, 0.000453], [-11.33, 0.999946, 0.000453], [-10.83, 1.000036, 0.000453], [-10.33, 1.000478, 0.000453], [-9.83, 0.999642, 0.000453], [-9.33, 1.000198, 0.000453], [-8.83, 0.99965, 0.000453], [-8.33, 1.000109, 0.000453],
           [-7.83, 1.000171, 0.000453], [-7.33, 0.99985, 0.000453], [-6.83, 1.000263, 0.000453], [-6.33, 1.000023, 0.000453], [-5.83, 0.999981, 0.000453], [-5.33, 1.000636, 0.000453], [-4.83, 1.000251, 0.000453], [-4.33, 1.000379, 0.000453],
           [-3.83, 0.999564, 0.000453], [-3.33, 0.999817, 0.000453], [-2.83, 0.998794, 0.000453], [-2.33, 0.997619, 0.000453], [-1.83, 0.997596, 0.000453], [-1.33, 0.997198, 0.000453], [-0.83, 0.997966, 0.000453], [-0.33, 0.997157, 0.000453],
           [0.17, 0.996975, 0.000453], [0.67, 0.997639, 0.000453], [1.17, 0.996962, 0.000453], [1.67, 0.997221, 0.000453], [2.17, 0.998231, 0.000453], [2.67, 0.998442, 0.000453], [3.17, 0.99951, 0.000453], [3.67, 1.000373, 0.000453],
           [4.17, 1.00033, 0.000453], [4.67, 0.999793, 0.000453], [5.17, 0.99972, 0.000453], [5.67, 0.999676, 0.000453], [6.17, 1.000327, 0.000453], [6.67, 1.000451, 0.000453], [7.17, 1.000709, 0.000453], [7.67, 1.000626, 0.000453],
           [8.17, 0.999295, 0.000453], [8.67, 1.000034, 0.000453], [9.17, 0.999592, 0.000453], [9.67, 1.000088, 0.000453], [10.17, 1.000032, 0.000453], [10.67, 1.000187, 0.000453], [11.17, 0.999791, 0.000453], [11.67, 0.999878, 0.000453]]
      - label: "Dip of 10 January 2025 (errors alike)"
        style: points
        points:
          [[-11.73, 1.00038], [-11.23, 0.99968], [-10.73, 0.999386], [-10.23, 0.999735], [-9.73, 1.0003], [-9.23, 0.999691], [-8.73, 0.999804], [-8.23, 1.00017],
           [-7.73, 0.999643], [-7.23, 1.000368], [-6.73, 0.999939], [-6.23, 1.000147], [-5.73, 1.000282], [-5.23, 0.999757], [-4.73, 0.999969], [-4.23, 0.99971],
           [-3.73, 1.000095], [-3.23, 1.000105], [-2.73, 0.998536], [-2.23, 0.998124], [-1.73, 0.998041], [-1.23, 0.997415], [-0.73, 0.997318], [-0.23, 0.997836],
           [0.27, 0.997854], [0.77, 0.997983], [1.27, 0.996903], [1.77, 0.997407], [2.27, 0.998226], [2.69, 0.998951], [3.27, 1.000322], [3.85, 1.000129],
           [4.27, 1.000485], [4.77, 0.999659], [5.27, 0.999878], [5.77, 0.99979], [6.27, 1.000612], [6.77, 0.999687], [7.27, 1.000024], [7.77, 1.000446],
           [8.27, 0.999398], [8.77, 0.99963], [9.27, 1.000026], [9.77, 0.999818], [10.27, 1.000341], [10.77, 0.999329], [11.27, 0.999877], [11.77, 0.999343]]
      - label: "Transit model"
        style: line
        points:
          [[-12, 1], [-3.15, 1], [-3, 0.999703], [-2.85, 0.998897], [-2.7, 0.998292], [-2.55, 0.998101], [-2.4, 0.997975], [-2.25, 0.997877],
           [-2.1, 0.997798], [-1.95, 0.997732], [-1.8, 0.997676], [-1.65, 0.99763], [-1.5, 0.99759], [-1.35, 0.997555], [-1.2, 0.997526], [-1.05, 0.997502],
           [-0.9, 0.997481], [-0.75, 0.997465], [-0.6, 0.997451], [-0.45, 0.997441], [-0.15, 0.997429], [0, 0.997428], [0.15, 0.997429], [0.45, 0.997441],
           [0.6, 0.997451], [0.75, 0.997465], [0.9, 0.997481], [1.05, 0.997502], [1.2, 0.997526], [1.35, 0.997555], [1.5, 0.99759], [1.65, 0.99763],
           [1.8, 0.997676], [1.95, 0.997732], [2.1, 0.997798], [2.25, 0.997877], [2.4, 0.997975], [2.55, 0.998101], [2.7, 0.998292], [2.85, 0.998897],
           [3, 0.999703], [3.15, 1], [12, 1]]
reproduce:
  command: python3 findings/code/tic-235271735-two-transits/analyze.py
  files:
  - path: findings/code/tic-235271735-two-transits/analyze.py
    label: Rebuilds the numbers from the light curves
  - path: findings/code/tic-235271735-two-transits/make_light_curve.py
    label: Makes the light curves from the public TESS data
  - path: findings/code/tic-235271735-two-transits/position.py
    label: Where on the sky the light goes missing
  - path: findings/code/tic-235271735-two-transits/compare_stars.py
    label: Other stars on the same detector at the two moments
  - path: findings/code/tic-235271735-two-transits/noise_filter.py
    label: Both dips measured with a strict noise model
  - path: findings/code/tic-235271735-two-transits/odds.py
    label: Chance that something else than a planet makes the dips (TRICERATOPS)
  - path: findings/code/tic-235271735-two-transits/graph.csv
    label: The numbers in the graph
  - path: findings/code/tic-235271735-two-transits/light_curve.csv
    label: Our light curve of all six sectors, from the raw images
  - path: findings/code/tic-235271735-two-transits/light_curve_checks.csv
    label: Sectors 71 and 87 in six kinds of light
  - path: findings/code/tic-235271735-two-transits/gaia_speeds.csv
    label: Single speeds of the star from Gaia DR4
  - path: findings/code/tic-235271735-two-transits/neighbours.csv
    label: Gaia DR3 stars within an arcminute
  - path: findings/code/tic-235271735-two-transits/odds_light.csv
    label: Folded light used for the odds
  - path: findings/code/tic-235271735-two-transits/odds_background_1.csv
    label: Background stars used for the odds, first half
  - path: findings/code/tic-235271735-two-transits/odds_background_2.csv
    label: Background stars used for the odds, second half
  - path: findings/code/tic-235271735-two-transits/periods.csv
    label: Every period tested and its verdict
  - path: findings/code/tic-235271735-two-transits/next_dips.csv
    label: Dates of the next possible dips
  - path: findings/code/tic-235271735-two-transits/results.json
    label: Fitted values
  - path: findings/code/tic-235271735-two-transits/position.json
    label: Result of the position test
  - path: findings/code/tic-235271735-two-transits/compare_stars.json
    label: Result for the other stars
  - path: findings/code/tic-235271735-two-transits/noise_filter.json
    label: Result of the noise model
  - path: findings/code/tic-235271735-two-transits/odds.txt
    label: Result of the odds
  repo: null
  data_inputs: "TESS full-frame images, sectors 6, 33, 71, 72, 87 and 111, and MIT Quick-Look light curves, sectors 71 and 87 (MAST); star data and speeds from Gaia DR3 and DR4; TESS Input Catalog"
credit:
  observed_by: "NASA TESS mission, ESA Gaia mission"
  measured_by: Nickolas Oberg with an AI-assisted search pipeline (Claude Code)
  found_by: "First dip as a planet candidate: M. Faschian (ExoFOP, 12 December 2026). The two dips as one planet, and the six orbits: Nickolas Oberg"
data:
  survey: "TESS"
  release: "Public full-frame images and light curves at MAST; Gaia DR4"
  usage_rules: Public NASA and ESA archive data
known_check:
  date: "2027-01-01"
  sources:
  - ExoFOP page of the star with its observing notes and files, TOI and community TOI lists
  - NASA's lists of automatic TESS signals and the tables that rate them
  - NASA Exoplanet Archive
  - Candidate lists of the public projects exofinder, kwarves and OpenOrbit
  - Files of public planet searches on Zenodo and GitHub
  - SkyDex, all reports and pull requests
  - NASA ADS full texts, INSPIRE and Europe PMC, by the names of the star
  - Forum of Planet Hunters TESS
  - Catalogues of variable and eclipsing stars
  - Web search
  result: "The first dip is a reported single-transit candidate: M. Faschian, ExoFOP note and file of 12 December 2026, which also lists the second dip as not matching. A program table of fergmolina (GitHub, and Zenodo 23535544 and 25058713) lists the star with a period of 17.1148 days. We found no earlier report that joins the two dips. SIMBAD was only searched through a mirror that lacks the newest papers, and the tables of VizieR could not be searched all at once."
reported_to: "not yet"
---

## Plain-language summary
TIC 235271735 is an orange star about 409 light-years away, a little smaller and cooler than the Sun. The TESS space telescope saw it fade by about 0.25% for six hours in November 2023 and again in January 2025. M. Faschian reported the first dip as a possible planet in December 2026. We measured both dips in the same way, and they agree in depth and length. If one planet causes both, it is about 4.3 times as wide as Earth, and its year lasts between 43 and 428 days, with six possible values. The next dates on which it may cross the star are in January and February 2027.

## Introduction
TIC 235271735 (TYC 751-1355-1) is a dwarf star of V = 11.3 and Gaia magnitude G = 11.0 at 125 pc. The TESS Input Catalog gives a temperature of 5283 ± 107 K, a radius of 0.84 ± 0.04 and a mass of 0.91 ± 0.12 solar units. TESS observed it in sectors 6 (2018), 33 (2020), 71 and 72 (2023), 87 (2025) and 111 (2026).

M. Faschian (ExoFOP, 12 December 2026) reported a dip in sector 71 at BJD 2460257.754 ± 0.002, about 2,300 ppm deep and 6.2 hours long, as a single-transit planet candidate of 4.3 Earth radii. Faschian also lists a dip in sector 87 at BJD 2460685.60 (1,370 ppm) and judges that it does not match the first one in depth and shape. A program table of fergmolina (GitHub; Zenodo 23535544 and 25058713) gives the star a period of 17.1148 days, whose times fall on both dips; it is 1/25 of the time between them, and the light at other moments of that period shows no dip (periods.csv in the files). Here we measure the two dips in the same way and test whether one planet can cause both.

## Methods
We made a light curve of all six sectors from the raw TESS full-frame images, with a fixed circle of 2.1 pixels and the sky taken from the faint pixels of the same image. The movement of the image and the level of the sky were fitted out, with the two dips left out of that fit. To compare the dips we used six further light curves that know nothing of the dips: the raw and the smoothed Quick-Look light of MIT, and plain sums in four circles of 1.1 to 2.9 pixels. In each of them the depth is the mean within 2.5 hours of the middle against a parabola through the light 4 to 18 hours away, and its error is the scatter of the same measurement at all other moments of the sector. The limits for calling the dips equal were fixed before this comparison, when our first depths from the images were already known.

Both dips were then fitted together as one planet with a limb-darkened transit model and errors enlarged for slow noise. If one planet causes both, its period is the time between them divided by a whole number. We tested all 85 such periods above 5 days on the light of the six sectors. A period is ruled out when the depth at a moment it predicts falls more than 4 sigma short of the shallower dip.

## Results
| Light curve | Dip of 2023 (ppm) | Dip of 2025 (ppm) | Difference (errors) |
|---|---|---|---|
| Ours, image motion fitted out | 2,656 ± 282 | 2,195 ± 241 | -1.2 |
| Ours, circle of 1.1 pixels | 2,862 ± 346 | 2,227 ± 273 | -1.4 |
| Ours, 1.5 pixels | 2,918 ± 387 | 2,183 ± 252 | -1.6 |
| Ours, 2.1 pixels | 2,648 ± 266 | 2,195 ± 248 | -1.2 |
| Ours, 2.9 pixels | 2,671 ± 345 | 2,153 ± 381 | -1.0 |
| MIT Quick-Look, raw | 2,721 ± 251 | 2,365 ± 255 | -1.0 |
| MIT Quick-Look, smoothed | 1,927 ± 197 | 1,505 ± 215 | -1.4 |

The two dips agree within 1.6 errors in every light curve, but the second is the shallower one each time. These light curves share the same images, so they are not independent of each other. Smoothing makes both dips shallower, by about a third. The depth does not change with the size of the circle beyond the errors. Fitted alone, the first dip is 2,776 ± 196 ppm deep and 6.5 hours long (6.2 to 7.0), the second 2,401 ± 161 ppm and 6.0 hours (5.8 to 6.3), so the lengths agree too. The size below comes from the fit to both dips in our light; the same fit to the raw Quick-Look light gives 2,607 ± 133 ppm and 4.4 Earth radii.

| Quantity | Value |
|---|---|
| Middle of the first dip (BJD_TDB) | 2460257.7534 ± 0.0043 |
| Middle of the second dip (BJD_TDB) | 2460685.6103 ± 0.0036 |
| Time between them | 427.8570 ± 0.0051 d |
| Depth at the centre, both dips together | 2,546 ± 122 ppm |
| Length, first to last contact | 6.1 h (6.0 to 6.3) |
| Radius | 4.30 Earth radii (4.05 to 4.57) |
| Impact parameter | 0.34 (0.10 to 0.60) |

Six periods are left. The other 79 are ruled out, the weakest case by 9 sigma. TESS has no usable light at any other moment that the six predict.

| Period (d) | Rough chance | Not a planet of this star | Distance (au) | Light (Earth = 1) | Temperature, no light reflected | Companion below (Jupiter masses) |
|---|---|---|---|---|---|---|
| 42.786 | 54% | 1.4% | 0.23 | 9.22 | 485 K | 20 |
| 85.571 | 24% | 2.7% | 0.37 | 3.66 | 385 K | 25 |
| 106.964 | 13% | 3.5% | 0.43 | 2.72 | 358 K | 24 |
| 142.619 | 6% | 4.8% | 0.52 | 1.85 | 325 K | 24 |
| 213.929 | 2% | 2.6% | 0.68 | 1.08 | 284 K | 32 |
| 427.857 | 0.3% | below 0.1% | 1.08 | 0.43 | 225 K | 41 |

The rough chances follow from the length of the dips and from how likely a planet is to cross its star and to be caught by TESS. The third column was calculated with TRICERATOPS (Giacalone et al. 2021) from the folded light of both dips, in which the shallower second dip has its full weight, and from the stars that Gaia sees around the target; six runs of 200,000 were put together for each orbit. Single runs scatter, and the highest single value for any orbit is 14%.

Among 18,357 stars whose light was examined in the same way, the two dips reach strengths of 17.5 and 13.6. With the light upside down, where no planet can appear, the strongest event in all these stars has 11.7. Even if the strength of the second dip is lowered to the smallest depth that we measured in any raw light, and a star with one false dip is taken to be ten times as likely to have another, we expect at most 0.03 chance pairs.

The missing light lies 1.3 ± 1.9 arcsec east and 0.7 ± 2.1 arcsec north of the star. Of the neighbours within an arcminute that are bright enough to cause the dips, the one that fits best is 14.8 arcsec away (G = 16.6) and fits worse than the star by 19.2 in chi2. We also measured 25 other stars on the same detector at each of the two moments. Their median depth is -49 and -72 ppm, and none shows a dip of 1,200 ppm or more at three times its error, so a fault of the camera is unlikely.

## Discussion
This is a candidate, not a confirmed planet. Two dips cannot show a steady period, and two different planets of similar size are possible in principle. The main doubt is the second dip. About four hours after its middle the light is too bright for one hour, by 830 ppm in our light and 570 ppm in the Quick-Look light, while the five hours around that time show no excess (+90 ± 166 ppm). A strict model of the star's noise (a Gaussian process that treats the dips like all other moments) finds them at only 3.5 and 5.8 sigma, 1,342 ± 384 and 1,734 ± 297 ppm, at the fitted middles and with a length of 6.2 hours. With shorter lengths of 3.3 and 4.7 hours they reach 1.4 and 2.9 sigma for the first dip and 3.9 and 5.9 for the second, and at the best moment within 1.4 hours of the middles at most 4.5 and 6.3. The star drifts slowly, and the model takes part of a dip of six hours for drift.

The 17 single speeds in Gaia DR4 scatter by 0.81 km/s, no more than their errors. If the orbit is round, they exclude a star on all six orbits and every companion above the masses in the table (3 sigma). They do not exclude a faint pair of eclipsing stars closer to the star than Gaia can separate; that case is part of the calculated chance above. Gaia sees no sign of a close companion (RUWE 0.88). A planet of this size most likely has a deep envelope of gas.

**Next crossings**

| Middle (UT) | Happens if the period is |
|---|---|
| 7 January 2027, 11:12 ± 16 min | 42.79 d |
| 28 January 2027, 20:38 ± 16 min | 106.96 d |
| 19 February 2027, 06:04 ± 17 min | 42.79 or 85.57 d |
| 3 April 2027, 00:55 ± 17 min | 42.79 d |
| 15 May 2027, 19:46 ± 19 min | any of the six |
| 27 June 2027, 14:38 ± 19 min | 42.79 d |
| 9 August 2027, 09:29 ± 20 min | 42.79 or 85.57 d |
| 30 August 2027, 18:55 ± 20 min | 106.96 d |

A crossing lasts about 6 hours. The one of 7 January can be seen whole from Hawaii, and the one of 19 February from California. If no dip comes on 7 January, 42.79 days is ruled out; if none comes on 19 February, 85.57 days is ruled out as well. No TESS observation of the star is planned up to sector 134 (August 2028).
