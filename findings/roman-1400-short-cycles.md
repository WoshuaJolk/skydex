---
id: roman-1400-short-cycles
name: Two short brightness cycles in Roman and ZTF data
short_description: Two sources brighten and fade every 3.432 and 2.875 hours in both visible and infrared light.
claim: Separate optical and infrared searches favor similar frequencies for V01 and W14. The cycles may differ from the orbital periods.
claim_type: candidate characterization
kind: variable-star
uat:
- Variable stars
- Light curves
moving: false
discoverer: Philip Youssef (@phyous)
discovered_date: '2026-12-29'
credit:
  observed_by: NASA Roman WFI program 1400 and Zwicky Transient Facility
  measured_by: Philip Youssef with AI assistance
  found_by: Philip Youssef (@phyous), AI-assisted analysis
data:
  survey: Roman WFI, XMM-LSS
  release: Program 1400, 23–27 December 2026 UTC
  usage_rules: Public data via STScI MAST. Derived measurements and source credits below.
known_check:
  date: '2026-12-30'
  sources:
  - VizieR cones (VSX, Gaia DR3 variability and eclipsing binaries, ZTF periods)
  - Skydex
  - ZTF
  - Roman WFI
  - Fink Rubin alerts
  - Pan-STARRS1
  result: The sources are cataloged. W14 has a prior Rubin alert. No period entry returned by the listed VizieR checks within 6″. Priority remains open.
reported_to: Roman Field Notes, public analysis
batch_count: 2
coords:
  ra_deg: 35.4896221
  dec_deg: -3.6324119
identifiers:
- Gaia DR3 2490288008918895488
- Gaia DR3 2490096212859032192
summary_rows:
- label: V01 cycle
  value: 3.432 hours
- label: W14 cycle
  value: 2.875 hours
- label: Roman and ZTF points
  value: 40 and 1,281
reproduce:
  files:
  - path: findings/code/roman-1400-short-cycles/periods.csv
    label: Positions, illustrative periods and replays
  - path: findings/code/roman-1400-short-cycles/v01.csv
    label: V01 phase and magnitude relative to each fitted band offset
  - path: findings/code/roman-1400-short-cycles/w14.csv
    label: W14 phase and relative magnitude by filter
  repo: https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6
  data_inputs: Public Roman WFI program 1400. The linked analysis includes methods, per-exposure references and checks.
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1400-short-cycles/v01.csv", "x": "cycle_day", "y": ["relative_mag"], "by": "survey", "fold": 0.1430050337128005}
    mode: "phase"
    x_label: "Phase, period 0.143005"
    y_label: "V01 relative magnitude"
    invert_y: true
    series:
      - label: "Roman"
        style: points
        points:
          [[0.0084, 0.1746], [0.01, 0.1186], [0.0315, 0.1559], [0.0375, 0.1579], [0.0589, 0.1561], [0.1519, 0.0784], [0.1722, 0.0511], [0.2915, -0.0434],
           [0.391, -0.1077], [0.4038, -0.127], [0.4318, -0.1414], [0.4338, -0.1347], [0.4957, -0.1404], [0.5232, -0.172], [0.5506, -0.138], [0.5672, -0.1282],
           [0.5947, -0.143], [0.6221, -0.1172], [0.7778, 0.0129], [0.7982, 0.0019], [0.8261, 0.0615], [0.8342, 0.0778], [0.8357, 0.0969], [0.8538, 0.1363],
           [0.9804, 0.1707], [0.9992, 0.1613]]
      - label: "ZTF"
        style: points
        points:
          [[0.0053, 0.259], [0.0059, 0.1755], [0.008, 0.1382], [0.0146, 0.3296], [0.0172, 0.2078], [0.0227, 0.1765], [0.0249, 0.1255], [0.0289, 0.2049],
           [0.029, 0.1633], [0.0323, 0.2309], [0.0357, 0.1108], [0.0397, 0.0313], [0.0593, 0.4987], [0.061, -0.1188], [0.0625, 0.4341], [0.0642, 0.0793],
           [0.0658, 0.4857], [0.0673, 0.1777], [0.0727, 0.007], [0.0789, 0.3891], [0.079, 0.0119], [0.0791, -0.0371], [0.0792, 0.134], [0.0817, 0.1228],
           [0.0839, 0.0928], [0.085, -0.0561], [0.0855, -0.32], [0.0903, 0.0515], [0.1071, -0.0104], [0.1094, 0.0307], [0.1132, -0.0064], [0.1158, 0.0161],
           [0.1201, 0.2631], [0.1347, 0.327], [0.1365, 0.4067], [0.1383, 0.1858], [0.1395, 0.0143], [0.1398, 0.2745], [0.1423, 0.6266], [0.143, 0.0588],
           [0.1435, 0.248], [0.1441, 0.2388], [0.1442, 0.2132], [0.149, 0.1117], [0.1493, 0.435], [0.1575, 0.2586], [0.1601, -0.0072], [0.1648, -0.0664],
           [0.1681, 0.1728], [0.1709, 0.0378], [0.1727, -0.0543], [0.1741, 0.1169], [0.1795, 0.0484], [0.1883, -0.3453], [0.1888, 0.0565], [0.1894, 0.1472],
           [0.1915, 0.1586], [0.1925, 0.1194], [0.1952, 0.2034], [0.1968, 0.2905], [0.1969, 0.1891], [0.1998, 0.0247], [0.2034, 0.2308], [0.2037, 0.2597],
           [0.2067, 0.305], [0.2101, 0.5025], [0.2109, 0.2799], [0.2109, 0.1964], [0.2118, 0.1763], [0.2131, 0.2237], [0.2142, 0.4491], [0.2167, 0.2685],
           [0.2192, -0.0382], [0.2204, 0.2665], [0.2216, -0.0564], [0.2234, 0.2531], [0.227, 0.1705], [0.2367, 0.0484], [0.2371, 0.0937], [0.2373, 0.0508],
           [0.2404, -0.0148], [0.257, 0.0294], [0.2587, -0.1286], [0.2602, 0.0788], [0.2621, 0.1823], [0.2642, -0.8244], [0.2647, -0.081], [0.2656, -0.3617],
           [0.27, 0.1384], [0.2713, 0.1189], [0.2733, 0.0901], [0.2775, -0.0748], [0.2795, -1.0935], [0.2813, -0.0406], [0.2836, -0.5498], [0.2856, -0.1176],
           [0.2897, -0.1561], [0.2901, -0.0381], [0.2926, -0.1418], [0.3084, -0.1809], [0.3088, 0.4231], [0.3112, -0.0424], [0.3118, 0.0621], [0.322, 0.266],
           [0.328, -0.0705], [0.3354, -0.0853], [0.3389, -0.034], [0.3392, 0.0856], [0.3409, 0.0935], [0.3413, -0.0071], [0.3442, -0.1043], [0.3458, 0.0945],
           [0.3489, -0.0869], [0.3503, -0.1592], [0.3564, -0.186], [0.3589, -0.0367], [0.3605, -0.3377], [0.3608, 0.0084], [0.3682, 0.0056], [0.373, -0.3269],
           [0.3762, -0.6339], [0.377, 0.0296], [0.3775, -0.116], [0.3808, 0.1582], [0.3837, -0.0604], [0.3896, -0.1604], [0.3906, 0.0747], [0.3966, 0.1167],
           [0.3972, -0.0305], [0.3998, 0.0334], [0.4061, 0.1723], [0.408, 0.0977], [0.4085, -0.0612], [0.4103, -0.0908], [0.4115, -0.076], [0.4169, 0.0656],
           [0.4189, 0.0065], [0.4214, -0.2051], [0.4268, -0.017], [0.4272, -0.074], [0.4289, -0.0759], [0.4311, 0.0299], [0.4315, -0.0297], [0.4317, 0.1514],
           [0.4333, 0.056], [0.4335, 0.0517], [0.4336, -0.1256], [0.4352, 0.1352], [0.4382, 0.0711], [0.4437, -0.1489], [0.4448, -0.3277], [0.4456, -0.0148],
           [0.4487, -0.4724], [0.4496, -0.1524], [0.4578, -0.156], [0.4579, 0.0276], [0.459, -0.023], [0.4592, -0.0285], [0.4599, 0.1397], [0.4608, -0.6681],
           [0.4624, -0.0726], [0.4639, -0.3441], [0.4678, -0.1022], [0.4708, -0.1379], [0.4721, -0.0616], [0.4728, -0.2091], [0.4771, -0.0494], [0.4838, -0.0372],
           [0.484, 0.1542], [0.4842, -0.1325], [0.4853, -0.0548], [0.4875, -0.0691], [0.4895, -0.1764], [0.4897, 0.0651], [0.49, -0.0033], [0.491, 0.0193],
           [0.4939, 0.0015], [0.4942, -0.0058], [0.4944, -0.0625], [0.498, 0.0964], [0.4988, 0.0952], [0.4994, -0.2525], [0.5003, 0.0333], [0.5017, -0.2963],
           [0.502, -0.1042], [0.5125, 0.1227], [0.5181, 0.0766], [0.5206, 0.122], [0.5247, -0.0631], [0.5251, -0.2439], [0.5255, -0.0659], [0.5258, -0.1325],
           [0.5291, -0.0798], [0.5296, -0.5029], [0.5312, 0.0129], [0.5317, -0.0042], [0.5374, -0.1137], [0.5375, -0.1174], [0.5403, -0.1701], [0.5435, -0.2144],
           [0.5437, 0.0109], [0.546, 0.0969], [0.5498, -0.5032], [0.5523, -0.1239], [0.5528, -0.371], [0.5578, 0.0737], [0.5592, -0.1284], [0.5621, -0.035],
           [0.5625, -0.3066], [0.5634, -0.0845], [0.564, 0.0852], [0.5681, -0.1505], [0.5706, -0.0235], [0.5741, -0.1325], [0.5756, -0.1007], [0.5812, -0.0954],
           [0.5872, -0.1541], [0.5879, -0.1557], [0.6049, 0.0109], [0.6063, 0.0867], [0.6074, -0.1143], [0.6079, -0.1629], [0.6081, -0.1448], [0.6094, -0.0236],
           [0.6125, 0.0295], [0.614, 0.2038], [0.615, -0.0834], [0.6158, -0.2053], [0.6184, -0.1399], [0.6311, -0.2247], [0.6314, 0.0496], [0.6382, -0.613],
           [0.6393, -0.2269], [0.6419, -0.0731], [0.6439, -0.1858], [0.6477, -0.116], [0.6481, 0.0198], [0.6555, -0.0041], [0.6566, -0.2514], [0.6569, 0.0259],
           [0.6579, -0.0885], [0.6613, 0.1076], [0.6693, 0.2127], [0.673, 0.0337], [0.675, -0.2892], [0.6763, -0.0985], [0.6765, -0.0062], [0.6767, -0.2735],
           [0.6783, -0.038], [0.6801, -0.3878], [0.683, -0.0205], [0.6845, 0.1758], [0.6954, -0.2762], [0.6957, -0.1248], [0.6987, -0.0229], [0.7017, 0.1301],
           [0.7114, 0.0735], [0.7133, -0.0617], [0.7195, -0.397], [0.721, 0.1873], [0.7214, -0.0921], [0.7234, -0.2274], [0.7322, 0.1078], [0.739, 0.013],
           [0.7393, -0.0343], [0.7425, 0.0168], [0.7432, -0.0942], [0.7523, -0.069], [0.7546, -0.0041], [0.7561, -0.0498], [0.7565, 0.1936], [0.7594, 0.0319],
           [0.7698, -0.1], [0.7709, 0.2991], [0.7724, -0.0109], [0.7729, -0.0794], [0.7747, 0.0996], [0.784, 0.0776], [0.7856, 0.1371], [0.7888, 0.0389],
           [0.7942, 0.0804], [0.7959, 0.0102], [0.804, 0.019], [0.8091, 0.2436], [0.8092, 0.2071], [0.8101, 0.2148], [0.8142, 0.0106], [0.82, 0.1518],
           [0.8215, -0.2006], [0.8233, 0.2244], [0.8241, 0.2988], [0.8247, 0.2583], [0.8307, 0.2901], [0.8435, 0.2397], [0.8553, 0.1289], [0.8559, 0.1805],
           [0.8561, -0.2977], [0.8569, 0.0877], [0.8573, -0.1142], [0.8589, 0.0451], [0.8678, -0.1202], [0.8685, 0.0575], [0.87, 0.1726], [0.8818, 0.3481],
           [0.888, 0.1656], [0.8913, 0.4135], [0.8913, -0.1006], [0.892, -0.2746], [0.8975, 0.3682], [0.8976, 0.1243], [0.8981, 0.2192], [0.8996, -0.1939],
           [0.9007, 0.3232], [0.9011, 0.3055], [0.9017, 0.1436], [0.9078, 0.2595], [0.9082, 0.0302], [0.9083, 0.0926], [0.9127, -0.3074], [0.9127, 0.1797],
           [0.915, 0.1795], [0.9152, 0.2701], [0.916, 0.1054], [0.9163, 0.2689], [0.9194, 0.2471], [0.9276, 0.2637], [0.9302, 0.1317], [0.9302, 0.0923],
           [0.9324, 0.0332], [0.9332, 0.1965], [0.9398, 0.4091], [0.9424, 0.2572], [0.9435, 0.1864], [0.9482, 0.0974], [0.9484, 0.4092], [0.9547, 0.4498],
           [0.9549, 0.4082], [0.9557, 0.0559], [0.9566, 0.1076], [0.9669, -0.0504], [0.9696, 0.0051], [0.9739, 0.0597], [0.9754, 0.2931], [0.9827, 0.3136],
           [0.9844, -0.0288], [0.9867, 0.3772], [0.9949, 0.3612], [0.9953, 0.1752], [0.9962, 0.1718], [0.9975, 0.3164]]
---

## Plain-language summary

Two points of light in the same patch of sky each brighten and fade several times a day. Years of visible-light measurements from the ground and five days of infrared observations from space favor the same two rhythms.

## Two clocks to test

| Local ID | Gaia DR3 | Cycle | ZTF points | Roman points | Fitted semiamplitude |
|---|---|---:|---:|---:|---:|
| [V01](https://phyous.github.io/roman-1400/#V01) | 2490288008918895488 | 3.432 h | 350 | 26 | 0.156 mag |
| [W14](https://phyous.github.io/roman-1400/#W14) | 2490096212859032192 | 2.875 h | 931 | 14 | 0.159 mag |

The chart and coordinates show V01. We folded each measurement onto a 0.14300503-day cycle, subtracting the fitted offset for its filter. Each source has its own downloadable phase table. The periods are useful for comparing the data, with no guarantee they will predict a particular future peak.

## How the surveys agree

For V01, the strongest optical and infrared peaks lie near 6.9928 and 6.993 cycles per day. Removing a Roman filter at a time keeps the leading frequency between 6.987 and 7.004. The same detector locations show the change in F213, while nearby comparison sources scatter by about 1.1%.

For W14 the two peaks lie near 8.349 and 8.350 cycles per day. A [Rubin alert](https://lsst.fink-portal.org/171141237101822295) already lies 0.34″ away. Only seven Roman measurements survive the strictest pixel-quality cut, too few to recover a unique period on their own.

## What could change the interpretation?

Nightly gaps in the optical data produce competing frequencies, and older Pan-STARRS measurements complicate both fits. These are exploratory selections. A continuous night of multicolor photometry covering at least two cycles could test whether alternate minima differ, as they might in an eclipsing pair. Stellar types, orbital periods and priority remain open.

AI-assisted analysis. [Roman archive](https://mast.stsci.edu/search/ui/#/roman_wfi) · [ZTF via IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html) · [Analysis and controls](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/review/variables) · [W14 checks](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/extension/changes/release)
