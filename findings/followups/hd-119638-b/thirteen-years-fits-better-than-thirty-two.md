---
parent: hd-119638-b
id: thirteen-years-fits-better-than-thirty-two
title: "A 13-year orbit fits HD 119638 b better than the 32-year one"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The period list of the entry skipped 13 years. In its own likelihood, a 13-year orbit with about 0.9 Jupiters beats the 32-year orbit by 4.8 to 14. The planet holds up. The node test of the entry does not test if Gaia and the speeds agree."
reproduce:
  command: cd findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/lst119.py
      label: "Lists the public spectra"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/lst.txt
      label: "Its output"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/orbit.py
      label: "Helper: Gaia visits and orbits"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/rvs.py
      label: "Speeds from the HARPS spectra"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/rvs.txt
      label: "Its output"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/rvs.json
      label: "Our speeds"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/jerk.py
      label: "Bend of the path in Gaia"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/jerk.txt
      label: "Its output"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/prof.py
      label: "Our own joint fit"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/seed.py
      label: "More starting points for it"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/prof2_entry.json
      label: "Its orbits, visits of the entry"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/prof2_own.json
      label: "Its orbits, our visits"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/jit.py
      label: "The same with free noise"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/jit_entry.txt
      label: "Its output, visits of the entry"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/jit_own.txt
      label: "Its output, our visits"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/like.py
      label: "Likelihood of the entry with more periods"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/like_full.txt
      label: "Output, 48 speeds"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/like_clean.txt
      label: "Output, 45 speeds"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/like_harps.txt
      label: "Output, HARPS only"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/like_own.txt
      label: "Output, our HARPS speeds"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/node.py
      label: "Node test with reversed and shuffled speeds"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/node_entry.txt
      label: "Its output, visits of the entry"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/node_own.txt
      label: "Its output, our visits"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/null.py
      label: "Fake data from long orbits"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/null.txt
      label: "Its output"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/fc.py
      label: "Expected speeds"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/fc.txt
      label: "Its output"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/pts.py
      label: "Points of the plot"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/pts_h.csv
      label: "HARPS points"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/pts_c.csv
      label: "CORALIE points"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/pts_13.csv
      label: "Curve, 13 years"
    - path: findings/followups/hd-119638-b/code/thirteen-years-fits-better-than-thirty-two/pts_32.csv
      label: "Curve, 32 years"
  data_inputs: "28 public HARPS spectra of HD 119638 (ESO archive); speeds, Gaia visits and program of the entry; Gaia DR4 epoch astrometry; Hipparcos-Gaia motions of Kervella et al. 2022 and Brandt 2021"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Velocity (m/s)"
  series:
    - label: "HARPS, our speeds"
      color: "#2855A7"
      style: points
      points:
        - [2004.1174, 16.92, 2.32]
        - [2004.5381, 17.82, 2.31]
        - [2006.2116, 6.69, 2.26]
        - [2006.3593, 9.19, 2.25]
        - [2008.2238, 5.51, 2.28]
        - [2008.2322, 5.09, 2.27]
        - [2008.2348, 6.1, 2.25]
        - [2008.2402, 6.18, 2.24]
        - [2008.243, 5.92, 2.26]
        - [2008.2458, 3.32, 2.26]
        - [2008.2483, 6.83, 2.28]
        - [2011.3254, 5.53, 2.29]
        - [2011.3255, 4.29, 2.29]
        - [2011.331, 1.96, 2.28]
        - [2011.331, 1.03, 2.26]
        - [2011.5906, 4.55, 2.28]
        - [2011.6071, 6.6, 2.28]
        - [2012.0133, 1.6, 2.27]
        - [2012.016, 4.71, 2.26]
        - [2012.0627, -2.34, 2.26]
        - [2012.0871, 0.31, 2.3]
        - [2012.0872, 0.03, 2.28]
        - [2012.4233, -0.66, 2.35]
        - [2012.4533, -1.15, 2.25]
        - [2013.1769, -1.57, 2.32]
        - [2013.1957, 0.48, 2.35]
        - [2013.2093, -4.4, 2.33]
        - [2013.2179, -0.37, 2.31]
    - label: "CORALIE"
      color: "#C2410C"
      style: points
      points:
        - [1999.1837, 13.99, 9.83]
        - [1999.1974, -7.76, 9.81]
        - [1999.2164, 3.72, 9.52]
        - [1999.3423, 5.21, 10.4]
        - [2004.3605, 12.6, 11.22]
        - [2004.3605, 17.19, 10.9]
        - [2006.1653, 4.03, 9.56]
        - [2006.2472, 13.47, 9.94]
        - [2006.3811, 0.55, 9.72]
        - [2006.4002, 0.91, 9.75]
        - [2006.4739, 24.29, 9.86]
        - [2007.1099, 7.83, 9.52]
        - [2007.454, 9.4, 7.21]
        - [2008.3467, -4.52, 7.45]
        - [2009.0838, 10.34, 7.68]
        - [2010.5995, 10.08, 7.46]
        - [2012.5026, -3.94, 7.72]
    - label: "13 years, 0.9 Jupiters"
      color: "#2E7D32"
      style: line
      points:
        - [1999.0, 1.13]
        - [1999.1, 1.0]
        - [1999.2, 0.87]
        - [1999.3, 0.74]
        - [1999.4, 0.61]
        - [1999.5, 0.48]
        - [1999.6, 0.35]
        - [1999.7, 0.21]
        - [1999.8, 0.08]
        - [1999.9, -0.06]
        - [2000.0, -0.2]
        - [2000.1, -0.34]
        - [2000.2, -0.48]
        - [2000.3, -0.63]
        - [2000.4, -0.77]
        - [2000.5, -0.92]
        - [2000.6, -1.07]
        - [2000.7, -1.22]
        - [2000.8, -1.38]
        - [2000.9, -1.54]
        - [2001.0, -1.7]
        - [2001.1, -1.87]
        - [2001.2, -2.03]
        - [2001.3, -2.21]
        - [2001.4, -2.38]
        - [2001.5, -2.56]
        - [2001.6, -2.75]
        - [2001.7, -2.94]
        - [2001.8, -3.13]
        - [2001.9, -3.33]
        - [2002.0, -3.54]
        - [2002.1, -3.75]
        - [2002.2, -3.97]
        - [2002.3, -4.19]
        - [2002.4, -4.42]
        - [2002.5, -4.66]
        - [2002.6, -4.9]
        - [2002.7, -5.14]
        - [2002.8, -5.39]
        - [2002.9, -5.64]
        - [2003.0, -5.88]
        - [2003.1, -6.1]
        - [2003.2, -6.29]
        - [2003.3, -6.41]
        - [2003.4, -6.42]
        - [2003.5, -6.22]
        - [2003.6, -5.62]
        - [2003.7, -4.29]
        - [2003.8, -1.66]
        - [2003.9, 2.88]
        - [2004.0, 8.9]
        - [2004.1, 14.17]
        - [2004.2, 17.07]
        - [2004.3, 18.06]
        - [2004.4, 18.06]
        - [2004.5, 17.63]
        - [2004.6, 17.04]
        - [2004.7, 16.41]
        - [2004.8, 15.79]
        - [2004.9, 15.2]
        - [2005.0, 14.64]
        - [2005.1, 14.12]
        - [2005.2, 13.63]
        - [2005.3, 13.17]
        - [2005.4, 12.74]
        - [2005.5, 12.34]
        - [2005.6, 11.97]
        - [2005.7, 11.61]
        - [2005.8, 11.27]
        - [2005.9, 10.96]
        - [2006.0, 10.65]
        - [2006.1, 10.36]
        - [2006.2, 10.09]
        - [2006.3, 9.82]
        - [2006.4, 9.57]
        - [2006.5, 9.32]
        - [2006.6, 9.09]
        - [2006.7, 8.86]
        - [2006.8, 8.64]
        - [2006.9, 8.43]
        - [2007.0, 8.22]
        - [2007.1, 8.02]
        - [2007.2, 7.83]
        - [2007.3, 7.64]
        - [2007.4, 7.45]
        - [2007.5, 7.27]
        - [2007.6, 7.1]
        - [2007.7, 6.93]
        - [2007.8, 6.76]
        - [2007.9, 6.59]
        - [2008.0, 6.43]
        - [2008.1, 6.27]
        - [2008.2, 6.12]
        - [2008.3, 5.96]
        - [2008.4, 5.81]
        - [2008.5, 5.67]
        - [2008.6, 5.52]
        - [2008.7, 5.38]
        - [2008.8, 5.23]
        - [2008.9, 5.09]
        - [2009.0, 4.95]
        - [2009.1, 4.82]
        - [2009.2, 4.68]
        - [2009.3, 4.55]
        - [2009.4, 4.41]
        - [2009.5, 4.28]
        - [2009.6, 4.15]
        - [2009.7, 4.02]
        - [2009.8, 3.89]
        - [2009.9, 3.76]
        - [2010.0, 3.64]
        - [2010.1, 3.51]
        - [2010.2, 3.38]
        - [2010.3, 3.26]
        - [2010.4, 3.13]
        - [2010.5, 3.01]
        - [2010.6, 2.88]
        - [2010.7, 2.76]
        - [2010.8, 2.63]
        - [2010.9, 2.51]
        - [2011.0, 2.38]
        - [2011.1, 2.26]
        - [2011.2, 2.14]
        - [2011.3, 2.01]
        - [2011.4, 1.89]
        - [2011.5, 1.76]
        - [2011.6, 1.64]
        - [2011.7, 1.51]
        - [2011.8, 1.39]
        - [2011.9, 1.26]
        - [2012.0, 1.13]
        - [2012.1, 1.0]
        - [2012.2, 0.87]
        - [2012.3, 0.74]
        - [2012.4, 0.61]
        - [2012.5, 0.48]
        - [2012.6, 0.35]
        - [2012.7, 0.21]
        - [2012.8, 0.08]
        - [2012.9, -0.06]
        - [2013.0, -0.2]
        - [2013.1, -0.34]
        - [2013.2, -0.48]
        - [2013.3, -0.63]
        - [2013.4, -0.77]
        - [2013.5, -0.92]
        - [2013.6, -1.07]
        - [2013.7, -1.22]
        - [2013.8, -1.38]
        - [2013.9, -1.54]
        - [2014.0, -1.7]
        - [2014.1, -1.87]
        - [2014.2, -2.03]
        - [2014.3, -2.21]
        - [2014.4, -2.38]
        - [2014.5, -2.56]
        - [2014.6, -2.75]
        - [2014.7, -2.94]
        - [2014.8, -3.13]
        - [2014.9, -3.33]
        - [2015.0, -3.54]
        - [2015.1, -3.75]
        - [2015.2, -3.97]
        - [2015.3, -4.19]
        - [2015.4, -4.42]
        - [2015.5, -4.66]
        - [2015.6, -4.9]
        - [2015.7, -5.14]
        - [2015.8, -5.39]
        - [2015.9, -5.64]
        - [2016.0, -5.88]
        - [2016.1, -6.1]
        - [2016.2, -6.29]
        - [2016.3, -6.41]
        - [2016.4, -6.42]
        - [2016.5, -6.22]
        - [2016.6, -5.62]
        - [2016.7, -4.29]
        - [2016.8, -1.66]
        - [2016.9, 2.88]
        - [2017.0, 8.9]
        - [2017.1, 14.17]
        - [2017.2, 17.07]
        - [2017.3, 18.06]
        - [2017.4, 18.06]
        - [2017.5, 17.63]
        - [2017.6, 17.04]
        - [2017.7, 16.41]
        - [2017.8, 15.79]
        - [2017.9, 15.2]
        - [2018.0, 14.64]
        - [2018.1, 14.12]
        - [2018.2, 13.63]
        - [2018.3, 13.17]
        - [2018.4, 12.74]
        - [2018.5, 12.34]
        - [2018.6, 11.97]
        - [2018.7, 11.61]
        - [2018.8, 11.27]
        - [2018.9, 10.96]
        - [2019.0, 10.65]
        - [2019.1, 10.36]
        - [2019.2, 10.09]
        - [2019.3, 9.82]
        - [2019.4, 9.57]
        - [2019.5, 9.32]
        - [2019.6, 9.09]
        - [2019.7, 8.86]
        - [2019.8, 8.64]
        - [2019.9, 8.43]
        - [2020.0, 8.22]
        - [2020.1, 8.02]
        - [2020.2, 7.83]
        - [2020.3, 7.64]
        - [2020.4, 7.45]
        - [2020.5, 7.27]
        - [2020.6, 7.1]
        - [2020.7, 6.93]
        - [2020.8, 6.76]
        - [2020.9, 6.59]
        - [2021.0, 6.43]
        - [2021.1, 6.27]
        - [2021.2, 6.12]
        - [2021.3, 5.96]
        - [2021.4, 5.81]
        - [2021.5, 5.67]
        - [2021.6, 5.52]
        - [2021.7, 5.38]
        - [2021.8, 5.23]
        - [2021.9, 5.09]
        - [2022.0, 4.95]
        - [2022.1, 4.82]
        - [2022.2, 4.68]
        - [2022.3, 4.55]
        - [2022.4, 4.41]
        - [2022.5, 4.28]
        - [2022.6, 4.15]
        - [2022.7, 4.02]
        - [2022.8, 3.89]
        - [2022.9, 3.76]
        - [2023.0, 3.64]
        - [2023.1, 3.51]
        - [2023.2, 3.38]
        - [2023.3, 3.26]
        - [2023.4, 3.13]
        - [2023.5, 3.01]
        - [2023.6, 2.88]
        - [2023.7, 2.76]
        - [2023.8, 2.63]
        - [2023.9, 2.51]
        - [2024.0, 2.38]
        - [2024.1, 2.26]
        - [2024.2, 2.14]
        - [2024.3, 2.01]
        - [2024.4, 1.89]
        - [2024.5, 1.76]
        - [2024.6, 1.64]
        - [2024.7, 1.51]
        - [2024.8, 1.39]
        - [2024.9, 1.26]
        - [2025.0, 1.13]
        - [2025.1, 1.0]
        - [2025.2, 0.87]
        - [2025.3, 0.74]
        - [2025.4, 0.61]
        - [2025.5, 0.48]
        - [2025.6, 0.35]
        - [2025.7, 0.21]
        - [2025.8, 0.08]
        - [2025.9, -0.06]
        - [2026.0, -0.2]
        - [2026.1, -0.34]
        - [2026.2, -0.48]
        - [2026.3, -0.63]
        - [2026.4, -0.77]
        - [2026.5, -0.92]
        - [2026.6, -1.07]
        - [2026.7, -1.22]
        - [2026.8, -1.38]
        - [2026.9, -1.54]
        - [2027.0, -1.7]
        - [2027.1, -1.87]
        - [2027.2, -2.03]
        - [2027.3, -2.21]
        - [2027.4, -2.38]
        - [2027.5, -2.56]
        - [2027.6, -2.75]
        - [2027.7, -2.94]
        - [2027.8, -3.13]
        - [2027.9, -3.33]
        - [2028.0, -3.54]
        - [2028.1, -3.75]
        - [2028.2, -3.97]
        - [2028.3, -4.19]
        - [2028.4, -4.42]
        - [2028.5, -4.66]
        - [2028.6, -4.9]
        - [2028.7, -5.14]
        - [2028.8, -5.39]
        - [2028.9, -5.64]
        - [2029.0, -5.88]
        - [2029.1, -6.1]
        - [2029.2, -6.29]
        - [2029.3, -6.41]
        - [2029.4, -6.42]
        - [2029.5, -6.22]
        - [2029.6, -5.62]
        - [2029.7, -4.29]
        - [2029.8, -1.66]
        - [2029.9, 2.88]
        - [2030.0, 8.9]
        - [2030.1, 14.17]
        - [2030.2, 17.07]
        - [2030.3, 18.06]
        - [2030.4, 18.06]
        - [2030.5, 17.63]
        - [2030.6, 17.04]
        - [2030.7, 16.41]
        - [2030.8, 15.79]
        - [2030.9, 15.2]
        - [2031.0, 14.64]
    - label: "32 years, 1.8 Jupiters"
      color: "#7C7C7C"
      style: line
      points:
        - [1999.0, 17.42]
        - [1999.1, 17.32]
        - [1999.2, 17.23]
        - [1999.3, 17.13]
        - [1999.4, 17.04]
        - [1999.5, 16.95]
        - [1999.6, 16.85]
        - [1999.7, 16.76]
        - [1999.8, 16.66]
        - [1999.9, 16.57]
        - [2000.0, 16.48]
        - [2000.1, 16.38]
        - [2000.2, 16.29]
        - [2000.3, 16.2]
        - [2000.4, 16.1]
        - [2000.5, 16.01]
        - [2000.6, 15.92]
        - [2000.7, 15.82]
        - [2000.8, 15.73]
        - [2000.9, 15.63]
        - [2001.0, 15.54]
        - [2001.1, 15.45]
        - [2001.2, 15.35]
        - [2001.3, 15.26]
        - [2001.4, 15.16]
        - [2001.5, 15.07]
        - [2001.6, 14.97]
        - [2001.7, 14.88]
        - [2001.8, 14.78]
        - [2001.9, 14.69]
        - [2002.0, 14.59]
        - [2002.1, 14.5]
        - [2002.2, 14.4]
        - [2002.3, 14.31]
        - [2002.4, 14.21]
        - [2002.5, 14.12]
        - [2002.6, 14.02]
        - [2002.7, 13.92]
        - [2002.8, 13.83]
        - [2002.9, 13.73]
        - [2003.0, 13.63]
        - [2003.1, 13.54]
        - [2003.2, 13.44]
        - [2003.3, 13.34]
        - [2003.4, 13.24]
        - [2003.5, 13.14]
        - [2003.6, 13.04]
        - [2003.7, 12.94]
        - [2003.8, 12.84]
        - [2003.9, 12.74]
        - [2004.0, 12.64]
        - [2004.1, 12.54]
        - [2004.2, 12.44]
        - [2004.3, 12.34]
        - [2004.4, 12.24]
        - [2004.5, 12.14]
        - [2004.6, 12.04]
        - [2004.7, 11.93]
        - [2004.8, 11.83]
        - [2004.9, 11.72]
        - [2005.0, 11.62]
        - [2005.1, 11.51]
        - [2005.2, 11.41]
        - [2005.3, 11.3]
        - [2005.4, 11.2]
        - [2005.5, 11.09]
        - [2005.6, 10.98]
        - [2005.7, 10.87]
        - [2005.8, 10.76]
        - [2005.9, 10.66]
        - [2006.0, 10.55]
        - [2006.1, 10.43]
        - [2006.2, 10.32]
        - [2006.3, 10.21]
        - [2006.4, 10.1]
        - [2006.5, 9.98]
        - [2006.6, 9.87]
        - [2006.7, 9.75]
        - [2006.8, 9.64]
        - [2006.9, 9.52]
        - [2007.0, 9.4]
        - [2007.1, 9.29]
        - [2007.2, 9.17]
        - [2007.3, 9.05]
        - [2007.4, 8.92]
        - [2007.5, 8.8]
        - [2007.6, 8.68]
        - [2007.7, 8.56]
        - [2007.8, 8.43]
        - [2007.9, 8.3]
        - [2008.0, 8.18]
        - [2008.1, 8.05]
        - [2008.2, 7.92]
        - [2008.3, 7.79]
        - [2008.4, 7.66]
        - [2008.5, 7.52]
        - [2008.6, 7.39]
        - [2008.7, 7.25]
        - [2008.8, 7.12]
        - [2008.9, 6.98]
        - [2009.0, 6.84]
        - [2009.1, 6.7]
        - [2009.2, 6.55]
        - [2009.3, 6.41]
        - [2009.4, 6.26]
        - [2009.5, 6.11]
        - [2009.6, 5.96]
        - [2009.7, 5.81]
        - [2009.8, 5.66]
        - [2009.9, 5.51]
        - [2010.0, 5.35]
        - [2010.1, 5.19]
        - [2010.2, 5.03]
        - [2010.3, 4.87]
        - [2010.4, 4.7]
        - [2010.5, 4.54]
        - [2010.6, 4.37]
        - [2010.7, 4.2]
        - [2010.8, 4.02]
        - [2010.9, 3.85]
        - [2011.0, 3.67]
        - [2011.1, 3.49]
        - [2011.2, 3.31]
        - [2011.3, 3.12]
        - [2011.4, 2.94]
        - [2011.5, 2.75]
        - [2011.6, 2.56]
        - [2011.7, 2.36]
        - [2011.8, 2.16]
        - [2011.9, 1.97]
        - [2012.0, 1.76]
        - [2012.1, 1.56]
        - [2012.2, 1.35]
        - [2012.3, 1.15]
        - [2012.4, 0.94]
        - [2012.5, 0.73]
        - [2012.6, 0.52]
        - [2012.7, 0.3]
        - [2012.8, 0.09]
        - [2012.9, -0.12]
        - [2013.0, -0.32]
        - [2013.1, -0.53]
        - [2013.2, -0.73]
        - [2013.3, -0.92]
        - [2013.4, -1.1]
        - [2013.5, -1.27]
        - [2013.6, -1.43]
        - [2013.7, -1.56]
        - [2013.8, -1.66]
        - [2013.9, -1.73]
        - [2014.0, -1.75]
        - [2014.1, -1.71]
        - [2014.2, -1.59]
        - [2014.3, -1.37]
        - [2014.4, -1.03]
        - [2014.5, -0.52]
        - [2014.6, 0.2]
        - [2014.7, 1.18]
        - [2014.8, 2.49]
        - [2014.9, 4.2]
        - [2015.0, 6.38]
        - [2015.1, 9.08]
        - [2015.2, 12.31]
        - [2015.3, 15.99]
        - [2015.4, 19.97]
        - [2015.5, 24.01]
        - [2015.6, 27.85]
        - [2015.7, 31.27]
        - [2015.8, 34.13]
        - [2015.9, 36.39]
        - [2016.0, 38.1]
        - [2016.1, 39.33]
        - [2016.2, 40.17]
        - [2016.3, 40.69]
        - [2016.4, 40.98]
        - [2016.5, 41.09]
        - [2016.6, 41.07]
        - [2016.7, 40.95]
        - [2016.8, 40.75]
        - [2016.9, 40.51]
        - [2017.0, 40.22]
        - [2017.1, 39.91]
        - [2017.2, 39.59]
        - [2017.3, 39.25]
        - [2017.4, 38.91]
        - [2017.5, 38.56]
        - [2017.6, 38.21]
        - [2017.7, 37.87]
        - [2017.8, 37.53]
        - [2017.9, 37.19]
        - [2018.0, 36.86]
        - [2018.1, 36.53]
        - [2018.2, 36.21]
        - [2018.3, 35.9]
        - [2018.4, 35.59]
        - [2018.5, 35.29]
        - [2018.6, 34.99]
        - [2018.7, 34.7]
        - [2018.8, 34.42]
        - [2018.9, 34.14]
        - [2019.0, 33.87]
        - [2019.1, 33.61]
        - [2019.2, 33.35]
        - [2019.3, 33.09]
        - [2019.4, 32.84]
        - [2019.5, 32.6]
        - [2019.6, 32.36]
        - [2019.7, 32.12]
        - [2019.8, 31.89]
        - [2019.9, 31.66]
        - [2020.0, 31.44]
        - [2020.1, 31.23]
        - [2020.2, 31.01]
        - [2020.3, 30.8]
        - [2020.4, 30.59]
        - [2020.5, 30.39]
        - [2020.6, 30.19]
        - [2020.7, 30.0]
        - [2020.8, 29.8]
        - [2020.9, 29.61]
        - [2021.0, 29.43]
        - [2021.1, 29.24]
        - [2021.2, 29.06]
        - [2021.3, 28.88]
        - [2021.4, 28.71]
        - [2021.5, 28.53]
        - [2021.6, 28.36]
        - [2021.7, 28.19]
        - [2021.8, 28.03]
        - [2021.9, 27.86]
        - [2022.0, 27.7]
        - [2022.1, 27.54]
        - [2022.2, 27.38]
        - [2022.3, 27.23]
        - [2022.4, 27.08]
        - [2022.5, 26.92]
        - [2022.6, 26.77]
        - [2022.7, 26.62]
        - [2022.8, 26.48]
        - [2022.9, 26.33]
        - [2023.0, 26.19]
        - [2023.1, 26.05]
        - [2023.2, 25.91]
        - [2023.3, 25.77]
        - [2023.4, 25.63]
        - [2023.5, 25.49]
        - [2023.6, 25.36]
        - [2023.7, 25.22]
        - [2023.8, 25.09]
        - [2023.9, 24.96]
        - [2024.0, 24.83]
        - [2024.1, 24.7]
        - [2024.2, 24.57]
        - [2024.3, 24.45]
        - [2024.4, 24.32]
        - [2024.5, 24.2]
        - [2024.6, 24.07]
        - [2024.7, 23.95]
        - [2024.8, 23.83]
        - [2024.9, 23.71]
        - [2025.0, 23.59]
        - [2025.1, 23.47]
        - [2025.2, 23.35]
        - [2025.3, 23.24]
        - [2025.4, 23.12]
        - [2025.5, 23.0]
        - [2025.6, 22.89]
        - [2025.7, 22.78]
        - [2025.8, 22.66]
        - [2025.9, 22.55]
        - [2026.0, 22.44]
        - [2026.1, 22.33]
        - [2026.2, 22.22]
        - [2026.3, 22.11]
        - [2026.4, 22.0]
        - [2026.5, 21.89]
        - [2026.6, 21.78]
        - [2026.7, 21.67]
        - [2026.8, 21.57]
        - [2026.9, 21.46]
        - [2027.0, 21.35]
        - [2027.1, 21.25]
        - [2027.2, 21.14]
        - [2027.3, 21.04]
        - [2027.4, 20.94]
        - [2027.5, 20.83]
        - [2027.6, 20.73]
        - [2027.7, 20.63]
        - [2027.8, 20.53]
        - [2027.9, 20.42]
        - [2028.0, 20.32]
        - [2028.1, 20.22]
        - [2028.2, 20.12]
        - [2028.3, 20.02]
        - [2028.4, 19.92]
        - [2028.5, 19.82]
        - [2028.6, 19.72]
        - [2028.7, 19.62]
        - [2028.8, 19.53]
        - [2028.9, 19.43]
        - [2029.0, 19.33]
        - [2029.1, 19.23]
        - [2029.2, 19.13]
        - [2029.3, 19.04]
        - [2029.4, 18.94]
        - [2029.5, 18.84]
        - [2029.6, 18.75]
        - [2029.7, 18.65]
        - [2029.8, 18.56]
        - [2029.9, 18.46]
        - [2030.0, 18.36]
        - [2030.1, 18.27]
        - [2030.2, 18.17]
        - [2030.3, 18.08]
        - [2030.4, 17.98]
        - [2030.5, 17.89]
        - [2030.6, 17.79]
        - [2030.7, 17.7]
        - [2030.8, 17.6]
        - [2030.9, 17.51]
        - [2031.0, 17.42]
evidence:
  - label: "13 against 32 years, 2 ln L, e up to 0.75"
    value: "4.8 (48 speeds), 14.1 (45 speeds), 8.9 (HARPS only)"
  - label: "Mass at 12 to 14 years"
    value: "0.9 to 1.0 Jupiters"
  - label: "Our copy of the likelihood"
    value: "matches the four orbits of the entry to 0.01"
  - label: "Far companion in fake data copies it"
    value: "0 of 120 with 45 speeds; 12 of 60 with all 48"
  - label: "Node test with reversed speeds"
    value: "same score as with the real speeds"
  - label: "Our HARPS speeds"
    value: "agree with the entry to 1.2 m/s"
  - label: "Expected speed in March 2027 against 2012-13"
    value: "−2 (13 years), +21 (32 years), +42 m/s (100 years)"
---

## Findings

**The planet holds up, and the short orbit fits best. The 32-year orbit in the entry is not the best one, because its list of periods skipped 13 years.** The entry gives two answers: about 16 years if the orbit is nearly round, and 32 years if a long shape is allowed. We rebuilt its calculation and tried more periods.

**1. Our copy matches.** For the entry's four orbits, our version of its likelihood gives the same numbers, to 0.01. So the results below are a fair comparison.

**2. A 13-year orbit beats the 32-year orbit.** The entry tried 12, 14 and 16 years, but not 13. At some other periods its search also missed slightly better orbits. The table shows how much worse each period is than the best one, in 2 ln L, for shapes up to e = 0.75. The entry's own rule for the 95% range is 4 or less.

| Period (years) | Entry | All 48 speeds | Without the 3 doubtful speeds (45) | HARPS only (28) |
|---|---|---|---|---|
| 12 | 0.9 | 3.2 | 3.5 | 4.1 |
| **13** | not tried | **0** | **0** | **0** |
| 14 | 0.4 | 4.0 | 2.6 | 2.3 |
| 16 | 3.1 | 7.9 | 7.8 | 5.0 |
| 32 | 0 | 4.8 | 14.1 | 8.9 |
| 42 | 0.2 | 5.0 | 14.4 | 9.7 |
| 60 | 8.3 | 11.8 | 20.2 | 15.5 |

The entry's own program, fed with our 13-year orbit, confirms it: a BIC gain of 55.5, against 50.7 for its 32-year orbit.

**3. The mass is about 0.9 Jupiters.** For shapes up to e = 0.75, periods of 12 to 14 years stay in the range, with 0.9 to 1.0 Jupiters. For the rounder limit (e = 0.45), 12 to 16 years stay, with 0.9 to 1.1 Jupiters. The entry's upper values of 55 years and 2.75 Jupiters drop out. These ranges come from the 45 speeds.

**4. One old speed matters a lot.** A CORALIE speed from April 1999 is 46 m/s off. The entry flags it, but keeps it in the fit behind its 32-year orbit. It makes all early CORALIE speeds look noisy, and so hides the difference between the orbits.

**5. The "node test" does not show what the entry says.** The entry turns the orbit on the sky by 180 degrees, sees a much worse fit (+103 to +112), and reads this as proof that Gaia and the speeds agree. But the direction on the sky is free in the fit. We reversed the sign of all speeds and fitted again. The test gave exactly the same score. With shuffled speeds it also gave about the same (middle value 131, real 131). It only shows that Gaia sees a signal. The real evidence for the planet is the total fit, and that stays strong.

## Could a far companion look like this?

We made fake data from a long orbit plus noise, on the real dates, and ran the same comparison. The score is how much 12.5 or 13.5 years beats 32 to 100 years, for shapes up to e = 0.95.

| True orbit in the fake data | Speeds used | Real data | Fakes as high as the real data |
|---|---|---|---|
| 100 years | 45 | 14.6 | 0 of 60 |
| 32 years | 45 | 14.6 | 0 of 60 |
| 32 years | all 48 | 5.0 | 12 of 60 |

So the short orbit is well supported without the doubtful speeds. With all 48 speeds the 32-year orbit is not excluded.

## Checks on the data

- **Speeds.** We measured the 28 HARPS spectra again with our own code. The speeds agree with the entry's to 1.2 m/s. With them, 13 years beats 32 years by 15.4.
- **Speeds alone** show only a steady fall of 1.5 m/s per year. They do not show a turn. The turn comes from Gaia.
- **Gaia.** In the entry's 58 visits, the path bends, and the bend changes. Random shuffles of the visits never did this as well (20,000 tries). With our own stricter choice of 45 visits, 0.07% did. No single visit carries it.
- **Another recipe.** With the Brandt version of the Hipparcos-Gaia motion, and without the 1999 speed, 13 years beats 32 years by 22.

## Limits

- The best shape sits at the limit of e = 0.75. With a limit of 0.95 it settles near 0.8. The speeds stop in 2013, apart from one in 2015 and one in 2020, so nobody saw the fast part of the orbit around 2016 and 2017.
- The 13-year orbit fits the long-term Hipparcos-Gaia motion less well (chi2 5.9 for two numbers) than the 32-year orbit does (0.6). This is included in all scores.
- If very long shapes are allowed (e = 0.95) and all 48 speeds are used, even 100 years is only 6.1 worse. The upper limit on the period then depends on the shape limit and on the 1999 speed.
- Our first search missed some good orbits. We fixed this by starting from the entry's orbits and from neighbouring periods.

## Next steps

One or two good speeds in 2027 can decide. Expected speed in March 2027 (orbits from the 45 speeds), compared with 2012 and 2013, on the same instrument scale:

| Orbit | Speed (m/s) |
|---|---|
| 13 years | −2 to −1 |
| 16 years | +2 |
| 32 years | +21 |
| 100 years | +42 |

HARPS changed its fibres in 2015, which moves its speeds by about 15 m/s. So a new spectrum alone is not enough. The jump must be measured too, for example with quiet stars seen before and after.
