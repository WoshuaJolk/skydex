---
parent: hip-7743-b-candidate
id: new-speeds-and-gaia-agree-on-the-planet
title: "The planet candidate holds: new speeds from the public spectra and Gaia agree on its orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We measured the speeds again with our own code and fitted Gaia on its own. The speeds alone give 4.3 years, Gaia sees the same orbit in size and direction, and activity does not follow it. Period 4.34 years, mass 1.34 Jupiters."
reproduce:
  command: cd findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/run.sh
      label: "Runs every test"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/lst.py
      label: "Lists the HARPS spectra"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/lst.txt
      label: "Its output"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/lst.csv
      label: "The list with release dates"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/orbit.py
      label: "Helper: Gaia visits and orbit columns"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/rvs.py
      label: "Speeds from the spectra"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/rvs.txt
      label: "Its output"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/rvs.json
      label: "Our speeds"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/fitrv.py
      label: "Period search in the speeds alone"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/fitrv.txt
      label: "Its output"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/act.py
      label: "Activity of the star"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/act.txt
      label: "Its output"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/joint.py
      label: "Speed orbit against Gaia"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/joint.txt
      label: "Its output"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/post.py
      label: "Ranges, direction test, forecast"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/post.txt
      label: "Its output"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/extra.py
      label: "August 2004 and the forecast test"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/extra.txt
      label: "Its output"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/pts_old.csv
      label: "Points, 2004 to 2013"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/pts_new.csv
      label: "Points, 2016 to 2025"
    - path: findings/followups/hip-7743-b-candidate/code/new-speeds-and-gaia-agree-on-the-planet/pts_curve.csv
      label: "Curve of the plot"
  data_inputs: "22 public HARPS spectra of HIP 7743 (ESO archive); Gaia DR4 epoch astrometry of source 4954335455582406528 (ESA archive)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Velocity (m/s)"
  series:
    - label: "Our speeds, 2004 to 2013"
      color: "#7C3AED"
      style: points
      points:
        - [2004.616, 6.6]
        - [2004.793, 10.0]
        - [2004.799, 10.5]
        - [2012.81, 20.0]
        - [2012.837, 32.9]
        - [2013.719, -4.2]
    - label: "Our speeds, 2016 to 2025"
      color: "#2855A7"
      style: points
      points:
        - [2016.646, 20.3]
        - [2018.434, -18.0]
        - [2019.469, -15.5]
        - [2019.682, -11.5]
        - [2020.848, 19.0]
        - [2020.952, 26.5]
        - [2020.99, 24.8]
        - [2021.801, 20.9]
        - [2021.803, 22.1]
        - [2021.825, 19.3]
        - [2022.8, -33.3]
        - [2022.817, -29.0]
        - [2024.67, 6.2]
        - [2024.747, 10.8]
        - [2025.686, 35.6]
        - [2025.721, 19.4]
    - label: "Orbit fitted to speeds and Gaia"
      color: "#7C7C7C"
      style: line
      points:
        - [2004.0, 25.7]
        - [2004.2, 24.8]
        - [2004.4, 21.7]
        - [2004.6, 16.0]
        - [2004.8, 7.6]
        - [2005.0, -2.9]
        - [2005.2, -14.1]
        - [2005.4, -23.6]
        - [2005.6, -29.5]
        - [2005.8, -31.1]
        - [2006.0, -29.1]
        - [2006.2, -24.7]
        - [2006.4, -18.9]
        - [2006.6, -12.4]
        - [2006.8, -5.9]
        - [2007.0, 0.5]
        - [2007.2, 6.4]
        - [2007.4, 11.8]
        - [2007.6, 16.5]
        - [2007.8, 20.5]
        - [2008.0, 23.5]
        - [2008.2, 25.3]
        - [2008.4, 25.6]
        - [2008.6, 24.1]
        - [2008.8, 20.2]
        - [2009.0, 13.7]
        - [2009.2, 4.6]
        - [2009.4, -6.4]
        - [2009.6, -17.3]
        - [2009.8, -25.9]
        - [2010.0, -30.4]
        - [2010.2, -30.8]
        - [2010.4, -28.0]
        - [2010.6, -23.0]
        - [2010.8, -16.9]
        - [2011.0, -10.4]
        - [2011.2, -3.9]
        - [2011.4, 2.3]
        - [2011.6, 8.1]
        - [2011.8, 13.3]
        - [2012.0, 17.8]
        - [2012.2, 21.5]
        - [2012.4, 24.2]
        - [2012.6, 25.6]
        - [2012.8, 25.3]
        - [2013.0, 23.1]
        - [2013.2, 18.5]
        - [2013.4, 11.2]
        - [2013.6, 1.3]
        - [2013.8, -9.8]
        - [2014.0, -20.3]
        - [2014.2, -27.7]
        - [2014.4, -31.0]
        - [2014.6, -30.3]
        - [2014.8, -26.6]
        - [2015.0, -21.2]
        - [2015.2, -15.0]
        - [2015.4, -8.4]
        - [2015.6, -2.0]
        - [2015.8, 4.1]
        - [2016.0, 9.8]
        - [2016.2, 14.8]
        - [2016.4, 19.0]
        - [2016.6, 22.4]
        - [2016.8, 24.7]
        - [2017.0, 25.7]
        - [2017.2, 24.9]
        - [2017.4, 22.0]
        - [2017.6, 16.6]
        - [2017.8, 8.4]
        - [2018.0, -2.0]
        - [2018.2, -13.2]
        - [2018.4, -22.9]
        - [2018.6, -29.2]
        - [2018.8, -31.1]
        - [2019.0, -29.4]
        - [2019.2, -25.1]
        - [2019.4, -19.4]
        - [2019.6, -13.0]
        - [2019.8, -6.4]
        - [2020.0, -0.1]
        - [2020.2, 5.9]
        - [2020.4, 11.4]
        - [2020.6, 16.2]
        - [2020.8, 20.2]
        - [2021.0, 23.3]
        - [2021.2, 25.2]
        - [2021.4, 25.6]
        - [2021.6, 24.3]
        - [2021.8, 20.6]
        - [2022.0, 14.4]
        - [2022.2, 5.4]
        - [2022.4, -5.4]
        - [2022.6, -16.5]
        - [2022.8, -25.3]
        - [2023.0, -30.2]
        - [2023.2, -30.9]
        - [2023.4, -28.3]
        - [2023.6, -23.5]
        - [2023.8, -17.5]
        - [2024.0, -11.0]
        - [2024.2, -4.4]
        - [2024.4, 1.8]
        - [2024.6, 7.6]
        - [2024.8, 12.9]
        - [2025.0, 17.5]
        - [2025.2, 21.2]
        - [2025.4, 24.0]
        - [2025.6, 25.5]
        - [2025.8, 25.4]
        - [2026.0, 23.4]
        - [2026.2, 19.0]
        - [2026.4, 11.9]
        - [2026.6, 2.2]
        - [2026.8, -8.9]
        - [2027.0, -19.5]
        - [2027.2, -27.2]
        - [2027.4, -30.9]
        - [2027.6, -30.4]
        - [2027.8, -27.0]
        - [2028.0, -21.7]
        - [2028.2, -15.5]
        - [2028.4, -9.0]
        - [2028.6, -2.5]
        - [2028.8, 3.6]
        - [2029.0, 9.3]
evidence:
  - label: "Period, joint fit"
    value: "4.34 years (4.27 to 4.40); entry 4.28 to 4.36"
  - label: "Mass, for a star of 0.73 suns"
    value: "1.34 Jupiters (1.20 to 1.51); entry 1.2 to 1.5"
  - label: "Speeds alone"
    value: "chi2 360 constant, 34 with a 4.32-year circle; 0 of 4000 shuffles as good"
  - label: "Gaia with the period of the speeds"
    value: "chi2 157 straight, 59 with the orbit; best of 3000 shuffles gains 38"
  - label: "Direction, sky against speeds"
    value: "6 degrees apart (−11 to +23)"
  - label: "Activity signs that follow the speeds"
    value: "none of 4"
  - label: "Speeds of 2022 to 2025 from the older ones"
    value: "chi2 20 for 6 points; constant speed 174"
---

## Findings

**The candidate holds.** The entry reports a giant planet with a 4.3-year orbit around HIP 7743. It says that one team ran every fit, and that nobody else had checked the result. It also gives no code. We started again from the public HARPS spectra and the Gaia DR4 visits, with our own code for every step.

| Quantity | Entry | Our result (95% range) |
|---|---|---|
| Period (years) | 4.28 to 4.36 | 4.34 (4.27 to 4.40) |
| Mass (Jupiters, star of 0.73 suns) | 1.2 to 1.5 | 1.34 (1.20 to 1.51) |
| Tilt (degrees) | 59 to 74 | 74 (64 to 84) |
| Size of orbit, speeds against Gaia | 1.08 (0.90 to 1.37) | 1.16 (0.87 to 1.75) |

The entry gives 90% ranges. The orbit is slightly oval: eccentricity 0.16 (0.05 to 0.27). The star swings by 28 m/s to each side.

**1. The speeds alone find the period.** We measured 22 speeds from 2004 to 2025. A constant speed gives chi2 360. A circle of 4.32 years gives 34. The next best period (0.43 years) gives 110. We shuffled the speeds 4000 times and searched all periods above half a year. The best shuffled set gives 61, so none comes near.

**2. Gaia sees the same orbit.** We fixed the period, the shape and the clock from the speeds, and fitted only the orbit's size and direction on the sky.

| Gaia path (86 visits) | chi2 |
|---|---|
| Straight line | 157 |
| **Orbit with the period of the speeds** | **59** |
| Best of 3000 shuffles of the visits | gain 38, against a real gain of 99 |

**3. The two also agree in direction.** An orbit seen in speeds and on the sky must point the same way in both. We turned one against the other. The best agreement is at 6 degrees, with a 95% range of −11 to +23. A turn by 45 degrees makes chi2 worse by about 17 to 22, and a turn by 90 degrees by 70. A turn by 180 degrees cannot be told apart from no turn, because Gaia does not see which side is nearer. The entry does not show this test.

## The August 2004 spectrum

The entry dropped one spectrum from August 2004 as unusable. We could measure it (signal to noise 33), and we kept it. It is our worst point: it lies 9 m/s below the final orbit. If we leave it out and predict it, the miss is 12 m/s, or about 2.8 times the error. Without it the orbit is the same (period 4.31 years, eccentricity 0.17). So the entry's choice does not matter for the result.

## How we did it

**Speeds.** We cut each spectrum into pieces of 25 Å and compared each piece with a mean spectrum of the star. This mean never contains the exposure that we measure. We left out the strongest bands of the Earth's air. We added 4 m/s to each error for noise of the star, as the entry did. HARPS got new fibres in 2015, so the speeds before and after have separate zero points.

**Joint orbit.** One orbit was fitted to 22 speeds and 86 Gaia visits. The total chi2 is 83.

## Controls

**Is it activity of the star?** Spots or a magnetic cycle can change the lines and fake a speed. We measured the calcium lines, H-alpha, and the width and depth of iron lines in the same spectra. None follows the speeds (chance 43% or more for each). Blue and red light give the same swing (slope 1.04). Spots would normally give more in blue light.

**Can the old speeds predict the new ones?** We fitted only the speeds up to 2021 and predicted the six from 2022 to 2025. The forecast gives chi2 20 for six points. A constant speed gives 174. The two speeds of October 2022 are 11 and 15 m/s lower than the forecast. The entry saw this too.

## Limits

- We used the same spectra and the same Gaia visits as the entry. The method is new, the data are not.
- Gaia alone cannot fix the period. It covers 5 years, and periods from 4 to 12 years fit it almost equally well. The period comes from the speeds.
- The star is a little noisier than its errors. Two speeds from September 2025, 13 days apart, differ by 16 m/s in our data too.
- The mass range does not include the error of the star's own mass. An error of 5% there changes the planet by about 3%.
- We added 0.03 mas to the Gaia errors.

## Next steps

- Four more HARPS spectra from September 2026 exist, but they stay private until September 2027. We did not use them. Our orbit predicts −3 m/s (68% range −7 to +1) for them, against the star's mean.
- The next deep low is in the middle of 2027, at −30 m/s (−33 to −26). Speeds in 2027 would be the best test.
