---
id: m37-eclipsing-triple-tilted-orbits
name: "An Eclipsing Triple Star with Strongly Tilted Orbits in the Cluster M37"
short_description: "A star in the cluster M37 is an eclipsing pair circled by a third star, its orbits tilted by 45 deg or more"
claim: "Gaia DR4 3451181560082149376, a G = 13.2 member of the open cluster M37 (NGC 2099), is a triple star with strongly tilted orbits. Its eclipsing pair has a period of 2.398005 d and a tilt of at least 85 deg at 3 sigma. The pair moves on a 1139 +/- 10 d orbit with a third star, and the tilt of that orbit is at most 40 deg at 3 sigma. The two orbital planes therefore differ by at least 45 deg, if the eclipsing companion is the smaller star, as the spectra indicate."
claim_type: "measurement: angle between the two orbits of a triple star (both periods were public before)"
kind: eclipsing-triple
uat:
  - "Eclipsing binary stars"
  - "Trinary stars"
  - "Open star clusters"
  - "Astrometric binary stars"
moving: false
coords:
  ra_deg: 88.001646
  dec_deg: 32.533247
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-27"
viewer: data-plot
identifiers:
  - "Gaia DR4 3451181560082149376"
  - "M37 (NGC 2099)"
  - "Nunez et al. 2015, X-ray source 107, doi:10.1088/0004-637X/809/2/161"
summary_rows:
  - label: "Close pair"
    value: "2.3980048 +/- 0.0000050 d"
    dim: "eclipses 0.23 to 0.25 mag and about 0.03 mag deep"
  - label: "Wide orbit"
    value: "1139 +/- 10 d, eccentricity 0.33"
    dim: "our fit to 78 Gaia DR4 passes; Gaia DR4 lists 1138 +/- 10 d"
  - label: "Tilts to our line of sight"
    value: "at least 85 deg (close), at most 40 deg (wide)"
    dim: "3 sigma limits; Gaia DR4 lists 20 +/- 8 for the wide orbit"
  - label: "Angle between the orbits"
    value: "at least 45 deg"
    dim: "3 sigma limit; 45 to 53 depending on how the errors are treated"
  - label: "Speed swing of the bright star"
    value: "65 +/- 8 km/s"
    dim: "32 Gaia DR4 spectra; 76 km/s with a second method"
reproduce:
  command: "python3 findings/code/m37-eclipsing-triple-tilted-orbits/check_tilt.py"
  files:
    - path: findings/code/m37-eclipsing-triple-tilted-orbits/chart.csv
      label: "The numbers in the chart"
    - path: findings/code/m37-eclipsing-triple-tilted-orbits/check_tilt.py
      label: "Wide orbit and angle between the orbits (Python with numpy)"
    - path: findings/code/m37-eclipsing-triple-tilted-orbits/wide_orbit_transits.csv
      label: "Gaia DR4 position for each of 78 passes"
    - path: findings/code/m37-eclipsing-triple-tilted-orbits/check_robustness.py
      label: "Other treatments of the errors, 600 false orbits and rough masses (Python with numpy)"
    - path: findings/code/m37-eclipsing-triple-tilted-orbits/check_close_tilt.py
      label: "Tilt of the close orbit from the eclipses (Python with numpy)"
    - path: findings/code/m37-eclipsing-triple-tilted-orbits/folded_eclipses.csv
      label: "1,579 brightness measurements from ZTF and Gaia, folded on the period"
    - path: findings/code/m37-eclipsing-triple-tilted-orbits/check_speeds.py
      label: "Speed swing from the Gaia DR4 spectra, two methods (Python with numpy; downloads 0.4 MB)"
    - path: findings/code/m37-eclipsing-triple-tilted-orbits/spectrum_times.csv
      label: "Time of each spectrum"
  data_inputs: "Gaia DR4 epoch astrometry, photometry and spectra (ESA archive); ZTF light curves (IRSA); TESS sectors 19, 44, 45, 59, 71 and 72."
credit:
  observed_by: "ESA Gaia, ZTF, NASA TESS"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "arXiv and Zenodo by name and source number, 2027-01-01"
    - "Public tables of Gaia DR4 eclipsing triples: Islam (arXiv:2612.32025), Boubée (doi:10.5281/zenodo.25597508), Badul, and Roberts on Zenodo, 2027-01-01"
    - "Skydex list of findings and the tables in its repository, 2027-01-01"
    - "SIMBAD paper list for the star (4 papers, mirror simbad.idia.ac.za), by title, 2027-01-01"
    - "Gaia DR4 orbit, mass, acceleration and multiple-orbit tables, 2027-01-01"
    - "AAVSO VSX and the M37 variable star surveys of Hartman et al. (2008) and Chang et al. (2015), 2026-12-27"
    - "Variable and binary tables from ZTF, TESS, ASAS-SN and Gaia DR3; triple star lists of Tokovinin and of Czavalinga et al. (2023)"
  result: "The combination of the two periods was public before: Boubée (Zenodo, 24 December 2026) timed the eclipses of this star in TESS data against the Gaia DR4 orbit. It did not pass the tests in that study and is not in its list of triples. The study does not mention the cluster or the angle between the orbits for this star, and we found no other report. Gaia DR4 itself tabulates both periods. Nunez et al. (2015) listed the star as an X-ray source and cluster member. ADS full text was not searched."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/m37-eclipsing-triple-tilted-orbits/chart.csv", "x": "tilt_deg", "line": ["rise", "three_sigma"]}
    mode: "scatter"
    x_label: "Tilt of the wide orbit (deg); 90 is edge-on"
    y_label: "Rise in chi-square above the best fit (scaled)"
    series:
      - label: "Best orbit at each tilt"
        style: line
        points:
          [[0, 1.5], [2, 1.5], [8, 1.2], [18, 0.2], [22, 0], [24, 0], [26, 0.2], [28, 0.5],
           [30, 1], [32, 1.8], [34, 3], [36, 4.5], [38, 6.4], [40, 8.9], [42, 12], [44, 15.7],
           [46, 20.2], [48, 25.5], [50, 31.8], [52, 39], [54, 47.3], [56, 56.6], [58, 66.9], [60, 77.8]]
      - label: "3-sigma level"
        style: line
        points:
          [[0, 9], [60, 9]]
---

## Plain-language summary
A star in the cluster M37 dims every 2.4 days because a smaller star passes in front of it. Gaia shows that this pair also circles with a third star every 3.1 years. We see the small orbit edge-on and the large one closer to face-on, so the two are tilted against each other by at least 45 degrees.

## Introduction
Many close pairs of stars have a distant third star. If the third star's orbit is strongly tilted, it can stretch the inner orbit, and tides can then shrink it. Triples with measured tilts test this idea, and one in a cluster also has a known age, here about 500 million years. Eclipsing triples are known in other clusters, such as NGC 6819 (Brewer et al. 2016, doi:10.3847/0004-6256/151/3/66) and Ruprecht 147 (Torres et al. 2020, doi:10.3847/1538-4357/ab911b), and tilted triples are known outside clusters. In one of them, V907 Scorpii, the two orbits differ by about 26 degrees (arXiv:2302.04613). As a group, Gaia DR4 triples with eclipses lean towards aligned orbits (arXiv:2612.32025), so strongly tilted ones are useful exceptions.

Published chances that the star belongs to M37 are 0.52 (Hunt and Reffert 2023, A&A 673, A114), 0.8 (Cantat-Gaudin et al. 2020, A&A 640, A1) and 0.93 (Nunez et al. 2015). The wide orbit shifts its apparent motion, which lowers such estimates.

## Methods
We fitted the eclipses in ZTF and Gaia DR4 light curves together, with the period fixed by TESS. We fitted an orbit to 78 Gaia DR4 positions without using Gaia's own solution, and enlarged the errors by a factor of 1.68 to match the scatter. We then fixed the tilt at a series of values and recorded how much worse the fit became. The two tilts give a lower limit on the angle between the orbits, whatever their directions on the sky.

To check that the bright star belongs to the eclipsing pair, we fitted eight absorption lines to all 32 Gaia DR4 spectra at once and let them move with the eclipse period. As a second method we compared each spectrum with the average of the other 31.

## Results
The main eclipse has a flat bottom, so the small star passes entirely in front of the bright one. This assumes that the companion is the smaller star, as the moving lines indicate. It requires a tilt of at least 85.05 degrees at 3 sigma. The attached script fits the same data with separate code and gives 85.2. Gaia DR4's automatic eclipse table gives a tilt of 75.8 +/- 0.5 degrees, with a poor fit. Our data disagree: chi-square rises by 204 at that tilt if the companion is the smaller star, and by about 50 if it is 1.3 times larger. A much larger companion beside a dominant third star would fit a tilt of about 78 degrees, and the angle between the orbits would then be about 38. That needs an implausibly small eclipsed star, and the moving lines speak against it.

The wide orbit has a period of 1139 +/- 10 days and a best tilt of 22.6 degrees, below 40.1 degrees at 3 sigma. Gaia DR4 lists 20 +/- 8 degrees. The planes therefore differ by at least 45 degrees.

The fit of the wide orbit is poor: chi-square is 186 for 66 degrees of freedom. One pass misses by 8 times its error and causes much of this: without it chi-square is 110 for 65 and the limit on the tilt is 36.6 degrees. We also tried other treatments. Without the 3 worst passes the upper limit on the tilt is 35 degrees, and without the 10 worst it is 32. With an extra error of 0.049 milliarcseconds on every pass it is again 40.1. The angle between the orbits stays at 45 degrees or more, up to 53.

We also made false orbits of known tilt with the same dates and enlarged errors, 200 for each tilt. Of those with a true tilt of 50 degrees, 2 came out below 40 and none as low as the measured 22.6. Of those at 80 degrees, none came out below 40. In a separate test we added the real misfits, in shuffled order, to 300 false orbits with a tilt of 40 degrees. None came out as low as 22.6.

The lines swing by 65 +/- 8 km/s at the eclipse period. This improves chi-square by 85, against at most 19 in 200 random reorderings of the dates. With the second method the swing is 76 km/s with a fit error of 2, but it runs from 27 to 79 depending on how much the average is smoothed, and 1 of 50 random reorderings did as well. The direction of the swing is always the same, and its size is less certain than the fit errors suggest. The ZTF position, the TESS difference image and the steady Gaia position during eclipse also place the eclipses on this star.

## Discussion
The masses are rough. We take 1.65 to 1.95 solar masses for the bright star from the cluster's age and its brightness, while Gaia DR4 lists 1.52 (1.32 to 1.60). The speeds then give about 0.6 to 0.95 for its close companion. The third star has about 0.75 to 0.85 if it gives no light, as a white dwarf would, and more if it is an ordinary star. The limit on the angle does not use the masses.

The TESS eclipse times shift by 4.2 +/- 1.2 minutes over the wide orbit, where 2.2 to 3.7 minutes are expected, but they also jump by 3 to 4 minutes between sectors, so they neither support nor contradict the tilt. An earlier timing study by A. Boubée, which used the TESS data and the Gaia orbit of this star, found no clear shift either (doi:10.5281/zenodo.25597508). New spectra and eclipse times good to one minute would test the result. The data do not show how the pair formed.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic, and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
