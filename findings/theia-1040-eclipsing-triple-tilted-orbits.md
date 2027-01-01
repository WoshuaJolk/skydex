---
id: theia-1040-eclipsing-triple-tilted-orbits
name: "A Tilted Triple Star in the Cluster Theia 1040"
short_description: "An eclipsing pair and a third star in the cluster Theia 1040 circle in planes about 20 deg or more apart"
claim: "Gaia DR4 278293986493660672, a G = 13.4 member of the star cluster Theia 1040, is a triple star. A known eclipsing pair with a period of 1.6677 d has a third star on an orbit of 341.9 +/- 1.5 d. Our fit puts the wide orbit at least 46.5 deg from edge-on (3 sigma). With the generous star sizes we assume, a pair this close can eclipse only within about 23.5 deg of edge-on. The two orbital planes then differ by about 20 deg or more at 3 sigma in our fit (14 deg with Gaia DR4's own tilt and error)."
claim_type: "link of existing observations"
kind: eclipsing-triple
uat:
  - "Eclipsing binary stars"
  - "Trinary stars"
  - "Open star clusters"
  - "Astrometric binary stars"
moving: false
coords:
  ra_deg: 69.014014
  dec_deg: 57.425752
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-28"
viewer: data-plot
identifiers:
  - "Gaia DR4 278293986493660672"
  - "TIC 356384725"
  - "Theia 1040 (Hunt and Reffert 2023)"
summary_rows:
  - label: "Close pair's period"
    value: "1.6677 d"
    dim: "eclipses 0.16 mag deep in ZTF; already in VSX and Gaia DR3"
  - label: "Wide orbit's period"
    value: "341.9 +/- 1.5 d"
    dim: "Gaia DR4; our own fit gives 341.6"
  - label: "Wide orbit's tilt"
    value: "156 deg, at least 136.5"
    dim: "our fit, 3 sigma; Gaia DR4 gives 147.9 +/- 6.8 (90 is edge-on)"
  - label: "Angle between the orbits"
    value: "about 20 deg or more"
    dim: "3 sigma in our fit; 14 deg with Gaia's own tilt and error"
  - label: "Cluster"
    value: "Theia 1040, 621 pc"
    dim: "about 600 million years old; Hunt and Reffert 2023"
reproduce:
  command: "python3 findings/code/theia-1040-eclipsing-triple-tilted-orbits/check_theia_1040.py"
  files:
    - path: findings/code/theia-1040-eclipsing-triple-tilted-orbits/chart.csv
      label: "The numbers in the chart"
    - path: findings/code/theia-1040-eclipsing-triple-tilted-orbits/check_theia_1040.py
      label: "Eclipses, wide orbit, tilt limit and angle between the orbits (Python with numpy, about a minute)"
    - path: findings/code/theia-1040-eclipsing-triple-tilted-orbits/gaia_transits.csv
      label: "Gaia DR4 position for each of 59 visits"
    - path: findings/code/theia-1040-eclipsing-triple-tilted-orbits/ztf_points.csv
      label: "1,645 ZTF brightness measurements"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive); ZTF light curve (IRSA). Star sizes and masses in step 4 are assumed upper values."
credit:
  observed_by: "ESA Gaia; Zwicky Transient Facility"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC. Public ZTF data, IRSA/Caltech."
known_check:
  date: "2027-01-01"
  sources:
    - "arXiv and Zenodo by name and source number, 2027-01-01"
    - "Public tables of Gaia DR4 eclipsing triples: Islam (arXiv:2612.32025), Boubée (doi:10.5281/zenodo.25597508), Badul, and Roberts on Zenodo, 2027-01-01: the star is in none of them"
    - "Skydex list of findings and the tables in its repository, 2027-01-01"
    - "SIMBAD paper list for the star (2 papers, mirror simbad.idia.ac.za), by title, 2027-01-01"
    - "VizieR catalogues at the star's position (mirror vizier.idia.ac.za), 2027-01-01"
    - "Gaia DR4 orbit, mass, acceleration and multiple-orbit tables, 2027-01-01; AAVSO VSX, 2026-12-28"
  result: "No earlier report found that links the eclipses to the wide orbit or gives the angle between them. The eclipses are not new: VSX and Gaia DR3 list them, and a data table of the Skydex finding tyc-8656-1674-1-eclipsing-binary-theia-1934 includes them from TESS. Gaia DR4 itself tabulates the wide orbit. ADS full text was not searched."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/theia-1040-eclipsing-triple-tilted-orbits/chart.csv", "x": "tilt_deg", "line": ["rise", "three_sigma", "limit_of_eclipses"]}
    mode: "scatter"
    x_label: "Tilt of the wide orbit (deg); 90 is edge-on"
    y_label: "Rise in chi-square above the best fit"
    series:
      - label: "Fit to 59 Gaia visits"
        style: line
        points:
          [[112, 56.7], [114, 53.4], [116, 49.6], [118, 45.3], [120, 40.6], [124, 30.8], [126, 26.3], [128, 22.1],
           [130, 18.3], [132, 15], [134, 12.1], [136, 9.5], [138, 7.4], [140, 5.6], [142, 4.1], [144, 2.9],
           [146, 1.9], [148, 1.2], [150, 0.6], [152, 0.3], [154, 0.1], [156, 0], [158, 0], [164, 0.6],
           [170, 1.5], [174, 1.9]]
      - label: "3-sigma level"
        style: line
        points:
          [[112, 9], [174, 9]]
      - label: "Furthest tilt at which the close pair could eclipse"
        style: line
        points:
          [[113.5, 0], [113.5, 60]]
---

## Plain-language summary
Two stars in the cluster Theia 1040 pass in front of each other every 1.67 days, as seen from Earth. Gaia shows that a third star travels with them on an orbit of about 11 months. The close pair must be seen nearly from the side, because it eclipses. The wide orbit is seen much closer to face-on. The two orbits therefore lie in different planes, about 20 degrees or more apart.

## Introduction
The angle between the two orbits of a triple star holds clues to how it formed. It is seldom known, because most methods measure only one of the orbits. Gaia DR4 gives the tilt of many wide orbits, and eclipses limit the tilt of a close one. The star is in Theia 1040 with a membership probability of 1.0 (Hunt and Reffert 2023, A&A 673, A114), which gives it a distance of 621 pc and an age of roughly 600 million years (380 to 910).

## Methods
We searched the ZTF brightness measurements for a repeating dip. We then fitted an orbit to 59 Gaia DR4 visits, without using Gaia's own solution, and repeated the fit with the tilt held at a range of values. The 3-sigma limit is the tilt at which chi-square has risen by 9.

For the close pair we need only the largest tilt away from edge-on that still allows an eclipse. It depends on the two radii and the separation. At 621 pc the star's brightness corresponds to an absolute magnitude of about 4.4 before any correction for dust, so the pair is roughly as bright as one or two stars like the Sun, or somewhat hotter ones if there is dust. From that we took sizes on the generous side: 3.4 solar radii and 3.0 solar masses together. These are assumed values, not fitted ones. The same limit covers 2.9 solar radii with only 2.0 solar masses.

To see how much the limit depends on single measurements, we repeated the whole fit 59 times and left out one visit each time.

## Results
ZTF gives a period of 1.66770 days and a dip of 0.16 mag. A second dip of 0.012 +/- 0.002 mag falls half a cycle later. Alternate main dips have similar depths, 0.159 and 0.148 mag, with a scatter of 0.014 per point. If they came from two equal stars, the true period would be twice as long and the limit on the close pair's tilt would be tighter.

The eclipses come from this point of light. Its nearest neighbour in Gaia DR3 is 9 arcseconds away and 7 magnitudes fainter. The brightest one within 20 arcseconds gives less than 7 percent of its light, too little for a dip of 0.16 mag even if it vanished completely. An unrelated eclipsing pair hidden behind the star, too close for Gaia to separate, remains possible but unlikely. Gaia DR3 has 358 stars bright enough to cause the dip within 15 arcminutes, so the chance that any one of them lies within 1 arcsecond is about 1 in 2,000, and it would also have to eclipse.

Without an orbit the Gaia positions give a chi-square of 1,551. With one they give 40.5 for 47 degrees of freedom. The period is 341.6 days, the eccentricity 0.23 and the tilt 156 degrees. The 3-sigma limit is 136.5 degrees, or 46.5 degrees from edge-on. The close pair can be at most 23.5 degrees from edge-on with the generous sizes above, and 18.8 degrees with 2.4 solar radii and 2.0 solar masses. The planes differ by at least 23 and 28 degrees in the two cases.

One visit carries much of this limit. Without it the 3-sigma tilt is 134.6 degrees and the angle between the planes is at least 21 degrees with the generous sizes. Leaving out any other visit gives a higher value. We therefore quote about 20 degrees or more.

If the third star gives no light, it has about 0.44 solar masses for a pair of 2.0. A brighter third star would have to be heavier.

## Discussion
The limit rests on our own fit. Gaia's tabulated tilt, 147.9 +/- 6.8 degrees, is less certain. Three of its standard errors allow a tilt of 127.5 degrees, and the smallest angle between the orbits would then be 14 degrees.

A period close to one year needs care, because the yearly parallax shift has nearly the same rhythm. In 100 sets of false positions without an orbit, the largest improvement in chi-square was 30. The real one is 1,510. The fitted parallax, 1.55 mas, also agrees with the cluster's 1.58 mas.

Gaia does not show which of the two bodies on the wide orbit is the eclipsing pair, but the angle is the same either way. Speeds from spectra would give the masses. The third star should also slowly turn the close orbit, so the depth of the eclipses may change over the coming decades.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
