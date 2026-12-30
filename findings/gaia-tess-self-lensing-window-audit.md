---
id: gaia-tess-self-lensing-window-audit
name: Timing uncertainty exceeds the flash duration for 657 of 667 binary self-lensing forecasts
short_description: The other ten dates all belong to HIP 64568, whose orbit keeps its companion far from the stellar disk.
claim: Among 667 distinct front conjunctions with spectroscopic direction in two Skydex catalogs, 657 have a formal Gaia DR4 timing uncertainty larger than the modeled flash duration. The ten exceptions belong to HIP 64568, where the nominal
  projected separation exceeds nine stellar radii.
claim_type: audit
kind: binary-orbit-audit
hunt: self-lensing-bh-tess
uat:
- Gravitational lensing
- Spectroscopic binary stars
- Astrometric binary stars
moving: false
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-29'
viewer: data-plot
batch_count: 53
images:
  cutouts:
  - src: findings/assets/gaia-tess-self-lensing-window-audit/ps1.webp
    label: HIP 64568 in Pan-STARRS1 color, saturated core, 4 arcmin
    crosshair:
    - 0.503
    - 0.495
  - src: findings/assets/gaia-tess-self-lensing-window-audit/red1950.webp
    label: HIP 64568 in POSS-I red, 7 June 1950, 4 arcmin
    crosshair:
    - 0.536
    - 0.437
  - src: findings/assets/gaia-tess-self-lensing-window-audit/red1990.webp
    label: HIP 64568 in POSS-II red, 24 January 1990, 4 arcmin
    crosshair:
    - 0.515
    - 0.474
  fov_arcsec: 240
coords:
  ra_deg: 198.517411
  dec_deg: 38.301093
  epoch_mjd: 57936.375
identifiers:
- HIP 64568
- TIC 180625528
- Gaia DR4 1522897482203494784
summary_rows:
- label: Input forecasts
  value: 1,246 for 53 stars
- label: Front conjunctions
  value: 667 distinct dates for 47 stars
- label: Median timing error
  value: 46.9 hours, one formal standard deviation
- label: TESS check
  value: 39 of 41 positive passages for the known lens SLB6
reproduce:
  command: python3 -B findings/code/gaia-tess-self-lensing-window-audit/verify.py
  data_inputs: Public Gaia DR4 orbital solutions, two published Skydex tables and derived QLP pulse statistics. See README for optional full downloads.
  files:
  - path: findings/code/gaia-tess-self-lensing-window-audit/README.md
    label: Data sources, physical assumptions, methods and failed controls
  - path: findings/code/gaia-tess-self-lensing-window-audit/verify.py
    label: Offline reconstruction of timing, geometry and search statistics
  - path: findings/code/gaia-tess-self-lensing-window-audit/forecasts.csv
    label: 1,246 entries from two published 2027–2029 forecasts
  - path: findings/code/gaia-tess-self-lensing-window-audit/orbits.csv
    label: Gaia DR4 orbital elements, errors and correlations
  - path: findings/code/gaia-tess-self-lensing-window-audit/radii.csv
    label: Radii adopted by the bright-star study for the eight joint orbits
  - path: findings/code/gaia-tess-self-lensing-window-audit/tested.csv
    label: Every input event with timing, geometry label and duplicate flag
  - path: findings/code/gaia-tess-self-lensing-window-audit/geometry.csv
    label: Minimum sky separation at nominal and perturbed orbits
  - path: findings/code/gaia-tess-self-lensing-window-audit/long.csv
    label: External sample of 40 long-period spectroscopic binaries
  - path: findings/code/gaia-tess-self-lensing-window-audit/search.csv
    label: Signed peak statistics and recovery tests for 95 systems
  - path: findings/code/gaia-tess-self-lensing-window-audit/cycles.csv
    label: Measurements by orbital cycle at each best phase
  - path: findings/code/gaia-tess-self-lensing-window-audit/profile-382044802.csv
    label: SLB6 photometry by cycle at the recovered phase
  - path: findings/code/gaia-tess-self-lensing-window-audit/profile-272090787.csv
    label: SLB5 photometry at the spurious peak
  - path: findings/code/gaia-tess-self-lensing-window-audit/qlp.csv
    label: MAST identifiers and hashes for 616 TESS light curves
  - path: findings/code/gaia-tess-self-lensing-window-audit/parquet.csv
    label: Public archive URLs and hashes for 89 Gaia files
  - path: findings/code/gaia-tess-self-lensing-window-audit/refresh.py
    label: Retrieve public inputs and independently check orbit selection
  - path: findings/code/gaia-tess-self-lensing-window-audit/scan.py
    label: TESS phase scan, repeat checks and injections
  - path: findings/code/gaia-tess-self-lensing-window-audit/media.py
    label: Rebuild the three archival cutouts around HIP 64568
  - path: findings/code/gaia-tess-self-lensing-window-audit/timing.csv
    label: Timing error in pulse durations for 667 distinct events
credit:
  observed_by: ESA Gaia and DPAC, NASA TESS and MIT QLP, Pan-STARRS1 and the Palomar Sky Surveys.
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe using forecasts by Chris Korhonen and @SinatrasC with Paradigma Discovery Well.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Gaia DR4 and TESS Quick-Look Pipeline
  release: Gaia DR4 NSS, public QLP sectors available on 29 December 2026, PS1 and DSS.
  usage_rules: Derived measurements from public products. Images use CDS HiPS Pan-STARRS1 color and STScI digitizations of the Palomar Sky Surveys.
known_check:
  date: '2026-12-29'
  sources:
  - Skydex open hunt and public binary self-lensing reports
  - Gaia DR4 NSS
  - TIC and ExoFOP
  - Kawahara et al. arXiv:2612.16695
  - Zenodo
  - Crossref
  result: The target lists and benchmark lenses are published. A related Skydex check examines orbital direction in a different table. Literature coverage is incomplete. No first detection or new lens is claimed.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-tess-self-lensing-window-audit/timing.csv", "x": "day", "y": ["other", "hip"], "line": ["duration"], "log": "y"}
    mode: "scatter"
    x_label: "Days since 1 January 2027"
    y_label: "Timing error in pulse durations"
    y_log: true
    series:
      - label: "Other binaries"
        style: points
        points:
          [[23.1, 8.7843], [54.5, 8.825], [85.9, 8.8658], [117.3, 8.9069], [148.7, 8.9481], [180.1, 8.9894], [211.5, 9.0309], [242.9, 9.0726],
           [274.3, 9.1144], [305.7, 9.1564], [14.8, 29.8102], [114.2, 30.3186], [213.6, 30.8341], [312.9, 31.3562], [412.3, 31.8847], [511.7, 32.4192],
           [611.1, 32.9595], [710.5, 33.5052], [809.9, 34.0561], [909.3, 34.612], [7.9, 14.8455], [17.7, 14.8943], [27.5, 14.9432], [37.3, 14.9921],
           [47, 15.041], [56.8, 15.0899], [66.6, 15.1388], [76.3, 15.1878], [86.1, 15.2367], [95.9, 15.2856], [3.6, 28.4302], [27.8, 28.6576],
           [52, 28.885], [76.2, 29.1124], [100.4, 29.3399], [124.6, 29.5674], [148.9, 29.7949], [173.1, 30.0224], [197.3, 30.25], [221.5, 30.4776],
           [14.3, 113.6131], [47.4, 114.8048], [80.5, 115.9966], [113.7, 117.1884], [146.8, 118.3803], [180, 119.5722], [213.1, 120.7642], [246.2, 121.9563],
           [279.4, 123.1484], [312.5, 124.3406], [5.1, 15.5585], [25.6, 15.6343], [46.2, 15.71], [66.8, 15.7858], [87.4, 15.8615], [108, 15.9373],
           [128.6, 16.0131], [149.2, 16.0889], [169.8, 16.1646], [190.4, 16.2404], [9.7, 11.302], [24.6, 11.3347], [39.5, 11.3673], [54.4, 11.4],
           [69.3, 11.4328], [84.2, 11.4655], [99.1, 11.4983], [114, 11.531], [128.9, 11.5638], [143.8, 11.5966], [6.7, 5.8836], [14.6, 5.8942],
           [22.5, 5.9048], [30.4, 5.9154], [38.4, 5.9259], [46.3, 5.9365], [54.2, 5.9471], [62.1, 5.9577], [70, 5.9683], [77.9, 5.9788],
           [13.5, 20.9073], [32.4, 20.9956], [51.3, 21.084], [70.3, 21.1723], [89.2, 21.2607], [108.1, 21.3491], [127.1, 21.4376], [146, 21.526],
           [165, 21.6145], [183.9, 21.7029], [10.3, 5.0022], [22.4, 5.0138], [34.6, 5.0254], [46.7, 5.037], [58.9, 5.0487], [71, 5.0603],
           [83.1, 5.072], [95.3, 5.0836], [107.4, 5.0953], [119.5, 5.107], [17.7, 26.4612], [46.2, 26.6489], [74.8, 26.8368], [103.3, 27.0246],
           [131.9, 27.2126], [160.4, 27.4006], [189, 27.5886], [217.5, 27.7767], [246.1, 27.9648], [274.7, 28.153], [4.4, 7.9688], [10.6, 7.9822],
           [16.7, 7.9956], [22.9, 8.009], [29, 8.0225], [35.1, 8.0359], [41.3, 8.0493], [47.4, 8.0627], [53.5, 8.0762], [59.7, 8.0896],
           [3.5, 29.4992], [27.2, 29.6891], [51, 29.879], [74.7, 30.0689], [98.4, 30.2589], [122.1, 30.4488], [145.9, 30.6388], [169.6, 30.8288],
           [193.3, 31.0189], [217, 31.2089], [18.3, 3.1857], [39.7, 3.2028], [61.1, 3.2199], [82.6, 3.237], [104, 3.2541], [125.4, 3.2712],
           [146.8, 3.2884], [168.2, 3.3055], [189.6, 3.3227], [211.1, 3.3398], [16.1, 5.348], [33, 5.37], [49.8, 5.392], [66.7, 5.414],
           [83.5, 5.4361], [100.4, 5.4582], [117.3, 5.4803], [134.1, 5.5025], [151, 5.5246], [167.8, 5.5468], [1.3, 4.5911], [6.6, 4.5995],
           [11.9, 4.6079], [17.2, 4.6163], [22.5, 4.6247], [27.9, 4.6331], [33.2, 4.6416], [38.5, 4.65], [43.8, 4.6584], [49.1, 4.6668],
           [9, 7.3093], [18.5, 7.3257], [28, 7.3422], [37.5, 7.3587], [47, 7.3752], [56.5, 7.3917], [66, 7.4081], [75.5, 7.4246],
           [84.9, 7.4411], [94.4, 7.4576], [0.3, 9.1938], [10.4, 9.2201], [20.5, 9.2463], [30.5, 9.2725], [40.6, 9.2988], [50.6, 9.325],
           [60.7, 9.3513], [70.8, 9.3775], [80.8, 9.4038], [90.9, 9.43], [6.9, 26.4705], [99.9, 27.1181], [192.9, 27.7675], [285.9, 28.4185],
           [378.9, 29.071], [471.8, 29.725], [564.8, 30.3802], [657.8, 31.0367], [750.8, 31.6943], [843.8, 32.353], [2, 4.7332], [13.7, 4.7461],
           [25.3, 4.759], [37, 4.7719], [48.6, 4.7848], [60.3, 4.7977], [72, 4.8106], [83.6, 4.8235], [95.3, 4.8364], [106.9, 4.8493],
           [5.8, 12.1762], [14.7, 12.2051], [23.6, 12.2341], [32.5, 12.263], [41.4, 12.2919], [50.3, 12.3208], [59.2, 12.3498], [68.1, 12.3787],
           [77, 12.4077], [85.9, 12.4366], [87.4, 44.5069], [190.3, 45.5201], [293.3, 46.5444], [396.2, 47.5791], [499.1, 48.6234], [602, 49.6767],
           [704.9, 50.7385], [807.9, 51.8083], [910.8, 52.8856], [1013.7, 53.9699], [3.4, 3.1098], [10.3, 3.1142], [17.1, 3.1186], [24, 3.123],
           [30.9, 3.1274], [37.8, 3.1318], [44.7, 3.1362], [51.6, 3.1406], [58.5, 3.145], [65.4, 3.1494], [5.4, 2.1763], [12.7, 2.1785],
           [20.1, 2.1806], [27.4, 2.1828], [34.8, 2.1849], [42.1, 2.1871], [49.5, 2.1892], [56.9, 2.1914], [64.2, 2.1936], [71.6, 2.1957],
           [5.3, 21.0736], [28.7, 21.2247], [52.1, 21.3757], [75.5, 21.5268], [98.9, 21.6779], [122.3, 21.829], [145.7, 21.9802], [169.1, 22.1313],
           [192.5, 22.2824], [215.9, 22.4336], [7.3, 20.9512], [46.2, 21.1381], [85, 21.3252], [123.9, 21.5124], [162.7, 21.6999], [201.5, 21.8876],
           [240.4, 22.0754], [279.2, 22.2635], [318, 22.4517], [356.9, 22.6401], [3.7, 38.5307], [131.5, 39.3486], [259.2, 40.1752], [387, 41.01],
           [514.8, 41.8525], [642.5, 42.7023], [770.3, 43.5589], [898, 44.422], [1025.8, 45.2911], [10.7, 41.6256], [50, 41.9218], [89.4, 42.2192],
           [128.7, 42.5175], [168, 42.8168], [207.3, 43.1172], [246.6, 43.4184], [286, 43.7206], [325.3, 44.0238], [364.6, 44.3278], [60.4, 55.9887],
           [167.2, 57.3539], [274, 58.7319], [380.8, 60.1216], [487.7, 61.5224], [594.5, 62.9334], [701.3, 64.354], [808.2, 65.7836], [915, 67.2215],
           [1021.8, 68.6674], [0.8, 6.527], [11.7, 6.5418], [22.7, 6.5567], [33.6, 6.5716], [44.5, 6.5865], [55.5, 6.6014], [66.4, 6.6163],
           [77.3, 6.6312], [88.3, 6.646], [99.2, 6.6609], [337.1, 10.2989], [368.5, 10.3462], [399.9, 10.3937], [431.2, 10.4413], [462.6, 10.4891],
           [494, 10.5371], [525.4, 10.5852], [556.8, 10.6335], [588.2, 10.6819], [619.6, 10.7305], [651, 10.7792], [682.4, 10.8281], [713.8, 10.8771],
           [745.2, 10.9263], [776.6, 10.9755], [1.5, 5.7251], [23.1, 5.7487], [44.8, 5.7723], [66.5, 5.796], [88.2, 5.8197], [109.9, 5.8435],
           [131.6, 5.8673], [153.2, 5.8912], [174.9, 5.9151], [196.6, 5.939], [218.3, 5.963], [240, 5.9871], [261.7, 6.0111], [283.4, 6.0353],
           [305, 6.0594], [326.7, 6.0837], [348.4, 6.1079], [370.1, 6.1322], [391.8, 6.1565], [413.5, 6.1809], [435.1, 6.2053], [456.8, 6.2298],
           [478.5, 6.2543], [500.2, 6.2788], [521.9, 6.3034], [21.1, 29.2158], [63.2, 29.6145], [105.4, 30.0135], [147.5, 30.4129], [189.6, 30.8126],
           [231.8, 31.2125], [273.9, 31.6128], [2.3, 6.8715], [69.2, 6.9925], [136.2, 7.1137], [203.1, 7.2349], [270.1, 7.3563], [337.1, 7.4778],
           [404, 7.5994], [471, 7.7212], [537.9, 7.843], [604.9, 7.9649], [671.9, 8.0869], [738.8, 8.209], [805.8, 8.3311], [872.7, 8.4534],
           [939.7, 8.5757], [1006.7, 8.6981], [1073.6, 8.8206], [232.5, 2.0497], [253.9, 2.0602], [275.3, 2.0707], [296.7, 2.0812], [318.1, 2.0917],
           [339.6, 2.1022], [361, 2.1127], [382.4, 2.1232], [403.8, 2.1338], [425.2, 2.1443], [446.7, 2.1548], [468.1, 2.1654], [489.5, 2.1759],
           [510.9, 2.1864], [532.3, 2.197], [24.6, 10.3988], [60.2, 10.4671], [95.9, 10.5355], [131.6, 10.6041], [167.2, 10.6728], [202.9, 10.7416],
           [238.5, 10.8106], [274.2, 10.8796], [309.8, 10.9488], [345.5, 11.0182], [381.1, 11.0876], [416.8, 11.1571], [452.4, 11.2268], [488.1, 11.2965],
           [523.7, 11.3664], [559.4, 11.4364], [595, 11.5064], [630.7, 11.5766], [666.3, 11.6469], [702, 11.7173], [737.6, 11.7877], [773.3, 11.8583],
           [808.9, 11.929], [844.6, 11.9997], [880.3, 12.0705], [49.7, 7.41], [188.6, 7.6607], [327.5, 7.9146], [30.8, 21.3226], [65.9, 21.5132],
           [101, 21.7038], [136.1, 21.8944], [171.3, 22.0851], [206.4, 22.2759], [241.5, 22.4667], [276.6, 22.6575], [311.8, 22.8484], [346.9, 23.0393],
           [382, 23.2302], [417.1, 23.4212], [452.3, 23.6123], [487.4, 23.8033], [522.5, 23.9945], [557.6, 24.1856], [592.7, 24.3768], [627.9, 24.568],
           [663, 24.7593], [698.1, 24.9505], [733.2, 25.1418], [768.4, 25.3332], [803.5, 25.5246], [838.6, 25.716], [873.7, 25.9074], [15.5, 5.8036],
           [80.5, 5.8861], [145.5, 5.969], [210.5, 6.0523], [275.4, 6.136], [340.4, 6.2201], [405.4, 6.3046], [470.4, 6.3894], [535.4, 6.4746],
           [600.4, 6.56], [665.4, 6.6458], [730.3, 6.7319], [795.3, 6.8182], [860.3, 6.9049], [925.3, 6.9918], [990.3, 7.0789], [1055.3, 7.1663],
           [9.6, 3.9465], [31.9, 3.9687], [54.1, 3.9909], [76.4, 4.0131], [98.6, 4.0353], [120.8, 4.0575], [143.1, 4.0798], [165.3, 4.102],
           [187.6, 4.1243], [209.8, 4.1466], [232, 4.1689], [254.3, 4.1912], [276.5, 4.2136], [298.8, 4.2359], [321, 4.2583], [343.2, 4.2806],
           [365.5, 4.303], [387.7, 4.3254], [410, 4.3478], [432.2, 4.3702], [454.4, 4.3926], [476.7, 4.4151], [498.9, 4.4375], [521.2, 4.46],
           [543.4, 4.4825], [14.5, 12.6955], [79.9, 12.84], [145.2, 12.985], [210.6, 13.1305], [276, 13.2764], [341.4, 13.4228], [406.8, 13.5697],
           [472.2, 13.717], [537.5, 13.8647], [602.9, 14.0128], [668.3, 14.1613], [733.7, 14.3102], [799.1, 14.4595], [864.5, 14.6091], [929.8, 14.7591],
           [995.2, 14.9093], [1060.6, 15.06], [16.8, 6.8118], [52.6, 6.8706], [88.3, 6.9294], [124, 6.9882], [159.7, 7.0471], [195.4, 7.106],
           [231.2, 7.165], [266.9, 7.224], [302.6, 7.2831], [338.3, 7.3422], [374, 7.4013], [409.8, 7.4605], [445.5, 7.5197], [481.2, 7.579],
           [516.9, 7.6383], [552.6, 7.6976], [588.4, 7.757], [624.1, 7.8164], [659.8, 7.8758], [695.5, 7.9353], [731.2, 7.9947], [767, 8.0543],
           [802.7, 8.1138], [838.4, 8.1734], [874.1, 8.233], [9.2, 28.2791], [39.2, 28.5221], [69.2, 28.7653], [99.2, 29.0085], [129.2, 29.2518],
           [159.3, 29.4952], [189.3, 29.7387], [219.3, 29.9823], [249.3, 30.226], [279.3, 30.4697], [309.4, 30.7135], [339.4, 30.9574], [369.4, 31.2013],
           [399.4, 31.4454], [429.5, 31.6895], [459.5, 31.9336], [489.5, 32.1779], [519.5, 32.4221], [549.5, 32.6665], [579.6, 32.9109], [609.6, 33.1554],
           [639.6, 33.3999], [669.6, 33.6445], [699.6, 33.8892], [729.7, 34.1339], [25.3, 9.9326], [55.8, 9.9841], [86.2, 10.0357], [116.6, 10.0873],
           [147.1, 10.1389], [177.5, 10.1905], [207.9, 10.2421], [238.4, 10.2937], [268.8, 10.3454], [299.2, 10.3971], [329.7, 10.4488], [360.1, 10.5005],
           [390.5, 10.5523], [421, 10.604], [451.4, 10.6558], [481.8, 10.7076], [512.3, 10.7594], [542.7, 10.8112], [573.1, 10.8631], [603.6, 10.9149],
           [634, 10.9668], [664.4, 11.0187], [694.9, 11.0706], [725.3, 11.1225], [755.7, 11.1744], [6.3, 2.6821], [28.7, 2.6964], [51, 2.7108],
           [73.4, 2.7252], [95.7, 2.7396], [118.1, 2.754], [140.4, 2.7684], [162.8, 2.7828], [185.1, 2.7973], [207.5, 2.8117], [229.8, 2.8262],
           [252.2, 2.8407], [274.5, 2.8552], [296.9, 2.8697], [319.2, 2.8842], [341.6, 2.8988], [363.9, 2.9133], [386.3, 2.9279], [408.6, 2.9425],
           [431, 2.957], [453.3, 2.9716], [475.7, 2.9862], [498, 3.0009], [520.4, 3.0155], [542.7, 3.0301], [37.1, 24.4717], [78.7, 24.745],
           [120.3, 25.0183], [3.9, 6.6839], [46.9, 6.7489], [89.9, 6.8141], [132.9, 6.8794], [175.9, 6.9448], [218.9, 7.0104], [261.9, 7.0761],
           [305, 7.1419], [348, 7.2078], [391, 7.2738], [434, 7.34], [477, 7.4063], [520, 7.4726], [563, 7.5391], [606, 7.6057],
           [649.1, 7.6723], [692.1, 7.7391], [735.1, 7.806], [778.1, 7.8729], [821.1, 7.9399], [864.1, 8.007], [907.1, 8.0743], [950.1, 8.1415],
           [993.2, 8.2089], [1036.2, 8.2763], [6, 13.9972], [29, 14.0901], [52.1, 14.1829], [75.2, 14.2759], [98.3, 14.3688], [121.4, 14.4618],
           [144.5, 14.5548], [167.6, 14.6478], [190.6, 14.7408], [213.7, 14.8338], [236.8, 14.9269], [259.9, 15.02], [283, 15.1131], [306.1, 15.2062],
           [329.1, 15.2993], [352.2, 15.3925], [375.3, 15.4857], [398.4, 15.5789], [421.5, 15.6721], [444.6, 15.7653], [467.7, 15.8586], [490.7, 15.9518],
           [513.8, 16.0451], [536.9, 16.1384], [560, 16.2317]]
      - label: "HIP 64568"
        style: points
        points:
          [[21.6, 0.9025], [67.1, 0.9124], [112.6, 0.9224], [158.2, 0.9323], [203.7, 0.9423], [249.2, 0.9523], [294.7, 0.9623], [340.2, 0.9724],
           [385.8, 0.9824], [431.3, 0.9925], [476.8, 1.0026], [522.3, 1.0127], [567.8, 1.0228], [613.4, 1.033], [658.9, 1.0431], [704.4, 1.0533],
           [749.9, 1.0635], [795.4, 1.0737], [841, 1.0839], [886.5, 1.0941], [932, 1.1044], [977.5, 1.1146], [1023, 1.1249], [1068.6, 1.1352]]
      - label: "One pulse duration"
        style: line
        points:
          [[0.3, 1], [1073.6, 1]]
---

## Plain-language summary

A compact object passing in front of its companion can briefly magnify the star. We checked two lists of dates when astronomers might see this flash. The typical timing uncertainty spans about ten expected flash durations.

## Introduction

[Chris Korhonen](https://skydex.org/tyche-2026-self-lensing-bh-sb1-null) and [@SinatrasC with Paradigma Discovery Well](https://skydex.org/gaia-dr4-bright-nss-tess-self-lensing-bh-null) published 1,246 forecasts for 2027–2029. The second study includes alternate configurations and timing estimates. [Parithosh](https://skydex.org/gaia-dr4-self-lensing-2027-2029-ephemeris-catalog#followup-dr4-velocities-fix-the-branch) showed how radial velocities distinguish front and back in another catalog. We tested which dates combine useful timing with a possible crossing.

## Methods

We reconstructed the listed conjunctions from Gaia DR4 orbital elements and propagated the correlations between period, eccentricity, periastron angle and epoch. At each date we compared one formal standard deviation in time with the full modeled pulse duration. We also searched TESS light curves at fixed orbital periods across all phases for these 53 stars, another 40 long-period binaries and two [known white-dwarf lenses](https://arxiv.org/abs/2612.16695).

## Results

The reconstructed times agree within five seconds. Velocities place the companion behind the star for 396 alternate entries. Another 163 entries have ambiguous direction. Removing 20 duplicates leaves 667 possible front conjunctions for 47 stars.

For **657 of 667** the timing error exceeds the pulse duration. The median standard error is **46.9 hours**. Correlated orbit draws give the same count. The ten remaining dates all concern HIP 64568. Its velocity amplitude and inclination put the projected separation above 6.7 solar radii at every phase. The catalog stellar radius is 0.685 solar radii.

TESS recovered a 304 ppm peak for the known lens SLB6 with 39 of 41 well-covered passages positive. The scan missed SLB5. No other star passed the repeat checks.

## Discussion

New velocity observations could narrow the timing intervals before observers commit to a single night. The table gives formal uncertainties conditional on each orbit. The images identify HIP 64568 and show its proper motion. The binary itself remains unresolved.

The long-period search recovered only 2 of 164 exposed synthetic pulses at 1,000 ppm and 67 at 5,000 ppm before the repeat checks. We infer no black-hole occurrence limit.
