---
id: vsx-cepheids-too-faint
name: "252 Stars Listed as Cepheids Are Too Faint to Be Cepheids"
short_description: "Gaia DR4 distances show that 252 entries in the Variable Star Index are far too faint; many are spotted stars"
claim: "The International Variable Star Index (VSX) lists 252 stars as Cepheids that are too faint to be Cepheids of any kind. With Gaia DR4 parallaxes, each is at least 2.35 magnitudes below both the classical and the type II relation between period and brightness. Of 1,053 VSX Cepheids that Gaia DR4 also calls Cepheids, 10 fail the same test. For 176 of the 252, another catalogue already gives a different class, most often a spotted, rotating star. For 76 we found no other class. That survey lists of Cepheids contain such stars was known; the new part is the list."
claim_type: audit
kind: correction
batch_count: 252
uat:
  - "Cepheid variable stars"
  - "Variable stars"
  - "Starspots"
  - "Catalogs"
moving: false
coords:
  ra_deg: 261.632385
  dec_deg: 40.637891
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "ROTSE1 J172631.80+403815.7"
  - "SSS_J133210.0-410204"
  - "SSS_J154330.2-250257"
  - "ASASSN-V J172840.96-293844.7"
  - "NSVS 7578528"
  - "NSVS 13183363"
summary_rows:
  - label: "Too faint for any Cepheid"
    value: "252 stars"
    dim: "by 2.35 magnitudes or more; median 4"
  - label: "Control"
    value: "10 of 1,053"
    dim: "VSX Cepheids that Gaia DR4 also lists"
  - label: "Median radius in Gaia DR4"
    value: "3.1 Suns"
    dim: "46 Suns for the control stars"
  - label: "Other class in another catalogue"
    value: "176 stars"
    dim: "140 of them spotted or rotating"
reproduce:
  command: "python3 findings/code/vsx-cepheids-too-faint/check.py"
  files:
    - path: findings/code/vsx-cepheids-too-faint/stars.csv
      label: "The list: 252 stars (grade A) and 64 weaker cases (grade B), with period, distance data, radius and other classes"
    - path: findings/code/vsx-cepheids-too-faint/control.csv
      label: "The 1,053 control stars"
    - path: findings/code/vsx-cepheids-too-faint/ogle_control.csv
      label: "Control: OGLE Cepheids of the Magellanic Clouds with the largest parallax over error"
    - path: findings/code/vsx-cepheids-too-faint/lightcurves.csv
      label: "Gaia DR4 light curves, measured: listed stars, control stars, and the stars removed with the reason"
    - path: findings/code/vsx-cepheids-too-faint/chart.csv
      label: The numbers in the chart
    - path: findings/code/vsx-cepheids-too-faint/check.py
      label: "Recomputes every number from the tables (Python with numpy and pandas, a second)"
  data_inputs: "VSX (VizieR B/vsx), Gaia DR4 tables gaia_source, epoch photometry, vari_cepheid, vari_classifier_result, vari_eclipsing_binary and ap_xp, the ASAS-SN catalogue (II/366) and the ZTF catalogue of Chen et al. (2020)."
credit:
  observed_by: "ESA Gaia; the surveys that found the variables, among them WISE, ASAS-SN, Catalina and Siding Spring, BEST, NSVS and ROTSE"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Udalski et al. (2018, arXiv:1810.09489) and Pietrukowicz et al. (2021, arXiv:2112.03284) showed that survey Cepheids include spotted stars and binaries, and OGLE publishes lists of wrong cases in its fields. Ripepi et al. (2019, arXiv:1810.10486) had already marked 9 of these stars as other variables in Gaia DR2. An earlier Skydex entry corrected NSVS 7578528. This list by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia; VSX"
  release: "Gaia DR4; VSX copy of 2027-01-01"
  usage_rules: "This work has made use of data from the European Space Agency (ESA) mission Gaia. This research has made use of the International Variable Star Index (VSX) database, operated at AAVSO, Cambridge, Massachusetts, USA."
known_check:
  date: "2027-01-01"
  sources:
    - "List of all known Galactic classical Cepheids (Pietrukowicz et al., update of March 2026, 3,640 stars), by position"
    - "OGLE lists of misclassified Cepheids, all seven folders, by position"
    - "OGLE collection of Galactic Cepheids (Udalski et al. 2018)"
    - "Gaia DR4 Cepheid paper (Ripepi et al., arXiv:2612.03559), searched by keyword"
    - "SIMBAD, by position, with the papers it links to these stars"
    - "Tables of Ripepi et al. (2019, J/A+A/625/A14), by position"
    - "arXiv, Zenodo and DataCite by topic; the files of Zenodo 25867425 (an audit of the Gaia DR4 Cepheids), by Gaia number"
    - "Skydex list of findings, by name and Gaia number"
  result: "One of the 252, NSVS 7578528, was already shown not to be a Cepheid in an earlier Skydex entry. Ripepi et al. (2019) class 9 others as not Cepheids. None of the 252 is in the 2026 list of classical Cepheids, which has no type II stars. One star that OGLE had already marked as rotating was removed from our list. We found no other list of this kind for VSX. SIMBAD still gives a Cepheid type for 81 of them. NASA ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/vsx-cepheids-too-faint/chart.csv", "x": "period_d", "y": ["w_mag"], "by": "group", "log": "x"}
    mode: "scatter"
    x_label: "Period (days)"
    y_label: "Dust-free absolute magnitude"
    x_log: true
    invert_y: true
    series:
      - label: "Cepheids in Gaia DR4"
        style: points
        points:
          [[3.6671, -5.482], [4.8392, -2.971], [7.2293, -5.756], [3.4218, -4.915], [3.9579, -5.14], [8.5567, -5.942], [2.7751, -5.202], [2.5218, -4.272],
           [5.6858, -6.403], [5.9535, -6.031], [3.2696, -5.312], [2.9919, -4.841], [1.1149, -3.323], [2.7618, -5.165], [5.3189, -5.869], [6.4243, -5.449],
           [4.1858, -5.781], [5.2531, -6.11], [5.4565, -5.43], [2.9456, -4.157], [3.3549, -5.481], [6.9004, -3.457], [8.4475, -4.124], [7.0968, -5.857],
           [20.1334, -7.237], [5.5567, -5.957], [1.9461, -2.029], [4.403, -5.631], [11.6, -6.606], [2.0064, -3.11], [0.7774, -2.93], [14.7949, -6.818],
           [11.8234, -6.469], [2.7747, -5.258], [3.7342, -5.058], [2.7973, -5.251], [3.1002, 1.565], [2.2783, -4.871], [4.6107, -5.791], [6.3088, -6.406],
           [34.02, -7.763], [6.4532, -5.812], [1.7246, -2.312], [1.828, -4.654], [3.6501, -5.737], [10.717, -6.34], [6.1556, -8.065], [1.24, -1.413],
           [5.5552, -7.854], [4.2709, -5.115], [11.2075, -7.072], [6.5615, -5.74], [2.522, -2.579], [1.7371, -3.751], [19.877, -8.672], [4.1614, -6.586],
           [9.938, -7.234], [3.7559, -5.254], [12.6044, -4.442], [3.843, -5.158], [4.8426, -5.259], [6.539, -3.856], [9.9923, -6.782], [1.8881, -5.324],
           [6.9326, -5.976], [13.156, -8.101], [13.596, -7.501], [4.6623, -5.352], [6.5997, -3.491], [6.3236, -6.271], [9.8423, -6.801], [0.8568, -2.005],
           [10.1445, -6.144], [9.812, -6.14], [15.673, -4.657], [14.7098, -6.733], [3.5484, -5.709], [4.7113, -5.986], [1.1154, -1.773], [5.1217, -5.584],
           [6.4795, -7.421], [5.4409, -5.323], [1.7055, -4.576], [6.2931, -5.867], [6.5636, -6.68], [2.7271, -5.421], [12.9389, -7.903], [3.0391, -5.16],
           [5.04, -6.345], [1.9105, -2.394], [2.3111, -3.8], [4.4231, -5.979], [3.1945, -5.156], [1.6396, -1.858], [5.3188, -5.944], [24.351, -7.317],
           [3.2284, -2.675], [0.8154, -2.932], [10.865, -4.064], [12.695, -4.504], [2.0635, -4.35], [3.1297, -5.343], [4.0164, -5.699], [7.7185, -5.747],
           [4.7161, -5.278], [6.8547, -6.4], [11.8476, -6.652], [51.3763, -8.928], [2.8616, -5.22], [7.754, -6.004], [3.4825, -4.826], [3.2006, -5.183],
           [13.6083, -6.977], [4.9978, -5.337], [8.4468, -6.208], [17.2736, -4.58], [3.631, -5.247], [11.9634, -7.82], [2.1141, -4.495], [1.9498, -2.4],
           [8.2199, -5.907], [2.1023, -4.38], [3.7282, -4.86], [6.3979, -5.906], [2.7055, -4.503], [5.0273, -5.122], [14.514, -4.389], [4.0491, -5.076],
           [5.26, -5.354], [10.2347, -7.895], [20.148, -7.441], [17.125, -6.959], [5.12, -5.707], [49.98, -9.963], [10.8859, -6.354], [4.8609, -5.812],
           [19.9, -8.026], [12.1803, -7.455], [4.9427, -7.1], [8.0393, -4.366], [4.3648, -5.121], [0.9858, -1.823], [9.561, -6.662], [6.763, -5.82],
           [7.3139, -3.777], [5.4844, -5.452], [6.1142, -5.486], [3.7823, -6.229], [4.2103, -3.41], [3.1739, -4.694], [2.1308, -5.079], [1.1654, -2.27],
           [3.7202, -5.367], [2.7778, -5.757], [20.154, -4.873], [9.8335, -6.707], [4.1754, -5.741], [7.0043, -6.15], [10.3045, -3.941], [6.6967, -5.468],
           [4.371, -4.8], [5.5004, -6.784], [3.8799, -6.378], [3.0517, -5.467], [4.315, -5.268], [1.462, -2.427], [2.5684, -4.126], [3.6713, -4.718],
           [3.3024, -3.082], [1.4681, -1.362], [6.705, -6.398], [5.2047, -5.357], [5.1532, -6.67], [4.4308, -5.69], [16.333, -7.164], [8.3011, -4.094],
           [28.585, -5.003], [5.6321, -6.257], [15.1933, -4.996], [4.79, -5.363], [41.52, -8.217], [10.1498, -6.077], [4.4824, -3.827], [13.3144, -4.521],
           [3.1221, -5.95], [14.1468, -6.803], [6.7169, -6.336], [22.02, -8.937], [3.181, -6.178], [13.139, -4.592], [2.3163, -5.132], [2.8072, -5.059],
           [18.1929, -7.449], [3.0139, -4.668], [3.0652, -5.025], [10.871, -4.432], [6.6283, -5.831], [2.0189, -2.17], [4.5278, -5.054], [3.7797, -5.315],
           [3.2119, -5.113], [4.4892, -6.584], [5.555, -5.472], [7.4152, -5.924], [4.8593, -5.867], [3.5761, -5.688], [1.5318, -3.793], [2.0157, -2.151],
           [4.473, -6.156], [14.7442, -6.738], [5.3663, -5.253], [2.8155, -5.369], [12.1373, -6.625], [1.5332, -1.728], [30.149, -8.375], [25.3645, -8.93],
           [1.7559, -4.548], [8.6161, -6.029], [3.8595, -4.85], [2.1374, -4.414], [1.8641, -4.358], [7.7951, -7.116], [4.2272, -5.357], [10.91, -6.827],
           [68.91, -9.444], [12.251, -4.231], [4.8024, -5.408], [4.39, 3.062], [4.256, -5.243], [4.6122, -5.207], [1.9555, -3.37], [5.2576, -5.279],
           [5.152, -5.448], [4.2182, -5.408], [5.8984, -5.568], [2.0712, -4.598], [7.6434, -6.259], [22.02, -5.689], [7.3802, -7.488], [13.3688, -6.804],
           [4.4699, -5.702], [3.3391, -5.327], [8.7519, -6.473], [9.769, -6.153], [1.7288, -4.734], [3.3956, -5.424], [1.4378, -1.7], [1.228, -3.598],
           [7.85, -6.057], [7.3036, -5.732], [7.8179, -6.05], [9.466, -6.033], [2.4974, -5.021], [9.0823, -3.577], [3.0873, -4.577], [4.29, -5.237],
           [16.215, -7.93], [4.9108, -5.312], [3.8325, -4.886], [12.6679, -7.327], [5.7297, -5.626], [4.56, -5.939], [4.5169, -5.338], [1.0162, -3.027],
           [15.0512, -5.216], [3.6159, -5.095], [3.0815, -5.351], [6.44, -6.305], [3.786, -5.396], [2.8624, -2.569], [6.4113, -5.887], [2.4992, -4.652],
           [6.379, -5.922], [7.578, -5.881], [7.2512, -5.92], [15.9675, -7.763], [2.2133, -3.122], [7.4282, -5.95], [2.7419, -3.249], [3.1812, -5.007],
           [20.84, -7.792], [10.2906, -6.669], [9, -6.303], [2.3981, -4.78], [3.1387, -5.397], [13.0179, -6.819], [5.0989, -5.228], [1.8224, -2.326],
           [12.5477, -4.532], [10.414, -4.674], [7.1768, -5.746], [4.3393, -5.491], [4.7444, -6.269], [7.4689, -5.903], [0.8164, -3.277], [1.7086, -3.009],
           [3.8894, -4.77], [2.0227, 3.835], [3.6498, -4.925], [1.7882, -4.664], [8.7555, -4.141], [7.595, -5.362], [3.6516, -5.651], [3.0523, -5.786],
           [6.6964, -6.628], [0.9229, -3.225], [1.3004, -4.055], [6.0034, -6.248], [7.3355, -8.044], [2.3089, -5.088], [11.048, -4.388], [3.2963, -5.241],
           [2.0285, -4.721], [4.2778, -5.018], [5.1789, -6.248], [16.6032, -8.072], [5.9384, -5.927], [6.3506, -6.049], [6.611, -5.315], [4.1709, -5.304],
           [5.0924, -5.57], [3.6426, -5.337], [9.44, -6.472], [3.4038, -5.617], [4.0356, -5.731], [5.1717, -5.858], [13.7768, -6.849], [3.9049, -5.63],
           [6.6167, -7.351], [4.7282, -6.123], [4.2736, -5.657], [12.107, -7.091], [2.4769, -4.448], [2.2274, -5.477], [11.279, -6.683], [8.8473, -6.054],
           [9.5347, -6.542], [5.295, -5.276], [4.7425, -6.035], [5.8696, -5.664], [3.0332, -4.908], [8.0502, -3.44], [6.3757, -7.369], [4.9445, -5.442],
           [6.1706, -6.031], [8.7, -6.442], [4.0451, -5.955], [6.3841, -6.216], [3.5309, -3.478], [21.7526, -7.99], [4.838, -5.776]]
      - label: "In VSX as Cepheids, too faint"
        style: points
        points:
          [[2.5586, -0.183], [7.0311, 1.08], [43.4787, -0.593], [6.0744, 0.519], [6.3778, 1.066], [3.144, 1.463], [4.9634, 0.033], [2.891, 0.695],
           [23.925, -1.248], [9.3194, 1.018], [2.6784, 2.795], [3.0391, 1.812], [8.111, -0.623], [21.78, 0.575], [2.499, 1.262], [30.3033, -1.371],
           [18.1646, 0.838], [7.7943, 0.434], [16.504, 0.82], [4.6137, 0.185], [3.948, 3.738], [3.8658, -0.353], [2.1523, 3.666], [4.3814, 0.883],
           [12.5844, -1.366], [8.849, 0.942], [3.3713, 1.197], [1.0453, 5.519], [5.1229, 1.098], [9.6505, 0.332], [2.4893, 1.239], [3.9902, 3.713],
           [19.13, -1.672], [5.365, 1.077], [5.0081, -0.135], [8.8271, 0.747], [6.8075, 0.831], [7.4585, -0.582], [22.6447, 3.555], [4.3396, 3.357],
           [8.1529, -1.283], [5.525, 1.459], [4.5156, 1.764], [6.8005, 1.44], [4.3127, -0.402], [11.4752, 0.031], [10.4127, -1.273], [3.552, -0.206],
           [14.714, -1.491], [6.2775, 1.097], [4.651, 4.474], [3.474, 0.424], [7.8, 3.201], [35, -1.952], [2.927, 0.475], [3.37, 2.871],
           [3.036, 2.582], [7.9, 3.81], [14, 4.32], [9.4, 3.841], [2.201, 1.648], [11.039, 1.993], [9.123, 4.306], [1.403, 3.747],
           [15.2, 3.688], [0.8141, 5.89], [4.202, 3.636], [1.633, 3.339], [14.4, 3.557], [31.34, -1.908], [38, -2.339], [38.85, -1.883],
           [8.4, 3.781], [34.8, -2.462], [3.7085, 1.262], [5.8928, 0.477], [20.1377, -2.303], [3.6688, 0.874], [2.8484, 1.111], [5.1512, 1.122],
           [3.0735, 0.284], [3.3873, 1.301], [1.5724, 2.557], [30.1, -1.524], [8.7898, 0.635], [3.9863, 3.1], [6.263, 1.003], [5.5161, -0.231],
           [5.9056, 0.791], [3.4974, 1.137], [2.6976, 1.771], [2.6976, 0.92], [23.0918, -2.48], [8.5955, -0.038], [6.9072, -0.185], [2.4326, 0.821],
           [18.792, -1.177], [5.5962, 0.38], [9.6168, 0.434], [5.7648, 0.797], [3.1046, 0.964], [2.9397, 1.288], [3.2201, 0.911], [7.8877, 1.122],
           [2.5803, 0.119], [30.52, -2.763], [7.7064, -0.713], [7.9412, 1.532], [3.2517, 0.766], [5.8003, 0.874], [5.0671, 0.835], [6.7742, -0.048],
           [22.3729, 0.609], [6.7255, 1.051], [7.9384, 1.398], [2.4303, 0.347], [2.3421, 0.149], [13.4168, -2.062], [3.9032, -0.05], [8.6469, 0.035],
           [6.0226, -0.707], [9.1378, -0.593], [30.03, -1.774], [7.3338, -1.067], [7.681, 0.266], [8.83, 1.025], [3.2868, -0.125], [11.9751, 1.244],
           [0.8445, 2.254], [2.2229, 3.806], [3.9083, 0.359], [4.2231, -0.518], [15.963, -0.751], [4.3912, 3.201], [2.3602, 0.842], [1.5827, 0.653],
           [9.5468, 1.49], [2.3726, 0.673], [7.1876, 1.427], [4.3284, 2.549], [14.704, 1.282], [16.192, 1.325], [4.6415, 1.41], [15.0517, 0.847],
           [2.8726, 1.214], [8.2874, 3.545], [7.9084, 1.194], [6.7295, 0.946], [4.6705, 1.074], [3.9462, 1.997], [16.836, 0.777], [2.8197, 1.231],
           [3.3091, 1.016], [9.936, -1.053], [2.3916, 0.613], [23.36, -1.321], [6.1519, 0.687], [4.9143, 0.866], [10.7163, -1.361], [4.368, 1.057],
           [17.388, -1.283], [20.65, -1.332], [18.786, -1.071], [2.8743, 1.202], [2.7389, 3.03], [10.398, -1.127], [29.177, -1.647], [1.1202, 1.527],
           [1.1009, 2.388], [2.9337, 0.098], [8.6525, 0.405], [20.432, -1.271], [2.5572, 1.367], [5.1035, 0.867], [1.8722, 0.916], [6.9324, 3.922],
           [14.1649, -1.164], [1.9211, 3.69], [6.2657, 1.084], [10.576, 0.096], [4.7868, 0.565], [7.6923, 0.639], [6.0504, 0.611], [8.7398, 0.693],
           [4.5053, -0.484], [4.3325, 1.622], [15.9806, 0.171], [15.0541, 1.098], [7.6621, 0.908], [1.0316, 3.335], [4.4503, 0.142], [8.7191, 0.536],
           [4.8156, 0.603], [2.7179, 2.984], [4.3857, 0.149], [2.3563, 1.355], [4.1, 3.791], [9.131, 0.713], [2.596, 3.436], [4.6375, 0.576],
           [5.305, 2.486], [3.2546, 0.853], [1.3935, 1.368], [6.7213, 0.825], [9.2005, 0.079], [10.4408, 0.309], [4.8745, -0.53], [4.896, 0.406],
           [4.0651, 0.758], [4.2103, 1.148], [26.6665, -1.895], [8.3277, 1.25], [12.4099, -1.363], [2.7072, 1.1], [2.9125, 1.488], [9.3607, 0.621],
           [2.3901, 1.717], [18.885, -1.604], [1.2521, 4.4], [3.7561, 0.199], [2.5168, 0.341], [2.7589, 3.078], [4.2386, -0.096], [3.4979, 1.043],
           [9.3392, -0.987], [6.6599, 0.708], [21.3, -1.009], [4.0017, -0.304], [8.1, 0.843], [1.0859, 1.412], [21.1616, -1.811], [2.7179, 3.96],
           [37.0124, -2.675], [6.0314, -0.077], [5.3611, 4.328], [3.9583, -0.145], [4.3179, -0.782], [2.1005, 1.159], [2.7825, 1.507], [9.0216, -0.552],
           [4.4138, 0.324], [4.0535, 1.351], [4.1727, 0.873], [5.1515, -0.419], [4.5957, 1.115], [7.1854, 1.062], [25.72, -2.125], [45.35, -1.606],
           [5.2585, -0.728], [3.0708, -0.243], [16.1696, -0.572], [0.9197, 3.654]]
---

## Plain-language summary
Cepheids are giant pulsating stars, and their period tells how bright they are. We found 252 stars in the main index of variable stars that carry the Cepheid label but are far too faint. Where another catalogue gives a type, it is mostly a star with dark spots that turn in and out of view.

## Introduction
A spotted star or a close pair can vary as smoothly as a Cepheid. Automatic surveys mislabel some, as Udalski et al. (2018) and Pietrukowicz et al. (2021) showed. VSX collects labels from these surveys.

## Methods
We matched all VSX stars typed as Cepheids (DCEP, DCEPS, CEP, CWA, CWB, ACEP) to Gaia DR4 within 0.5 arcsecond, and kept those with a parallax at least ten times its error and RUWE below 1.4. Parallax, brightness and colour give a magnitude that dust affects little. A star enters the list if it lies more than 8 times the scatter below both the classical and the type II relation. We left out stars listed as Cepheids by Gaia DR4 or OGLE, stars with another class in SIMBAD, and six possible Cepheids of the Large Magellanic Cloud. We then folded Gaia DR4 light curves on the VSX period.

## Results
The 252 stars have VSX periods of 0.8 to 45 days. VSX types 69 as classical, 85 as type II and 98 as Cepheid only. By name, 93 come from WISE and 76 from ASAS-SN. The median radius in Gaia DR4 is 3.1 Suns. Of 80 drawn at random from a first list of 268, all still had their Cepheid type on the VSX site on 1 January 2027.

| Class in Gaia DR4, ASAS-SN or ZTF | Stars |
|---|---|
| Spotted or rotating | 140 |
| Eclipsing or ellipsoidal | 9 |
| Long period | 8 |
| Delta Scuti | 3 |
| Young star | 3 |
| Two different classes | 13 |
| No other class found | 76 |

We measured the light curves of all 252. Only 24 follow one smooth, steady curve, against 34 of 40 control stars. In those 24 the blue light changes less than 1.4 times as much as the red; in 31 of the 34 control stars it changes more. Another 16 hardly vary at all in Gaia, so their listed periods need a check too. The light curves also took 16 stars off the list: in 4 a close neighbour is the variable, 8 vary far less than VSX says, and 4 vary so smoothly that they could still be Cepheids.

The nearest, ROTSE1 J172631.80+403815.7, is 109 parsecs away and smaller than the Sun. NSVS 7578528 had already been shown to be a binary in an earlier Skydex entry (`gaia-dr4-srsc01071-agn-refutation-and-radio-binary-orbits`). Three stars of the files, WISE J103331.9-500629 in the list and WISE J120614.0-695848 and ASASSN-V J120758.89-694040.8 in grade B, are close binaries by Gaia DR4 velocities and TESS light; see the entry `eleven-listed-cepheids-ellipsoidal-binaries`.

## Discussion
A parallax can be wrong. As a test we matched 9,660 OGLE Cepheids of the Magellanic Clouds, which are too far for a real parallax of this quality. Four (0.04 per cent) pass our cuts all the same, one of them a VSX entry that we had listed before this test. With about 6,800 VSX Cepheids outside the Clouds, about three such cases may remain in our list.

Limits: the light curves have 49 to 239 points each, and the weaker cases were not measured. The colour test was added after we had seen the first 63 light curves. Each star needs a closer look before its type is changed. The other classes are automatic too; ASAS-SN still calls 33 of the 252 Cepheids. The cut was raised from 4 to 8 times the scatter after a first run, and the 64 stars in between are in the file as grade B.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 252, the number of objects that carry the finding. Nothing else changed.
