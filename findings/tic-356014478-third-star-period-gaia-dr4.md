---
id: tic-356014478-third-star-period-gaia-dr4
name: "TIC 356014478 Has a 248-Day Orbit, and the 329-Day Eclipse Signal Is Its Neighbour's"
short_description: "The eclipses and their 329-day wave come from the star 6.2 arcsec away. The 248-day orbit is this star's own"
claim: "Eclipse timing gave TIC 356014478 a third body of 9.58 +/- 2.87 solar masses on a 328.6 +/- 0.8 d orbit (arXiv:2604.04004). The eclipses and that 328.6 d wave in fact belong to the neighbour 6.2 arcsec away, TIC 356014480, as a follow-up by Avi Agola showed and our own test confirms. Gaia DR4 positions of TIC 356014478 show its own orbit of 248.4 +/- 0.8 d (orbit table: 248.6 d). The two periods belong to two stars and do not contradict each other."
claim_type: audit
kind: literature-correction
uat:
  - "Astrometric binary stars"
  - "Eclipsing binary stars"
  - "Trinary stars"
  - "Orbit determination"
moving: false
coords:
  ra_deg: 254.306971
  dec_deg: 66.955449
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "TIC 356014478"
  - "Gaia DR4 1636535307469148544"
  - "2MASS J16571368+6657199"
  - "Borkovits et al. 2026 (arXiv:2604.04004)"
  - "Mitnyan et al. 2024 (arXiv:2402.01486)"
summary_rows:
  - label: "Orbital period from Gaia"
    value: "248.4 +/- 0.8 d"
    dim: "our fit to 66 visits; Gaia DR4 orbit 248.6 +/- 0.6 d"
  - label: "Period published before"
    value: "328.6 +/- 0.8 d"
    dim: "eclipse timing, arXiv:2604.04004; the eclipses are the neighbour's"
  - label: "Where the eclipses are"
    value: "TIC 356014480"
    dim: "the neighbour 6.2 arcsec away, Gaia DR4 1636535307469149056"
  - label: "Wave in its eclipse times"
    value: "328 d, 44 minutes each way"
    dim: "207 TESS eclipses; follow-up by Avi Agola"
  - label: "Companion of the 248-day orbit"
    value: "about 0.5 solar masses (0.32 to 0.72)"
    dim: "Gaia DR4 mass table, for a star of 0.86"
reproduce:
  command: "python3 findings/code/tic-356014478-third-star-period-gaia-dr4/check_tic356.py"
  files:
    - path: findings/code/tic-356014478-third-star-period-gaia-dr4/tic356_period_scan.csv
      label: The numbers in the chart
    - path: findings/code/tic-356014478-third-star-period-gaia-dr4/check_tic356.py
      label: "Orbit fits and limits (Python with numpy, about a minute)"
    - path: findings/code/tic-356014478-third-star-period-gaia-dr4/orbit.py
      label: "Orbit fitter used by the script"
    - path: findings/code/tic-356014478-third-star-period-gaia-dr4/gaia_visits.csv
      label: "Gaia DR4 position for each of 66 visits"
    - path: findings/code/tic-356014478-third-star-period-gaia-dr4/neighbour_visits.csv
      label: "Gaia DR4 positions of the neighbour, 61 visits"
  data_inputs: "Gaia DR4 epoch astrometry, source and orbit tables (ESA archive); published orbit values from arXiv:2604.04004, entered in the script as constants."
credit:
  observed_by: "ESA Gaia; NASA TESS (published eclipse timing)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "arXiv by TIC and Gaia number, and Zenodo by the same names, 2026-12-31"
    - "Skydex findings on GitHub by TIC and Gaia number (commit 26525d715), 2026-12-31"
    - "SIMBAD (mirror simbad.idia.ac.za), 2026-12-31"
    - "Gaia DR4 orbit table (nss_two_body_orbit) and mass table (nss_masses), 2026-12-31"
    - "Text of arXiv:2604.04004 and arXiv:2402.01486, 2026-12-31"
  result: "The disagreement between the two periods is not new. Mitnyan et al. 2024 (A&A 685, A43, arXiv:2402.01486) list 328 d from eclipse times beside 250 d from Gaia DR3 for this star, without discussing the difference. The first version of this entry missed that table. What is added here is the test of the 328.6 d orbit with the individual Gaia DR4 positions. Gaia DR4 itself tabulates the 248.6 d orbit. The published paper flags its own third-body mass as unrealistically large and suggests the third body may be another binary."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-356014478-third-star-period-gaia-dr4/tic356_period_scan.csv", "x": "period_d", "line": ["chi2"], "log": "xy"}
    mode: "scatter"
    x_label: "Trial period (days)"
    y_label: "Misfit of the best orbit (chi-square)"
    x_log: true
    y_log: true
    series:
      - label: "Misfit of the best orbit (chi-square)"
        style: line
        points:
          [[15.019, 1212.73], [15.039, 1348.13], [15.059, 1365.12], [15.079, 1418.96], [15.099, 1455.64], [15.12, 1548.01], [15.14, 1531.3], [15.16, 1449.49],
           [15.181, 1388.06], [15.201, 1317.78], [15.222, 1286.35], [15.242, 1370.58], [15.263, 1437.78], [15.283, 1468.56], [15.304, 1428.55], [15.325, 1277.24],
           [15.346, 1267.39], [15.367, 1278.69], [15.388, 1217.28], [15.409, 1137.71], [15.43, 1129.44], [15.451, 1096.76], [15.472, 1055.12], [15.493, 1209.19],
           [15.515, 1379.47], [15.536, 1515.45], [15.557, 1487.38], [15.579, 1418.84], [15.6, 1389.63], [15.622, 1394.58], [15.644, 1444.36], [15.665, 1404.3],
           [15.687, 1495.56], [15.709, 1462.15], [15.731, 1407.77], [15.753, 1397.62], [15.775, 1381.87], [15.797, 1408.18], [15.819, 1491.11], [15.841, 1485.12],
           [15.864, 1467.31], [15.886, 1458.73], [15.908, 1474.39], [15.931, 1515.14], [15.953, 1523.01], [15.976, 1515.02], [15.998, 1446.24], [16.021, 1324.57],
           [16.044, 1327.68], [16.067, 1223.56], [16.09, 1231.12], [16.113, 1300.54], [16.136, 1350.76], [16.159, 1390.79], [16.182, 1356.09], [16.205, 1408.54],
           [16.229, 1394.57], [16.252, 1188.98], [16.275, 1195.03], [16.299, 1328.58], [16.323, 1416.34], [16.346, 1385.17], [16.37, 1446.82], [16.418, 1361.42],
           [16.441, 1396.67], [16.465, 1425.97], [16.489, 1418.35], [16.514, 1405.7], [16.538, 1279.63], [16.562, 1296.22], [16.587, 1263.77], [16.611, 1356.44],
           [16.635, 1413.71], [16.66, 1478.16], [16.685, 1465.77], [16.709, 1333.05], [16.734, 1217.96], [16.759, 1108.09], [16.784, 1156.09], [16.809, 1214.03],
           [16.834, 1263.76], [16.859, 1262.28], [16.884, 1247.68], [16.91, 1263.48], [16.935, 1230.81], [16.96, 1163.59], [16.986, 1245.3], [17.012, 1461.59],
           [17.037, 1444.42], [17.063, 1338.16], [17.089, 1328.67], [17.115, 1340.2], [17.141, 1446.13], [17.167, 1485.62], [17.193, 1447.9], [17.219, 1437.07],
           [17.246, 1315.88], [17.272, 1374.58], [17.298, 1392.47], [17.325, 1388.31], [17.352, 1409.04], [17.378, 1302.75], [17.405, 1174.83], [17.432, 923.67],
           [17.459, 807.51], [17.486, 893.73], [17.513, 922.67], [17.541, 992.81], [17.568, 1163.17], [17.595, 1300.93], [17.623, 1316.18], [17.65, 1193.84],
           [17.678, 1236.35], [17.706, 1241.41], [17.733, 1321], [17.761, 1221.72], [17.789, 1342.81], [17.817, 1366.38], [17.846, 1284.28], [17.874, 1256.91],
           [17.902, 1279.14], [17.931, 1350.22], [17.959, 1417.76], [17.988, 1417.71], [18.017, 1360.93], [18.045, 1321.12], [18.074, 1354.25], [18.103, 1341.31],
           [18.162, 1383.15], [18.191, 1359.47], [18.22, 1289.53], [18.25, 1266.93], [18.279, 1203.32], [18.309, 1205.36], [18.339, 1278.56], [18.369, 1262.62],
           [18.398, 1097.5], [18.428, 918.45], [18.459, 983.99], [18.489, 1133.39], [18.519, 1259.05], [18.55, 1430.03], [18.58, 1392.91], [18.611, 1307.86],
           [18.642, 1275.54], [18.672, 1282.79], [18.703, 1307.58], [18.735, 1402.73], [18.766, 1401.38], [18.797, 1447.54], [18.828, 1458.36], [18.86, 1381.96],
           [18.891, 1353.79], [18.923, 1416.89], [18.955, 1448.9], [18.987, 1451.73], [19.019, 1500.44], [19.051, 1443.04], [19.083, 1400.82], [19.115, 1435.63],
           [19.148, 1449.52], [19.18, 1489.42], [19.213, 1495.39], [19.246, 1444.29], [19.279, 1404.52], [19.312, 1318.59], [19.345, 1263.52], [19.378, 1228.43],
           [19.411, 1288.32], [19.445, 1290.69], [19.478, 1316.17], [19.512, 1324.01], [19.546, 1434.37], [19.58, 1435.59], [19.614, 1489.59], [19.648, 1491.96],
           [19.682, 1434.03], [19.717, 1432.84], [19.751, 1437.53], [19.786, 1397.45], [19.82, 1380.19], [19.855, 1433.74], [19.89, 1443.12], [19.925, 1405.47],
           [19.961, 1423.87], [19.996, 1420.09], [20.032, 1374.05], [20.067, 1419.77], [20.103, 1478.92], [20.139, 1498.51], [20.175, 1445.79], [20.211, 1342.47],
           [20.247, 1203.02], [20.284, 1119.49], [20.32, 1156.61], [20.357, 1200.61], [20.394, 1306.02], [20.431, 1371.31], [20.505, 1423.71], [20.542, 1435.01],
           [20.58, 1482.61], [20.617, 1470.11], [20.655, 1406.42], [20.693, 1268.4], [20.731, 1178.36], [20.769, 1181.24], [20.807, 1231.25], [20.846, 1308.87],
           [20.884, 1368.94], [20.923, 1474.56], [20.962, 1466], [21.001, 1472.14], [21.04, 1379.01], [21.079, 1307.16], [21.119, 1298.65], [21.159, 1333.43],
           [21.198, 1413.2], [21.238, 1343.7], [21.318, 1406.85], [21.359, 1461.35], [21.399, 1497.85], [21.44, 1521.62], [21.481, 1493.03], [21.522, 1377.42],
           [21.563, 1220.48], [21.604, 1119.68], [21.646, 1096.2], [21.687, 1181.94], [21.729, 1313.38], [21.771, 1432.45], [21.813, 1507.01], [21.855, 1501.38],
           [21.898, 1361.73], [21.94, 1223.26], [21.983, 1218.19], [22.026, 1324.16], [22.069, 1378.45], [22.112, 1329.66], [22.156, 1286.94], [22.199, 1337.72],
           [22.243, 1324.21], [22.287, 1353.49], [22.331, 1453.78], [22.375, 1479.91], [22.42, 1371.61], [22.464, 1227.47], [22.509, 1218.91], [22.554, 1206.36],
           [22.599, 1187.67], [22.645, 1326.6], [22.69, 1472.41], [22.736, 1440.68], [22.782, 1312.1], [22.874, 1111.67], [22.921, 1057.75], [22.967, 1193.96],
           [23.014, 1367.26], [23.108, 1387.15], [23.156, 1351], [23.203, 1281.98], [23.251, 1300.64], [23.299, 1409.32], [23.348, 1496.06], [23.445, 1389.39],
           [23.493, 1445.33], [23.542, 1460.9], [23.592, 1429.77], [23.641, 1500.96], [23.691, 1454.34], [23.741, 1421.01], [23.791, 1444.69], [23.841, 1455.02],
           [23.891, 1477.41], [23.942, 1442.03], [23.993, 1448.36], [24.044, 1433.06], [24.095, 1432.87], [24.147, 1446.74], [24.199, 1444.7], [24.303, 1392.25],
           [24.355, 1303.46], [24.408, 1091.89], [24.461, 1230.34], [24.514, 1288.35], [24.568, 1248.96], [24.621, 1293.9], [24.675, 1362.23], [24.729, 1387.76],
           [24.783, 1436.73], [24.838, 1445.02], [24.893, 1473.35], [24.948, 1404.27], [25.003, 1353.36], [25.059, 1346.98], [25.114, 1368.81], [25.17, 1441.67],
           [25.227, 1389.73], [25.283, 1380.78], [25.34, 1394.13], [25.397, 1430.6], [25.454, 1454.99], [25.512, 1498.99], [25.57, 1468.96], [25.628, 1391.99],
           [25.686, 1338.14], [25.745, 1326.41], [25.804, 1329.04], [25.863, 1345.33], [25.922, 1475.94], [25.982, 1398.76], [26.042, 1193.25], [26.102, 996.46],
           [26.163, 925.61], [26.223, 917.22], [26.285, 1096.31], [26.346, 1348.48], [26.407, 1268.36], [26.47, 1229.27], [26.532, 1252.92], [26.594, 1210.07],
           [26.657, 1198.79], [26.72, 1376.47], [26.784, 1477.52], [26.847, 1462.53], [26.911, 1416.97], [26.976, 1346.73], [27.04, 1370.83], [27.105, 1386.54],
           [27.236, 1395.44], [27.302, 1317.65], [27.368, 1291.85], [27.435, 1331.59], [27.502, 1355.62], [27.569, 1508.42], [27.636, 1281.79], [27.704, 949.77],
           [27.773, 597.59], [27.841, 366.57], [27.91, 278.71], [27.979, 398.49], [28.049, 694.31], [28.119, 1014.59], [28.189, 1313.87], [28.259, 1452.3],
           [28.33, 1507.43], [28.545, 1528.05], [28.618, 1539.89], [28.691, 1438.98], [28.764, 1365.46], [28.911, 1301.51], [28.985, 1386.68], [29.06, 1422.34],
           [29.135, 1512.38], [29.21, 1494.76], [29.286, 1464.33], [29.362, 1376.75], [29.439, 1340.65], [29.516, 1339.24], [29.593, 1366.55], [29.671, 1468.41],
           [29.75, 1522.49], [29.907, 1390.68], [29.987, 1280.85], [30.067, 1205.58], [30.147, 1183.08], [30.228, 1310.43], [30.309, 1358.66], [30.39, 1424.23],
           [30.473, 1477.25], [30.555, 1506.63], [30.638, 1482.88], [30.721, 1488.98], [30.805, 1481.15], [30.89, 1447.29], [30.974, 1404.52], [31.06, 1372.16],
           [31.145, 1408.38], [31.318, 1458.81], [31.405, 1497.19], [31.493, 1393.39], [31.581, 1428.84], [31.67, 1412.57], [31.759, 1479.35], [31.849, 1496.8],
           [31.939, 1471.16], [32.03, 1422.4], [32.121, 1420.1], [32.212, 1422.99], [32.305, 1459.56], [32.397, 1532.64], [32.491, 1423.82], [32.584, 1403.06],
           [32.679, 1352.37], [32.774, 1235.28], [32.869, 1156.71], [32.965, 1211.79], [33.062, 1344.64], [33.159, 1402.79], [33.355, 1497.91], [33.454, 1399.81],
           [33.553, 1445.73], [33.654, 1438.33], [33.754, 1396.95], [33.855, 1395.03], [33.957, 1370.93], [34.06, 1438.9], [34.163, 1350.93], [34.267, 1355.49],
           [34.371, 1258.43], [34.476, 1315.33], [34.582, 1386.04], [34.688, 1420.03], [34.795, 1413.01], [34.903, 1329.52], [35.011, 1275.02], [35.12, 1248.84],
           [35.23, 1294.32], [35.34, 1403.84], [35.451, 1449.82], [35.563, 1251.12], [35.675, 1054.94], [35.788, 656.77], [35.902, 398.17], [36.017, 369.44],
           [36.132, 553.81], [36.248, 881.73], [36.365, 1213.68], [36.483, 1391.22], [36.601, 1432.4], [36.72, 1348.26], [36.84, 1314.65], [36.961, 1408.96],
           [37.082, 1472.63], [37.328, 1477.98], [37.451, 1411.89], [37.702, 1447.48], [37.828, 1508.67], [37.955, 1522.32], [38.083, 1400.5], [38.212, 1358.3],
           [38.342, 1397.33], [38.473, 1417.98], [38.605, 1446.2], [38.737, 1331.83], [38.871, 1201.76], [39.005, 804.79], [39.14, 614.37], [39.276, 488.85],
           [39.414, 469.7], [39.552, 645.48], [39.691, 877.67], [39.831, 1166.69], [39.972, 1408.77], [40.114, 1487.17], [40.257, 1503.79], [40.402, 1462.96],
           [40.547, 1374.19], [40.693, 1377.93], [40.84, 1518.46], [40.989, 1509.31], [41.138, 1485.28], [41.289, 1483.34], [41.44, 1428.05], [41.593, 1405.35],
           [41.747, 1419.48], [41.902, 1451.74], [42.058, 1443.26], [42.215, 1413.51], [42.374, 1309.02], [42.534, 1333.61], [42.695, 1474.11], [42.857, 1514.23],
           [43.02, 1436.58], [43.185, 1312.98], [43.351, 1304.88], [43.518, 1255.75], [43.687, 1361.89], [43.856, 1346.44], [44.027, 1392.48], [44.2, 1446.84],
           [44.374, 1364.71], [44.549, 1321.54], [44.725, 1366.59], [44.903, 1297.43], [45.083, 1336.92], [45.264, 1450.51], [45.446, 1505.93], [45.63, 1405.93],
           [45.815, 1367.48], [46.002, 1359.31], [46.38, 1368.11], [46.571, 1359.8], [46.764, 1426.36], [46.959, 1360.83], [47.155, 1467.45], [47.353, 1512.26],
           [47.553, 1523.64], [47.754, 1523.58], [48.162, 1494.2], [48.368, 1434.92], [48.576, 1443.93], [48.786, 1416.06], [48.998, 1435.58], [49.212, 1489.51],
           [49.428, 1507.2], [49.864, 1491.56], [50.086, 1494.63], [50.309, 1445.45], [50.534, 1477.15], [50.762, 1471.57], [50.991, 1485.67], [51.223, 1385.11],
           [51.692, 1377.79], [51.93, 1475.18], [52.17, 1435.76], [52.412, 1368.79], [52.657, 1494.97], [52.904, 1445.99], [53.153, 1441.26], [53.404, 1355.13],
           [53.658, 1292.78], [53.915, 1401], [54.174, 1443.41], [54.435, 1481.12], [54.699, 1442.52], [54.965, 1410.92], [55.234, 1444.02], [55.506, 1321.99],
           [56.058, 1367.67], [56.338, 1401.04], [56.62, 1222.27], [56.906, 1133.35], [57.194, 984.2], [57.486, 799.46], [57.78, 888.43], [58.078, 1089.12],
           [58.378, 1397.09], [58.681, 1459.55], [58.988, 1496.78], [59.298, 1454.67], [59.612, 1374.39], [59.928, 1324.13], [60.248, 1352.66], [60.572, 1449.92],
           [60.898, 1445.02], [61.563, 1450.61], [61.901, 1472.39], [62.242, 1485.56], [62.587, 1478.68], [62.937, 1430.62], [63.29, 1457.79], [63.647, 1464.58],
           [64.008, 1428.06], [64.373, 1450.96], [64.742, 1451.99], [65.116, 1350.13], [65.494, 1295.46], [65.876, 1269.9], [66.263, 1268.28], [66.654, 1328.84],
           [67.05, 1444.76], [67.451, 1452.8], [67.857, 1442.66], [68.267, 1239.77], [68.683, 1020.71], [69.104, 950.25], [69.529, 994.67], [69.961, 1045.5],
           [70.397, 1078.96], [70.839, 1309.78], [71.287, 1447.61], [71.74, 1405.32], [72.199, 1394.22], [72.664, 1431.13], [73.135, 1510.06], [73.612, 1497.33],
           [74.095, 1516.78], [74.585, 1455.84], [75.081, 1409.28], [75.584, 1403.81], [76.094, 1378.95], [76.611, 1450.69], [77.665, 1466.93], [78.204, 1239.6],
           [78.749, 1174.65], [79.303, 1210.64], [79.864, 1283.57], [80.433, 1386.64], [81.011, 1421.2], [81.597, 1525.54], [82.191, 1532.57], [82.794, 1474.56],
           [83.406, 1361.04], [84.027, 1279.4], [85.298, 1462.18], [85.948, 1507.31], [86.607, 1489.33], [87.277, 1458.37], [87.957, 1469.33], [88.648, 1463.38],
           [89.35, 1444.3], [90.064, 1380.47], [90.788, 1498.6], [91.525, 1506.04], [92.273, 1465.79], [93.034, 1464.98], [93.808, 1510.24], [95.394, 1507.97],
           [96.207, 1487.93], [97.034, 1435.97], [98.733, 1484.09], [99.604, 1487.87], [100.491, 1478.88], [101.394, 1462.26], [102.314, 1440.16], [103.25, 1458.15],
           [104.203, 1500.24], [105.175, 1534.89], [106.164, 1551.37], [107.172, 1478.79], [108.2, 1429.2], [109.248, 1402.98], [110.316, 1313.94], [111.405, 1273.08],
           [112.516, 1298.59], [113.649, 1334.06], [114.806, 1329.1], [115.986, 1447.93], [117.19, 1493.22], [118.42, 1489.71], [119.676, 1519.61], [120.959, 1511.89],
           [123.609, 1458.08], [126.378, 1439.64], [127.81, 1420.83], [129.274, 1395.74], [130.772, 1353.46], [132.306, 1424.59], [133.875, 1510.39], [135.483, 1528.38],
           [137.129, 1366.48], [138.817, 1238.08], [140.546, 1238.08], [142.318, 1383.07], [146.001, 1516.47], [147.915, 1491.01], [149.88, 1154.98], [151.898, 696.36],
           [153.97, 421.21], [156.101, 365.25], [158.29, 484.28], [160.543, 696.13], [162.86, 1039.38], [165.245, 1336.69], [167.701, 1446.8], [170.231, 1471.29],
           [175.527, 1442.77], [178.301, 1409.11], [181.163, 1497.33], [184.12, 1553.88], [187.174, 1519.8], [190.331, 1433.41], [193.597, 1395.52], [196.976, 1444.76],
           [200.476, 1512.51], [204.102, 1451.8], [207.862, 1316.15], [211.763, 1360.56], [215.814, 1401.17], [220.022, 1439.67], [224.398, 1467.5], [228.951, 1244.43],
           [233.693, 827.31], [238.635, 314.45], [243.791, 111.42], [249.174, 58.65], [254.801, 152.19], [260.688, 434.76], [266.853, 933.96], [273.317, 1337.93],
           [280.102, 1487.77], [287.232, 1489.75], [294.735, 1421], [302.64, 1310.4], [310.981, 1301.33], [319.795, 1367.75], [329.123, 1514.45], [339.012, 1478.78],
           [349.513, 1435.39], [360.685, 1412.51], [372.595, 1417.55], [385.319, 1441.56], [398.943, 1481.91], [429.3, 1474.53], [446.279, 1455.27], [464.657, 1332.11],
           [484.613, 1321.25], [506.361, 1356.15], [530.152, 1417.09], [556.289, 1554.08], [585.137, 1533.42], [617.141, 1449.33], [652.848, 1402.38], [692.941, 1340.2],
           [738.28, 1265.33], [789.967, 1297.05], [849.437, 1467.19], [918.59, 1508.25], [1000, 1529.28]]
---

## Plain-language summary
Two stars lie 6.2 arcsec apart and look like one to the TESS telescope. One of them holds a pair that eclipses every 9.5 days, with shifts in the eclipse times that repeat every 329 days. These were listed under TIC 356014478. The eclipses in fact come from the neighbour. TIC 356014478 itself swings on the sky every 248 days, because an unseen companion circles it.

## Introduction
Borkovits and co-workers (2026, arXiv:2604.04004) fitted the eclipse times of many TESS triple-star candidates. For TIC 356014478 they give an outer period of 328.6 +/- 0.8 d, an eccentricity of 0.19, an outer semimajor axis of 458 +/- 38 solar radii and a third body of 9.58 +/- 2.87 solar masses, with 80 percent of the total mass. Their table marks the mass as unrealistically large. Mitnyan and co-workers (2024, arXiv:2402.01486) had found 328 +/- 1 d and a third body of 4.85 +/- 0.67 solar masses from fewer eclipse times. Their table also lists the Gaia DR3 orbit of 250 +/- 1 d for the same star, so the disagreement between the two periods was already on record. Gaia DR4 now gives the position of the star at each visit.

## Methods
We averaged the Gaia DR4 positions within each of 66 visits and fitted a position, a straight motion, a parallax and one orbit, searching all periods from 10 to 4000 d. An extra error of 0.048 mas was added to each visit so that chi-square equals its expected value. Gaia's own orbit solution was not used as input. We then held the published period, and finally fitted two orbits at once: ours and a second one with the published period and eccentricity.

## Results
Our fit gives 248.4 +/- 0.8 d, eccentricity 0.28 +/- 0.06, a size of 0.590 +/- 0.020 mas and a tilt of 73.5 +/- 1.8 deg. No trial period more than 10 percent away comes close (chi-square 303 against 54). With 328.6 d as the only orbit, chi-square is 1567 with the published eccentricity and 1501 with the eccentricity free.

If TIC 356014478 held the eclipsing pair, which it does not, the published body would move it by 3.68 +/- 0.31 mas with Gaia's parallax of 2.161 mas, or 3.78 mas with the parallax corrected for its estimated bias (2.221 mas). Fitted together with the 248 d orbit, a second orbit at 328.6 d has a size of 0.045 mas and lowers chi-square by only 4.9 for five more numbers. 99.7 percent of the allowed values are below 0.11 mas. No other starting point of the second orbit in its cycle gives a larger size.

A bright third star could hide its motion only if it gave at least 78 percent of all the light. The whole system has an absolute G magnitude of about 5.6, far fainter than a star of 9.6 solar masses.

A second star of almost the same brightness, Gaia DR4 1636535307469149056, lies 6.2 arcsec away with the same parallax and motion, so the two are probably a wide pair. Its 61 visits are fitted by a single star (chi-square 53). Holding an orbit of 328.6 d with the published eccentricity gives 48 and a size of 0.026 mas. The light of the neighbour does not move by 3.7 mas either. This does not rule out the published body there, because the eclipsing pair may give only a small part of that light.

For the 248 d orbit, Gaia DR4's mass table gives the star 0.86 solar masses and its companion 0.50 (0.32 to 0.72).

## Discussion
The TIC catalogue gives this Gaia source for TIC 356014478, and the first version of this entry had not checked which of the two stars shows the eclipses. It is the neighbour, as Avi Agola showed in a [follow-up](https://skydex.org/tic-356014478-third-star-period-gaia-dr4#followup-the-two-periods-belong-to-two-stars). We repeated the test. In the TESS images the light lost in eclipse sits on the neighbour (fraction 1.01 +/- 0.04, 37 sectors). In ZTF, which sees the two stars separately, the neighbour dips by 2.33 +/- 0.18 percent and TIC 356014478 by -0.02 +/- 0.18. Our times of 207 eclipses swing with a period of 328 d and 44 minutes each way; a 248 d wave does not fit them. So Gaia and the eclipse times do not disagree. The follow-up also finds that a third star of about one solar mass fits the times nearly as well as one of 10; we have not repeated that.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: The eclipses and the 328.6 d signal belong to the neighbour TIC 356014480, not to TIC 356014478 (was: a published 329-day star was not seen by Gaia; our position test looked at the wrong star). Changed: name, short description, claim, summary rows, summary, results, discussion. Found by [Avi Agola's follow-up](https://skydex.org/tic-356014478-third-star-period-gaia-dr4#followup-the-two-periods-belong-to-two-stars). The 248-day orbit and all fitted numbers stay.
