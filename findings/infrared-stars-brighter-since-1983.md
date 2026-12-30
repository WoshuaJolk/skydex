---
id: infrared-stars-brighter-since-1983
name: "Which bright infrared stars were still faint in 1983? Nine of 24,330, and all nine were known"
short_description: "Of 24,330 bright infrared stars of 2006, nine had lit up since 1983. All nine were already known."
claim: "We compared 24,330 bright infrared stars of 2006 and 2007 (3 janskys or more, no listed neighbor) with satellite maps of 1983 (IRAS) and 1996 (MSX). Nine had become at least five times brighter and were still bright in 2010: V1280 Scorpii, V838 Monocerotis, V445 Puppis, FG Sagittae, Sakurai's star, V2494 Cygni, WISE J180956.27-330500.2, V583 Cassiopeiae and DZ Crucis. All nine were already known. Six of them give a rate: about one such star every two years (0.5 a year, 95% range 0.24 to 1.2), or 0.8 a year with the losses we know of. The search can't see crowded places, stars that lit up after 2007, or stars that had faded again by 2010. Within 5 degrees of the Milky Way's middle line it misses most stars that lit up between 1983 and 1996."
claim_type: measurement
kind: variable-star-population
uat:
- Infrared sources
- Circumstellar dust
- Eruptive variable stars
- Sky surveys
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-30'
status: finding
viewer: data-plot
images:
  cutout: null
  figure: findings/assets/infrared-stars-brighter-since-1983/nine-stars.webp
  figure_caption: "The nine in 1983, 1996, and 2006/07. Open signs with an arrow: not seen, at most this bright. No 1996 sign: not mapped then. For V445 Puppis the blue sign is from 2010."
summary_rows:
- label: Lit up since 1983
  value: "9 of 24,330"
  dim: "at least five times brighter, still bright in 2010; all nine already known"
- label: How often
  value: "about one every two years"
  dim: "0.5 a year (0.24 to 1.2), or 0.8 with the losses we know of"
- label: Already there in 1983 or 1996
  value: "24,222 of 24,330"
  dim: "with at least a fifth of their light of 2006/07"
- label: Can't tell, or faint in 2010
  value: "99 of 24,330"
  dim: "crowded places, near stars that moved, single false values"
- label: Known rises found in the test
  value: "5 of 6"
  dim: "the sixth lies in a crowd near the galaxy's center"
- label: Made-up rises that come back
  value: "95, 88, 97 of 100"
  dim: "in the old maps only: beyond 10 degrees from the Milky Way's middle line, 5 to 10, within 5. Within 5 this holds for rises after 1996; for earlier ones it is 31"
reproduce:
  command: python3 findings/code/infrared-stars-brighter-since-1983/check.py
  files:
  - path: findings/code/infrared-stars-brighter-since-1983/chart.csv
    label: The numbers in the chart
  - path: findings/code/infrared-stars-brighter-since-1983/check.py
    label: Counts the numbers again (plain Python, no packages)
  - path: findings/code/infrared-stars-brighter-since-1983/README.md
    label: "All rules, tests and limits in full"
  - path: findings/code/infrared-stars-brighter-since-1983/nine.csv
    label: "The nine: brightness in 1983, 1996, 2006/07 and 2010"
  - path: findings/code/infrared-stars-brighter-since-1983/listed-in-1983.csv
    label: "The 21,810 stars that IRAS lists in 1983"
  - path: findings/code/infrared-stars-brighter-since-1983/other-stars.csv
    label: "The other 2,520 stars and what the old lists say"
  - path: findings/code/infrared-stars-brighter-since-1983/exam.csv
    label: "The tests before the search: planned marks and results"
  - path: findings/code/infrared-stars-brighter-since-1983/known-rises.csv
    label: The known rises used in the test
  - path: findings/code/infrared-stars-brighter-since-1983/recount.py
    label: "Makes the two star tables from the public lists (numpy, scipy)"
  - path: findings/code/infrared-stars-brighter-since-1983/draw.py
    label: Draws the picture (matplotlib, pillow)
  repo: null
  data_inputs: "AKARI/IRC (VizieR II/297); IRAS Point Source and Faint Source Catalogs (II/125, II/156A) with their lists of rejected sources and the small structures (IRSA); IRIS map at 12 micrometers (CADE); MSX6C (V/114) and MSX pictures (CDS); WISE All-Sky and AllWISE (IRSA); 2MASS."
credit:
  observed_by: "IRAS (1983), MSX (1996), AKARI (2006 to 2007), WISE (2010), 2MASS"
  measured_by: "Lists and maps: the teams of these satellites; IRIS map: Miville-Deschênes and Lagache 2005"
  found_by: "The nine stars: the authors named under 'Who saw it before' and those they cite. The comparison and the rate: @emrgnt-cmplxty"
data:
  survey: "IRAS; MSX; AKARI/IRC; WISE; 2MASS"
  release: "IRAS PSC 2.1, FSC 2.0 and reject lists; IRIS; MSX6C; AKARI/IRC of 2010; WISE All-Sky; AllWISE"
  usage_rules: "Public archive data. AKARI is a JAXA project with the participation of ESA. WISE is a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA. The lists came from VizieR (CDS, Strasbourg) and IRSA. Our tables and the picture: CC BY 4.0."
known_check:
  date: '2026-12-30'
  sources:
  - "SIMBAD, VSX and GCVS for the nine"
  - "Onozato and others 2015 (arXiv 1501.05721), Gandhi and others 2012 (arXiv 1204.5745), Rao and Lambert 2015 (arXiv 1412.7623), Burris and others 2023 (arXiv 2306.11945)"
  - "Two web searches for a comparison of IRAS with AKARI or WISE"
  - "Skydex, live index of 30 December 2026 and all texts (copy of 29 December), by subject and by the nine names"
  result: "All nine are known and described in papers. Onozato and others compared the same satellites before us, for sources that IRAS lists well and north of -30 degrees, and found four risen sources, two of our nine among them. Gandhi and others looked for stars like Sakurai's in the first part of WISE's sky and found one that IRAS doesn't list. We found no comparison of the whole sky that also takes stars IRAS doesn't list, and no rate. On Skydex, iras-07230-2420-outburst-ended, 2mass-j18083208-1725549 and others follow single stars since 1983; none compares whole lists."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/infrared-stars-brighter-since-1983/chart.csv", "x": "in_1983", "y": ["in_2006"], "by": "what", "log": "xy"}
    mode: "scatter"
    x_label: "Brightness in 1983 (janskys)"
    y_label: "Brightness in 2006/07 (janskys)"
    x_log: true
    y_log: true
    series:
      - label: "Also there in 1983 (1 star in 30 shown)"
        style: points
        points:
          [[54.4, 54.08], [2.75, 3.531], [9.1, 8.937], [6.5, 8.65], [16, 12.75], [13.3, 16.92], [25, 25.84], [2.72, 3.478],
           [15.9, 20.65], [2.59, 3.049], [2.649, 3.504], [6.7, 5.875], [2.72, 3.524], [8.02, 10.68], [3.727, 4.588], [6.31, 6.389],
           [2.7, 3.509], [15.05, 20.57], [10.66, 7.53], [3.44, 4.265], [289, 41.37], [2.94, 4.06], [4.17, 5.361], [2.69, 3.152],
           [2.65, 3.131], [2.73, 3.907], [27.6, 21.78], [3.84, 4.904], [3.85, 4.946], [3.52, 3.81], [4.71, 5.887], [3.74, 4.668],
           [6.15, 8.43], [4.03, 4.092], [11.3, 12.79], [62.3, 62.19], [5.85, 4.429], [8.52, 8.804], [13.2, 17.18], [5.69, 6.545],
           [6.26, 8.598], [2.48, 3.074], [2.83, 3.704], [16.6, 23.08], [5.47, 4.295], [3.22, 4.198], [4.97, 6.169], [3.22, 4.371],
           [5.41, 6.917], [5.66, 7.35], [14.6, 19.33], [4.1, 5.43], [2.98, 3.875], [3.65, 3.955], [2.63, 3.453], [10.1, 12.67],
           [32.2, 23.01], [3.75, 3.513], [15.3, 12.3], [13.8, 19.5], [2.9, 4.039], [8.13, 10.39], [2.23, 3.005], [9.62, 13],
           [5.79, 7.078], [6.306, 7.494], [13.4, 14.24], [5.728, 7.348], [3.23, 3.437], [282, 173.3], [3.11, 3.962], [157, 169.7],
           [4.24, 5.661], [5.54, 7.287], [5.04, 4.045], [2.86, 3.671], [6.79, 6.082], [3.18, 3.418], [21.13, 22.76], [3.16, 3.214],
           [3.75, 5.02], [10.7, 9.269], [33, 31.88], [7.77, 6.463], [146.4, 135], [20, 11.69], [3.01, 3.164], [2.93, 3.967],
           [2.83, 3.103], [2.59, 3.423], [4.11, 5.32], [18.9, 17.11], [3.8, 5.007], [7.74, 3.389], [2.6, 3.332], [3.031, 5.107],
           [8.65, 11.1], [2.44, 3.047], [8.08, 10.47], [3.81, 4.231], [12.8, 15.56], [3.514, 4.499], [4.9, 6.557], [3.66, 4.124],
           [4.42, 4.974], [2.362, 3.153], [7.7, 9.233], [5.73, 5.694], [2.539, 3.057], [5.34, 5.075], [2.63, 3.223], [5.41, 5.729],
           [7.24, 6.401], [3.561, 3.005], [2.33, 3.112], [6.29, 3.681], [2.795, 3.166], [6.81, 8.588], [21, 18.28], [2.55, 3.414],
           [4.3, 4.38], [5.062, 6.043], [2.82, 3.534], [2.468, 3.16], [7.3, 6.463], [4.75, 5.78], [10.8, 8.693], [5.6, 5.052],
           [19.6, 20.51], [12.33, 13.78], [5.613, 7.45], [8.36, 9.421], [10.32, 13.57], [3.63, 4.568], [2.96, 4.086], [3.83, 5.997],
           [2.7, 3.6], [15.6, 19.79], [2.805, 3.483], [2.97, 4.056], [9.28, 7.682], [8.74, 8.259], [3.158, 3.847], [3.9, 5.219],
           [32.5, 40.12], [3.9, 4.313], [14.2, 18.78], [292, 240], [12.6, 9.184], [45.7, 42.09], [4.836, 9.195], [4.86, 3.174],
           [3.29, 4.163], [3.18, 3.886], [3, 5.842], [4.536, 5.855], [3.74, 3.728], [7.33, 9.244], [5.78, 6.393], [5.54, 4.063],
           [3.541, 4.404], [2.55, 3.35], [3.72, 5.03], [7.79, 7.944], [8.569, 6.351], [9.71, 9.257], [63.85, 38.47], [16.1, 12.4],
           [8.99, 11.53], [5.94, 3.619], [86.9, 113.7], [10.9, 14.45], [104, 87.42], [4.26, 5.779], [4.15, 5.517], [31.71, 38.76],
           [5.05, 4.384], [17, 14.03], [69.57, 66.38], [13.3, 16.62], [27.4, 26.45], [69.72, 70.58], [19.1, 12.86], [19.1, 18.21],
           [11.7, 10.76], [9.11, 9.056], [21.7, 26.7], [5.787, 6.708], [4.07, 5.086], [3.05, 3.67], [3.76, 3.53], [114.5, 92.25],
           [3.49, 4.646], [3.29, 3.629], [6.8, 4.506], [5.8, 6.518], [28.67, 16.51], [42.7, 44.86], [3.85, 4.973], [3.08, 4.218],
           [3.98, 3.491], [6.901, 5.499], [72.27, 3.448], [12.75, 10.65], [4.09, 5.537], [15.9, 20], [3.067, 4.4], [12.6, 7.358],
           [3.27, 4.326], [12.9, 17.74], [9.479, 11.68], [7.17, 9.302], [8.42, 8.092], [5.491, 3.732], [10.6, 12.2], [2.17, 3.118],
           [63.7, 89.06], [3.64, 3.286], [9.15, 12.62], [4.11, 3.712], [95, 55.32], [7.02, 9.512], [12.63, 6.73], [5.3, 4.542],
           [17.8, 14.75], [43.3, 59.18], [3.57, 3.369], [7.49, 7.461], [18.33, 25.6], [2.87, 3.543], [5.71, 7.822], [4.36, 3.461],
           [130, 89.27], [8.67, 5.683], [2.62, 3.473], [17.8, 22.88], [171, 92.5], [4.8, 6.605], [6.594, 5.183], [3.13, 3.924],
           [6.19, 4.717], [15.4, 20.14], [2.242, 3.106], [5.99, 8.086], [26.66, 33.68], [2.62, 3.411], [9.472, 12.81], [13.59, 14.19],
           [12.3, 11.56], [11.9, 13.47], [5.39, 3.024], [21.5, 21.48], [4.47, 4.723], [33.3, 24.6], [5.052, 5.086], [4.19, 5.825],
           [10.91, 10.23], [4.76, 6.186], [3.7, 3.488], [22.9, 17.42], [23.77, 31.61], [3.52, 4.814], [2.36, 3.31], [16.6, 13.87],
           [13.6, 12.62], [2.82, 3.487], [5.283, 4.803], [3.29, 4.431], [13.5, 7.622], [7.81, 10.29], [9.28, 12.63], [23.6, 33.74],
           [10.9, 9.989], [2.42, 3.023], [9.03, 12.31], [3.98, 5.273], [3.01, 3.125], [3.53, 3.671], [4.01, 5.528], [3.6, 3.917],
           [109, 111.5], [2.86, 3.666], [161, 174.4], [7.61, 4.801], [5.78, 10.08], [12.54, 15.95], [2.86, 3.884], [6.4, 7.769],
           [3.58, 3.757], [30.1, 19.84], [5.24, 6.215], [4.13, 5.734], [14.6, 12.99], [8.038, 7.426], [2.59, 3.608], [11.5, 8.311],
           [4.24, 3.21], [5.006, 5.771], [3.42, 3.921], [16.35, 5.855], [10, 4.039], [35.2, 29.88], [6.61, 5.761], [4.43, 5.591],
           [5.31, 5.507], [3.89, 3.522], [11.79, 12.64], [3.833, 3.198], [11.48, 15.68], [14, 13.23], [4.531, 5.744], [5.67, 6.644],
           [13.8, 10.73], [7.27, 5.376], [37.7, 56.26], [18.4, 24.98], [7.42, 8.102], [4.87, 4.713], [6, 7.909], [34.4, 10.6],
           [6.608, 8.688], [2.38, 3.272], [2.61, 3.647], [2.92, 3.278], [10.35, 8.903], [3.32, 4.774], [6.7, 5.843], [4.762, 3.804],
           [2.445, 3.381], [21.97, 10.54], [5.41, 5.441], [7.715, 4.393], [5.99, 5.892], [7.052, 5.109], [9.74, 6.191], [14.24, 11.73],
           [3.58, 4.393], [2.55, 3.236], [5.96, 7.948], [52.1, 37.88], [23, 22.88], [2.88, 3.614], [3.67, 5.083], [10.55, 9.311],
           [7.1, 5.401], [13.3, 16.57], [67.5, 54.94], [4.318, 3.417], [4.77, 5.156], [3.182, 4.24], [2.906, 4.049], [3.734, 3.053],
           [23.4, 15.82], [9.47, 11.33], [40.5, 35.03], [8.12, 5.777], [15.1, 20.27], [5.419, 5.997], [10.96, 9.067], [43, 28.18],
           [16.1, 16.59], [5.51, 3.966], [27.7, 19.89], [69.2, 94.97], [16.3, 21.73], [2.8, 3.596], [3.83, 4.432], [6.81, 7.372],
           [3.22, 4.18], [21.3, 7.983], [3.73, 4.751], [13.95, 8.702], [4.567, 3.268], [4.24, 3.861], [34.3, 29.45], [4.93, 4.157],
           [7.385, 4.605], [13, 8.461], [25.3, 42.71], [2.33, 3.218], [6.651, 5.639], [30.1, 41.71], [19.6, 14.45], [4.712, 3.236],
           [25, 34.35], [3.55, 4.111], [7.03, 6.938], [12.5, 18.2], [12.1, 11.38], [3.37, 4.389], [60.5, 90.38], [6.3, 4.665],
           [8.344, 4.379], [7.976, 7.166], [4.91, 3.878], [5.927, 8.202], [2.83, 3.378], [4.62, 4.791], [2.89, 3.978], [1.94, 3.589],
           [4.986, 6.74], [2.333, 3.714], [16.8, 17.2], [3.49, 3.186], [25.13, 30.04], [10.9, 9.963], [40.1, 14.97], [9.251, 8.934],
           [6.91, 6.894], [3.88, 3.763], [10.4, 10.82], [7.74, 9.823], [3.26, 3.003], [6.693, 5.851], [6.14, 5.691], [4.48, 5.295],
           [6.431, 6.288], [8.12, 10.92], [3.976, 3.473], [25.6, 20.66], [50, 40.29], [37.66, 34.83], [4.01, 4.147], [2.35, 3.223],
           [14.11, 8.896], [2.69, 3.22], [24.1, 19.6], [13.2, 14], [2.58, 3.778], [9.26, 3.52], [5.38, 4.655], [2.66, 4.021],
           [4.64, 3.854], [3.4, 4.193], [4.99, 6.266], [4.171, 3.169], [9.74, 9.729], [11.9, 8.494], [18.2, 24.24], [8.336, 3.122],
           [39.91, 15.71], [4.68, 4.018], [7.27, 8.094], [14.5, 16.21], [31.2, 15.48], [14.27, 6.981], [6.05, 5.217], [5.16, 6.678],
           [6.05, 3.127], [3.91, 3.438], [13.1, 13.06], [5.39, 4.143], [6.68, 8.732], [7.961, 3.74], [4.52, 4.615], [3.035, 3.265],
           [9.243, 6.123], [12.64, 15.47], [3.818, 3.601], [20.16, 11.26], [6.23, 5.17], [5.651, 4.072], [2.3, 6.73], [7.49, 8.459],
           [4.91, 4.086], [2.35, 3.686], [3.72, 3.115], [17.6, 16.41], [5.65, 7.098], [5.94, 4.107], [21.4, 15.25], [27.9, 27.63],
           [18.3, 18], [6.46, 3.152], [10.2, 9.483], [4.19, 5.602], [25.1, 9.597], [3.26, 3.64], [6.66, 9.456], [3.24, 3.552],
           [5.17, 6.16], [6.26, 5.37], [7.98, 4.909], [4.587, 3.597], [11.6, 8.223], [4.13, 4.197], [13.2, 13.18], [15.5, 9.932],
           [7.81, 5.569], [2.72, 3.514], [4.74, 3.119], [4.7, 3.393], [3.39, 3.051], [14.4, 3.918], [6.67, 7.906], [4.42, 3.248],
           [3.24, 3.014], [9.74, 5.072], [5.68, 5.486], [4.34, 5.969], [3.61, 3.826], [4.12, 4.921], [220, 228.9], [39.1, 28.08],
           [6.44, 4.81], [17.3, 17.45], [6.61, 3.091], [2.77, 3.634], [11.4, 8.939], [24.04, 4.723], [2.89, 3.972], [27.4, 21.15],
           [4.68, 5.325], [28.2, 36.52], [60.33, 25.98], [28.3, 20.4], [3.74, 4.01], [3.37, 4.381], [16.5, 15.66], [4.09, 5.187],
           [35.1, 36.92], [56.24, 67.45], [6.58, 10.24], [3.99, 3.367], [3.17, 7.463], [3.72, 3.55], [24.6, 12.6], [3.022, 3.146],
           [3.92, 5.064], [5.058, 3.409], [3.78, 3.552], [6.99, 4.634], [101.4, 77.59], [13.23, 12.42], [11.34, 5.764], [8.237, 4.008],
           [3.85, 3.195], [5.84, 3.666], [6.13, 3.109], [2.05, 3.063], [6.575, 5.092], [11.67, 4.799], [4.17, 5.574], [4.39, 4.282],
           [7.47, 6.98], [4.96, 5.621], [3.495, 3.998], [6.04, 5.613], [12.1, 6.472], [3.771, 4.787], [4.22, 3.762], [5.802, 6.057],
           [6.56, 9.204], [11.5, 7.141], [22.71, 13.86], [5.678, 5.779], [6.23, 6.648], [4.39, 4.403], [5.499, 4.028], [4.41, 5.767],
           [2.91, 4.859], [4.67, 4.711], [5.01, 6.677], [3.96, 5.097], [5.246, 4.721], [3.47, 4.296], [13.01, 16.12], [2.95, 3.888],
           [12.8, 7.687], [254, 203.5], [5.56, 3.879], [2.88, 3.825], [3, 4.2], [2.58, 3.364], [9.05, 6.729], [3.804, 3.849],
           [15.4, 12.49], [14.92, 9.391], [3.79, 4.104], [3.375, 3.511], [3.563, 4.722], [2.46, 3.235], [3.533, 4.821], [5.524, 6.538],
           [10.5, 7.607], [9.011, 12.09], [4.01, 3.129], [3.57, 4.516], [112, 58.82], [3.77, 3.309], [7.791, 5.213], [36.3, 23.77],
           [4.342, 6.541], [3.17, 4.295], [13.2, 10.84], [29.7, 18.6], [24.18, 24.96], [3.19, 4.061], [34.7, 16.06], [5.196, 4.479],
           [8.69, 9.315], [7.378, 7.147], [4.57, 6.185], [6.808, 7.32], [3.08, 4.034], [6.39, 7.508], [56.94, 53.29], [6.55, 4.297],
           [105, 96.15], [6.32, 7.902], [97.8, 54.45], [5.19, 6.86], [3.893, 5.011], [4.989, 3.016], [6.79, 5.82], [10.7, 12.99],
           [14.09, 16.14], [23.2, 28.18], [31.9, 33.71], [5.43, 3.553], [5.205, 4.929], [9.9, 10.72], [3.28, 3.478], [5.635, 5.655],
           [2.43, 3.203], [15.2, 4.703], [8.71, 5.274], [3.54, 3.168], [5.95, 6.959], [90.55, 78.97], [2.55, 3.412], [6.756, 6.983],
           [3.445, 4.682], [39.79, 53.46], [2.93, 3.199], [4.086, 4.526], [2.98, 3.342], [3.47, 3.751], [7.33, 9.605], [2.79, 3.778],
           [39.2, 25.14], [8.94, 12.42], [12.3, 10.72], [4.39, 5.806], [5.28, 7.277], [16.69, 14.64], [42.41, 40.73], [39.14, 41.51],
           [21.9, 25.58], [3.782, 4.286], [7.99, 9.872], [50.37, 18.94], [5.2, 7.038], [4.508, 3.941], [185.5, 137.9], [4.08, 4.8],
           [3.05, 3.348], [21.7, 29.12], [3.403, 3.345], [16.1, 16.74], [12.2, 12.5], [19, 26.27], [8.726, 8.449], [20.62, 19.65],
           [63.1, 66.54], [5.04, 7.03], [11.7, 18.45], [3.36, 3.386], [21.8, 28.49], [3.52, 4.385], [22.4, 23.38], [26, 18.88],
           [5.03, 6.283], [18.5, 25.18], [10.3, 11.99], [16.2, 22.46], [18.61, 20.44], [7.198, 5.051], [33.6, 45.12], [7.15, 6.546],
           [2.32, 3.051], [4.114, 3.378], [11.7, 9.78], [5.708, 7.211], [4.92, 3.989], [4.34, 5.296], [5.126, 6.709], [10, 10.42],
           [64.7, 57.39], [5.28, 6.662], [5.29, 7.004], [10.8, 7.533], [5.67, 6.243], [3.87, 5.019], [22.1, 30.35], [5.191, 6.816],
           [2.59, 3.347], [3.834, 4.439], [4.93, 6.135], [10.2, 13.68], [11.7, 12.96], [2.83, 3.7], [87.3, 61.97], [2.44, 3.218],
           [3.85, 4.894], [4.42, 5.553], [7.327, 9.592], [144.9, 102.7], [2.52, 3.056], [3.54, 4.45], [3.75, 5.457], [5.598, 7.77],
           [5.023, 5.463], [5.04, 10.07], [8.97, 12.22], [4.41, 5.492], [9.66, 13.34], [18.19, 26.91], [6.13, 6.27], [14.5, 15.15],
           [6.72, 7.896], [13.4, 16.76], [7.51, 5.611], [27.5, 28.84], [5.64, 6.446]]
      - label: "The nine: seen in 1983, but weaker"
        style: points
        points:
          [[0.344, 8.729], [0.951, 4.969]]
      - label: "The nine: at most this bright in 1983"
        style: points
        points:
          [[1.08, 23], [0.25, 20.11], [0.6, 20.83], [0.437, 14.06], [1.27, 13.26], [0.78, 5.168], [2.23, 3.122]]
      - label: "Delta Scorpii, not counted"
        style: points
        points:
          [[3.4, 17.17]]
      - label: "Five times brighter than in 1983"
        style: line
        points:
          [[0.2, 1], [60, 300]]
---

## Plain-language summary

Some stars throw off gas that turns to dust. The dust hides the star from our eyes and glows in infrared light instead. We asked which bright infrared stars of 2006 were still faint in 1983, when the satellite IRAS mapped nearly the whole sky in infrared light.

**The answer is nine of 24,330, and all nine were already known.** So this search found no overlooked star. A few could still hide where it sees badly. A star like this, bright enough and glowing for years, lights up about once every two years, probably somewhat more often.

## Who saw it before

The nine belong to the authors of the papers linked in the table and to those they cite. In the table's order these are Chesneau and others 2008, Munari and others 2002, Ashok and Banerjee 2003, Gehrz and others 2005, Duerbeck and Benetti 1996, Magakian and others 2013, Gandhi and others 2012, Onozato and others 2015, and Rushton and others 2008. [Onozato and others 2015](https://arxiv.org/abs/1501.05721) compared the same satellites before us, for stars that IRAS lists well. They found four risen sources, among them V2494 Cygni and V583 Cassiopeiae. A star IRAS doesn't list couldn't come out there. [Gandhi and others 2012](https://arxiv.org/abs/1204.5745) found theirs, a star that IRAS doesn't list, in the first part of WISE's sky. [Rao and Lambert 2015](https://arxiv.org/abs/1412.7623) and [Burris and others 2023](https://arxiv.org/abs/2306.11945) made such comparisons for a rare kind of soot-making star.

## Methods

1. **Stars of 2006 and 2007:** every point without a listed neighbor that the satellite AKARI saw with 3 janskys or more (a unit of brightness) at 9 micrometers. That gives 22,613. Another 1,717 have no value there. For them the brightness counts that the satellite WISE saw in 2010.
2. **Old maps:** IRAS in 1983 for the whole sky, MSX in 1996 for the Milky Way's band. At least one of them must show less than a fifth of the later light at the star's place. We asked its list of stars first, then the map itself.
3. **2010:** WISE must still see at least a third of the light.

We built the method on a quarter of the sky. Then we fixed the rules and the marks, passed the tests, and opened the rest once.

## Results

| Star | What it is | 1983 | 1996 | 2006/07 | 2010 |
|---|---|--:|--:|--:|--:|
| [V1280 Scorpii](https://doi.org/10.1051/0004-6361:200809485) | nova of 2007 with much dust | below 1.1 | not mapped | 23.0 | 33.0 |
| [V838 Monocerotis](https://doi.org/10.1051/0004-6361:20020715) | two stars that merged in 2002 | below 0.25 | below 0.1 | 20.1 | 36.5 |
| [V445 Puppis](https://doi.org/10.1051/0004-6361:20031160) | helium nova of 2000 | below 0.6 | below 0.1 | no value | 20.8 |
| [FG Sagittae](https://doi.org/10.1086/428569) | burnt-out star that lit up again, dust since 1992 | below 0.44 | not mapped | 14.1 | 14.6 |
| [Sakurai's star](https://doi.org/10.1086/310241) | burnt-out star that lit up again in 1996 | below 1.3 | below 0.11 | 13.3 | 30.2 |
| [V2494 Cygni](https://doi.org/10.1093/mnras/stt626) | young star in a long outburst | 0.34 | 3.9 | 8.7 | 18.7 |
| [WISE J1810-3305](https://doi.org/10.1088/2041-8205/751/1/L1) | giant that wrapped itself in dust | below 0.78 | not mapped | 5.2 | 8.3 |
| [V583 Cassiopeiae](https://doi.org/10.1093/pasj/psv008) | old giant that makes soot | 0.95 | 3.2 | 5.0 | 4.1 |
| [DZ Crucis](https://doi.org/10.1111/j.1365-2966.2008.13031.x) | nova of 2003 with dust | below 2.2 | below 0.1 | 3.1 | 1.2 |

*Janskys, at 12 micrometers (1983, 2010), 8.3 (1996), and 9 (2006/07).*

In the chart the nine lie left of the line, except DZ Crucis: there the map of 1983 is too noisy, and only 1996 shows the rise. V583 Cassiopeiae and DZ Crucis only just pass. V583 Cassiopeiae rose 5.2 times between 12 micrometers in 1983 and 9 in 2006, but only 4.3 times when both years are taken at 12. IRAS's list shows its rise. The map of 1983 is too noisy there to say.

Of the others, the old maps show 24,222 with at least a fifth of their light. For 99 we can't tell, or WISE saw them faint or not at all.

**How often?** Three stars rose in the 10 years after 1996 near the Milky Way's middle line, three in the 23.5 years after 1983 farther out. With the share the search finds, that is 0.52 a year, with 95% certainty between 0.24 and 1.2. That range covers only the luck of small numbers. Three known losses all push the number up. AKARI [misses a third of the bright sources near the galaxy's center](https://skydex.org/akari-list-gaps-milky-way-center) (corrected for that: 0.63). V445 Puppis can't be counted by this rule (with it: 0.64). Delta Scorpii fell at the last step (with it: 0.57). All three together give 0.8 a year. We put this calculation together after the look. The plan had only said that both maps are counted apart, and it had promised the correction for AKARI's gaps.

## How well was it tested?

- **Known rises:** 5 of 6 passed, as asked. Three of the six stood in our own plan, so only the other three were a real test. Two of them passed. All six were still bright in 2010, so this hardly tested the later steps.
- **Made-up rises:** 95 of 100 came back more than 10 degrees from the Milky Way's middle line, 88 at 5 to 10 degrees, 97 within 5 (needed: 85, 70, 80). This asked only the old maps, and the 97 holds for rises after 1996. The last step also wants two steady stars nearby for comparison. Beyond 10 degrees one place in three doesn't have them, so there the whole way lets through at most 63 in 100. The map must also show these stars at the right brightness. That leaves 54. Only Delta Scorpii fell that way, a known star that grew five times brighter when a [disk of gas](https://doi.org/10.1051/0004-6361:20010911) formed around it.
- **Two tests could hardly fail.** They looked for listed stars in the pictures of the same satellite (385 of 400, and 60 of 60 right). They check our program, not the search.
- **Second count:** four programs, written apart, give the same numbers for the 22,613 stars, and two of them for the 1,717.

## What it can't see

- **Stars near the Milky Way's middle line that lit up between 1983 and 1996.** Only the map of 1983 could show them, and it is too coarse for that crowd. Within 5 degrees 31 of 100 made-up rises come back from it. By our own rate four or five such stars should have lit up there in those years. We found two. And 797 of our stars are listed as bright only in 1996. Whether they were bright in 1983, too, we don't know.
- **Crowded places.** One bright source in ten has a neighbor or isn't a clear point and was left out.
- **Stars that lit up after 2007,** and those that had faded again by 2010. V1047 Centauri, a dusty nova of 2005, was lost that way.
- **Weak or far stars.** At the distance of the galaxy's center, 3 janskys means 2,700 to 11,500 times the Sun's light, depending on how warm the dust is.
- **Smaller rises.** Nine more stars seem to have risen three to five times. Nobody has looked at them.

Eight of the nine had helped us build or test the method. Only DZ Crucis came out without help. So the search shows that nothing it could see was overlooked, not that it would find every unknown star.

NASA's planned satellite NEO Surveyor will map the sky at similar wavelengths. Then the same comparison would cover more than 40 years.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
