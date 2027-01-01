---
id: tic-116158958-two-planets
name: TIC 116158958, candidates at 5.9 and 11.8 days
short_description: "Two possible planets, about 2.2 and 2.7 times as wide as Earth, around an orange dwarf 355 light-years away"
claim: "The orange dwarf TIC 116158958, 355 light-years away, dims by about 0.1% for two to three hours in two separate rhythms: every 5.908 days and every 11.821 days. TESS saw 27 dips of the first and 12 of the second between 2020 and 2024. The likely causes are two planets about 2.2 and 2.7 times as wide as Earth, which get about 74 and 29 times as much light. One dip of the outer one was listed before us as a single dip without a period, by the kwarves project. The calculated chance that the cause is something else than a planet of this star is at most 2.2% for the outer one; for the inner one it is at most 2.8%. Main doubt: most single dips are weak, and in 2024 the outer signal is missing at the times that a strict clock predicts; dips of the right depth come about 6 to 7 hours later. A third signal, every 17.75 days, misses one of our limits, so we only call it a hint. The masses are unknown and the planets are not confirmed."
claim_type: candidate detection
kind: exoplanet-candidate
uat:
- Exoplanet astronomy
- Transit photometry
- K dwarf stars
- Exoplanet systems
moving: false
discoverer: "Nickolas Oberg (@obergnick)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 267.394527
  dec_deg: 41.024680
  epoch_mjd: null
identifiers:
- TIC 116158958
- 2MASS J17493462+4101282
- LAMOST J174934.62+410128.3
- Gaia DR4 1344803085566181248
- Gaia DR3 1344803085566181248
summary_rows:
- label: periods
  value: "5.90809 and 11.82149 d"
  dim: "±0.00003 and ±0.00032 d"
- label: sizes
  value: "about 2.2 and 2.7 Earth radii"
  dim: "±0.2 and ±0.2"
- label: light received
  value: "74 and 29 times Earth's"
  dim: "about 820 and 650 K without reflection"
- label: masses
  value: "not measured"
  dim: "below 9 and 10 Jupiter masses (3 sigma, Gaia speeds)"
- label: evidence
  value: "27 and 12 TESS dips"
  dim: "2020 to 2024; 11.9 and 10.1 sigma together"
- label: seen before
  value: "one dip of the outer planet"
  dim: "listed by kwarves, without a period"
- label: main doubt
  value: "outer signal comes hours late in 2024"
  dim: "chance of something else: at most 2.8% and at most 2.2%"
- label: hint of a third
  value: "17.75 d"
  dim: "misses one of our limits"
- label: distance
  value: "109 pc (355 light-years)"
  dim: "Gaia parallax"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-116158958-two-planets/graph.csv", "x": "hours_from_mid_transit", "y": ["inner_tess", "outer_tess_minus_0.003"], "line": ["inner_model", "outer_model_minus_0.003"], "err": "inner_error"}
    mode: phase
    x_label: "Hours from mid-transit"
    y_label: "Relative flux"
    series:
      - label: "5.91-day signal, 30-minute averages"
        style: points
        points:
          [[-7.75, 1, 0.000109], [-7.25, 0.999868, 0.000109], [-6.75, 1.000202, 0.000109], [-6.25, 0.999986, 0.00011], [-5.75, 1.000068, 0.000109], [-5.25, 1.000223, 0.000109], [-4.75, 1.000002, 0.00011], [-4.25, 0.999822, 0.00011],
           [-3.75, 0.99985, 0.00011], [-3.25, 1.000042, 0.00011], [-2.75, 1.000051, 0.000111], [-2.25, 0.999952, 0.000111], [-1.75, 1.000037, 0.000112], [-1.25, 0.999744, 0.000114], [-0.75, 0.999203, 0.000115], [-0.25, 0.998869, 0.000116],
           [0.25, 0.999183, 0.000116], [0.75, 0.999349, 0.000115], [1.25, 0.999692, 0.000113], [1.75, 0.999889, 0.000111], [2.25, 0.999985, 0.000109], [2.75, 1.000109, 0.000108], [3.25, 1.000094, 0.000108], [3.75, 1.00003, 0.00011],
           [4.25, 0.999889, 0.000109], [4.75, 1.000061, 0.000109], [5.25, 0.999974, 0.000109], [5.75, 1.000032, 0.000111], [6.25, 1.000079, 0.00011], [6.75, 0.999969, 0.00011], [7.25, 0.999878, 0.00011], [7.75, 1.000029, 0.00011]]
      - label: "11.82-day signal, moved down by 0.003"
        style: points
        points:
          [[-7.75, 0.997135], [-7.25, 0.997055], [-6.75, 0.996826], [-6.25, 0.997351], [-5.75, 0.996918], [-5.25, 0.996965], [-4.75, 0.997034], [-4.25, 0.997124],
           [-3.75, 0.996987], [-3.25, 0.997041], [-2.75, 0.996901], [-2.25, 0.996898], [-1.75, 0.996859], [-1.25, 0.996821], [-0.75, 0.995813], [-0.25, 0.995655],
           [0.25, 0.996009], [0.75, 0.996099], [1.25, 0.996572], [1.75, 0.996889], [2.25, 0.997068], [2.75, 0.996897], [3.25, 0.996768], [3.75, 0.997272],
           [4.25, 0.997205], [4.75, 0.996893], [5.25, 0.997006], [5.75, 0.997002], [6.25, 0.996804], [6.75, 0.996818], [7.25, 0.996899], [7.75, 0.997014]]
      - label: "Model, 5.91-day signal"
        style: line
        points:
          [[-8, 1], [-1.4, 1], [-1.3, 0.999999], [-1.2, 0.999765], [-1.1, 0.99944], [-1, 0.999348], [-0.9, 0.999291], [-0.8, 0.999249],
           [-0.7, 0.999218], [-0.6, 0.999194], [-0.5, 0.999175], [-0.4, 0.999161], [-0.3, 0.99915], [-0.2, 0.999143], [-0.1, 0.999139], [0, 0.999137],
           [0.1, 0.999139], [0.2, 0.999143], [0.3, 0.99915], [0.4, 0.999161], [0.5, 0.999175], [0.6, 0.999194], [0.7, 0.999218], [0.8, 0.999249],
           [0.9, 0.999291], [1, 0.999348], [1.1, 0.99944], [1.2, 0.999765], [1.3, 0.999999], [1.4, 1], [8, 1]]
      - label: "Model, 11.82-day signal"
        style: line
        points:
          [[-8, 0.997], [-1.5, 0.997], [-1.4, 0.996995], [-1.3, 0.996864], [-1.2, 0.996489], [-1.1, 0.996203], [-1, 0.996114], [-0.9, 0.996058],
           [-0.8, 0.996015], [-0.7, 0.995981], [-0.6, 0.995954], [-0.5, 0.995933], [-0.4, 0.995916], [-0.3, 0.995904], [-0.2, 0.995896], [-0.1, 0.99589],
           [0, 0.995889], [0.1, 0.99589], [0.2, 0.995896], [0.3, 0.995904], [0.4, 0.995916], [0.5, 0.995933], [0.6, 0.995954], [0.7, 0.995981],
           [0.8, 0.996015], [0.9, 0.996058], [1, 0.996114], [1.1, 0.996203], [1.2, 0.996489], [1.3, 0.996864], [1.4, 0.996995], [1.5, 0.997],
           [8, 0.997]]
reproduce:
  command: python3 findings/code/tic-116158958-two-planets/analyze.py b
  files:
  - path: findings/code/tic-116158958-two-planets/graph.csv
    label: The numbers in the chart
  - path: findings/code/tic-116158958-two-planets/analyze.py
    label: Rebuilds the numbers from the light curves
  - path: findings/code/tic-116158958-two-planets/blind_search.py
    label: Blind period search, with the upside-down and the shifted controls
  - path: findings/code/tic-116158958-two-planets/blind_search_gpu.py
    label: The same search on a graphics card, used for the result here
  - path: findings/code/tic-116158958-two-planets/make_light_curve.py
    label: Makes both light curves from the public TESS files
  - path: findings/code/tic-116158958-two-planets/chance.py
    label: How often noise lines up this strongly
  - path: findings/code/tic-116158958-two-planets/position.py
    label: Measures where on the sky the light is missing
  - path: findings/code/tic-116158958-two-planets/delays.py
    label: Measures whether the dips come early or late, per year
  - path: findings/code/tic-116158958-two-planets/halves.py
    label: Searches each half of the light alone and predicts the other half
  - path: findings/code/tic-116158958-two-planets/speeds.py
    label: Mass limits from Gaia's single speeds
  - path: findings/code/tic-116158958-two-planets/odds.py
    label: Chance that something else than a planet makes the dips (TRICERATOPS)
  - path: findings/code/tic-116158958-two-planets/light_curve.csv
    label: Official TESS light curve in 10-minute averages
  - path: findings/code/tic-116158958-two-planets/light_curve_2.csv
    label: Official TESS light curve, last sector
  - path: findings/code/tic-116158958-two-planets/light_curve_pixels.csv
    label: Our light curve from the raw images
  - path: findings/code/tic-116158958-two-planets/transits_b.csv
    label: The dips of the 5.9-day signal, with time and depth of each
  - path: findings/code/tic-116158958-two-planets/folded_light_curve_b.csv
    label: Folded light curve and model, 5.9-day signal
  - path: findings/code/tic-116158958-two-planets/results_b.json
    label: Fitted values, 5.9-day signal
  - path: findings/code/tic-116158958-two-planets/transits_c.csv
    label: The dips of the 11.8-day signal, with time and depth of each
  - path: findings/code/tic-116158958-two-planets/folded_light_curve_c.csv
    label: Folded light curve and model, 11.8-day signal
  - path: findings/code/tic-116158958-two-planets/results_c.json
    label: Fitted values, 11.8-day signal
  - path: findings/code/tic-116158958-two-planets/transits_d.csv
    label: The dips of the 17.75-day hint, with time and depth of each
  - path: findings/code/tic-116158958-two-planets/folded_light_curve_d.csv
    label: Folded light curve and model, 17.75-day hint
  - path: findings/code/tic-116158958-two-planets/results_d.json
    label: Fitted values, 17.75-day hint
  - path: findings/code/tic-116158958-two-planets/chance_b.json
    label: Result of chance.py, 5.9-day signal, calculated on a graphics card
  - path: findings/code/tic-116158958-two-planets/odds_b.txt
    label: Result of the odds, 5.9-day signal
  - path: findings/code/tic-116158958-two-planets/chance_c.json
    label: Result of chance.py, 11.8-day signal, calculated on a graphics card
  - path: findings/code/tic-116158958-two-planets/blind_gpu_c.json
    label: Result of the blind search and its controls, 11.8-day signal
  - path: findings/code/tic-116158958-two-planets/odds_c.txt
    label: Result of the odds, 11.8-day signal
  - path: findings/code/tic-116158958-two-planets/odds_background.csv
    label: Background stars used for the odds
  - path: findings/code/tic-116158958-two-planets/gaia_speeds.csv
    label: Single speeds of the star from Gaia DR4
  - path: findings/code/tic-116158958-two-planets/speeds.json
    label: Result of the speed fits
  - path: findings/code/tic-116158958-two-planets/position.json
    label: Result of the position measurement
  - path: findings/code/tic-116158958-two-planets/neighbours.csv
    label: Neighbouring stars from Gaia
  repo: null
  data_inputs: "TESS light curves and full-frame images of sectors 25, 26, 40, 52, 53, 79 and 80 (MAST); star data and speeds from Gaia DR3 and DR4; TESS Input Catalog"
credit:
  observed_by: "NASA TESS mission, ESA Gaia mission"
  measured_by: Nickolas Oberg with an AI-assisted search pipeline (Claude Code)
  found_by: Nickolas Oberg
data:
  survey: "TESS"
  release: "Public light curves and full-frame images at MAST; Gaia DR4"
  usage_rules: Public NASA and ESA archive data
known_check:
  date: "2027-01-01"
  sources:
  - ExoFOP page of the star and its observing notes, TOI and community TOI lists
  - NASA's lists of automatic TESS signals and the tables that rate them
  - NASA Exoplanet Archive
  - Candidate lists of the public projects exofinder, kwarves and OpenOrbit
  - Files of public planet searches on Zenodo and GitHub
  - SkyDex, all reports and pull requests
  - SIMBAD, NASA ADS full texts, INSPIRE and Europe PMC, by the names of the star
  - Forum of Planet Hunters TESS
  - Lists of eclipsing and variable stars
  - Web search
  result: "We found no earlier report of these two planet candidates. One transit of the outer planet was listed before as a single dip without a period by the kwarves project (CitizenSky, GitHub, 1 January 2027, dip at BTJD 2392.181). NASA's full-frame search had flagged a signal of 17.77 days in sector 40, close to our hint; the ExoMiner catalogue (Zenodo 17707413) labels it a false positive. SIMBAD was only searched through a mirror that lacks the newest papers, the tables of VizieR could not be searched all at once, and the page of this star at kwarves was not found."
reported_to: "not yet"
---

## Plain-language summary
TIC 116158958 is an orange dwarf, a star somewhat smaller and cooler than the Sun, 355 light-years away. Its light drops by about a thousandth every 5.9 days, and also every 11.8 days, as if two small planets take turns passing in front of it. The TESS space telescope saw 27 dips of the first and 12 of the second between 2020 and 2024. The planets would be about 2.2 and 2.7 times as wide as Earth and far too hot for liquid water. There are signs of a third planet every 17.75 days, but those are not strong enough yet. In 2024 the dips of the outer planet came hours late, perhaps because the planets pull on each other. Everything still has to be confirmed.

## Introduction
TIC 116158958 is a K-type dwarf of Gaia magnitude 11.6, 109 pc away. It has about 0.75 times the radius and mass of the Sun and a surface temperature of about 4700 K (TESS Input Catalog, Gaia DR3). It turns once in about 8 days (Fetherolf et al. 2023), and its spots change its light by about 1%. TESS looked at it in seven sectors: 25 and 26 (2020), 40 (2021), 52 and 53 (2022), 79 and 80 (2024).

Two earlier lists touch this star. The public project kwarves (CitizenSky, GitHub, 1 January 2027) has one dip, in sector 40, as a single transit without a period; it is a transit of the 11.8-day candidate. NASA's automatic search of sector 40 alone flagged a signal of 17.77 days, which the ExoMiner catalogue (Zenodo 17707413) labels a false positive. It is close to the third signal described below. Nobody reported the 5.9-day or the 11.8-day period, as far as we could find.

## Methods
We use the official light curves (PDCSAP; two-minute data for sectors 25 and 26, the TESS-SPOC product from the full-frame images for the others), averaged over 10 minutes. As a second source we measured the light ourselves from the raw full-frame images. A Gaussian process, a statistical model of noise that remembers its past, describes the star's own changes in every sector and gives the strength of a dip at any moment. It treats the predicted moments like all others. Left out are the first five and the last two hours of every stretch of data, points more than 3.8 sigma too bright (with up to two points after them) and lone points 6.5 sigma too faint. When one signal is measured, the light within 2.5 hours of the dips of the other two is cut out, including those of the 17.75-day hint.

## Results
| Quantity | Inner candidate | Outer candidate |
|---|---|---|
| Period (d) | 5.90809 ± 0.00003 | 11.82149 ± 0.00032 |
| Mid-transit (BJD_TDB) | 2460169.2544 ± 0.0025 | 2459439.4615 ± 0.0043 |
| Mean depth (ppm) | 763 ± 64 | 1015 ± 100 |
| Duration (h) | 2.6 (2.4 to 2.7) | 2.7 (2.5 to 2.9) |
| Planet radius (Earth = 1) | 2.23 ± 0.16 | 2.66 ± 0.20 |
| Impact parameter | 0.40 (0.22 to 0.52) | 0.66 (0.59 to 0.72) |
| Distance from the star (au) | 0.058 | 0.092 |
| Light received (Earth = 1) | 74 ± 9 | 29 ± 4 |
| Chance of not being a planet of this star | at most 2.8% | at most 2.2% |

**Strength.** A blind search of all periods from 3 to 100 days finds the inner signal first and, once its dips are cut out, the outer one. Added up, the dips reach 11.9 sigma for the inner and 10.1 sigma for the outer candidate. To see how often noise does that, chance.py makes the rare cases in which the shifted sectors line up on purpose, and counts each with its true weight. With the noise of this star's own light (averaged in slightly shifted 10-minute steps), the chance of even one such signal among the 61,798 stars that we searched comes out below one in a thousand, for both together. This assumes that the noise of one sector does not know about the next.

**Prediction.** The dips of 2020 and 2021 alone fix each clock well enough to predict those of 2022 and 2024. Exactly at the predicted moments the later light is lower by 634 ± 71 ppm (8.9 sigma) for the inner and 677 ± 109 ppm (6.2 sigma) for the outer candidate. For the outer one this rests on the dips of 2022; those of 2024 are discussed below.

**Raw images.** Our own light from the raw images shows the same dips: 720 ± 51 ppm (14.2 sigma) and 849 ± 72 ppm (11.8 sigma).

**Consistency.** The dips of each candidate agree with one depth (chi2 16.6 for 26 and 14.4 for 11 degrees of freedom). Odd and even dips are 880 ± 96 and 668 ± 86 ppm deep for the inner candidate, 941 ± 142 and 1088 ± 142 ppm for the outer one. Half an orbit later we find 126 ± 71 and 44 ± 91 ppm. Until 2022 the clearest dips of the outer candidate come up to 27 minutes early or late (chi2 8 for 5 dips).

**The dips of 2024.** This is the weak point of the outer candidate. At the times of its clock, the raw-image light of 2024 has nothing: -13 ± 128 ppm in four dips, against 1246 ± 87 ppm in the years before. But the three strongest lone dips of 2024 in that light come at BTJD 3468.20, 3491.84 and 3503.68 (5.1, 6.7 and 5.5 sigma). They lie 23.64 and 11.84 days apart, that is two and one periods of this candidate, and 6 to 7 hours after the times of its clock. The official light has gaps at two of these moments. So the outer planet seems to come late, not to be gone. Planets with periods this close to 1 : 2 : 3 can pull each other off schedule by hours, which may also be why the 17.75-day dips do not keep time. We have not yet checked this with a model of their gravity. Because the numbers in the table assume a strict clock, the true size of the outer planet may be somewhat larger.

**Position.** The light goes missing at the star, within a few arcseconds (east 6.2 ± 2.5, north -0.7 ± 1.9 arcsec for the inner and east 2.6 ± 1.5, north 0.9 ± 1.3 arcsec for the outer candidate). Gaia has no other star within 23 arcsec. The brightest neighbour, 25 arcsec away and 2.2 magnitudes fainter, and all others fit worse by chi2 63 and 153 or more.

**Mass limits.** Gaia measured the star's speed 39 times between 2015 and 2020. The companions must be lighter than 9 and 10 Jupiter masses (3 sigma, each fitted on its own), so neither is a star.

**Chance of another cause.** With TRICERATOPS (Giacalone et al. 2021) we compared planets of this star with eclipsing stars and with planets of unseen stars. Each signal was judged as if it were alone. The chance that it is not a planet of this star is at most 2.2% for the outer candidate; for the inner candidate it is at most 2.8%.

**A third signal.** Every 17.750 days there is a third series of dips, 976 ± 109 ppm deep, 8.9 sigma from 10 dips. Its period is 1.50 times that of the outer candidate. It is not a candidate for us, because its dips do not keep strict time: some come more than 45 minutes early or late, and the dips of one half of the data do not predict those of the other half. Without that test, noise that lines up by chance is not excluded. On 26 June 2021 a transit of the outer candidate came at the same time as one of this signal, and the light dropped by about 0.34%, nearly three times as much as in other transits of the outer candidate. That deep dip is cut out of all numbers above. If it is not two planets at once, it remains unexplained.

## Discussion
These are candidates, not confirmed planets. Most single dips are weak, about two to four sigma, so the planets mainly show when the dips are added up. With 2.2 and 2.7 Earth radii both probably have a thick layer of gas or water around their cores. The ratio of the periods is 2.0009.

The next transits of the inner candidate are due on 4 January at about 11 UT and 10 January at about 09 UT 2027, uncertain by about 9 minutes. Those of the outer one cannot be predicted to better than many hours, because of its delays. A model of the gravity between the planets can test all three signals at once, and may even give their masses.
