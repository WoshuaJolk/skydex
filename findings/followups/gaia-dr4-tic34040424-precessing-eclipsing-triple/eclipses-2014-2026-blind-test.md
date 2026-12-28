---
parent: gaia-dr4-tic34040424-precessing-eclipsing-triple
id: eclipses-2014-2026-blind-test
title: "TIC 34040424: 12 years of ASAS-SN images match the three-body forecast; the eclipses were fading before 2018"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "I refitted this triple star with my own code, using Gaia and TESS only. The forecast matches 139 ASAS-SN images taken in eclipse from 2014 to 2026: measured depth is 1.04 +- 0.02 times the forecast. In 2014 the eclipse was deeper than in 2018. The end in late 2028 holds."
reproduce:
  command: cd findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test && gcc -O3 -march=native -shared -fPIC orbit.c -lm -o libtri.so && python3 fore.py && python3 ctl.py && python3 season.py && python3 depth.py && python3 plotdata.py
  files:
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/orbit.c
      label: "Three-body orbit and eclipse depth"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/tri.py
      label: "Reader and helpers"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/fit.py
      label: "Fit to Gaia and TESS"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/polish.py
      label: "Final fit, entry vector and rivals"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/polish.txt
      label: "Output of polish.py"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/mc.py
      label: "Error chain"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/chain.txt
      label: "400 draws from the chain"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/best.txt
      label: "Best fit"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/best_1.txt
      label: "Start values, main solution"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/best_2.txt
      label: "Start values, rival 1"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/best_3.txt
      label: "Start values, rival 2"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/prep.py
      label: "Cleaning of the survey data"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/asassn.csv
      label: "ASAS-SN readings, cleaned"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/asas3.csv
      label: "ASAS-3 readings, cleaned"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/fore.py
      label: "Blind forecast for each image"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/fore.txt
      label: "Output of fore.py"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/ctl.py
      label: "Controls and rivals"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/ctl.txt
      label: "Output of ctl.py"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/depth.py
      label: "Test of the depth change"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/depth.txt
      label: "Output of depth.py"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/season.py
      label: "Start, end and timetable"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/season.txt
      label: "Output of season.py"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/plotdata.py
      label: "Plot data and last eclipses"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/plotdata.txt
      label: "Output of plotdata.py"
    - path: findings/followups/gaia-dr4-tic34040424-precessing-eclipsing-triple/code/eclipses-2014-2026-blind-test/nights.csv
      label: "Measured and forecast depth per night"
  data_inputs: "Gaia DR4 nss_multiple_orbits and nss_masses; TESS eclipse times, distances and speeds of the entry (v1.5.2); ASAS-SN Sky Patrol V3 (Shappee et al. 2014; Kochanek et al. 2017); ASAS-3 (Pojmanski 2002)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "TIC 34040424: dimming (mag)"
  series:
    - label: "ASAS-SN nights (new), at any moment of the eclipse"
      color: "#2563eb"
      style: points
      points:
        - [2014.7807, 0.1053]
        - [2017.5215, 0.0785]
        - [2017.9783, 0.0575]
        - [2018.6637, 0.0822]
        - [2018.7781, 0.0485]
        - [2019.4629, 0.0592]
        - [2019.5204, 0.066]
        - [2019.6346, 0.0712]
        - [2019.977, 0.088]
        - [2020.0343, 0.0487]
        - [2020.6048, 0.0464]
        - [2021.5756, 0.0601]
        - [2021.9184, 0.1149]
        - [2022.6034, 0.1138]
        - [2022.6609, 0.0916]
        - [2022.7751, 0.1318]
        - [2022.8318, 0.0652]
        - [2023.4602, 0.1255]
        - [2023.8594, 0.0445]
        - [2023.9169, 0.1237]
        - [2023.9742, 0.1366]
        - [2024.602, 0.114]
        - [2025.4587, 0.1286]
        - [2026.8292, 0.1142]
    - label: "Blind forecast for the same moments"
      color: "#f59e0b"
      style: points
      points:
        - [2014.7807, 0.1021]
        - [2017.5215, 0.0639]
        - [2017.9783, 0.0615]
        - [2018.6637, 0.0663]
        - [2018.7781, 0.0457]
        - [2019.4629, 0.0484]
        - [2019.5204, 0.0649]
        - [2019.6346, 0.069]
        - [2019.977, 0.0967]
        - [2020.0343, 0.0575]
        - [2020.6048, 0.0443]
        - [2021.5756, 0.044]
        - [2021.9184, 0.1133]
        - [2022.6034, 0.1067]
        - [2022.6609, 0.1042]
        - [2022.7751, 0.1149]
        - [2022.8318, 0.0479]
        - [2023.4602, 0.1271]
        - [2023.8594, 0.0428]
        - [2023.9169, 0.1248]
        - [2023.9742, 0.1251]
        - [2024.602, 0.1182]
        - [2025.4587, 0.1247]
        - [2026.8292, 0.107]
    - label: "Forecast at the middle of each main eclipse"
      color: "#111827"
      style: line
      points:
        - [2006.33, -0.0]
        - [2006.387, -0.0]
        - [2006.444, -0.0]
        - [2006.501, -0.0]
        - [2006.558, 0.0026]
        - [2006.615, 0.0063]
        - [2006.673, 0.0077]
        - [2006.73, 0.0073]
        - [2006.787, 0.0061]
        - [2006.844, 0.0054]
        - [2006.901, 0.0059]
        - [2006.958, 0.0083]
        - [2007.015, 0.0134]
        - [2007.072, 0.0211]
        - [2007.129, 0.0273]
        - [2007.186, 0.0259]
        - [2007.243, 0.0219]
        - [2007.301, 0.0262]
        - [2007.358, 0.0387]
        - [2007.415, 0.0506]
        - [2007.472, 0.0564]
        - [2007.529, 0.0565]
        - [2007.586, 0.0541]
        - [2007.643, 0.0519]
        - [2007.7, 0.0516]
        - [2007.757, 0.0547]
        - [2007.814, 0.0622]
        - [2007.872, 0.0728]
        - [2007.929, 0.0828]
        - [2007.986, 0.0855]
        - [2008.043, 0.0802]
        - [2008.1, 0.0794]
        - [2008.157, 0.0904]
        - [2008.214, 0.102]
        - [2008.271, 0.1064]
        - [2008.328, 0.1067]
        - [2008.386, 0.1064]
        - [2008.443, 0.1053]
        - [2008.5, 0.1045]
        - [2008.557, 0.1055]
        - [2008.614, 0.107]
        - [2008.671, 0.111]
        - [2008.728, 0.1151]
        - [2008.785, 0.1151]
        - [2008.842, 0.1152]
        - [2008.899, 0.1147]
        - [2008.956, 0.1154]
        - [2009.014, 0.1201]
        - [2009.071, 0.1207]
        - [2009.128, 0.1244]
        - [2009.185, 0.1244]
        - [2009.242, 0.1211]
        - [2009.299, 0.1188]
        - [2009.356, 0.1188]
        - [2009.413, 0.1235]
        - [2009.47, 0.1266]
        - [2009.527, 0.1275]
        - [2009.585, 0.1267]
        - [2009.642, 0.1268]
        - [2009.699, 0.1271]
        - [2009.756, 0.1271]
        - [2009.813, 0.1261]
        - [2009.87, 0.1251]
        - [2009.927, 0.1269]
        - [2009.984, 0.1262]
        - [2010.041, 0.1265]
        - [2010.099, 0.1249]
        - [2010.156, 0.1243]
        - [2010.213, 0.1256]
        - [2010.27, 0.1284]
        - [2010.327, 0.1318]
        - [2010.384, 0.1288]
        - [2010.441, 0.1291]
        - [2010.498, 0.1288]
        - [2010.555, 0.129]
        - [2010.612, 0.1295]
        - [2010.669, 0.1251]
        - [2010.727, 0.1443]
        - [2010.784, 0.1296]
        - [2010.841, 0.1443]
        - [2010.898, 0.1443]
        - [2010.955, 0.1443]
        - [2011.012, 0.1443]
        - [2011.069, 0.1443]
        - [2011.126, 0.1292]
        - [2011.183, 0.1285]
        - [2011.241, 0.1282]
        - [2011.298, 0.1285]
        - [2011.355, 0.1315]
        - [2011.412, 0.1284]
        - [2011.469, 0.1312]
        - [2011.526, 0.127]
        - [2011.583, 0.1256]
        - [2011.64, 0.1261]
        - [2011.697, 0.126]
        - [2011.754, 0.1306]
        - [2011.811, 0.1319]
        - [2011.869, 0.1268]
        - [2011.926, 0.125]
        - [2011.983, 0.1249]
        - [2012.04, 0.1261]
        - [2012.097, 0.1259]
        - [2012.154, 0.1251]
        - [2012.211, 0.1251]
        - [2012.268, 0.1262]
        - [2012.325, 0.1268]
        - [2012.383, 0.1273]
        - [2012.44, 0.1271]
        - [2012.497, 0.1268]
        - [2012.554, 0.1275]
        - [2012.611, 0.1267]
        - [2012.668, 0.1275]
        - [2012.725, 0.1274]
        - [2012.782, 0.1263]
        - [2012.839, 0.1227]
        - [2012.896, 0.1188]
        - [2012.954, 0.1188]
        - [2013.011, 0.1257]
        - [2013.068, 0.1247]
        - [2013.125, 0.1197]
        - [2013.182, 0.1194]
        - [2013.239, 0.1184]
        - [2013.296, 0.1193]
        - [2013.353, 0.1199]
        - [2013.41, 0.1201]
        - [2013.467, 0.1201]
        - [2013.524, 0.1199]
        - [2013.582, 0.1182]
        - [2013.639, 0.1152]
        - [2013.696, 0.1146]
        - [2013.753, 0.1146]
        - [2013.81, 0.1153]
        - [2013.867, 0.1152]
        - [2013.924, 0.115]
        - [2013.981, 0.1108]
        - [2014.038, 0.109]
        - [2014.096, 0.1098]
        - [2014.153, 0.1108]
        - [2014.21, 0.1112]
        - [2014.267, 0.1111]
        - [2014.324, 0.1111]
        - [2014.381, 0.1104]
        - [2014.438, 0.1069]
        - [2014.495, 0.1052]
        - [2014.552, 0.1031]
        - [2014.61, 0.1061]
        - [2014.667, 0.1086]
        - [2014.724, 0.107]
        - [2014.781, 0.1022]
        - [2014.838, 0.0971]
        - [2014.895, 0.0969]
        - [2014.952, 0.1003]
        - [2015.009, 0.1022]
        - [2015.066, 0.1027]
        - [2015.123, 0.1025]
        - [2015.18, 0.1014]
        - [2015.237, 0.097]
        - [2015.295, 0.0925]
        - [2015.352, 0.0893]
        - [2015.409, 0.0907]
        - [2015.466, 0.0969]
        - [2015.523, 0.0994]
        - [2015.58, 0.0927]
        - [2015.637, 0.0835]
        - [2015.694, 0.0814]
        - [2015.752, 0.0839]
        - [2015.809, 0.0887]
        - [2015.866, 0.0909]
        - [2015.923, 0.0917]
        - [2015.98, 0.0897]
        - [2016.037, 0.0856]
        - [2016.094, 0.0804]
        - [2016.151, 0.076]
        - [2016.208, 0.0762]
        - [2016.265, 0.0822]
        - [2016.323, 0.0883]
        - [2016.379, 0.0842]
        - [2016.437, 0.0751]
        - [2016.494, 0.0699]
        - [2016.551, 0.0715]
        - [2016.608, 0.0766]
        - [2016.665, 0.0811]
        - [2016.722, 0.0825]
        - [2016.779, 0.0815]
        - [2016.836, 0.0773]
        - [2016.893, 0.0726]
        - [2016.951, 0.0683]
        - [2017.008, 0.0669]
        - [2017.065, 0.0709]
        - [2017.122, 0.0787]
        - [2017.179, 0.0807]
        - [2017.236, 0.0718]
        - [2017.293, 0.0647]
        - [2017.35, 0.0648]
        - [2017.408, 0.0698]
        - [2017.465, 0.0751]
        - [2017.522, 0.0775]
        - [2017.579, 0.0774]
        - [2017.636, 0.0751]
        - [2017.693, 0.0704]
        - [2017.75, 0.0657]
        - [2017.807, 0.0638]
        - [2017.864, 0.0658]
        - [2017.921, 0.0738]
        - [2017.978, 0.0795]
        - [2018.035, 0.0752]
        - [2018.093, 0.0659]
        - [2018.15, 0.0639]
        - [2018.207, 0.0683]
        - [2018.264, 0.0744]
        - [2018.321, 0.0778]
        - [2018.378, 0.0796]
        - [2018.435, 0.0774]
        - [2018.492, 0.0741]
        - [2018.549, 0.0696]
        - [2018.607, 0.0665]
        - [2018.664, 0.0677]
        - [2018.721, 0.0739]
        - [2018.778, 0.0819]
        - [2018.835, 0.0825]
        - [2018.892, 0.0746]
        - [2018.949, 0.0693]
        - [2019.006, 0.0716]
        - [2019.063, 0.0782]
        - [2019.121, 0.0836]
        - [2019.178, 0.0865]
        - [2019.235, 0.0857]
        - [2019.292, 0.0827]
        - [2019.349, 0.0785]
        - [2019.406, 0.0755]
        - [2019.463, 0.0752]
        - [2019.52, 0.0798]
        - [2019.577, 0.0882]
        - [2019.634, 0.0929]
        - [2019.691, 0.0883]
        - [2019.749, 0.0812]
        - [2019.806, 0.0816]
        - [2019.863, 0.0879]
        - [2019.92, 0.0941]
        - [2019.977, 0.0969]
        - [2020.034, 0.0972]
        - [2020.091, 0.0959]
        - [2020.148, 0.0927]
        - [2020.205, 0.0894]
        - [2020.262, 0.0884]
        - [2020.32, 0.0906]
        - [2020.377, 0.0973]
        - [2020.434, 0.1025]
        - [2020.491, 0.1024]
        - [2020.548, 0.0973]
        - [2020.605, 0.0957]
        - [2020.662, 0.1002]
        - [2020.719, 0.1044]
        - [2020.777, 0.1067]
        - [2020.834, 0.107]
        - [2020.891, 0.1068]
        - [2020.948, 0.1061]
        - [2021.005, 0.104]
        - [2021.062, 0.1025]
        - [2021.119, 0.1035]
        - [2021.176, 0.1067]
        - [2021.233, 0.1108]
        - [2021.29, 0.1111]
        - [2021.347, 0.1106]
        - [2021.404, 0.1071]
        - [2021.462, 0.1098]
        - [2021.519, 0.1112]
        - [2021.576, 0.1152]
        - [2021.633, 0.1153]
        - [2021.69, 0.1153]
        - [2021.747, 0.1152]
        - [2021.804, 0.1147]
        - [2021.861, 0.1136]
        - [2021.918, 0.1138]
        - [2021.976, 0.1151]
        - [2022.033, 0.1181]
        - [2022.09, 0.1201]
        - [2022.147, 0.1198]
        - [2022.204, 0.1179]
        - [2022.261, 0.1176]
        - [2022.318, 0.1198]
        - [2022.375, 0.1192]
        - [2022.432, 0.1234]
        - [2022.489, 0.1245]
        - [2022.547, 0.1231]
        - [2022.604, 0.1188]
        - [2022.661, 0.1195]
        - [2022.718, 0.1195]
        - [2022.775, 0.1188]
        - [2022.832, 0.126]
        - [2022.889, 0.127]
        - [2022.946, 0.1271]
        - [2023.003, 0.1274]
        - [2023.06, 0.127]
        - [2023.118, 0.127]
        - [2023.175, 0.1264]
        - [2023.232, 0.1262]
        - [2023.289, 0.1252]
        - [2023.346, 0.125]
        - [2023.403, 0.1262]
        - [2023.46, 0.1256]
        - [2023.517, 0.1267]
        - [2023.574, 0.1258]
        - [2023.632, 0.1254]
        - [2023.689, 0.1245]
        - [2023.746, 0.1293]
        - [2023.803, 0.1261]
        - [2023.86, 0.1241]
        - [2023.917, 0.1254]
        - [2023.974, 0.1351]
        - [2024.031, 0.1273]
        - [2024.088, 0.1293]
        - [2024.145, 0.1295]
        - [2024.202, 0.1289]
        - [2024.26, 0.1278]
        - [2024.317, 0.1296]
        - [2024.374, 0.1272]
        - [2024.431, 0.1291]
        - [2024.488, 0.1328]
        - [2024.545, 0.1443]
        - [2024.602, 0.1443]
        - [2024.659, 0.129]
        - [2024.716, 0.1251]
        - [2024.774, 0.1443]
        - [2024.831, 0.1328]
        - [2024.888, 0.1296]
        - [2024.945, 0.1288]
        - [2025.002, 0.1291]
        - [2025.059, 0.1293]
        - [2025.116, 0.1344]
        - [2025.173, 0.1343]
        - [2025.23, 0.1296]
        - [2025.287, 0.1297]
        - [2025.345, 0.1311]
        - [2025.402, 0.1252]
        - [2025.459, 0.1266]
        - [2025.516, 0.1345]
        - [2025.573, 0.127]
        - [2025.63, 0.1243]
        - [2025.687, 0.1258]
        - [2025.744, 0.1264]
        - [2025.801, 0.1263]
        - [2025.858, 0.1268]
        - [2025.915, 0.1257]
        - [2025.973, 0.126]
        - [2026.03, 0.1262]
        - [2026.087, 0.1272]
        - [2026.144, 0.1269]
        - [2026.201, 0.1235]
        - [2026.258, 0.1195]
        - [2026.315, 0.1256]
        - [2026.372, 0.126]
        - [2026.429, 0.1192]
        - [2026.487, 0.1195]
        - [2026.544, 0.1153]
        - [2026.601, 0.1153]
        - [2026.658, 0.1154]
        - [2026.715, 0.1152]
        - [2026.772, 0.1177]
        - [2026.829, 0.1168]
        - [2026.886, 0.1153]
        - [2026.943, 0.1122]
        - [2027.0, 0.1071]
        - [2027.058, 0.1054]
        - [2027.115, 0.1065]
        - [2027.172, 0.1085]
        - [2027.229, 0.1061]
        - [2027.286, 0.0975]
        - [2027.343, 0.0887]
        - [2027.4, 0.0835]
        - [2027.457, 0.0835]
        - [2027.514, 0.0865]
        - [2027.571, 0.0889]
        - [2027.628, 0.0892]
        - [2027.686, 0.0861]
        - [2027.743, 0.0775]
        - [2027.8, 0.0656]
        - [2027.857, 0.055]
        - [2027.914, 0.0534]
        - [2027.971, 0.0592]
        - [2028.028, 0.0585]
        - [2028.085, 0.0463]
        - [2028.142, 0.0343]
        - [2028.2, 0.0277]
        - [2028.257, 0.026]
        - [2028.314, 0.0275]
        - [2028.371, 0.0297]
        - [2028.428, 0.0309]
        - [2028.485, 0.0292]
        - [2028.542, 0.0244]
        - [2028.599, 0.0167]
        - [2028.656, 0.0094]
        - [2028.713, 0.006]
        - [2028.77, 0.0076]
        - [2028.827, 0.0096]
        - [2028.885, 0.0057]
        - [2028.942, 0.001]
        - [2028.999, -0.0]
        - [2029.056, -0.0]
evidence:
  - label: "ASAS-SN images in eclipse"
    value: "139 on 32 nights, October 2014 to October 2026"
  - label: "Measured depth / blind forecast"
    value: "1.04 +- 0.02"
  - label: "Depth in October 2014"
    value: "0.105 +- 0.005 mag; the 2018 path across the star gives 0.068"
  - label: "Tilt between the orbits"
    value: "15.7 +- 0.2 degrees (entry: 16.07 +- 0.30)"
  - label: "Last main eclipse of 5 ppt or more"
    value: "2028 Nov 19 in 80% of the fits, same date as the entry"
  - label: "Eclipse season (model)"
    value: "About 2006.5 to the end of 2028; next one about 2081.6"
---

The entry shows a triple star whose main eclipses got deeper from 2018 to 2023 and then began to fade. It uses five TESS sectors and Gaia. It says that the main eclipses end in late 2028. I tested this with data the entry does not use: ASAS-SN images from 2013 to 2026.

## Findings

**The orbit holds in a second program.** I wrote my own three-body code. I fitted it to the Gaia DR4 catalogue orbits and to the TESS eclipse times, distances and speeds in the entry. I find the same solution.

| | My fit | Entry |
|---|---|---|
| Mass of star 1 (suns) | 1.08 +- 0.06 | 1.058 +- 0.077 |
| Mass of star 2 (suns) | 0.350 +- 0.012 | 0.343 +- 0.016 |
| Mass of star 3 (suns) | 0.163 +- 0.008 | 0.160 +- 0.011 |
| Radius of star 1 (suns) | 1.144 +- 0.020 | 1.131 +- 0.027 |
| Angle between the two orbits (degrees) | 15.7 +- 0.2 | 16.07 +- 0.30 |

The entry's own best numbers, put into my code without any fit, also give all ten TESS eclipse times within the errors I used (0.6 minutes for main eclipses, 1.6 for the second ones).

**ASAS-SN agrees with the forecast.** The fit above used no ASAS-SN data. From it I computed the brightness at the moment of each ASAS-SN image. 139 good images on 32 nights fall in a main eclipse. The measured depth is 1.04 +- 0.02 times the forecast. The misfit drops from 4,024 (no eclipses) to 186 for 139 images.

| Night | Images | ASAS-SN (mag) | Forecast (mag) |
|---|---|---|---|
| October 2014 | 6 | 0.105 +- 0.005 | 0.102 |
| July 2017 | 4 | 0.079 +- 0.007 | 0.064 |
| August 2018 | 4 | 0.082 +- 0.010 | 0.066 |
| August 2019 | 2 | 0.071 +- 0.010 | 0.069 |
| October 2022 | 6 | 0.132 +- 0.006 | 0.115 |
| December 2023 | 8 | 0.124 +- 0.007 | 0.125 |
| August 2024 | 7 | 0.114 +- 0.006 | 0.118 |
| October 2026 | 6 | 0.114 +- 0.008 | 0.107 |

These are depths at the moment of the images, not at the middle of the eclipse. Nights with a forecast above 0.04 mag are in `nights.csv`.

**The eclipses were fading before 2018.** The entry starts in 2018, when the eclipse was shallow. ASAS-SN shows that it was deeper before. In October 2014 it was 0.105 +- 0.005 mag deep. If star 2 had crossed star 1 on the 2018 path, the same six images would show 0.068 mag (misfit 69 for six images, against 8 for the model). In the model the path was central around 2010.9, moved out until about late 2017, turned back, and was central again around 2024.6 to 2024.8. So the change in 2018 to 2026 is only part of a longer swing.

**The end in 2028 holds, with some spread.** In my best fit the last main eclipse of at least 5 ppt is on 2028 November 19, with 6.8 ppt (entry: 6.12 ppt). In 20% of my error chain that eclipse is already below 5 ppt. The entry says that the last contact is on December 10 in all its 18 cases. In my chain 35% of the draws have a later, very shallow one in 2029, mostly below 0.5 ppt. The second eclipses end in 2031, as in the entry.

**The whole season.** In the model, main eclipses began about 2006.5 (95%: 2005.8 to 2007.1). The next season starts about 2081.6 (95%: 2081.0 to 2082.3).

**Dates for observers.** Middle of some main eclipses (TDB), from Gaia and TESS only. `season.txt` has the full list.

| Middle | Error (minutes) | Depth in the TESS band (ppt) |
|---|---|---|
| 2027-07-08 01:56 | 1.2 | 79 +- 3 |
| 2027-09-29 12:18 | 3.5 | 72 +- 3 |
| 2028-02-22 12:54 | 3.2 | 35 +- 3 |
| 2028-08-07 08:38 | 4.6 | 18 +- 3 |
| 2028-10-29 17:36 | 4.5 | 11.0 +- 2.5 |
| 2028-11-19 14:45 | 7.5 | 6.8 +- 2.0 |

## Controls

- **Wrong times.** I shifted the forecast by 1,131 random steps between 0.6 and 10.4 days. Every one fits worse than no eclipses at all, by 1,787 or more. The real one is better by 3,842.
- **Clock.** The best shift of the whole forecast is 5.4 +- 2.7 minutes, close to zero.
- **Fixed period.** An eclipse of fixed shape with a constant period, fitted to ASAS-SN itself, reaches 2,815 at most. The three-body forecast reaches 3,842 with nothing fitted.
- **Fixed depth.** With the model's times but one path across the star for all years, the best value is 3,574. So ASAS-SN alone sees the depth change, with a gain of 268.
- **Rival orbit.** The best other solution keeps star 2 on one side of the centre of star 1 at all five TESS dates. It is worse by 306 for Gaia and TESS (entry: 295) and by 754 for ASAS-SN.
- **False dips.** Of 1,439 nights with three or more images outside eclipse, one is fainter than 0.05 mag. It comes from the noisiest camera (bq), 1.4 days from an eclipse.

## Limits

- I did not measure the TESS images again. The TESS times, distances, speeds and the size ratio of the stars are from the entry, so the two fits are not fully independent.
- I used the Gaia catalogue orbits, not the single Gaia measurements. For the outer orbit from astrometry I assumed a correlation of 0.98 between two of its angles.
- The mass of star 1 depends on the Gaia value, as in the entry.
- The 2014 depth rests on one night, with six images from two cameras. A few nights differ from the forecast by 2 to 3 errors. ASAS-SN errors are about 12% too small, also outside eclipse.
- ASAS-3 (2000 to 2009) has only two images in the forecast eclipses, both where it should be very shallow. It cannot test the start of the season.
- ASAS-SN cannot see the second eclipses: 50 images give 0.001 +- 0.002 mag. This is no surprise, because star 2 is very red.
- The start and the return of the season come from the model only.

## Next steps

- Add ASAS-SN to the entry, and say that the 2018 eclipse was near the shallowest point of a longer swing.
- Observe main eclipses in 2027 and 2028. Their depth falls fast and fixes the last date.
- Look for plates or survey images from 2007 to 2013, when the model has central eclipses around 2010.9.
