---
parent: an-cam-third-star
id: gaia-acceleration-and-harvard-plates
title: "AN Cam: Gaia sees the pull of the third star, and Harvard plates show the orbit turning since 1906"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "Gaia DR4 lists a sideways pull on AN Cam that the entry does not mention. My fit to eclipse times alone forecasts its size: 0.63 +- 0.03; Gaia has 0.60 mas/yr2. With Gaia, the third star has 0.66 Msun and a 15.2-year orbit. Old plates show the pair's orbit turning."
reproduce:
  command: cd findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates && sh run.sh
  files:
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/run.sh
      label: "Runs everything but the scan"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/orbit.c
      label: "Three-body motion"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/an.py
      label: "Data and model"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/lm.py
      label: "Least squares"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/scan.py
      label: "Search from random starting points"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/scan_times.txt
      label: "Solutions from eclipse times alone"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/scan_gaia.txt
      label: "Solutions with Gaia"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/runs.py
      label: "Fits, controls and refits with noise"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/runs.txt
      label: "Output of runs.py"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/runs.json
      label: "All solutions"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/old.py
      label: "Old eclipse times, geometry, forecast"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/old.txt
      label: "Output of old.py"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/plates.py
      label: "Eclipse times from Harvard plates"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/plate_times.txt
      label: "Output of plates.py"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/plate_times.csv
      label: "Eclipse times by era"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/plates.csv
      label: "Harvard plate readings"
    - path: findings/followups/an-cam-third-star/code/gaia-acceleration-and-harvard-plates/eclipse_times.csv
      label: "TESS eclipse times of the entry"
  data_inputs: "Eclipse times of the entry; Gaia DR4 nss_acceleration_astro and nss_two_body_orbit; Southworth 2021 (arXiv:2103.03644) for masses, shape and old eclipse times; Harvard plates, DASCH DR7"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Minutes late against the steady clock of Southworth 2021"
  series:
    - label: "Main eclipse, three-star model"
      color: "#dc2626"
      style: line
      points:
        - [1890.0, 108.8]
        - [1892.0, 106.2]
        - [1894.0, 98.4]
        - [1896.0, 87.2]
        - [1898.0, 77.0]
        - [1900.0, 79.7]
        - [1902.0, 81.3]
        - [1904.0, 97.2]
        - [1906.0, 98.8]
        - [1908.0, 93.8]
        - [1910.0, 84.4]
        - [1912.0, 72.5]
        - [1914.0, 67.5]
        - [1916.0, 60.5]
        - [1918.0, 80.8]
        - [1920.0, 89.3]
        - [1922.0, 87.7]
        - [1924.0, 80.7]
        - [1926.0, 69.9]
        - [1928.0, 58.7]
        - [1930.0, 61.4]
        - [1932.0, 57.1]
        - [1934.0, 76.5]
        - [1936.0, 79.8]
        - [1938.0, 75.7]
        - [1940.0, 66.9]
        - [1942.0, 55.2]
        - [1944.0, 47.4]
        - [1946.0, 44.5]
        - [1948.0, 58.1]
        - [1950.0, 69.4]
        - [1952.0, 69.1]
        - [1954.0, 62.9]
        - [1956.0, 52.6]
        - [1958.0, 40.8]
        - [1960.0, 40.8]
        - [1962.0, 33.3]
        - [1964.0, 55.3]
        - [1966.0, 60.5]
        - [1968.0, 57.4]
        - [1970.0, 49.3]
        - [1972.0, 37.9]
        - [1974.0, 28.2]
        - [1976.0, 30.0]
        - [1978.0, 34.6]
        - [1980.0, 49.2]
        - [1982.0, 50.3]
        - [1984.0, 44.9]
        - [1986.0, 35.2]
        - [1988.0, 23.3]
        - [1990.0, 19.7]
        - [1992.0, 11.8]
        - [1994.0, 33.5]
        - [1996.0, 41.0]
        - [1998.0, 39.0]
        - [2000.0, 31.6]
        - [2002.0, 20.6]
        - [2004.0, 9.7]
        - [2006.0, 13.0]
        - [2008.0, 10.5]
        - [2010.0, 28.7]
        - [2012.0, 31.3]
        - [2014.0, 26.8]
        - [2016.0, 17.7]
        - [2018.0, 5.9]
        - [2020.0, -0.8]
        - [2022.0, -5.7]
        - [2024.0, 11.1]
        - [2026.0, 15.6]
        - [2028.0, 15.6]
    - label: "Second eclipse, three-star model"
      color: "#2563eb"
      style: line
      points:
        - [1890.0, -86.0]
        - [1892.0, -88.5]
        - [1894.0, -92.7]
        - [1896.0, -97.5]
        - [1898.0, -100.3]
        - [1900.0, -117.2]
        - [1902.0, -78.6]
        - [1904.0, -72.6]
        - [1906.0, -73.8]
        - [1908.0, -77.1]
        - [1910.0, -81.8]
        - [1912.0, -86.1]
        - [1914.0, -89.2]
        - [1916.0, -93.9]
        - [1918.0, -60.7]
        - [1920.0, -59.9]
        - [1922.0, -62.0]
        - [1924.0, -66.0]
        - [1926.0, -70.8]
        - [1928.0, -74.0]
        - [1930.0, -85.9]
        - [1932.0, -57.5]
        - [1934.0, -46.7]
        - [1936.0, -47.5]
        - [1938.0, -50.5]
        - [1940.0, -55.0]
        - [1942.0, -59.6]
        - [1944.0, -62.0]
        - [1946.0, -77.2]
        - [1948.0, -36.0]
        - [1950.0, -33.8]
        - [1952.0, -35.5]
        - [1954.0, -39.2]
        - [1956.0, -44.1]
        - [1958.0, -47.7]
        - [1960.0, -54.6]
        - [1962.0, -39.6]
        - [1964.0, -21.0]
        - [1966.0, -21.3]
        - [1968.0, -23.9]
        - [1970.0, -28.2]
        - [1972.0, -33.0]
        - [1974.0, -35.5]
        - [1976.0, -53.6]
        - [1978.0, -12.3]
        - [1980.0, -7.7]
        - [1982.0, -9.2]
        - [1984.0, -12.6]
        - [1986.0, -17.3]
        - [1988.0, -21.4]
        - [1990.0, -25.2]
        - [1992.0, -24.6]
        - [1994.0, 4.5]
        - [1996.0, 4.9]
        - [1998.0, 2.6]
        - [2000.0, -1.5]
        - [2002.0, -6.3]
        - [2004.0, -9.2]
        - [2006.0, -23.5]
        - [2008.0, 9.6]
        - [2010.0, 18.1]
        - [2012.0, 17.1]
        - [2014.0, 14.0]
        - [2016.0, 9.4]
        - [2018.0, 5.0]
        - [2020.0, 2.5]
        - [2022.0, -9.6]
        - [2024.0, 29.4]
        - [2026.0, 30.7]
        - [2028.0, 30.7]
    - label: "Main eclipse, Harvard plates"
      color: "#f59e0b"
      style: points
      points:
        - [1906.4, 69.0, 29.0]
        - [1927.2, 34.0, 14.0]
        - [1948.7, 7.0, 36.0]
    - label: "Second eclipse, Harvard plates"
      color: "#16a34a"
      style: points
      points:
        - [1906.2, -132.0, 22.0]
        - [1927.3, -116.0, 14.0]
        - [1939.5, -83.0, 14.0]
        - [1946.6, -118.0, 36.0]
        - [1975.3, -44.0, 14.0]
evidence:
  - label: "Sideways acceleration, forecast from eclipse times"
    value: "0.63 +- 0.03 mas/yr2 (Gaia DR4: 0.604)"
  - label: "Its change per year, forecast"
    value: "0.22 +- 0.03 mas/yr3 (Gaia DR4: 0.201)"
  - label: "Third star, with Gaia"
    value: "0.66 +- 0.02 Msun, 15.2 +- 0.15 years, e 0.43"
  - label: "Tilt between the two orbits"
    value: "34 +- 1 degrees"
  - label: "Change of the gap between eclipses, 1906 to today"
    value: "201 +- 36 minutes (three-star model: 172)"
  - label: "Second eclipse of 17 January 2027"
    value: "17:11.5 UTC +- 0.5 min (entry: 17:10 to 17:14)"
---

The entry says that the eclipses of AN Cam come early and late because a third star pulls on the pair. It rests on TESS eclipse times and one change of speed. I found two more data sets that can test this: the motion on the sky from Gaia DR4, and Harvard plates from 1890 to 1989.

## Findings

**Gaia sees the pull.** Gaia DR4 has a solution for this star with acceleration (type JerkColour, significance 129). The entry does not mention it. The path of the pair on the sky bends, and the bend itself changes. I fitted my own three-star model to the 22 TESS eclipse times of the entry, without Gaia. Then I computed what Gaia should see.

| | Forecast from eclipse times | Gaia DR4 |
|---|---|---|
| Acceleration | 0.63 +- 0.03 mas/yr2 | 0.604 +- 0.005 |
| Change of the acceleration | 0.22 +- 0.03 mas/yr3 | 0.201 +- 0.011 |
| Angle between the two | 26 +- 2 degrees, either side | 27 degrees |
| Speed of the pair, 2014 to 2020 minus about 1979 | -3.7 +- 1.0 km/s | -5.1 (with the old velocities) |

Eclipse times cannot tell north from east, or left from right. All the rest had to match, and it does. This is strong evidence that the third star is real.

**With Gaia, the orbit is much better known.** Random starting points give one solution, and its mirror description.

| Third star | Eclipse times and Gaia | Entry |
|---|---|---|
| Mass | 0.66 +- 0.02 Msun | 0.56 to 0.72 Msun |
| Period | 15.2 +- 0.15 years | 14 to 22 years |
| Shape of the orbit | e = 0.43 +- 0.01 | not given |
| Tilt against the pair's orbit | 34 +- 1 degrees | not given |

The orbit is about 9 au wide, or 29 mas on the sky.

**The Harvard plates show the orbit turning.** A tilted third star also turns the long axis of the pair's orbit slowly. Then the main eclipse runs late and the second one early, as we look back in time. I used 4,536 plates and fitted the eclipse times era by era.

| Mean year | Change of the gap between main and second eclipse, against today | Three-star model |
|---|---|---|
| 1906 | -201 +- 36 min | -172 min |
| 1927 | -150 +- 19 min | -135 min |
| 1948 | -125 +- 50 min | -124 min |

The model was not fitted to the plates. A steady clock needs zero in each row. For all eight good plate values, a steady clock gives chi2 104, even with its own best period. The three-star model gives 24.

**Four old times that did not fit now fit.** Southworth (2021) could not fit the older published times with a steady clock. With the third star, the four times from 2009 to 2014 are 1 to 6 minutes from the forecast. A main eclipse of 2000 is 12 minutes off, against 42 minutes in that paper. Four others (1930, 1982, 1983 and one of 2000) are still off by 1.6 to 6 hours, so these four are probably poor measurements.

**Forecast for early 2027** (UTC, seen from central Europe):

| Eclipse | Middle | Entry |
|---|---|---|
| Main, 1 January | 08:16.0 +- 0.6 min | 08:15.3 |
| Second, 17 January | 17:11.5 +- 0.5 min | 17:10.9 |
| Main, 22 January | 08:14.6 +- 0.6 min | 08:13.9 |
| Second, 7 February | 17:10.5 +- 0.5 min | 17:09.9 |

Without a third star the entry expects 17:28 on 17 January.

## Controls

- **False Gaia signals.** I gave the fit wrong Gaia values and started from three solutions each time. The true values give chi2 0.6. Half the acceleration gives 55, and 1.5 times gives 122. A reversed change gives 192, and one turned by 90 degrees gives 17 or 107. So the eclipse times do not fit just any acceleration.
- **Eclipses left out.** The fit to 22 times forecasts the two eclipses of late 2024 to about 44 +- 28 and 7 +- 20 seconds.
- **Moved clocks on the plates.** For the eight good plate values, the true clock improves chi2 by 20 to 258. The best of 60 moved clocks gains 2 to 8. I dropped two values of the main eclipse (1938 and 1987) because their signal is too weak.

## Limits

- The plates also show a shift that is the same for both eclipses: the model is about 30 to 60 minutes late in the first half of the century. A change of 1.3 seconds in the mean period removes it (chi2 falls from 24 to 3.5 for eight values). I do not know the cause. It is more than my refits allow.
- The fit has very small chi2 because the entry's timing errors look too large. The real scatter is about 4 seconds.
- I did not work from the single Gaia measurements. I computed the path of the pair over the Gaia years and fitted it as Gaia does, with even sampling. I doubled the Gaia errors for this.
- The masses of the pair are fixed at 1.380 and 1.402 Msun. I left out effects of relativity and tides, which are small here.
- I tested only one more star, not two.

## Next steps

- Observe the second eclipse of 17 January 2027. The two ideas differ by 17 minutes.
- Look for the third star with an interferometer or a large telescope. It should be roughly 20 to 40 mas away.
- Add the Gaia acceleration to the entry.
