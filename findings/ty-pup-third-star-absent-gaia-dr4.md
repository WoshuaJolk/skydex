---
id: ty-pup-third-star-absent-gaia-dr4
name: "Gaia Sees No Third Star Moving TY Puppis"
short_description: "Gaia DR4 positions rule out the 1.1-solar-mass third star proposed for the contact binary TY Puppis"
claim: "The proposed third star of the contact binary TY Puppis (at least 1.1 solar masses, period 3.62 yr, arXiv:1807.00478) would move the pair by at least 5.66 mas on the sky. 108 Gaia DR4 visits over 5.1 years show an orbit of 0.018 mas at that period, which is what noise alone produces, and an orbit of 0.04 mas would have been noticed. Eclipse times from 2001 to 2026 also do not follow the 3.62-year cycle."
claim_type: audit
kind: literature-correction
uat:
  - "Contact binary stars"
  - "Eclipsing binary minima timing method"
  - "Trinary stars"
  - "Astrometric binary stars"
moving: false
coords:
  ra_deg: 113.192510
  dec_deg: -20.791767
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-30"
viewer: data-plot
identifiers:
  - "TY Pup"
  - "HD 60265"
  - "HIP 36683"
  - "Gaia DR4 5620104860188835200"
  - "Sarotsakulchai et al. 2018 (arXiv:1807.00478)"
summary_rows:
  - label: "Motion the third star requires"
    value: "5.66 mas or more"
    dim: "pair's orbit of 1.25 au at 221 pc"
  - label: "Motion found at 3.62 yr"
    value: "0.018 mas"
    dim: "noise alone gives 0.014 (median)"
  - label: "Smallest motion we would have noticed"
    value: "about 0.04 mas"
    dim: "an orbit this large looks as small as ours in 0.1% of trials"
  - label: "Light needed to hide the motion"
    value: "10.3 Suns, 36% of the total"
    dim: "the 2018 paper found no third light"
  - label: "Eclipse times against the published cycle"
    value: "7.3 min scatter"
    dim: "about a curve with the published cycle; 2.6 min about a curve without it"
viewer_data:
  plot:
    mode: scatter
    x_label: "Year"
    y_label: "Eclipse shift (min)"
    series:
      - label: "published 3.62-year cycle"
        color: "#9ca3af"
        style: line
        points: [[2001.25, 7.4], [2001.45, 9.5], [2001.66, 10.3], [2001.86, 9.9], [2002.07, 8.3], [2002.27, 5.6], [2002.48, 2.2], [2002.68, -1.5], [2002.89, -5.0], [2003.10, -7.8], [2003.30, -9.7], [2003.51, -10.4], [2003.71, -9.7], [2003.92, -7.9], [2004.12, -5.0], [2004.33, -1.5], [2004.53, 2.1], [2004.74, 5.5], [2004.94, 8.2], [2005.15, 9.9], [2005.35, 10.3], [2005.56, 9.5], [2005.76, 7.4], [2005.97, 4.4], [2006.18, 0.9], [2006.38, -2.8], [2006.59, -6.1], [2006.79, -8.6], [2007.00, -10.1], [2007.20, -10.3], [2007.41, -9.2], [2007.61, -6.9], [2007.82, -3.8], [2008.02, -0.2], [2008.23, 3.4], [2008.43, 6.6], [2008.64, 9.0], [2008.84, 10.2], [2009.05, 10.2], [2009.26, 8.9], [2009.46, 6.4], [2009.67, 3.2], [2009.87, -0.4], [2010.08, -4.0], [2010.28, -7.1], [2010.49, -9.3], [2010.69, -10.3], [2010.90, -10.0], [2011.10, -8.5], [2011.31, -5.9], [2011.51, -2.6], [2011.72, 1.1], [2011.92, 4.6], [2012.13, 7.6], [2012.34, 9.6], [2012.54, 10.4], [2012.75, 9.9], [2012.95, 8.1], [2013.16, 5.4], [2013.36, 1.9], [2013.57, -1.7], [2013.77, -5.2], [2013.98, -8.0], [2014.18, -9.8], [2014.39, -10.4], [2014.59, -9.6], [2014.80, -7.7], [2015.00, -4.8], [2015.21, -1.3], [2015.42, 2.4], [2015.62, 5.8], [2015.83, 8.4], [2016.03, 10.0], [2016.24, 10.3], [2016.44, 9.4], [2016.65, 7.2], [2016.85, 4.2], [2017.06, 0.6], [2017.26, -3.0], [2017.47, -6.3], [2017.67, -8.8], [2017.88, -10.1], [2018.08, -10.2], [2018.29, -9.1], [2018.50, -6.7], [2018.70, -3.6], [2018.91, 0.0], [2019.11, 3.7], [2019.32, 6.8], [2019.52, 9.1], [2019.73, 10.3], [2019.93, 10.1], [2020.14, 8.7], [2020.34, 6.2], [2020.55, 2.9], [2020.75, -0.7], [2020.96, -4.3], [2021.16, -7.3], [2021.37, -9.4], [2021.58, -10.3], [2021.78, -10.0], [2021.99, -8.3], [2022.19, -5.7], [2022.40, -2.3], [2022.60, 1.4], [2022.81, 4.9], [2023.01, 7.8], [2023.22, 9.7], [2023.42, 10.4], [2023.63, 9.8], [2023.83, 7.9], [2024.04, 5.1], [2024.25, 1.7], [2024.45, -2.0], [2024.66, -5.4], [2024.86, -8.2], [2025.07, -9.9], [2025.27, -10.4], [2025.48, -9.5], [2025.68, -7.5], [2025.89, -4.5], [2026.09, -1.0], [2026.30, 2.7], [2026.50, 6.0]]
      - label: "ASAS-3"
        color: "#2563eb"
        points: [[2001.35, 0.4], [2003.44, 1.4], [2004.28, -0.0], [2005.45, -0.6], [2006.23, -0.0], [2007.41, -3.8], [2008.37, -2.4], [2009.23, -1.8]]
      - label: "ASAS-SN"
        color: "#16a34a"
        points: [[2015.43, -3.8], [2016.51, -9.6], [2017.48, -8.9], [2018.32, -11.4], [2018.84, -21.0], [2019.47, -14.6], [2020.48, -17.9], [2021.46, -20.6], [2022.47, -19.5], [2023.46, -29.7], [2024.50, -27.9], [2025.53, -26.4], [2026.40, -34.0]]
      - label: "Gaia"
        color: "#a855f7"
        points: [[2015.65, -7.0], [2016.38, -5.9], [2017.52, -9.8], [2018.65, -13.1], [2019.44, -13.8]]
      - label: "TESS"
        color: "#ea580c"
        points: [[2023.08, -20.0], [2025.08, -24.1]]
reproduce:
  command: "python3 findings/code/ty-pup-third-star-absent-gaia-dr4/check_ty_pup.py"
  files:
    - path: findings/code/ty-pup-third-star-absent-gaia-dr4/check_ty_pup.py
      label: "Orbit test, false orbits and eclipse shifts (Python with numpy, a few seconds)"
    - path: findings/code/ty-pup-third-star-absent-gaia-dr4/gaia_visits.csv
      label: "Gaia DR4 position for each of 108 visits"
    - path: findings/code/ty-pup-third-star-absent-gaia-dr4/eclipse_shifts.csv
      label: "28 eclipse shifts measured by season, 2001 to 2026"
  data_inputs: "Gaia DR4 epoch astrometry and photometry (ESA archive); ASAS-3; ASAS-SN Sky Patrol; TESS sectors 61 and 88 (MAST). The published orbit is entered in the script as constants."
credit:
  observed_by: "ESA Gaia; ASAS; ASAS-SN; NASA TESS"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC. Public TESS data, NASA/MAST. Public ASAS and ASAS-SN data."
known_check:
  date: "2026-12-31"
  sources:
    - "Zenodo by star name and Skydex findings by star name and Gaia number (commit 9c956ee79), 2026-12-31"
    - "arXiv and Zenodo, 2026-12-30"
    - "Skydex findings on GitHub, 2026-12-30"
    - "SIMBAD (mirror simbad.idia.ac.za), papers listed for each star since 2015, 2026-12-31"
  result: "No earlier test of this third star with Gaia positions found. Zenodo record 25704062 tests many contact binaries in the same way but does not list TY Puppis under any of its names."
reported_to: "not yet"
---

## Plain-language summary
TY Puppis is a pair of stars so close that they touch. Its eclipses do not keep perfect time, and a 2018 paper explained this with a third star a little heavier than the Sun, circling every 3.6 years. Such a star would swing the pair back and forth on the sky by an amount that Gaia measures easily. Gaia sees no swing. The eclipses must shift for another reason.

## Introduction
Eclipse times shift when a third star moves the pair towards us and away again, because the light then has a shorter or longer way to travel. Other effects can shift them too. Sarotsakulchai et al. (arXiv:1807.00478) fitted a 3.62-year cycle of 0.0072 days to eclipse times of TY Puppis. They derived an orbit of 1.25 au for the pair and a third star of at least 1.12 solar masses. Their formula also has a slow lengthening of the pair's period. They found very little extra light, quoted earlier searches that saw no spectral lines of a third star, and asked for more evidence.

## Methods
At Gaia's distance, 1.25 au is 5.66 mas on the sky. Any tilt other than edge-on makes the true orbit larger. We fitted 108 Gaia DR4 visits with a position, a straight motion and a parallax, then added a circular orbit of 3.62 years. To see what the test can detect, we added false orbits of known size to the data.

We also measured eclipse shifts by season in ASAS-3, ASAS-SN, Gaia and TESS brightness data. We compared them with the published formula, and then with a parabola of our own with and without the published cycle. All shifts are measured from the published formula without its cycle, so its slow lengthening is already taken out.

## Results
The fit without an orbit has a chi-square of 192.9. The orbit lowers it only to 188.3, with four more free numbers, and has a size of 0.018 mas. Noise alone gives 0.014 mas in the middle case. With the required orbit added in 500 random directions, the chi-square without an orbit was always above 400,000.

A third star can hide the motion only if its own light balances that of the pair. That needs 10.3 times the light of the Sun, or 36 percent of the total. A normal star of this mass gives about one tenth as much, and the 2018 paper found no third light.

The new eclipse times miss the published formula, cycle and lengthening included, by 18 minutes on average. For a fair test of the cycle we let the smooth part of the formula change. The scatter is then 7.3 minutes with the published cycle and 2.6 minutes without it. A 3.62-year cycle fitted on top of that curve has a size of 0.5 minutes, against the published 10.4.

## Discussion
The third star of the 2018 paper is ruled out for its published period. Its formula also has the opposite sign of phase from its own table of times. We tested both signs and neither fits the new data. The other sign leaves a scatter of 8.0 minutes.

This result does not say what moves the eclipses. They have come earlier and earlier since about 2010, by about 24 minutes in early 2025. The slow lengthening of 2018 does not continue. A slow change of the pair's own period could do this. A third body with a period of several decades is not excluded by Gaia's five years of data. The ASAS-SN g-band points are less reliable than the others because the star is close to saturation there. The shifts were measured with other programs that are not attached, so the script starts from the measured values.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
