---
id: bd38-1670-orbit-turning
name: "BD+38 1670: The 85-Day Orbit Has Turned by About 84 Degrees in 29 Years"
short_description: "Velocities from 1987 to 1992 and from Gaia show an orbit turning 290 degrees a century; the cause is open"
claim: "The long axis of the 85.18-day orbit of BD+38 1670 (HIP 33982) pointed to 19.5 +- 2.2 degrees in velocities from 1987 to 1992 and to 104.0 +- 2.4 degrees in Gaia DR4 velocities. Fitted together, they give a turning rate of 290 +- 11 degrees per century. Gaia's sky motion alone gives the same new direction, and two infrared velocities from 2001 fall close to where the turning orbit puts them. Relativity and tides are far too weak. An outer body strong enough to do it would show in the Gaia data, and the cause is not established."
claim_type: discovery
kind: spectroscopic-binary
uat:
  - "Apsidal motion"
  - "Spectroscopic binary stars"
  - "Multiple stars"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
coords:
  ra_deg: 105.770098
  dec_deg: 38.141018
identifiers:
  - "BD+38 1670"
  - "HIP 33982"
  - "G 87-20"
  - "G 107-44"
  - "TIC 16553489"
  - "Gaia DR4 946948827441088000"
summary_rows:
  - label: "Direction of the long axis"
    value: "19.5 to 104.0 deg"
    dim: "mean dates 1989.0 and 2018.3"
  - label: "Turning rate"
    value: "290 +- 11 deg per century"
    dim: "one turn in about 124 years"
  - label: "Fit, 48 velocities"
    value: "chi2 30 turning, 816 fixed"
    dim: "209 fixed with instrument errors added"
  - label: "Companion"
    value: "0.82 solar masses"
    dim: "3 to 4 percent of the star's light"
reproduce:
  command: "python3 findings/code/bd38-1670-orbit-turning/check.py"
  files:
    - path: findings/code/bd38-1670-orbit-turning/chart.csv
      label: "The numbers in the chart"
    - path: findings/code/bd38-1670-orbit-turning/velocities.csv
      label: "The 29 old, 19 Gaia and 2 infrared velocities"
    - path: findings/code/bd38-1670-orbit-turning/controls.csv
      label: "The same fits on 40 other binaries of the old survey"
    - path: findings/code/bd38-1670-orbit-turning/rate_scan.txt
      label: "Best chi2 for each turning rate, without and with the infrared velocities"
    - path: findings/code/bd38-1670-orbit-turning/check.py
      label: "Recomputes the numbers in the text (Python standard library, about 20 seconds)"
    - path: findings/code/bd38-1670-orbit-turning/three_body.py
      label: "Three-body runs of the turning rate (numpy, scipy, a few minutes)"
    - path: findings/code/bd38-1670-orbit-turning/simulate.py
      label: "The simulations; needs core.py and the source tables"
    - path: findings/code/bd38-1670-orbit-turning/core.py
      label: "Fit routines used by simulate.py"
    - path: findings/code/bd38-1670-orbit-turning/second_test.py
      label: "A second, separately written test of the turn and of its causes (numpy, scipy, about three minutes)"
  data_inputs: "Latham et al. (2002), VizieR J/AJ/124/1144; Gaia DR4 epoch velocities, orbit and mass tables from the Gaia archive; Mazeh et al. (2003), arXiv:astro-ph/0309103, table 3; all read 2027-01-01."
credit:
  observed_by: "Latham et al. (2002); Mazeh et al. (2003); ESA Gaia"
  measured_by: "The same authors, and the Gaia Data Processing and Analysis Consortium"
  found_by: "Comparison of the published orbits by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public ESA/Gaia/DPAC data; published tables."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex: text search of a copy of the repository for the star's names and Gaia number"
    - "SIMBAD: the star's listed papers, titles read"
    - "arXiv: source text of astro-ph/0309103, 0812.2424, astro-ph/0110536, 2602.17870 and 2411.17819 searched for the star"
    - "arXiv, Zenodo, DataCite and Crossref: searches by name and by topic"
  result: "We found no report of this change. arXiv:2602.17870 compares old spectroscopic orbits with Gaia DR3 and lists the star in a table; we saw no mention of it turning. The full text of Latham et al. (1992, 2002), the Hipparcos photocentric orbits paper (2013) and the ROSAT paper of 1997, and the candidate table of arXiv:2411.17819, were not read. ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/bd38-1670-orbit-turning/chart.csv", "x": "phase", "y": ["velocity_km_s"], "by": "group"}
    mode: "scatter"
    x_label: "Orbit phase, same clock for both sets"
    y_label: "Velocity about the mean (km/s)"
    series:
      - label: "1987 to 1992, 29 velocities"
        style: points
        points:
          [[0.026, 27.16], [0.143, 12.62], [0.153, 13.13], [0.19, 4.25], [0.2, 2.02], [0.21, 1.07], [0.213, -0.1], [0.293, -9.38],
           [0.306, -11.47], [0.318, -11.92], [0.33, -12.45], [0.341, -14.7], [0.354, -15.06], [0.359, -15.48], [0.39, -15.73], [0.418, -17.25],
           [0.493, -17.75], [0.493, -16.32], [0.564, -16.29], [0.58, -15.38], [0.634, -13.08], [0.705, -7.65], [0.813, 2.87], [0.849, 7.6],
           [0.888, 14.23], [0.891, 13.77], [0.895, 14.48], [0.943, 21.99], [0.979, 25.5]]
      - label: "Gaia, 19 velocities"
        style: points
        points:
          [[0.032, 19.37], [0.155, 17.3], [0.214, 9.8], [0.215, 10.06], [0.218, 9.31], [0.291, -7.65], [0.306, -9.72], [0.309, -10.51],
           [0.324, -13.43], [0.326, -14.3], [0.361, -19.65], [0.377, -21.06], [0.555, -15.9], [0.599, -13.25], [0.599, -12.48], [0.75, 0.57],
           [0.751, 0.96], [0.796, 4.04], [0.949, 16.24]]
---

## Plain-language summary
Two stars circle each other every 85 days on a stretched orbit. The direction of the stretch has swung by about 84 degrees in 29 years. Something is pulling on the orbit. We do not know what.

## Introduction
BD+38 1670 is 72 parsecs away. Latham et al. (2002) measured its orbit from 29 velocities. Gaia DR4 measured it again from velocities and from its motion on the sky.

## Methods
We fitted both velocity sets with one orbit and a separate zero point for each, once with a fixed axis and once with a turning one. Pass lines were written before the fits.

## Results
| Test | Result |
|---|---|
| Fixed orbit | chi2 816 |
| Fixed, plus errors in squared and cubed velocity for each instrument | chi2 209 |
| Turning orbit | chi2 30 |
| Gaia's sky motion alone | 105.0 +- 2.1 deg, or 180 deg from it |
| 1,000 simulated fixed orbits, real dates and errors | largest gain from turning 9.7 |
| 40 other binaries from Latham et al. | largest gain 7.1; none turns |

Mazeh et al. (2003) published two infrared velocities from early 2001, which we found after the fit. They differ by 30.3 km/s. The turning orbit gives 29.2, the old orbit 35.7 and the Gaia orbit 19.9.

Each set alone gives the same shape: period 85.18 and 85.23 days, eccentricity 0.239 and 0.248, velocity swing 22.6 +- 0.3 and 21.6 +- 0.2 km/s. The swings differ by 2.8 errors. A clock error of half a day, or a period alias between 80 and 90 days, leaves the fixed orbit above 800. Light of the companion mixed into the lines, up to 20 percent, turns the old orbit by less than 3 degrees in simulations.

## What could turn it
Relativity gives 0.02 degrees per century, and tides in the bright star much less.

**A body further out.** It would need a period below about 5.5 years. It would then move the two stars by at least 0.4 milliarcseconds on the sky, and Gaia's orbit fits to about 0.015. Gaia shows no other star sharing this motion within half a degree.

**A close pair as companion.** Gaia's mass table gives 0.84 solar masses for the star and 0.82 for the companion, with only 3.6 percent of the star's light. One normal star of that mass would be almost as bright as the primary. Two red dwarfs could fit. Two equal ones with a 3.5-day period in the plane of the wide orbit would turn it by 286 degrees per century.

The infrared velocities speak against the simplest form of this. The companion stays within about 5 km/s of the wide orbit on both dates, while a member of such a pair would swing by 28 to 49 km/s. Two random dates look so calm in about 1 case in 100. We had set 5 in 100 as the least we would accept for a cause in the headline, so that line failed. A pair tilted by some 40 degrees, with a period of 8 to 9 days, swings less; with all tilts allowed the chance is 3 to 7 in 100.

## Discussion
The turn rests on three instruments and two methods. The cause is open, and a close pair is the best candidate we have. Infrared spectra over two weeks could decide. A faint ROSAT source (2RXS J070304.9+380844, about 15 counts) lies 13 arcsec away, as active red dwarfs might give. TESS light varies at about 3.5 days, but 3 of 36 neighbouring stars passed the same test, so we do not use it.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
