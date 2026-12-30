---
parent: hd-71251-83d
id: the-slow-signal-is-not-the-activity-of-the-star
title: "The slow signal of HD 71251 does not follow the activity of the star, so a second planet is likely"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We measured speeds and activity from all 163 spectra. Both signals are the same in four colours. A cycle of the star could make at most 3 of the 21 m/s of the slow signal. As a planet it would have 1.3 to 2.0 Jupiters. The 83-day planet holds up."
reproduce:
  command: cd findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/lst.py
      label: "Lists the public spectra"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/lst.txt
      label: "Its output"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/hgca.txt
      label: "Hipparcos-Gaia motion of the star"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/orbit.py
      label: "Helper: solves the orbit equation"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/act.py
      label: "Calcium and H-alpha"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/act.txt
      label: "Its output, by year"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/act.json
      label: "All activity values"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/rvs.py
      label: "Speeds from the spectra, in four colours"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/rvs.txt
      label: "Its output"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/col.py
      label: "Both signals by colour, and the period search"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/col.txt
      label: "Its output"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/corr.py
      label: "Speeds against activity"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/corr.txt
      label: "Its output"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/cyc.py
      label: "How much a cycle of the star could do"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/cyc.txt
      label: "Its output"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/outer.py
      label: "True mass of the outer companion"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/outer.txt
      label: "Its output, our speeds"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/outer_header.txt
      label: "Its output, header speeds"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/null.py
      label: "Sky test with a fixed orbit"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/null.txt
      label: "Its output"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/plant.py
      label: "Fake planets, noise and wrong times"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/plant.txt
      label: "Its output"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/pts.py
      label: "Points of the plot"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/pts_n.csv
      label: "Nights"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/pts_s.csv
      label: "Seasons"
    - path: findings/followups/hd-71251-83d/code/the-slow-signal-is-not-the-activity-of-the-star/pts_c.csv
      label: "Curve"
  data_inputs: "163 public CORALIE spectra of HD 71251 (ESO archive); Gaia DR4 positions from the entry; Hipparcos-Gaia motion (Brandt 2021)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Velocity without the 83-day signal (m/s)"
  series:
    - label: "Our speeds, nights"
      color: "#9DB7DD"
      style: points
      points:
        - [2001.15, 8.572, 13.178]
        - [2003.01, -27.868, 12.68]
        - [2003.03, -40.296, 13.192]
        - [2004.02, -20.732, 13.763]
        - [2004.23, -16.608, 13.904]
        - [2004.27, -27.981, 12.633]
        - [2005.22, -29.097, 13.637]
        - [2005.98, -25.993, 12.763]
        - [2006.02, -4.981, 12.616]
        - [2006.11, -36.066, 12.638]
        - [2006.11, -30.175, 13.304]
        - [2006.13, -22.894, 13.316]
        - [2006.14, -17.359, 13.251]
        - [2006.15, 18.039, 13.42]
        - [2006.16, -7.551, 13.565]
        - [2006.17, -20.894, 13.887]
        - [2006.22, 8.663, 13.201]
        - [2006.22, 1.556, 13.766]
        - [2006.24, -14.869, 13.2]
        - [2006.33, -13.516, 13.979]
        - [2006.33, -25.619, 21.297]
        - [2006.35, -4.998, 18.185]
        - [2006.98, 1.327, 12.965]
        - [2007.02, -4.513, 12.381]
        - [2007.05, -0.881, 12.249]
        - [2007.07, -22.021, 12.66]
        - [2007.11, -1.489, 12.481]
        - [2007.12, 17.748, 12.192]
        - [2007.16, 0.857, 12.604]
        - [2007.19, -4.068, 13.783]
        - [2007.2, -4.651, 14.602]
        - [2008.84, 9.618, 9.778]
        - [2008.94, 5.868, 9.821]
        - [2008.96, 11.214, 9.351]
        - [2008.98, 26.5, 9.229]
        - [2009.02, 0.958, 9.103]
        - [2009.16, 12.32, 9.395]
        - [2010.01, 22.741, 9.078]
        - [2011.21, 39.379, 9.03]
        - [2012.99, -6.089, 9.572]
        - [2013.31, -6.029, 9.275]
        - [2013.92, -3.783, 9.412]
        - [2013.92, -8.105, 9.073]
        - [2013.93, -4.676, 9.184]
        - [2013.93, -25.448, 9.155]
        - [2013.94, -11.554, 9.131]
        - [2013.94, 0.108, 9.258]
        - [2013.95, -8.308, 9.13]
        - [2013.95, -2.487, 9.26]
        - [2013.95, 1.592, 9.439]
        - [2013.96, -11.701, 9.344]
        - [2014.04, 8.4, 9.254]
        - [2014.18, -11.556, 9.121]
        - [2014.32, -0.001, 9.321]
        - [2015.11, -17.612, 10.055]
        - [2015.32, -15.499, 9.93]
        - [2016.05, -3.875, 9.801]
        - [2016.05, -8.481, 9.983]
        - [2016.09, -16.594, 9.863]
        - [2016.92, -12.135, 9.859]
        - [2016.95, -10.586, 9.742]
        - [2016.97, -21.444, 9.788]
        - [2017.75, 2.705, 10.547]
        - [2017.75, 5.659, 10.548]
        - [2017.8, -11.584, 9.912]
        - [2017.87, -22.523, 9.933]
        - [2018.0, -9.359, 9.978]
        - [2018.24, -53.096, 9.775]
        - [2018.24, -53.457, 9.69]
        - [2018.85, 1.811, 10.362]
        - [2019.04, -4.765, 10.172]
        - [2019.16, 6.218, 9.985]
        - [2019.25, -0.91, 10.311]
        - [2019.25, -9.964, 10.344]
        - [2019.87, 10.546, 9.956]
        - [2019.9, -1.785, 10.054]
        - [2019.92, 13.632, 10.26]
        - [2019.94, 5.882, 9.904]
        - [2019.95, -5.651, 9.903]
        - [2019.97, 13.494, 9.991]
        - [2019.97, 10.117, 10.203]
        - [2019.98, 17.92, 9.909]
        - [2019.99, 12.279, 10.136]
        - [2020.0, 1.463, 9.889]
        - [2020.02, 9.64, 9.839]
        - [2020.04, 7.757, 9.881]
        - [2020.05, 9.224, 9.988]
        - [2020.06, 12.698, 10.143]
        - [2020.07, 11.492, 10.283]
        - [2020.08, 11.174, 10.232]
        - [2020.09, 12.309, 10.362]
        - [2020.11, 7.738, 10.396]
        - [2020.12, -3.799, 10.159]
        - [2020.13, 19.266, 10.055]
        - [2020.15, 3.422, 10.247]
        - [2020.16, 17.915, 10.372]
        - [2020.19, 4.592, 10.468]
        - [2020.2, 20.656, 10.255]
        - [2020.2, 12.413, 10.169]
        - [2020.9, 24.236, 10.43]
        - [2020.94, 23.517, 10.03]
        - [2020.95, 33.147, 9.979]
        - [2020.96, 26.973, 10.045]
        - [2020.98, 15.624, 9.856]
        - [2021.01, 23.06, 9.969]
        - [2021.02, 26.018, 9.981]
        - [2021.04, 11.143, 10.209]
        - [2021.06, 18.154, 10.237]
        - [2021.06, 11.898, 10.332]
        - [2021.09, 32.453, 10.941]
        - [2021.1, 4.867, 9.927]
        - [2021.12, 27.366, 10.404]
        - [2021.13, 18.361, 10.436]
        - [2021.14, 19.955, 9.96]
        - [2021.16, 14.052, 10.433]
        - [2021.18, 18.593, 9.877]
        - [2021.19, 27.215, 10.133]
        - [2021.19, 38.601, 10.241]
        - [2021.22, 8.643, 10.089]
        - [2021.23, 11.985, 10.917]
        - [2021.25, 12.027, 10.301]
        - [2021.26, 16.146, 10.792]
        - [2021.27, 22.232, 10.366]
        - [2021.28, 14.312, 10.113]
        - [2021.3, 24.285, 10.325]
        - [2021.31, 16.451, 10.399]
        - [2021.32, 24.594, 10.072]
        - [2021.33, 21.211, 10.058]
        - [2021.38, 17.117, 10.497]
        - [2021.39, 30.243, 10.335]
        - [2021.81, 28.978, 10.33]
        - [2021.97, 22.781, 10.065]
        - [2022.02, 12.056, 9.886]
        - [2022.09, 12.943, 9.875]
        - [2022.18, 16.74, 10.054]
        - [2022.28, 7.61, 9.866]
        - [2022.36, 27.012, 9.947]
        - [2022.96, 12.426, 10.01]
        - [2023.08, 23.42, 9.9]
        - [2023.15, 15.365, 9.857]
        - [2023.23, 13.376, 10.065]
        - [2024.02, 15.246, 9.871]
        - [2024.03, 17.471, 9.804]
        - [2024.05, 2.047, 9.88]
        - [2024.06, 4.688, 9.841]
        - [2024.08, 4.131, 9.817]
        - [2024.13, 16.563, 9.859]
        - [2024.13, 12.559, 9.743]
        - [2024.27, -7.379, 10.093]
        - [2024.86, 4.669, 9.767]
        - [2024.9, 9.075, 9.854]
        - [2024.96, -4.002, 9.691]
        - [2025.0, -8.58, 9.803]
    - label: "Mean of each season"
      color: "#C2410C"
      style: points
      points:
        - [2004.17, -22.173, 7.734]
        - [2006.18, -13.08, 3.736]
        - [2007.1, -1.694, 4.273]
        - [2008.98, 11.156, 3.852]
        - [2013.99, -6.057, 2.561]
        - [2016.06, -9.635, 5.705]
        - [2016.95, -14.721, 5.656]
        - [2017.95, -21.455, 8.546]
        - [2019.11, -1.434, 4.576]
        - [2020.05, 9.326, 2.023]
        - [2021.15, 20.462, 1.839]
        - [2022.1, 18.133, 3.78]
        - [2023.1, 16.188, 4.978]
        - [2024.1, 8.276, 3.487]
        - [2024.93, 0.251, 4.889]
    - label: "Slow signal, 11.6 years"
      color: "#2E7D32"
      style: line
      points:
        - [2001.0, 8.69]
        - [2001.1, 7.64]
        - [2001.2, 6.56]
        - [2001.3, 5.47]
        - [2001.4, 4.36]
        - [2001.5, 3.24]
        - [2001.6, 2.11]
        - [2001.7, 0.97]
        - [2001.8, -0.17]
        - [2001.9, -1.31]
        - [2002.0, -2.44]
        - [2002.1, -3.57]
        - [2002.2, -4.69]
        - [2002.3, -5.79]
        - [2002.4, -6.88]
        - [2002.5, -7.95]
        - [2002.6, -8.99]
        - [2002.7, -10.01]
        - [2002.8, -11.0]
        - [2002.9, -11.95]
        - [2003.0, -12.87]
        - [2003.1, -13.75]
        - [2003.2, -14.6]
        - [2003.3, -15.39]
        - [2003.4, -16.15]
        - [2003.5, -16.85]
        - [2003.6, -17.51]
        - [2003.7, -18.11]
        - [2003.8, -18.67]
        - [2003.9, -19.16]
        - [2004.0, -19.6]
        - [2004.1, -19.99]
        - [2004.2, -20.31]
        - [2004.3, -20.57]
        - [2004.4, -20.78]
        - [2004.5, -20.92]
        - [2004.6, -21.0]
        - [2004.7, -21.02]
        - [2004.8, -20.98]
        - [2004.9, -20.87]
        - [2005.0, -20.7]
        - [2005.1, -20.48]
        - [2005.2, -20.19]
        - [2005.3, -19.84]
        - [2005.4, -19.44]
        - [2005.5, -18.98]
        - [2005.6, -18.46]
        - [2005.7, -17.89]
        - [2005.8, -17.26]
        - [2005.9, -16.59]
        - [2006.0, -15.86]
        - [2006.1, -15.09]
        - [2006.2, -14.27]
        - [2006.3, -13.42]
        - [2006.4, -12.52]
        - [2006.5, -11.58]
        - [2006.6, -10.62]
        - [2006.7, -9.62]
        - [2006.8, -8.59]
        - [2006.9, -7.54]
        - [2007.0, -6.46]
        - [2007.1, -5.37]
        - [2007.2, -4.26]
        - [2007.3, -3.13]
        - [2007.4, -2.0]
        - [2007.5, -0.86]
        - [2007.6, 0.28]
        - [2007.7, 1.41]
        - [2007.8, 2.55]
        - [2007.9, 3.68]
        - [2008.0, 4.79]
        - [2008.1, 5.9]
        - [2008.2, 6.98]
        - [2008.3, 8.05]
        - [2008.4, 9.09]
        - [2008.5, 10.1]
        - [2008.6, 11.09]
        - [2008.7, 12.04]
        - [2008.8, 12.96]
        - [2008.9, 13.83]
        - [2009.0, 14.67]
        - [2009.1, 15.47]
        - [2009.2, 16.22]
        - [2009.3, 16.92]
        - [2009.4, 17.57]
        - [2009.5, 18.17]
        - [2009.6, 18.72]
        - [2009.7, 19.21]
        - [2009.8, 19.64]
        - [2009.9, 20.02]
        - [2010.0, 20.34]
        - [2010.1, 20.6]
        - [2010.2, 20.79]
        - [2010.3, 20.93]
        - [2010.4, 21.0]
        - [2010.5, 21.02]
        - [2010.6, 20.97]
        - [2010.7, 20.86]
        - [2010.8, 20.69]
        - [2010.9, 20.45]
        - [2011.0, 20.16]
        - [2011.1, 19.81]
        - [2011.2, 19.4]
        - [2011.3, 18.93]
        - [2011.4, 18.41]
        - [2011.5, 17.83]
        - [2011.6, 17.2]
        - [2011.7, 16.52]
        - [2011.8, 15.79]
        - [2011.9, 15.01]
        - [2012.0, 14.19]
        - [2012.1, 13.33]
        - [2012.2, 12.43]
        - [2012.3, 11.49]
        - [2012.4, 10.52]
        - [2012.5, 9.52]
        - [2012.6, 8.49]
        - [2012.7, 7.44]
        - [2012.8, 6.36]
        - [2012.9, 5.26]
        - [2013.0, 4.15]
        - [2013.1, 3.03]
        - [2013.2, 1.9]
        - [2013.3, 0.76]
        - [2013.4, -0.38]
        - [2013.5, -1.52]
        - [2013.6, -2.66]
        - [2013.7, -3.78]
        - [2013.8, -4.9]
        - [2013.9, -6.0]
        - [2014.0, -7.08]
        - [2014.1, -8.15]
        - [2014.2, -9.19]
        - [2014.3, -10.2]
        - [2014.4, -11.18]
        - [2014.5, -12.13]
        - [2014.6, -13.04]
        - [2014.7, -13.92]
        - [2014.8, -14.75]
        - [2014.9, -15.54]
        - [2015.0, -16.28]
        - [2015.1, -16.98]
        - [2015.2, -17.63]
        - [2015.3, -18.22]
        - [2015.4, -18.76]
        - [2015.5, -19.25]
        - [2015.6, -19.68]
        - [2015.7, -20.05]
        - [2015.8, -20.36]
        - [2015.9, -20.62]
        - [2016.0, -20.81]
        - [2016.1, -20.94]
        - [2016.2, -21.01]
        - [2016.3, -21.02]
        - [2016.4, -20.96]
        - [2016.5, -20.84]
        - [2016.6, -20.67]
        - [2016.7, -20.43]
        - [2016.8, -20.13]
        - [2016.9, -19.77]
        - [2017.0, -19.36]
        - [2017.1, -18.88]
        - [2017.2, -18.35]
        - [2017.3, -17.77]
        - [2017.4, -17.14]
        - [2017.5, -16.45]
        - [2017.6, -15.72]
        - [2017.7, -14.94]
        - [2017.8, -14.11]
        - [2017.9, -13.25]
        - [2018.0, -12.34]
        - [2018.1, -11.4]
        - [2018.2, -10.43]
        - [2018.3, -9.42]
        - [2018.4, -8.39]
        - [2018.5, -7.33]
        - [2018.6, -6.26]
        - [2018.7, -5.16]
        - [2018.8, -4.05]
        - [2018.9, -2.92]
        - [2019.0, -1.79]
        - [2019.1, -0.65]
        - [2019.2, 0.49]
        - [2019.3, 1.63]
        - [2019.4, 2.76]
        - [2019.5, 3.89]
        - [2019.6, 5.0]
        - [2019.7, 6.1]
        - [2019.8, 7.19]
        - [2019.9, 8.25]
        - [2020.0, 9.28]
        - [2020.1, 10.29]
        - [2020.2, 11.27]
        - [2020.3, 12.22]
        - [2020.4, 13.13]
        - [2020.5, 14.0]
        - [2020.6, 14.83]
        - [2020.7, 15.61]
        - [2020.8, 16.35]
        - [2020.9, 17.04]
        - [2021.0, 17.69]
        - [2021.1, 18.28]
        - [2021.2, 18.81]
        - [2021.3, 19.29]
        - [2021.4, 19.72]
        - [2021.5, 20.08]
        - [2021.6, 20.39]
        - [2021.7, 20.64]
        - [2021.8, 20.82]
        - [2021.9, 20.95]
        - [2022.0, 21.01]
        - [2022.1, 21.01]
        - [2022.2, 20.95]
        - [2022.3, 20.83]
        - [2022.4, 20.65]
        - [2022.5, 20.4]
        - [2022.6, 20.1]
        - [2022.7, 19.74]
        - [2022.8, 19.31]
        - [2022.9, 18.84]
        - [2023.0, 18.3]
        - [2023.1, 17.71]
        - [2023.2, 17.07]
        - [2023.3, 16.38]
        - [2023.4, 15.65]
        - [2023.5, 14.86]
        - [2023.6, 14.03]
        - [2023.7, 13.17]
        - [2023.8, 12.26]
        - [2023.9, 11.31]
        - [2024.0, 10.34]
        - [2024.1, 9.33]
        - [2024.2, 8.29]
        - [2024.3, 7.23]
        - [2024.4, 6.15]
        - [2024.5, 5.05]
        - [2024.6, 3.94]
        - [2024.7, 2.81]
        - [2024.8, 1.68]
        - [2024.9, 0.54]
        - [2025.0, -0.6]
        - [2025.1, -1.74]
        - [2025.2, -2.87]
        - [2025.3, -4.0]
        - [2025.4, -5.11]
        - [2025.5, -6.21]
evidence:
  - label: "83-day signal, our speeds"
    value: "28.2 ± 1.2 m/s; 27.8 to 28.2 in four colours"
  - label: "Slow signal, our speeds"
    value: "21.0 ± 1.3 m/s; 19.6 to 22.4 in four colours"
  - label: "Largest effect of a stellar cycle"
    value: "about 3 m/s"
  - label: "Slow signal with activity fitted too"
    value: "21 m/s, no change"
  - label: "True mass of the outer companion"
    value: "1.3 to 2.0 Jupiters; more than 3 excluded"
  - label: "Gaia hint of its wobble"
    value: "chi2 better by 13.5; noise does this in 0.2% of tries"
  - label: "Same orbit at a wrong time"
    value: "best match one year early, so no proof"
---

## Findings

**The 83-day planet holds up. The slow signal of about 12 years does not come from the activity of the star, as far as we can see, so a second planet is now the better explanation.** The entry had left this open. It used the speeds in the headers of the spectra. We went back to all 163 public CORALIE spectra and measured the speeds and the activity of the star ourselves.

**1. Both signals are the same in every colour.** Star spots change the speeds more in blue light than in red light. A planet does not.

| Light used | 83-day signal (m/s) | Slow signal (m/s) |
|---|---|---|
| Entry (header speeds) | 29.4 ± 1.5 | 19.4 ± 1.8 |
| Our speeds, all colours | 28.2 ± 1.2 | 21.0 ± 1.3 |
| 4000 to 4600 Å | 28.2 ± 1.6 | 22.4 ± 1.7 |
| 4600 to 5200 Å | 27.8 ± 1.3 | 22.3 ± 1.4 |
| 5200 to 5800 Å | 27.9 ± 1.5 | 20.2 ± 1.6 |
| 5800 to 6800 Å | 28.1 ± 1.6 | 19.6 ± 1.8 |

The timing agrees between the colours too, within 5 degrees. A blind search in our speeds finds 83.13 days first, and then the slow signal.

**2. The star is active, but not in step with the slow signal.** We measured the calcium lines and the H-alpha line, the usual signs of activity. The calcium index is about 0.32, which means a rather active star.

- Neither line shows a clear period near 83 days or near 12 years. The strongest periods are no better than in shuffled data.
- Inside one season, the speeds do follow H-alpha a little: about 4 m/s for a typical change. So the activity test works on this star.
- With that rate, a cycle of 12 years could make at most about 3 m/s. The slow signal has 21 m/s.
- If the activity is fitted together with the orbits, the slow signal stays at 21 m/s.

**3. If the slow signal is a planet, it is a planet and not a star.** Speeds only give a least mass. We added the 59 visits of Gaia and the long-term motion between Hipparcos and Gaia, which the entry did not use.

| True mass (Jupiters) | Worse than the best fit (chi2) |
|---|---|
| 1.3 | 3.3 |
| **1.6** | **0** |
| 2.0 | 3.1 |
| 2.5 | 11 |
| 3.0 | 22 |
| 5.0 | 71 |

So the true mass is about 1.3 to 2.0 Jupiters, at a period of 11.7 years. More than 3 Jupiters is excluded.

**4. Gaia gives a hint of the outer planet, but no proof.** With this orbit, the path on the sky fits better by 13.5. We tested what that means:

| Test | Result |
|---|---|
| No planet, only noise (20,000 tries) | as good in 0.2% |
| Fake planets of the same least mass, random tilts (3000) | usually better by 30; as small as ours in 12% |
| The same orbit at a wrong time | best match about one year too early, better by 16 |

Noise alone rarely does this. But the gain is smaller than expected for a planet, and the timing is not exact. By chance, a match would be that close in time in about one case of three.

## How we did it

**Speeds.** Each piece of a spectrum (25 Å) was compared with a mean spectrum that does not contain the same exposure. Each of the three states of the instrument has its own zero point for each piece. Our speeds and the header speeds agree to 5 m/s, which is about the noise.

**Activity.** Calcium H and K with the usual triangular windows, and H-alpha with windows of 0.6 and 1.6 Å. We compared nights, seasons, and nights inside the same season.

**Sky.** The first test used a fixed orbit with a high eccentricity (0.30), as the speeds alone prefer. That gave a gain of 8.2 only. The numbers above use the orbit of the joint fit (0.08). A round orbit gives the same result (13.6).

## Limits

- The spectra come from one instrument. A slow drift of the instrument could copy the slow signal. We did not test this with other stars. The entry reports that a correction with quiet stars makes no difference for the 83 days.
- Only two turns of the slow signal are covered, and the first part has few nights.
- We measured the link between activity and speed inside seasons. A long cycle could act in another way.
- Three changes in the zero point can hide part of a slow change in the activity. The years 2015 to 2025 alone, with one zero point, give the same answer.
- The weak 27-day rhythm in the leftover speeds is not significant in our speeds.

## Next steps

- Gaia DR5 will cover almost the whole slow orbit. A planet of 1.6 Jupiters should then show clearly.
- A few speeds per year until about 2030 will show if the slow signal turns again on time.
