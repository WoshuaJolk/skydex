---
id: iron-absorbed-quasar-gaia-star-j0355-1330-hendrik
name: 'Quasar behind dense iron absorption, listed by Gaia as a red star (WISEA J035555.84-133033.1, candidate)'
short_description: A very luminous quasar at redshift 1.80 that hides its blue light and looks like a red star
claim: The Gaia DR4 source 5111150037318929280, classified there as an M-type star, is a quasar at z = 1.80 +/- 0.02 (one strong line, H-alpha, seen by SPHEREx in two passes six months apart). Its light drops by about 80 to 90% shortward of 0.78 micrometres, which is probably overlapping iron absorption (FeLoBAL type). No earlier redshift was found.
claim_type: new discovery
status: candidate
kind: quasar
uat:
- Quasars
- Broad-absorption line quasar
- Active galactic nuclei
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/iron-absorbed-quasar-gaia-star-j0355-1330-hendrik/legacy.webp
  cutout_label: Legacy Survey DR10, colour (N up, E left)
  fov_arcsec: 60
coords:
  ra_deg: 58.982682
  dec_deg: -13.509205
  epoch_mjd: null
identifiers:
- Gaia DR4 5111150037318929280
- WISEA J035555.84-133033.1
summary_rows:
- label: redshift
  value: 1.80 +/- 0.02
  dim: 'H-alpha at 1.84 um; the two passes give 1.793 and 1.798; the error reflects the width of the SPHEREx channels'
- label: H-alpha line
  value: 2.6 times the surrounding light
  dim: '19 sigma by point-source fit, 13 sigma by aperture; the star next to it shows 0.98 and 1.01'
- label: light lost below 0.78 um
  value: about 80 to 90%
  dim: 'relative to the light just redward of the edge'
- label: brightness
  value: 'g 19.70, r 19.08, i 17.36, z 16.66, W1 13.50, W4 6.61'
  dim: Pan-STARRS (AB) and AllWISE (Vega)
- label: total luminosity
  value: log L = 47.5 to 47.7 erg/s if not magnified
  dim: 'standard factors, uncertain by at least 0.2 dex; no dust correction'
- label: motion
  value: none
  dim: 'parallax 0.04 +/- 0.10 mas, proper motion 0.07 mas/yr'
- label: single point source?
  value: RUWE 1.04, multi-peak fraction 0
  dim: 'Gaia DR4; but the Legacy Survey lists a faint extended source 0.6 arcsec away'
reproduce:
  command: python3 findings/code/iron-absorbed-quasar-gaia-star-j0355-1330-hendrik/reproduce.py
  files:
  - path: findings/code/iron-absorbed-quasar-gaia-star-j0355-1330-hendrik/reproduce.py
    label: Loads the public data and re-measures spectrum, line, redshift, luminosity and surroundings
  - path: findings/code/iron-absorbed-quasar-gaia-star-j0355-1330-hendrik/gaia_spectrum.csv
    label: Calibrated Gaia DR4 mean spectrum
  - path: findings/code/iron-absorbed-quasar-gaia-star-j0355-1330-hendrik/spherex_photometry.csv
    label: SPHEREx brightness in every usable image, quasar and comparison star
  - path: findings/code/iron-absorbed-quasar-gaia-star-j0355-1330-hendrik/spectrum.csv
    label: Data of the chart
  - path: findings/code/iron-absorbed-quasar-gaia-star-j0355-1330-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: Gaia DR4 mean spectra and Legacy Survey DR10 through data.lsdb.io; SPHEREx level-2 images from the public IRSA bucket
credit:
  observed_by: Gaia (ESA); SPHEREx (NASA/JPL-Caltech); DESI Legacy Imaging Surveys; Pan-STARRS; WISE
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a search of the public Gaia DR4 mean spectra
data:
  survey: Gaia DR4, SPHEREx, Legacy Survey DR10, Pan-STARRS DR1, SkyMapper DR4, AllWISE
  release: Gaia DR4; SPHEREx level 2 as public in December 2026
  usage_rules: Derived values and a small cutout from public data; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main branch and all retrievable pull request heads
  - SIMBAD, only through the IDIA mirror (the CDS site itself returned an error page)
  - NED
  - Milliquas (VII/290 and VII/294) and Gaia DR3 quasar candidates in VizieR
  - AllBRICQS paper text (arXiv:2508.06028)
  - web search
  result: No earlier redshift or identification was found. NED has only the WISE source name. Gaia DR4 itself includes the source in its quasar candidate table and its celestial reference frame, so it had presumably been flagged as a possible active galaxy, but the candidate table calls it a star with quasar probability 0 and an automatic redshift of 2.79. TNS, ZTF, NEOWISE, NOIRLab and eROSITA could not be reached. Two published lists name it as a quasar candidate (Guo et al. 2018, J/A+A/618/A144, without a redshift, and Yang and Shen 2023, J/ApJS/264/9, with a color redshift of 1.10).
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/iron-absorbed-quasar-gaia-star-j0355-1330-hendrik/spectrum.csv", "x": "wavelength_um", "y": ["spherex_mjy", "panstarrs_mjy"], "line": ["gaia_mjy"], "err": "spherex_err", "log": "xy"}
    mode: "scatter"
    x_label: "Wavelength (micrometres)"
    y_label: "Brightness (millijansky)"
    x_log: true
    y_log: true
    series:
      - label: "SPHEREx"
        style: points
        points:
          [[0.7481, 0.3382, 0.03856], [0.7543, 0.31826, 0.04164], [0.7654, 0.46313, 0.04117], [0.7717, 0.48257, 0.04561], [0.783, 0.89059, 0.05091], [0.7897, 0.89141, 0.05658], [0.8017, 0.74809, 0.04828], [0.8086, 0.72451, 0.05069],
           [0.8206, 0.88475, 0.05363], [0.8277, 0.66152, 0.05049], [0.8331, 0.65132, 0.0501], [0.8401, 0.72652, 0.04846], [0.8526, 0.7809, 0.05184], [0.8596, 0.68124, 0.04776], [0.8729, 0.81342, 0.0523], [0.8801, 0.85089, 0.05095],
           [0.8936, 1.04409, 0.06087], [0.9009, 0.94475, 0.05572], [0.9148, 0.92656, 0.05442], [0.9222, 0.93368, 0.05414], [0.9367, 0.98231, 0.05722], [0.944, 0.81829, 0.05127], [0.9589, 0.95928, 0.05845], [0.9663, 0.89923, 0.05414],
           [0.982, 0.80954, 0.05529], [0.9854, 0.7969, 0.05108], [0.9895, 0.98096, 0.05598], [1.0051, 0.73546, 0.05203], [1.0087, 0.69184, 0.04889], [1.0294, 0.75084, 0.05277], [1.033, 0.89648, 0.05462], [1.0537, 0.77729, 0.0513],
           [1.0573, 0.81031, 0.05253], [1.0791, 0.92557, 0.07123], [1.0828, 0.91097, 0.07252], [1.1049, 0.67939, 0.04931], [1.1057, 0.77428, 0.05008], [1.1075, 0.77038, 0.05551], [1.1085, 0.94006, 0.05429], [1.1313, 0.7751, 0.04815],
           [1.1329, 0.81501, 0.0518], [1.1586, 0.95447, 0.05294], [1.1604, 0.82472, 0.05022], [1.1861, 0.94629, 0.05456], [1.1862, 1.00773, 0.05546], [1.1881, 0.88916, 0.05221], [1.2146, 1.03265, 0.05981], [1.2166, 0.92979, 0.05401],
           [1.2218, 0.94689, 0.05737], [1.222, 1.01085, 0.05927], [1.2434, 0.90345, 0.0535], [1.251, 0.88993, 0.05556], [1.2511, 0.83334, 0.05118], [1.273, 1.06952, 0.06075], [1.2805, 1.04685, 0.05917], [1.3033, 0.92533, 0.05333],
           [1.3111, 0.89814, 0.05664], [1.334, 0.98036, 0.05577], [1.3421, 0.80326, 0.04974], [1.3659, 1.15193, 0.05602], [1.3743, 1.1376, 0.05854], [1.398, 1.0233, 0.05322], [1.4069, 0.9275, 0.05573], [1.4318, 1.10753, 0.0581],
           [1.4406, 1.15928, 0.05978], [1.4661, 1.14873, 0.05939], [1.4754, 1.07842, 0.05285], [1.4755, 1.06431, 0.05635], [1.5112, 0.94343, 0.05185], [1.5113, 0.93795, 0.05347], [1.5481, 0.81699, 0.04697], [1.5482, 0.89593, 0.05192],
           [1.5853, 0.78111, 0.04825], [1.5854, 0.74043, 0.04663], [1.6236, 0.71598, 0.08278], [1.6236, 0.67707, 0.04584], [1.6457, 0.76022, 0.0504], [1.6483, 0.73664, 0.0492], [1.6835, 0.70229, 0.04597], [1.6861, 0.72051, 0.04836],
           [1.7226, 0.89697, 0.05259], [1.7253, 0.80172, 0.04912], [1.7623, 0.92472, 0.05352], [1.7651, 0.97736, 0.05816], [1.8037, 1.65598, 0.06842], [1.8064, 1.5618, 0.07709], [1.8456, 2.32658, 0.07947], [1.8486, 2.26077, 0.07679],
           [1.8487, 2.26338, 0.08328], [1.8489, 2.29003, 0.07541], [1.8915, 0.97794, 0.05573], [1.8918, 1.01212, 0.05185], [1.9355, 0.90529, 0.04983], [1.9356, 0.90173, 0.05135], [1.9797, 0.99566, 0.06155], [1.9804, 0.88299, 0.04932],
           [2.0257, 0.93767, 0.04944], [2.0261, 0.92955, 0.0536], [2.0553, 0.92124, 0.04975], [2.0722, 0.88488, 0.04701], [2.0731, 0.85979, 0.04687], [2.1027, 0.84915, 0.04475], [2.1207, 0.88173, 0.04732], [2.1214, 0.84915, 0.04603],
           [2.1696, 0.81569, 0.0456], [2.1707, 0.96549, 0.04974], [2.2027, 0.90848, 0.04663], [2.2204, 0.89912, 0.04936], [2.2535, 0.83743, 0.04693], [2.2713, 0.84416, 0.04617], [2.3054, 0.91231, 0.05186], [2.3236, 1.01484, 0.0553],
           [2.3578, 0.98244, 0.05259], [2.3762, 1.04959, 0.05116], [2.4359, 0.97413, 0.0622], [2.452, 0.93892, 0.05332], [2.4903, 0.89454, 0.04461], [2.5148, 0.95972, 0.04778], [2.558, 0.88698, 0.04584], [2.5827, 0.90122, 0.04419],
           [2.6269, 0.95812, 0.04471], [2.6525, 0.92517, 0.04593], [2.6977, 0.93378, 0.0434], [2.724, 0.90804, 0.04546], [2.7448, 0.87941, 0.04529], [2.771, 0.92398, 0.0444], [2.8194, 0.91844, 0.04872], [2.8462, 0.9311, 0.04424],
           [2.8965, 0.92927, 0.04439], [2.9237, 0.92633, 0.04476], [2.9763, 0.99948, 0.04621], [3.0029, 1.0167, 0.04746], [3.058, 1.10785, 0.04826], [3.0861, 1.20514, 0.0505], [3.1422, 1.08268, 0.04837], [3.1705, 1.12906, 0.04582],
           [3.2284, 1.11291, 0.04716], [3.2567, 1.10052, 0.04818], [3.3164, 1.12371, 0.04776], [3.329, 1.15669, 0.0466], [3.345, 1.1472, 0.04913], [3.4071, 1.16778, 0.04761], [3.4198, 1.03367, 0.04313], [3.4995, 1.28035, 0.05179],
           [3.5119, 1.2873, 0.04808], [3.5932, 1.56293, 0.0578], [3.6064, 1.56843, 0.05544], [3.6901, 1.42968, 0.05353], [3.7033, 0.36781, 0.05292], [3.7896, 1.35861, 0.05709], [3.8023, 1.37819, 0.05475], [3.8271, 1.49434, 0.09938],
           [3.8295, 1.51383, 0.10446], [3.8601, 1.34155, 0.09896], [3.8623, 1.35549, 0.09874], [3.8937, 1.56525, 0.10326], [3.8959, 1.57986, 0.10764], [3.9274, 1.47488, 0.10075], [3.9297, 1.6241, 0.10837], [3.9616, 1.41876, 0.09967],
           [3.964, 1.50844, 0.10544], [3.9704, 1.52612, 0.10155], [3.9706, 1.60501, 0.10234], [3.996, 1.61562, 0.10927], [4.0051, 1.62623, 0.1041], [4.0053, 1.56683, 0.09906], [4.0309, 1.5913, 0.11207], [4.0401, 1.8594, 0.1119],
           [4.066, 1.85557, 0.12067], [4.0753, 1.74655, 0.11382], [4.1014, 1.69798, 0.11658], [4.1107, 1.82484, 0.11314], [4.1369, 1.88346, 0.11571], [4.1465, 1.67367, 0.11496], [4.1726, 1.87335, 0.1214], [4.1823, 1.72586, 0.11475],
           [4.2086, 1.91158, 0.11449], [4.2183, 1.9133, 0.11906], [4.2448, 1.78227, 0.11503], [4.2545, 1.8998, 0.11787], [4.2545, 1.79975, 0.11822], [4.2908, 2.07469, 0.12047], [4.291, 1.89443, 0.12467], [4.3276, 1.95382, 0.12268],
           [4.3278, 2.05881, 0.12605], [4.3645, 1.98639, 0.18332], [4.3646, 2.07743, 0.1273], [4.4018, 2.24006, 0.13286], [4.4018, 1.80062, 0.11761], [4.4298, 2.09868, 0.1466], [4.4321, 2.62715, 0.15494], [4.4615, 2.13559, 0.14837],
           [4.4637, 2.09328, 0.14362], [4.4937, 2.22257, 0.14638], [4.496, 1.95154, 0.13472], [4.5262, 2.0261, 0.14711], [4.5286, 2.28924, 0.14554], [4.5591, 2.17869, 0.14812], [4.5614, 2.07679, 0.14727], [4.5922, 2.38561, 0.15899],
           [4.5947, 2.06756, 0.14333], [4.5947, 2.12034, 0.14903], [4.5949, 2.42966, 0.15443], [4.628, 2.17894, 0.15402], [4.6283, 2.3578, 0.16286], [4.6621, 2.46704, 0.19391], [4.6963, 2.4749, 0.17545], [4.6965, 2.47595, 0.1758],
           [4.7305, 2.55454, 0.17628], [4.7307, 2.54287, 0.17646], [4.7515, 2.74503, 0.17792], [4.7646, 2.58, 0.1749], [4.7649, 2.46176, 0.17023], [4.7854, 2.6731, 0.16714], [4.7854, 2.31058, 0.17514], [4.7988, 2.41375, 0.17981],
           [4.7993, 2.61413, 0.17834], [4.8335, 2.53246, 0.19134], [4.8338, 2.71829, 0.19035], [4.8561, 2.57755, 0.18262], [4.8685, 2.53536, 0.1902], [4.8919, 2.4483, 0.18261], [4.9044, 2.58596, 0.18824], [4.9256, 2.26724, 0.19283],
           [4.9277, 2.27241, 0.19223], [4.9403, 2.82924, 0.21017], [4.9615, 3.00027, 0.21643], [4.9638, 2.47466, 0.21543], [4.9764, 2.55015, 0.20397], [4.9999, 2.40156, 0.19571], [5.0124, 2.52475, 0.21481]]
      - label: "Pan-STARRS (independent)"
        style: points
        points:
          [[0.481, 0.0477], [0.617, 0.0843], [0.752, 0.4138], [0.866, 0.7907], [0.962, 0.8726]]
      - label: "Gaia"
        style: line
        points:
          [[0.44, 0.02015], [0.442, 0.02073], [0.444, 0.02072], [0.446, 0.02056], [0.45, 0.02056], [0.452, 0.02098], [0.454, 0.02173], [0.456, 0.02269],
           [0.458, 0.02397], [0.464, 0.02873], [0.466, 0.03039], [0.47, 0.03372], [0.474, 0.03713], [0.476, 0.03867], [0.478, 0.0398], [0.48, 0.0402],
           [0.482, 0.04031], [0.484, 0.04059], [0.486, 0.04058], [0.49, 0.04008], [0.492, 0.04039], [0.494, 0.04163], [0.496, 0.04358], [0.498, 0.04663],
           [0.5, 0.05151], [0.502, 0.05842], [0.504, 0.06684], [0.506, 0.07559], [0.508, 0.08405], [0.51, 0.09145], [0.512, 0.09693], [0.514, 0.10004],
           [0.516, 0.10041], [0.518, 0.09833], [0.52, 0.09453], [0.526, 0.08208], [0.528, 0.07945], [0.53, 0.07827], [0.532, 0.0786], [0.534, 0.08019],
           [0.538, 0.08564], [0.54, 0.08815], [0.542, 0.09023], [0.544, 0.09128], [0.546, 0.09094], [0.548, 0.08929], [0.55, 0.08645], [0.552, 0.08289],
           [0.554, 0.07878], [0.558, 0.07065], [0.56, 0.06726], [0.562, 0.06475], [0.564, 0.0634], [0.566, 0.06325], [0.568, 0.06403], [0.57, 0.06565],
           [0.572, 0.06761], [0.576, 0.07212], [0.578, 0.07399], [0.58, 0.07554], [0.582, 0.07659], [0.584, 0.07686], [0.586, 0.0766], [0.588, 0.07554],
           [0.59, 0.07401], [0.592, 0.07212], [0.594, 0.06982], [0.6, 0.06282], [0.604, 0.05897], [0.606, 0.05767], [0.608, 0.05699], [0.61, 0.05673],
           [0.612, 0.05697], [0.614, 0.05753], [0.616, 0.05844], [0.62, 0.06087], [0.63, 0.06868], [0.634, 0.07163], [0.636, 0.06761], [0.638, 0.06846],
           [0.64, 0.07516], [0.642, 0.08621], [0.644, 0.09232], [0.646, 0.09222], [0.648, 0.08762], [0.65, 0.07945], [0.652, 0.06971], [0.654, 0.06194],
           [0.656, 0.0599], [0.658, 0.06493], [0.66, 0.07637], [0.662, 0.09148], [0.664, 0.10604], [0.666, 0.118], [0.668, 0.12635], [0.67, 0.13116],
           [0.672, 0.1314], [0.674, 0.1275], [0.676, 0.12264], [0.678, 0.11932], [0.68, 0.11999], [0.682, 0.12565], [0.684, 0.13561], [0.686, 0.14945],
           [0.69, 0.18482], [0.692, 0.20159], [0.694, 0.21495], [0.696, 0.22174], [0.698, 0.22126], [0.7, 0.21489], [0.702, 0.2048], [0.704, 0.19135],
           [0.71, 0.14997], [0.712, 0.14047], [0.714, 0.13507], [0.716, 0.13349], [0.718, 0.13487], [0.72, 0.1382], [0.722, 0.14351], [0.724, 0.14984],
           [0.726, 0.15776], [0.73, 0.17841], [0.732, 0.19117], [0.734, 0.20581], [0.736, 0.22298], [0.738, 0.24231], [0.742, 0.28916], [0.744, 0.31379],
           [0.746, 0.33706], [0.748, 0.35657], [0.75, 0.37183], [0.752, 0.38117], [0.754, 0.38698], [0.756, 0.38824], [0.758, 0.38673], [0.762, 0.37996],
           [0.764, 0.3802], [0.766, 0.3863], [0.768, 0.40077], [0.77, 0.42703], [0.772, 0.462], [0.774, 0.50501], [0.78, 0.67117], [0.782, 0.72926],
           [0.784, 0.7859], [0.786, 0.83443], [0.788, 0.87185], [0.79, 0.89606], [0.792, 0.9049], [0.794, 0.90184], [0.796, 0.88911], [0.798, 0.86778],
           [0.8, 0.84108], [0.802, 0.81031], [0.808, 0.71826], [0.81, 0.69523], [0.812, 0.68022], [0.814, 0.67101], [0.816, 0.6703], [0.818, 0.67288],
           [0.822, 0.68818], [0.828, 0.7155], [0.832, 0.72058], [0.834, 0.71551], [0.838, 0.69613], [0.842, 0.66783], [0.844, 0.65072], [0.848, 0.62992],
           [0.85, 0.62561], [0.852, 0.62412], [0.854, 0.62889], [0.856, 0.63974], [0.858, 0.65606], [0.86, 0.6754], [0.862, 0.69962], [0.866, 0.75476],
           [0.868, 0.78619], [0.87, 0.80622], [0.872, 0.83489], [0.874, 0.85918], [0.876, 0.88024], [0.88, 0.91388], [0.884, 0.93727], [0.89, 0.96338],
           [0.894, 0.97101], [0.896, 0.97989], [0.902, 0.99526], [0.906, 0.99964], [0.908, 1.00791], [0.91, 1.00603], [0.914, 0.99382], [0.916, 0.98645],
           [0.918, 0.96754], [0.92, 0.95473], [0.922, 0.9497], [0.926, 0.91847], [0.932, 0.88748], [0.936, 0.874], [0.942, 0.86148], [0.944, 0.87124],
           [0.946, 0.86566], [0.948, 0.8638], [0.95, 0.87683], [0.952, 0.87753], [0.954, 0.88644], [0.956, 0.89998], [0.958, 0.9062], [0.96, 0.9163],
           [0.964, 0.94163], [0.966, 0.93953], [0.97, 0.94394], [0.972, 0.92719], [0.974, 0.92689], [0.976, 0.91527], [0.978, 0.8919], [0.98, 0.89154],
           [0.982, 0.86688], [0.984, 0.85859]]
---

## Plain-language summary

Gaia lists this object as an ordinary red star, but it is the bright core of a galaxy whose light travelled about 10 billion years. Dense gas around it, probably rich in iron, swallows most of its blue light, which is why it passes for a star.

## Introduction

A small fraction of quasars drive winds so dense that iron absorption removes nearly all light shortward of magnesium (2800 angstroms at rest). These overlapping-trough FeLoBAL quasars are rare, and searches based on colour or on an automatic spectral fit tend to miss them.

## Methods

I read the 1.79 billion mean spectra of Gaia DR4, checked the 670 million with enough signal for shapes unlike their neighbours in a statistical model, and inspected 241 of the 446 undisturbed non-quasar outliers by eye. From the edge at 0.78 micrometres I predicted H-alpha near 1.85 micrometres, and then measured all public SPHEREx images there. None of 1,500 normal control spectra passed the selection. In good spectra it recovers 78 to 96% of strong artificial features, in faint ones almost none.

## Results

| Quantity | Pass 1 | Pass 2 |
|---|---:|---:|
| Usable SPHEREx images on the H-alpha line (1.83 to 1.87 um) | 3 | 1 |
| Redshift | 1.793 | 1.798 |
| Drop in chi-squared when the line is added | 347 | 151 |

The line reaches 2.3 mJy over 0.9 mJy of surrounding light. The edge at 0.78 micrometres appears in Gaia, Pan-STARRS, SkyMapper and SPHEREx, so it is not a fault of the Gaia spectrum. A shape search among 2.0 million other Gaia outliers found no second case.

## Discussion

Reasons for caution:

- **No high-resolution spectrum.** Gaia and SPHEREx blur individual iron and magnesium lines together. The iron absorption is inferred from the shape, not resolved, and heavy unusual dust could contribute.
- **One outlier.** A single second-pass point at 3.70 micrometres lies far below its neighbours (0.37 against about 1.4 mJy); the first pass does not show it.
- **One strong line.** The redshift rests on H-alpha together with the edge near 2800 angstroms at rest. H-beta and Paschen lines are only marginally seen. In the second pass, a single image lies on the line itself.
- **Luminosity depends on the conversion factor.** The measured value is log lambda*L = 46.77 at 3100 angstroms. Totals of 47.5 to 47.7 use average quasar factors that may not suit an absorbed one.
- **Magnification by a foreground galaxy is not excluded, and there is a hint of one.** The Legacy Survey lists a faint extended source (z = 21.2 mag) 0.6 arcsec away; only 7 of 1,429 stars of similar brightness have such a companion. The light at 1.2 to 3 arcsec is also slightly high in the r band (2 of 60 stars have as much), but not significantly in g, i or z. It could be a foreground galaxy, the host galaxy or a leftover of the bright point source. Gaia sees a single, undisturbed point (RUWE 1.04, multi-peak fraction 0), which argues against several bright images at separations Gaia resolves, but not against magnification of one image. The true luminosity could therefore be lower.
- **Known class.** Such quasars have been known for more than two decades. Others may be as luminous or more so: SDSS J1352+4239 is estimated at log L = 48.0 after dust correction ([arXiv:2001.07347](https://arxiv.org/abs/2001.07347)), and the brightest one reported in 2025, J1356+3840, at 47.18 ([arXiv:2508.06028](https://arxiv.org/html/2508.06028)). No record is claimed.

An optical and near-infrared spectrum at a resolution of about 1,000 would settle the absorption and the redshift. A sharp image (adaptive optics or space-based) would show whether a foreground galaxy is present.

## Corrections

- **2026-12-30:** Added two earlier lists that already name this object as a quasar candidate. Guo et al. 2018 (J/A+A/618/A144) give no redshift, Yang and Shen 2023 (J/ApJS/264/9) estimate 1.10 from colors. New are the redshift of 1.80 from H-alpha and the iron absorption, not the suspicion that it is a quasar.
