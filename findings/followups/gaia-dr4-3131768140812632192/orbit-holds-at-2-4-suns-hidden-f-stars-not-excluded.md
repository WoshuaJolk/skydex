---
parent: gaia-dr4-3131768140812632192
id: orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded
title: "The orbit holds with a 2.4-sun companion; two hidden F stars are still not excluded"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We fitted the raw Gaia data again with a re-measured 2012 speed. The companion has 2.36 suns (2.17 to 2.59) if dark, less than the 2.76 of the entry. Two F stars fit slightly better, and the LAMOST spectrum cannot settle it."
reproduce:
  command: cd findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/quad.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/lit.py
      label: "Helper: companions that shine"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/fit1.py
      label: "First fit, Gaia only"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/fit1.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/plate.py
      label: "LAMOST speeds of the plate against Gaia"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/plate.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/getlam.py
      label: "Fetches spectra of the plate"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/getg.py
      label: "Fetches spectra of like giants and F dwarfs"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/lamrv.py
      label: "Speed of 2012, nebula lines left out"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/speed2012.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/orb.py
      label: "Orbit, kinds of companion, light ratio"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/orb.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/plant.py
      label: "All orbits that fit, planted orbits"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/plant.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/last.py
      label: "One normal star, mass shares, speeds to come, plot"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/last.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/blue.py
      label: "F-star light in the blue, window by window"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/blue.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/break.py
      label: "Blue test against giants of the same plate"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/break.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/platecorr.py
      label: "Same, with temperature, gravity and metals taken out"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/platecorr.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/curve.csv
      label: "Curve of the plot"
    - path: findings/followups/gaia-dr4-3131768140812632192/code/orbit-holds-at-2-4-suns-hidden-f-stars-not-excluded/speeds.csv
      label: "Speeds of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds and source table; LAMOST DR7 low-resolution spectra and catalogues; Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Speed (km/s)"
  series:
    - label: "Speeds: Gaia, and LAMOST 2012"
      color: "#2855A7"
      style: points
      points:
        - [2014.708, 60.78]
        - [2015.147, 70.53]
        - [2015.147, 67.65]
        - [2015.212, 69.83]
        - [2015.688, 68.53]
        - [2015.759, 67.54]
        - [2016.857, 59.55]
        - [2017.203, 58.77]
        - [2017.616, 57.25]
        - [2017.616, 51.87]
        - [2017.633, 58.95]
        - [2017.745, 51.89]
        - [2017.844, 54.43]
        - [2017.844, 52.49]
        - [2018.108, 52.38]
        - [2018.108, 51.35]
        - [2018.109, 51.93]
        - [2018.109, 49.72]
        - [2018.11, 50.3]
        - [2018.12, 51.16]
        - [2018.12, 47.54]
        - [2018.121, 48.02]
        - [2018.121, 51.02]
        - [2018.366, 47.07]
        - [2018.366, 46.21]
        - [2018.635, 46.71]
        - [2018.679, 46.76]
        - [2019.123, 39.85]
        - [2019.632, 41.89]
        - [2019.774, 38.16]
        - [2012.152, 46.6]
    - label: "Middle of the orbits that fit"
      color: "#C2410C"
      style: line
      points:
        - [2011.6, 49.32]
        - [2011.7, 48.55]
        - [2011.8, 47.77]
        - [2011.9, 47.02]
        - [2012.0, 46.33]
        - [2012.1, 45.57]
        - [2012.2, 44.87]
        - [2012.3, 44.21]
        - [2012.4, 43.57]
        - [2012.5, 42.89]
        - [2012.6, 42.23]
        - [2012.7, 41.55]
        - [2012.8, 40.94]
        - [2012.9, 40.46]
        - [2013.0, 40.05]
        - [2013.1, 39.72]
        - [2013.2, 39.52]
        - [2013.3, 39.44]
        - [2013.4, 39.42]
        - [2013.5, 39.61]
        - [2013.6, 40.33]
        - [2013.7, 41.57]
        - [2013.8, 43.31]
        - [2013.9, 45.24]
        - [2014.0, 47.71]
        - [2014.1, 50.46]
        - [2014.2, 53.45]
        - [2014.3, 56.54]
        - [2014.4, 59.46]
        - [2014.5, 61.96]
        - [2014.6, 64.03]
        - [2014.7, 65.74]
        - [2014.8, 67.07]
        - [2014.9, 68.06]
        - [2015.0, 68.68]
        - [2015.1, 68.98]
        - [2015.2, 69.09]
        - [2015.3, 69.04]
        - [2015.4, 68.86]
        - [2015.5, 68.56]
        - [2015.6, 68.17]
        - [2015.7, 67.71]
        - [2015.8, 67.18]
        - [2015.9, 66.59]
        - [2016.0, 65.98]
        - [2016.1, 65.32]
        - [2016.2, 64.65]
        - [2016.3, 63.96]
        - [2016.4, 63.27]
        - [2016.5, 62.56]
        - [2016.6, 61.83]
        - [2016.7, 61.11]
        - [2016.8, 60.38]
        - [2016.9, 59.65]
        - [2017.0, 58.91]
        - [2017.1, 58.18]
        - [2017.2, 57.43]
        - [2017.3, 56.69]
        - [2017.4, 55.94]
        - [2017.5, 55.18]
        - [2017.6, 54.43]
        - [2017.7, 53.67]
        - [2017.8, 52.91]
        - [2017.9, 52.14]
        - [2018.0, 51.38]
        - [2018.1, 50.61]
        - [2018.2, 49.84]
        - [2018.3, 49.07]
        - [2018.4, 48.29]
        - [2018.5, 47.52]
        - [2018.6, 46.75]
        - [2018.7, 45.98]
        - [2018.8, 45.2]
        - [2018.9, 44.43]
        - [2019.0, 43.7]
        - [2019.1, 42.97]
        - [2019.2, 42.25]
        - [2019.3, 41.56]
        - [2019.4, 40.91]
        - [2019.5, 40.33]
        - [2019.6, 39.8]
        - [2019.7, 39.35]
        - [2019.8, 39.02]
        - [2019.9, 38.86]
        - [2020.0, 38.91]
        - [2020.1, 39.23]
        - [2020.2, 39.78]
        - [2020.3, 40.62]
        - [2020.4, 42.04]
        - [2020.5, 43.84]
        - [2020.6, 46.04]
        - [2020.7, 48.6]
        - [2020.8, 51.44]
        - [2020.9, 54.46]
        - [2021.0, 57.42]
        - [2021.1, 60.22]
        - [2021.2, 62.57]
        - [2021.3, 64.54]
        - [2021.4, 66.14]
        - [2021.5, 67.36]
        - [2021.6, 68.1]
        - [2021.7, 68.35]
        - [2021.8, 68.48]
        - [2021.9, 68.53]
        - [2022.0, 68.46]
        - [2022.1, 68.3]
        - [2022.2, 67.98]
        - [2022.3, 67.61]
        - [2022.4, 67.12]
        - [2022.5, 66.55]
        - [2022.6, 65.95]
        - [2022.7, 65.35]
        - [2022.8, 64.7]
        - [2022.9, 64.08]
        - [2023.0, 63.51]
        - [2023.1, 62.84]
        - [2023.2, 62.19]
        - [2023.3, 61.53]
        - [2023.4, 60.85]
        - [2023.5, 60.12]
        - [2023.6, 59.4]
        - [2023.7, 58.67]
        - [2023.8, 57.93]
        - [2023.9, 57.18]
        - [2024.0, 56.46]
        - [2024.1, 55.69]
        - [2024.2, 54.94]
        - [2024.3, 54.19]
        - [2024.4, 53.44]
        - [2024.5, 52.69]
        - [2024.6, 51.93]
        - [2024.7, 51.18]
        - [2024.8, 50.41]
        - [2024.9, 49.65]
        - [2025.0, 48.88]
        - [2025.1, 48.1]
        - [2025.2, 47.33]
        - [2025.3, 46.61]
        - [2025.4, 45.84]
        - [2025.5, 45.08]
        - [2025.6, 44.32]
        - [2025.7, 43.56]
        - [2025.8, 42.83]
        - [2025.9, 42.15]
        - [2026.0, 41.49]
        - [2026.1, 40.85]
        - [2026.2, 40.31]
        - [2026.3, 39.93]
        - [2026.4, 39.73]
        - [2026.5, 39.72]
        - [2026.6, 39.88]
        - [2026.7, 40.0]
        - [2026.8, 40.39]
        - [2026.9, 41.06]
        - [2027.0, 42.25]
        - [2027.1, 44.12]
        - [2027.2, 46.29]
        - [2027.3, 48.06]
        - [2027.4, 50.42]
        - [2027.5, 52.56]
        - [2027.6, 55.2]
        - [2027.7, 58.12]
        - [2027.8, 60.75]
        - [2027.9, 63.15]
        - [2028.0, 65.09]
        - [2028.1, 66.27]
        - [2028.2, 66.8]
        - [2028.3, 67.37]
        - [2028.4, 67.54]
        - [2028.5, 67.79]
        - [2028.6, 67.56]
        - [2028.7, 67.43]
        - [2028.8, 67.31]
        - [2028.9, 66.97]
        - [2029.0, 66.58]
    - label: "Low edge (68%)"
      color: "#9CA3AF"
      style: line
      points:
        - [2011.6, 45.48]
        - [2011.7, 44.87]
        - [2011.8, 44.26]
        - [2011.9, 43.74]
        - [2012.0, 43.36]
        - [2012.1, 42.87]
        - [2012.2, 42.46]
        - [2012.3, 41.91]
        - [2012.4, 41.34]
        - [2012.5, 40.86]
        - [2012.6, 40.34]
        - [2012.7, 39.95]
        - [2012.8, 39.59]
        - [2012.9, 39.21]
        - [2013.0, 38.94]
        - [2013.1, 38.71]
        - [2013.2, 38.56]
        - [2013.3, 38.4]
        - [2013.4, 38.38]
        - [2013.5, 38.47]
        - [2013.6, 38.57]
        - [2013.7, 38.98]
        - [2013.8, 39.83]
        - [2013.9, 41.14]
        - [2014.0, 43.08]
        - [2014.1, 45.51]
        - [2014.2, 48.51]
        - [2014.3, 52.04]
        - [2014.4, 55.53]
        - [2014.5, 58.91]
        - [2014.6, 61.76]
        - [2014.7, 64.11]
        - [2014.8, 65.88]
        - [2014.9, 67.08]
        - [2015.0, 67.85]
        - [2015.1, 68.29]
        - [2015.2, 68.46]
        - [2015.3, 68.48]
        - [2015.4, 68.35]
        - [2015.5, 68.09]
        - [2015.6, 67.72]
        - [2015.7, 67.28]
        - [2015.8, 66.76]
        - [2015.9, 66.19]
        - [2016.0, 65.6]
        - [2016.1, 64.96]
        - [2016.2, 64.31]
        - [2016.3, 63.64]
        - [2016.4, 62.95]
        - [2016.5, 62.25]
        - [2016.6, 61.54]
        - [2016.7, 60.81]
        - [2016.8, 60.09]
        - [2016.9, 59.38]
        - [2017.0, 58.66]
        - [2017.1, 57.95]
        - [2017.2, 57.23]
        - [2017.3, 56.5]
        - [2017.4, 55.78]
        - [2017.5, 55.04]
        - [2017.6, 54.3]
        - [2017.7, 53.56]
        - [2017.8, 52.81]
        - [2017.9, 52.05]
        - [2018.0, 51.27]
        - [2018.1, 50.5]
        - [2018.2, 49.72]
        - [2018.3, 48.94]
        - [2018.4, 48.14]
        - [2018.5, 47.34]
        - [2018.6, 46.54]
        - [2018.7, 45.76]
        - [2018.8, 44.96]
        - [2018.9, 44.18]
        - [2019.0, 43.4]
        - [2019.1, 42.64]
        - [2019.2, 41.87]
        - [2019.3, 41.13]
        - [2019.4, 40.41]
        - [2019.5, 39.73]
        - [2019.6, 39.12]
        - [2019.7, 38.63]
        - [2019.8, 38.26]
        - [2019.9, 38.06]
        - [2020.0, 38.11]
        - [2020.1, 38.37]
        - [2020.2, 38.89]
        - [2020.3, 39.56]
        - [2020.4, 40.22]
        - [2020.5, 41.21]
        - [2020.6, 42.59]
        - [2020.7, 44.13]
        - [2020.8, 45.88]
        - [2020.9, 47.99]
        - [2021.0, 50.19]
        - [2021.1, 52.56]
        - [2021.2, 55.03]
        - [2021.3, 57.2]
        - [2021.4, 59.3]
        - [2021.5, 61.45]
        - [2021.6, 63.29]
        - [2021.7, 64.8]
        - [2021.8, 65.97]
        - [2021.9, 66.63]
        - [2022.0, 66.53]
        - [2022.1, 66.39]
        - [2022.2, 65.89]
        - [2022.3, 65.33]
        - [2022.4, 64.7]
        - [2022.5, 64.16]
        - [2022.6, 63.49]
        - [2022.7, 62.99]
        - [2022.8, 62.44]
        - [2022.9, 61.91]
        - [2023.0, 61.35]
        - [2023.1, 60.7]
        - [2023.2, 60.18]
        - [2023.3, 59.48]
        - [2023.4, 58.74]
        - [2023.5, 57.99]
        - [2023.6, 57.29]
        - [2023.7, 56.55]
        - [2023.8, 55.8]
        - [2023.9, 55.06]
        - [2024.0, 54.33]
        - [2024.1, 53.6]
        - [2024.2, 52.86]
        - [2024.3, 52.11]
        - [2024.4, 51.35]
        - [2024.5, 50.58]
        - [2024.6, 49.81]
        - [2024.7, 49.05]
        - [2024.8, 48.3]
        - [2024.9, 47.54]
        - [2025.0, 46.76]
        - [2025.1, 45.97]
        - [2025.2, 45.21]
        - [2025.3, 44.41]
        - [2025.4, 43.67]
        - [2025.5, 42.88]
        - [2025.6, 42.14]
        - [2025.7, 41.39]
        - [2025.8, 40.72]
        - [2025.9, 40.05]
        - [2026.0, 39.48]
        - [2026.1, 39.05]
        - [2026.2, 38.84]
        - [2026.3, 38.63]
        - [2026.4, 38.55]
        - [2026.5, 38.54]
        - [2026.6, 38.52]
        - [2026.7, 38.63]
        - [2026.8, 38.88]
        - [2026.9, 39.08]
        - [2027.0, 39.45]
        - [2027.1, 39.76]
        - [2027.2, 40.15]
        - [2027.3, 40.85]
        - [2027.4, 41.8]
        - [2027.5, 42.63]
        - [2027.6, 43.93]
        - [2027.7, 44.7]
        - [2027.8, 45.57]
        - [2027.9, 46.87]
        - [2028.0, 47.95]
        - [2028.1, 49.34]
        - [2028.2, 51.39]
        - [2028.3, 53.68]
        - [2028.4, 55.95]
        - [2028.5, 58.24]
        - [2028.6, 60.33]
        - [2028.7, 61.56]
        - [2028.8, 61.62]
        - [2028.9, 61.46]
        - [2029.0, 61.35]
    - label: "High edge (68%)"
      color: "#9CA3AF"
      style: line
      points:
        - [2011.6, 51.38]
        - [2011.7, 50.62]
        - [2011.8, 49.85]
        - [2011.9, 49.09]
        - [2012.0, 48.39]
        - [2012.1, 47.69]
        - [2012.2, 47.02]
        - [2012.3, 46.39]
        - [2012.4, 45.76]
        - [2012.5, 45.22]
        - [2012.6, 44.59]
        - [2012.7, 44.01]
        - [2012.8, 43.38]
        - [2012.9, 42.73]
        - [2013.0, 42.0]
        - [2013.1, 41.53]
        - [2013.2, 41.26]
        - [2013.3, 41.7]
        - [2013.4, 42.65]
        - [2013.5, 43.93]
        - [2013.6, 45.6]
        - [2013.7, 47.48]
        - [2013.8, 49.53]
        - [2013.9, 52.02]
        - [2014.0, 54.36]
        - [2014.1, 56.5]
        - [2014.2, 58.72]
        - [2014.3, 60.9]
        - [2014.4, 62.9]
        - [2014.5, 64.74]
        - [2014.6, 66.11]
        - [2014.7, 67.27]
        - [2014.8, 68.18]
        - [2014.9, 68.77]
        - [2015.0, 69.36]
        - [2015.1, 69.74]
        - [2015.2, 69.84]
        - [2015.3, 69.74]
        - [2015.4, 69.5]
        - [2015.5, 69.11]
        - [2015.6, 68.63]
        - [2015.7, 68.09]
        - [2015.8, 67.53]
        - [2015.9, 67.02]
        - [2016.0, 66.4]
        - [2016.1, 65.75]
        - [2016.2, 65.07]
        - [2016.3, 64.37]
        - [2016.4, 63.68]
        - [2016.5, 62.95]
        - [2016.6, 62.22]
        - [2016.7, 61.49]
        - [2016.8, 60.74]
        - [2016.9, 59.98]
        - [2017.0, 59.22]
        - [2017.1, 58.47]
        - [2017.2, 57.71]
        - [2017.3, 56.94]
        - [2017.4, 56.16]
        - [2017.5, 55.38]
        - [2017.6, 54.6]
        - [2017.7, 53.8]
        - [2017.8, 53.02]
        - [2017.9, 52.24]
        - [2018.0, 51.48]
        - [2018.1, 50.71]
        - [2018.2, 49.95]
        - [2018.3, 49.19]
        - [2018.4, 48.44]
        - [2018.5, 47.69]
        - [2018.6, 46.93]
        - [2018.7, 46.18]
        - [2018.8, 45.44]
        - [2018.9, 44.72]
        - [2019.0, 44.02]
        - [2019.1, 43.35]
        - [2019.2, 42.69]
        - [2019.3, 42.12]
        - [2019.4, 41.59]
        - [2019.5, 41.1]
        - [2019.6, 40.67]
        - [2019.7, 40.34]
        - [2019.8, 40.1]
        - [2019.9, 39.95]
        - [2020.0, 39.96]
        - [2020.1, 40.1]
        - [2020.2, 40.83]
        - [2020.3, 42.08]
        - [2020.4, 43.84]
        - [2020.5, 46.22]
        - [2020.6, 49.29]
        - [2020.7, 52.6]
        - [2020.8, 56.14]
        - [2020.9, 59.4]
        - [2021.0, 62.19]
        - [2021.1, 64.59]
        - [2021.2, 66.52]
        - [2021.3, 67.76]
        - [2021.4, 68.64]
        - [2021.5, 69.03]
        - [2021.6, 69.29]
        - [2021.7, 69.45]
        - [2021.8, 69.47]
        - [2021.9, 69.36]
        - [2022.0, 69.26]
        - [2022.1, 69.08]
        - [2022.2, 68.87]
        - [2022.3, 68.65]
        - [2022.4, 68.44]
        - [2022.5, 68.18]
        - [2022.6, 67.82]
        - [2022.7, 67.36]
        - [2022.8, 66.89]
        - [2022.9, 66.42]
        - [2023.0, 66.0]
        - [2023.1, 65.49]
        - [2023.2, 65.02]
        - [2023.3, 64.78]
        - [2023.4, 64.28]
        - [2023.5, 63.88]
        - [2023.6, 63.31]
        - [2023.7, 62.66]
        - [2023.8, 61.96]
        - [2023.9, 61.24]
        - [2024.0, 60.49]
        - [2024.1, 59.7]
        - [2024.2, 58.94]
        - [2024.3, 58.16]
        - [2024.4, 57.38]
        - [2024.5, 56.61]
        - [2024.6, 55.83]
        - [2024.7, 55.04]
        - [2024.8, 54.27]
        - [2024.9, 53.47]
        - [2025.0, 52.7]
        - [2025.1, 51.92]
        - [2025.2, 51.14]
        - [2025.3, 50.35]
        - [2025.4, 49.57]
        - [2025.5, 48.78]
        - [2025.6, 47.99]
        - [2025.7, 47.21]
        - [2025.8, 46.43]
        - [2025.9, 45.65]
        - [2026.0, 44.9]
        - [2026.1, 44.26]
        - [2026.2, 43.53]
        - [2026.3, 42.89]
        - [2026.4, 42.77]
        - [2026.5, 43.17]
        - [2026.6, 44.36]
        - [2026.7, 46.17]
        - [2026.8, 47.83]
        - [2026.9, 50.03]
        - [2027.0, 51.86]
        - [2027.1, 54.15]
        - [2027.2, 56.53]
        - [2027.3, 59.27]
        - [2027.4, 62.3]
        - [2027.5, 64.76]
        - [2027.6, 66.45]
        - [2027.7, 67.62]
        - [2027.8, 68.1]
        - [2027.9, 68.34]
        - [2028.0, 68.67]
        - [2028.1, 68.92]
        - [2028.2, 69.14]
        - [2028.3, 69.15]
        - [2028.4, 69.14]
        - [2028.5, 69.12]
        - [2028.6, 69.08]
        - [2028.7, 68.95]
        - [2028.8, 68.76]
        - [2028.9, 68.66]
        - [2029.0, 68.52]
evidence:
  - label: "Companion, if dark"
    value: "2.36 suns (68%: 2.17 to 2.59); entry 2.76"
  - label: "Period"
    value: "6.68 years (68%: 6.41 to 7.06); entry 7.26"
  - label: "2012 speed on the Gaia scale"
    value: "46.6 +- 2.4 km/s; entry 44.42 +- 4.42"
  - label: "Two F stars against dark"
    value: "chi2 better by 2.7, not decisive"
  - label: "F-star light in the blue spectrum"
    value: "hint only; 15 of 73 giants on the same plate reach the expected level"
---

## Findings

The orbit is real and the companion is heavy. From the raw Gaia passes and speeds, plus the 2012 LAMOST spectrum measured again, we find a period of 6.7 years and a companion of 2.36 suns. The entry gives 7.26 years and 2.76 suns. Both of its values are inside our 95% range.

| | Period (years) | Companion, if dark (suns) |
|---|---|---|
| Entry | 7.26 (6.52 to 9.44) | 2.76 (2.35 to 3.27) |
| Our fit, Gaia only | 7.31 (6.57 to 8.23) | 2.53 (2.25 to 2.89) |
| **Our fit, Gaia and 2012** | **6.68 (6.41 to 7.06)** | **2.36 (2.17 to 2.59)** |
| 95% range of that fit | 6.17 to 8.85 | 1.98 to 2.96 |

If the companion is one dark object, the chance is 80% that it is above 2.2 suns and 5% that it is above 2.8 suns. A heavy neutron star now fits as well as a mass-gap object.

**Two hidden F stars fit a little better than a dark companion.** The entry names this as its main worry. We could not settle it.

| Companion | chi2 against dark | Total mass (suns) |
|---|---|---|
| Dark | 0 | 2.32 |
| Two equal normal stars (1.2 each) | −2.7 | 2.42 |
| Three equal normal stars (0.8 each) | −0.5 | 2.35 |
| Normal star with a 1.0-sun white dwarf | −2.8 | 2.50 |
| One normal star, A stars included | +12.9 | 1.8 |

A single normal star is disfavoured. The others cannot be told apart. The sky orbit is about 0.8 times the size expected from the speeds with a dark companion. In simulated data with a dark companion, 11% of the cases show a preference for light about as strong as this one (chi2 better by 2.9 or more; the real star gives 3.3).

**The 2012 spectrum has nebula light in it.** The star lies in the direction of the Rosette Nebula. The spectrum has strong emission at H-alpha, H-beta and [O III]. Other fibres on the plate show it too, so it does not come from the star. Nobody should read it as gas falling onto a companion.

## How we did it

**2012 speed.** The entry added 5.0 ± 1.5 km/s to the LAMOST speed of 39.42 km/s. On the spectrograph that took this spectrum, 42 stars of similar colour need 7.6 ± 0.7 km/s. We also measured the speed directly against 33 stars from the same spectrograph that have good Gaia speeds, with the nebula lines left out. This gives 46.6 ± 2.4 km/s on the Gaia scale. The entry used 44.42 ± 4.42.

**Orbit.** We fitted 74 Gaia passes, 30 Gaia speeds and the 2012 speed together with our own code. The giant has 1.25 ± 0.15 suns.

**F-star light in the blue.** Next to this giant, two F stars should give 11% of the light at 5300 Å and 22% at 4050 Å. We compared the spectrum with 80 LAMOST giants of nearly the same temperature, gravity and metals, and measured how much F-star light must be added.

| Test | Light found (1 = two F stars) |
|---|---|
| Target | 1.14 |
| 80 similar giants from other plates | −0.03 ± 0.35 |
| The same giants with F-star light added | 0.98 ± 0.28 |
| 73 giants from the target's own plate | 0.54 ± 0.76 |

Against the 80 giants this looks like a detection. Against giants from its own plate it does not: 15 of the 73 reach 1.0 without any reason to have F stars. With temperature, gravity and metals taken into account, the target is 2.0 times the scatter above them, and 6 of the 73 are further out. Flat light without any lines, such as badly subtracted sky, also fits the target slightly better than F-star light (chi2 lower by 10). So this test is a hint at most.

## Controls

- Planted orbits: with a dark companion we get back a sky-to-speed ratio of 1.01 (0.90 to 1.12). With two F stars we get 0.87 (0.79 to 0.96). The two ranges overlap, so Gaia cannot decide this alone.
- Parallax shift: 0.050 mas or none, in place of Gaia's 0.069, changes the companion by 0.04 suns or less.
- Giant of 1.05 or 1.45 suns: the companion becomes 2.16 or 2.47.
- The entry's own 2012 speed in our fit gives 6.85 years and 2.41 suns, so the lower mass does not come from our new speed alone.
- Our first blue test was wrong. The nebula lines filled the hydrogen lines and gave an impossible negative amount of F-star light. We left those lines out and ran it again; only the second run is shown.

## Limits

- The orbit is longer than the Gaia data. One speed from 2012 sets much of the period. A solution near 9 to 10 years with a 3-sun companion costs only 5 to 7 in chi2.
- The noise of the blue spectrum was set from its own misfit, because the listed noise was about twice too large.
- An older position (UCAC5, about 2000) exists. Its error is larger than the shift expected from the orbit, so we did not use it.

## Next steps

1. One high-resolution spectrum with good signal below 4500 Å. Two F stars would show there as a second set of lines.
2. Speeds in 2027 and 2028. We expect about 44 km/s in early 2027 (40 to 54) and about 67 km/s in late 2028 (62 to 69). They fix the period and with it the mass.
