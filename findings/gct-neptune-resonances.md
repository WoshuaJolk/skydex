---
id: gct-neptune-resonances
name: "132 distant objects in step with Neptune"
batch_count: 132
short_description: "132 objects of the GCT survey keep pace with Neptune for 10 million years; 37 had no resonance label before"
claim: "132 distant objects of the GCT survey stay in a mean-motion resonance with Neptune for 10 million years in numerical integrations: 124 of the 557 tested first, 37 of them without a resonance label until then, and 8 added later. The resonances go from 1:1 (Neptune Trojans) to 7:1 near 110 AU."
claim_type: measurement
status: candidate
kind: resonant-trans-neptunian-objects
uat:
  - Trans-Neptunian objects
  - Orbital resonances
moving: true
discoverer: "Gioele Cerati (@gioelecerati)"
discovered_date: "2026-12-27"
viewer: data-plot
identifiers:
  - "GCT survey numbers (catalog.csv)"
summary_rows:
  - label: tested
    value: "579 objects (557 on 27 Dec 2026, the others later), 25 orbits each, 10 million years"
  - label: locked for the whole time
    value: "132: 56 in 3:2 · 19 in 7:4 · 14 in 2:1 · 10 in 5:2 · 6 Trojans · 27 in 14 others"
    dim: "of the first 124, 37 had no resonance label before and 39 a provisional one"
  - label: less certain
    value: "16 locked most of the time · 18 probable"
  - label: most distant
    value: "GCT0614, 7:1, a = 110 AU"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gct-neptune-resonances/chart.csv", "x": "a_au", "y": ["e"], "by": "group", "log": "x"}
    mode: "scatter"
    x_label: "semimajor axis (AU)"
    y_label: "eccentricity"
    x_log: true
    series:
      - label: "locked for 10 million years"
        style: points
        points:
          [[30.07, 0.0433], [30.07, 0.0797], [30.07, 0.0647], [30.07, 0.03], [30.07, 0.0235], [30.07, 0.0736], [47.73, 0.3189], [47.73, 0.2822],
           [47.73, 0.2558], [47.73, 0.0788], [47.73, 0.2361], [47.73, 0.2146], [47.73, 0.2652], [47.73, 0.2151], [47.73, 0.2489], [47.73, 0.219],
           [47.73, 0.2366], [47.73, 0.2777], [47.74, 0.1779], [39.41, 0.2226], [39.41, 0.1992], [39.4, 0.2643], [39.4, 0.2595], [39.41, 0.2492],
           [39.4, 0.2567], [39.4, 0.2666], [39.41, 0.1532], [39.4, 0.2246], [39.4, 0.2917], [39.4, 0.321], [39.4, 0.323], [39.41, 0.1107],
           [39.41, 0.0464], [39.41, 0.1755], [39.4, 0.2718], [39.4, 0.2535], [39.4, 0.2631], [39.41, 0.2185], [39.4, 0.3081], [39.4, 0.2563],
           [39.4, 0.3191], [39.4, 0.2109], [39.4, 0.2966], [39.41, 0.0939], [39.41, 0.2147], [39.4, 0.2958], [39.4, 0.2579], [39.4, 0.2155],
           [39.4, 0.2728], [39.4, 0.1838], [39.4, 0.2592], [39.41, 0.0849], [39.41, 0.2471], [39.41, 0.1698], [39.41, 0.2835], [39.4, 0.2372],
           [39.4, 0.2433], [39.41, 0.261], [39.41, 0.2111], [39.41, 0.1967], [39.41, 0.1191], [39.4, 0.1756], [39.41, 0.2544], [39.41, 0.1987],
           [39.4, 0.1948], [39.4, 0.2299], [39.41, 0.0881], [39.4, 0.2271], [39.4, 0.2204], [39.4, 0.2306], [39.4, 0.217], [39.41, 0.1632],
           [39.4, 0.1561], [39.4, 0.2323], [36.43, 0.1318], [36.43, 0.1198], [36.43, 0.1183], [36.43, 0.0991], [62.55, 0.3594], [42.27, 0.1449],
           [42.27, 0.315], [42.27, 0.1595], [42.27, 0.2288], [42.27, 0.109], [42.27, 0.1761], [75.77, 0.4648], [55.39, 0.4285], [55.39, 0.2968],
           [55.39, 0.2966], [55.39, 0.3727], [55.39, 0.4375], [55.39, 0.4219], [55.39, 0.4125], [55.39, 0.4091], [55.39, 0.4364], [55.39, 0.4409],
           [43.67, 0.2731], [43.67, 0.2811], [43.67, 0.1526], [43.67, 0.1381], [43.67, 0.2317], [43.66, 0.2591], [43.67, 0.2727], [43.67, 0.2115],
           [43.67, 0.1951], [43.67, 0.1189], [43.67, 0.1223], [43.67, 0.2117], [43.67, 0.1052], [43.67, 0.0964], [43.67, 0.129], [43.66, 0.0936],
           [43.67, 0.1948], [43.67, 0.1595], [43.67, 0.0353], [52.9, 0.4016], [44.5, 0.1575], [45.05, 0.2064], [45.04, 0.1774], [69.32, 0.5307],
           [69.32, 0.5049], [69.32, 0.487], [57.82, 0.3947], [51.63, 0.3389], [110.03, 0.5996], [59.02, 0.416], [50.35, 0.2784], [50.35, 0.3352],
           [79.92, 0.5427], [62.55, 0.4437], [47.73, 0.3168], [39.4, 0.2926]]
      - label: "locked most of the time or probable"
        style: points
        points:
          [[47.73, 0.2257], [39.4, 0.1294], [39.4, 0.1933], [39.42, 0.1904], [39.41, 0.2094], [55.38, 0.2957], [43.66, 0.2212], [43.67, 0.223],
           [43.67, 0.1919], [43.67, 0.2187], [43.67, 0.0406], [40.37, 0.1056], [51.63, 0.3128], [45.43, 0.2325], [45.72, 0.1831], [45.72, 0.2298],
           [47.74, 0.2136], [47.73, 0.0751], [47.73, 0.2837], [39.73, 0.2173], [39.41, 0.1945], [39.41, 0.1665], [39.4, 0.2247], [42.28, 0.1452],
           [43.67, 0.1375], [43.67, 0.1504], [43.67, 0.1653], [43.67, 0.2552], [44.51, 0.1142], [41.56, 0.1696], [38.73, 0.0033], [42.83, 0.1014],
           [45.81, 0.273], [93.69, 0.6278]]
      - label: "other survey objects"
        style: points
        points:
          [[64.16, 0.4206], [62.23, 0.4156], [78.73, 0.5375], [46.32, 0.0884], [113.66, 0.6396], [55.69, 0.2698], [54.67, 0.3496], [53.05, 0.2398],
           [45.55, 0.0777], [43.84, 0.0751], [44.2, 0.0728], [50.08, 0.3023], [105.3, 0.6767], [43.91, 0.0133], [45.75, 0.1245], [47.32, 0.0866],
           [43.97, 0.1969], [95.41, 0.6414], [45.31, 0.2615], [50.28, 0.4062], [60.61, 0.4079], [45.97, 0.1508], [53.1, 0.307], [101.91, 0.6856],
           [32.13, 0.4089], [60.99, 0.4424], [45.39, 0.1987], [44.05, 0.1068], [75.92, 0.3566], [43.9, 0.1758], [42.92, 0.0348], [39.35, 0.1814],
           [38.23, 0.4775], [78.58, 0.5644], [44.76, 0.2512], [29.29, 0.4842], [53.85, 0.5722], [51.06, 0.6733], [43.36, 0.6775], [38.4, 0.0472],
           [42.51, 0.1015], [39.29, 0.2989], [43.8, 0.1741], [51.38, 0.2918], [53.56, 0.4503], [46.76, 0.2307], [41.82, 0.1258], [43.23, 0.0702],
           [41.41, 0.1069], [43.19, 0.3525], [46.64, 0.1255], [41.5, 0.1045], [41.68, 0.0375], [76.39, 0.5289], [45.79, 0.1381], [41.4, 0.1129],
           [55.94, 0.305], [47.09, 0.2492], [43.3, 0.0344], [42.64, 0.0661], [41.47, 0.0478], [43.7, 0.0983], [78.23, 0.5101], [50.19, 0.2711],
           [37.55, 0.3665], [45.43, 0.0883], [42.98, 0.1012], [110.98, 0.6782], [45.15, 0.0908], [83.45, 0.5572], [38.62, 0.0404], [50.26, 0.2417],
           [62.94, 0.4471], [42.44, 0.1987], [51.2, 0.338], [40.79, 0.0474], [43.85, 0.2123], [43.21, 0.1987], [38.29, 0.0509], [47.29, 0.201],
           [52.14, 0.2307], [41.32, 0.1041], [42.96, 0.1], [103.48, 0.6706], [96.73, 0.6795], [44.29, 0.047], [60.4, 0.4252], [47.5, 0.0957],
           [103.1, 0.7811], [43.4, 0.0483], [47.38, 0.0377], [40.22, 0.04], [43.8, 0.0596], [43.23, 0.0506], [47.05, 0.2619], [58.47, 0.3169],
           [42.33, 0.196], [46.25, 0.1491], [46.41, 0.2884], [71.04, 0.4767], [46.84, 0.1635], [40.3, 0.0615], [44.98, 0.1515], [58.78, 0.3394],
           [43.75, 0.1329], [96.99, 0.5644], [45.19, 0.1045], [45.47, 0.0551], [42.7, 0.095], [58.74, 0.416], [43.58, 0.0537], [44.97, 0.1497],
           [38.98, 0.0897], [70.34, 0.4592], [45.27, 0.3491], [43.81, 0.0719], [41.79, 0.4736], [32.53, 0.0994], [32.92, 0.1862], [60.06, 0.5209],
           [54.96, 0.5009], [62.92, 0.4347], [40.11, 0.0797], [45.69, 0.1598], [52.55, 0.3573], [46.27, 0.1976], [45.85, 0.1626], [40.49, 0.1998],
           [41.55, 0.057], [46.92, 0.0432], [42.63, 0.0937], [44.66, 0.0657], [44.23, 0.0376], [43.67, 0.0441], [42.95, 0.0348], [42.55, 0.089],
           [46.97, 0.0389], [49.88, 0.2523], [92.09, 0.698], [47.46, 0.2072], [88.01, 0.7345], [43.73, 0.0442], [34.53, 0.2172], [41.77, 0.1025],
           [43.82, 0.0536], [43.79, 0.0547], [47.23, 0.086], [50.56, 0.2935], [40.92, 0.0886], [59.64, 0.4623], [41.04, 0.0249], [42.75, 0.1083],
           [46.07, 0.1192], [60.91, 0.3769], [52.04, 0.3859], [42.71, 0.0955], [45.08, 0.1314], [39.01, 0.364], [44.88, 0.1753], [47.07, 0.1634],
           [38.64, 0.0501], [58.4, 0.4023], [79.61, 0.4751], [41.53, 0.0337], [43.63, 0.0817], [45.5, 0.1674], [40.25, 0.0381], [63.07, 0.4245],
           [40.74, 0.0974], [59.82, 0.361], [58.61, 0.3644], [40.94, 0.1105], [40.47, 0.0774], [38.15, 0.0068], [71.07, 0.5202], [95.17, 0.5889],
           [42.03, 0.0918], [54.45, 0.3219], [54.67, 0.3069], [46.43, 0.1739], [41.05, 0.3338], [42.99, 0.1305], [42.04, 0.1448], [52.27, 0.155],
           [40.95, 0.1286], [83.44, 0.5765], [97.94, 0.8022], [32.88, 0.281], [46.72, 0.217], [45, 0.1576], [56.58, 0.3261], [66.57, 0.4818],
           [41.65, 0.0625], [40.28, 0.0861], [38.73, 0.0508], [43.5, 0.1089], [43.8, 0.121], [41.84, 0.1099], [41.37, 0.1175], [40.35, 0.0385],
           [54.13, 0.3363], [42.73, 0.0106], [42.67, 0.2126], [41.65, 0.1055], [40.59, 0.0853], [52.28, 0.2859], [40.4, 0.0939], [45.7, 0.1889],
           [40.14, 0.0769], [49.29, 0.2399], [43.23, 0.1664], [43.3, 0.0078], [45.52, 0.128], [96.73, 0.5868], [34.36, 0.3458], [64.89, 0.4375],
           [44.82, 0.5483], [45.77, 0.014], [40.53, 0.01], [80.26, 0.56], [46.63, 0.23], [51.34, 0.3189], [43.9, 0.1439], [79.9, 0.8127],
           [46.54, 0.1824], [56.81, 0.3303], [44.76, 0.1757], [43.55, 0.1432], [43.9, 0.0588], [109.14, 0.6663], [43.54, 0.0399], [40.78, 0.0995],
           [43.98, 0.052], [42.88, 0.0287], [50.78, 0.2999], [46.92, 0.2826], [42.87, 0.0653], [45.89, 0.1807], [84.81, 0.5728], [46.19, 0.1441],
           [45.27, 0.0791], [44.45, 0.0797], [46.11, 0.1], [43.82, 0.1955], [42.91, 0.0041], [56.76, 0.4509], [48.01, 0.2328], [44.83, 0.0634],
           [46.77, 0.1442], [45.34, 0.0035], [42.69, 0.0231], [44.54, 0.0776], [55.58, 0.3343], [45.97, 0.22], [59.91, 0.5462], [49.9, 0.2201],
           [40.99, 0.0651], [42.81, 0.0756], [43.76, 0.0415], [45.56, 0.0502], [73.18, 0.5158], [43.13, 0.0516], [42.53, 0.0352], [42.42, 0.0539],
           [42.67, 0.0549], [43.09, 0.1571], [39.2, 0.2433], [44.89, 0.0822], [39.14, 0.0536], [45.63, 0.225], [46.75, 0.1733], [40.2, 0.0631],
           [54.63, 0.8251], [54.27, 0.3601], [41.32, 0.0416], [52.49, 0.0753], [43.34, 0.0404], [42.29, 0.0363], [39.69, 0.3532], [41.39, 0.1415],
           [47.04, 0.2152], [44.11, 0.1258], [42.27, 0.0565], [42.48, 0.0986], [45.68, 0.183], [42.48, 0.1112], [43.33, 0.0738], [43.51, 0.0089],
           [44.07, 0.0514], [44.27, 0.0391], [42.69, 0.0311], [42.61, 0.0421], [43.66, 0.1018], [40.42, 0.0843], [44.68, 0.1814], [59.93, 0.4273],
           [45.13, 0.1814], [54.94, 0.3846], [43.43, 0.078], [38.51, 0.0254], [44.56, 0.0984], [43.16, 0.0593], [41.97, 0.1258], [44.12, 0.4311],
           [42.91, 0.0268], [43.23, 0.074], [43.92, 0.0975], [43.94, 0.099], [46.52, 0.08], [43.54, 0.0358], [41.56, 0.0502], [48.27, 0.3309],
           [45.49, 0.2079], [83.62, 0.5776], [46.87, 0.2162], [43.77, 0.0645], [44.89, 0.1002], [40.92, 0.094], [44.7, 0.0492], [44.06, 0.0831],
           [45.14, 0.1169], [46.01, 0.0501], [43.75, 0.0379], [37.84, 0.0526], [42.59, 0.0619], [43.57, 0.1792], [44.91, 0.1302], [40.95, 0.1078],
           [42.72, 0.1224], [43.96, 0.0264], [66.25, 0.4159], [41.81, 0.1292], [88.54, 0.5954], [43.47, 0.0608], [98.14, 0.6395], [43.98, 0.0097],
           [45.51, 0.1536], [47.37, 0.1888], [41.85, 0.0911], [45.33, 0.191], [99.56, 0.6403], [45.63, 0.0634], [47.21, 0.3847], [42.52, 0.1472],
           [43.88, 0.1475], [47.15, 0.195], [42.94, 0.046], [49.07, 0.2487], [42.74, 0.012], [43.4, 0.7541], [43.98, 0.0271], [45.45, 0.0485],
           [42.82, 0.042], [64.53, 0.4541], [42.47, 0.0144], [45.14, 0.1758], [45.75, 0.0648], [44.38, 0.097], [43.92, 0.0343], [44.11, 0.0519],
           [45.55, 0.036], [71.19, 0.5813], [46.05, 0.1922], [43.18, 0.0348], [44.3, 0.0827], [46.36, 0.1747], [55.51, 0.3145], [43.79, 0.1548],
           [44.31, 0.0657], [46.58, 0.0932], [41.4, 0.0973], [45.67, 0.0724], [44, 0.0398], [46.52, 0.0853], [53.75, 0.2754], [39.01, 0.0358],
           [41.38, 0.101], [43.76, 0.0491], [43.84, 0.0681], [50.05, 0.2639], [55.39, 0.233]]
  export_pill: "132 Neptune resonants · GCT survey · 25 orbits x 10 Myr each"
images:
  figure: findings/assets/gct-neptune-resonances/figure.webp
  figure_caption: "Top: size and shape of the orbits, with the resonances. Bottom: the 7:1 angle of GCT0614 over 10 million years."
reproduce:
  command: null
  files:
    - path: findings/code/gct-neptune-resonances/chart.csv
      label: The numbers in the chart
    - path: findings/code/gct-neptune-resonances/catalog.csv
      label: "One row per object: resonance, how many of 25 orbits stay locked, centre and range of the angle"
    - path: findings/code/gct-neptune-resonances/reso.py
      label: "REBOUND integration and resonance test"
  repo: null
  data_inputs: "GCT survey astrometry; JPL DE440 planet positions"
credit:
  observed_by: "DECam, CFHT MegaCam, Subaru HSC and Euclid programmes in public archives"
  measured_by: "G. Cerati"
  found_by: "Objects: GCT survey (G. Cerati); independent reports by others are listed per object in catalog.csv. Resonances already published here: GCT0341 in 7:4 by Nassim Louissi (as AQR33A); GCT0053 in 7:2, checked independently by Lamps (@AppleLamps)."
data:
  survey: "GCT survey (gct-archive-407-tnos)"
  release: "2026-12-26, 559 objects; 3 objects added on 2026-12-31, 15 on 2027-01-01 and 4 on 2027-01-02"
  usage_rules: "Orbits only; no astrometry in this entry."
known_check:
  date: "2027-01-01"
  sources: ["GCT survey page", "Skydex pages of the objects reported by others"]
  result: "No new objects are claimed here: this entry is about the motion of objects already listed in the survey. 20 of the 132 have an MPC designation."
reported_to: "Nothing to report: no new astrometry."
---

## Plain-language summary
Some objects beyond Neptune go around the Sun in step with it: for example two turns of theirs for every three of Neptune, as Pluto does. This rhythm keeps them safe from close encounters. I followed the orbits of 579 objects of my survey for 10 million years, and 132 of them stay in step all the time.

## Introduction
The survey page (gct-archive-407-tnos, arXiv:2611.14330) gives each object a class. For many objects the resonance was a guess from the size of the orbit, marked "provisional", and most of the less common resonances were never tested. This entry tests all of them in the same way.

## Methods
For each object I fitted the orbit to its positions and drew 24 more orbits from the uncertainty of the fit. I integrated all 25 for 10 million years with the Sun and the four giant planets (REBOUND, WHFast, step 0.4 yr; largest relative energy error 1.3e-06). For every resonance p:q up to order 10 within 0.6 AU of the mean semimajor axis I followed the resonant angles, including those with the node.

- **Locked**: the angle leaves a gap of at least 25 degrees over the whole 10 million years, for the best orbit and for at least 90% of the 25.
- **Locked most of the time**: the same, but in at least five of the ten 1-million-year windows. This is close to the usual definition of Gladman et al. (2008), more than half of 10 million years.
- **Probable**: at least half of the 25 orbits pass the second test.

I repeated the 12 locked objects in resonances of order 5 or higher with half the time step: 12 of 12 gave the same result.

## Results
132 objects are locked, 16 are locked most of the time and 18 are probable. Another 125 pass the test for fewer than half of their orbits, and I do not count them: most have a well measured orbit that only touches the edge of a resonance.

| resonance | locked objects | which |
|---|---:|---|
| 3:2 | 56 | see catalog.csv (56 objects) |
| 7:4 | 19 | see catalog.csv (19 objects) |
| 2:1 | 14 | see catalog.csv (14 objects) |
| 5:2 | 10 | see catalog.csv (10 objects) |
| 1:1 | 6 | GCT0014, GCT0015, GCT0044, GCT0077, GCT0276, GCT0339 |
| 5:3 | 6 | GCT0032, GCT0067, GCT0362, GCT0458, GCT0538, GCT0653 |
| 4:3 | 4 | GCT0041, GCT0168, GCT0466, GCT0724 |
| 7:2 | 3 | GCT0053, GCT0384, GCT0410 |
| 11:6 | 2 | GCT0329, GCT0444 |
| 13:6 | 2 | GCT0068, GCT0267 |
| 3:1 | 2 | GCT0189, GCT0771 |
| 4:1 | 1 | GCT0430 |
| 7:3 | 1 | GCT0618 |
| 9:5 | 1 | GCT0049 |
| 8:3 | 1 | GCT0191 |
| 9:4 | 1 | GCT0296 |
| 7:1 | 1 | GCT0614 |
| 11:4 | 1 | GCT0292 |
| 13:3 | 1 | GCT0656 |

Three of the 132 were added to the survey on 31 December 2026: GCT0723 (7:4), GCT0724 (4:3) and GCT0731 (3:2). I chose them because shorter tests had already put them in a resonance. In each, all 25 orbits stay locked. The other 22 objects added that day had shorter tests with up to 7 orbits or with the best orbit only, and none of them came out resonant; they are not counted here.

Two more were added to this page on 1 January 2027: GCT0754 (3:2) and GCT0767 (7:4). In each, all 25 orbits stay locked. GCT0767 is candidate C681 of Zesen Huang, and the credit for finding it goes to them. I tested GCT0757–GCT0766, GCT0768 and GCT0769, added to the survey on 1 January, in the same way: none of them is locked or probable. GCT0770, added the same day, is not in a resonance either.

GCT0771 was added on 2 January 2027. It goes around the Sun once while Neptune goes around three times (3:1), and all 25 orbits stay locked.

GCT0773 (2:1) and GCT0774 (3:2) were added the same day. In each, all 25 orbits stay locked. The angle of GCT0773 stays on one side, around 280 degrees, as is common in the 2:1 resonance. I also tested GCT0772, which is close to the 5:2 resonance: 9 of its 25 orbits stay in it at least half of the time and none all the time, so I do not count it.

2026 HQ26 is not in the survey, because Rubin discovered it. I found it in older CFHT images ([rubin-discoveries-decam-precoveries](https://skydex.org/rubin-discoveries-decam-precoveries)), and with those its orbit (a 65.95 AU, perihelion 44.34 AU) passes the same test: all 25 orbits stay locked in the 13:4 resonance. It is not counted in the 132.

2025 OP345 is not counted either, because Rubin discovered it. It was in the survey as GCT0749 until I recognised it on 1 January 2027. It passes the same test: all 25 orbits stay locked in the 5:3 resonance.

37 of the first 124 had no resonance label on the survey page, and 39 had a provisional one that is now confirmed. Five provisional labels do not hold: GCT0293 and GCT0331 never stay locked, and GCT0101, GCT0479 and GCT0505 do so only for a minority of their orbits.

## Discussion
These numbers are not the true proportions between resonances: the survey covers some parts of the sky much better than others, and objects in resonance are easier to see in some directions. The integrations have only the Sun and the four giant planets. The 34 less certain objects are mostly close to the edge of a resonance, so their class can change with the test used.

The half-step check covers only the resonances of order 5 or higher.

## Corrections
- 2026-12-31: added GCT0723, GCT0724, GCT0731 and GCT0749 (124 before, 128 now), with the same test, and a note on 2026 HQ26. The results of the first 557 objects do not change.
- 2027-01-01: GCT0749 is removed (128 before, 127 now): it is 2025 OP345, a Rubin discovery that was already designated. MPC designations added for GCT0320 = 2015 HR196 and GCT0465 = 2025 HU115, which were designated after I had added them to the survey. I tested both, and GCT0531 = 2026 GN134, again with orbits fitted to my positions and the MPC ones together. GCT0320 stays locked in 3:2 and GCT0531 stays out of resonance. The joint fit moves GCT0465 below the 50 % rule for 9:5 (5 of 25 orbits, 14 before), so it is no longer probable and leaves catalog.csv: 18 probable now, 19 before. The results of the other objects do not change.
- 2027-01-01: credit to Zesen Huang added in catalog.csv for GCT0538 (C142), which was public first in [Huang's list](https://skydex.org/huang-decam-distant-body-candidates).
- 2027-01-01 (evening): added GCT0754 and GCT0767 (127 before, 129 now), and twelve more tested objects that are not in a resonance (574 tested now, 560 before). H and size of GCT0294, GCT0301 and GCT0424, and the orbit of GCT0466, are now the same as on the survey page. I tested GCT0466 again with that orbit: it stays locked in 4:3. The results of the other objects do not change.
- 2027-01-01: one more tested object, GCT0770 (575 tested now, 574 before). None of its 25 orbits is in a resonance, so the list of 129 does not change.
- 2027-01-02: added GCT0771, in the 3:1 resonance (129 before, 130 now; 576 objects tested, 575 before). The results of the other objects do not change.
- 2027-01-02: added GCT0773 in the 2:1 resonance and GCT0774 in the 3:2 (130 before, 132 now), and one more tested object that is not counted, GCT0772 (579 tested, 576 before). The results of the other objects do not change.
