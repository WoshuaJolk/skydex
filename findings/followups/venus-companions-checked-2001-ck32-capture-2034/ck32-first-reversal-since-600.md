---
parent: venus-companions-checked-2001-ck32-capture-2034
id: ck32-first-reversal-since-600
title: "2001 CK32 is projected to make its first turn relative to Venus in at least 1,400 years"
kind: follow-up
author: "jobiweiss (@jobiweiss)"
date: 2027-01-01
summary: "In 32 covariance draws including A2, the Venus-relative angle decreases from 600 CE until mid-2033. It then reverses repeatedly without completing a full circuit for at least 1,000 years. A rising barrier and falling resonance energy accompany the change."
evidence:
  - label: First minimum since 600 CE
    value: "Mid-2033 at −43.67° with one-year smoothing"
  - label: Full relative circuits after the minimum through 4600
    value: "Zero in the nominal orbit and all 32 draws"
reproduce:
  command: bash findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/reproduce.sh
  data_inputs: "JPL SBDB solution 64, DE421 initial states and JPL Horizons for the separate energy calculation"
  files:
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/turn.csv
      label: "Nominal angle and range of 32 draws"
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/checks.csv
      label: "Turn times and angular spans for each run"
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/reproduce.sh
      label: "Run the trajectory experiment"
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/requirements.txt
      label: "Python dependencies"
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/322756.json
      label: "JPL SBDB solution 64 and covariance"
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/integrate.py
      label: "Joint draws and integration"
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/orbits.py
      label: "Initial conditions and element conversion"
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/core.py
      label: "Planetary system setup"
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/drag.c
      label: "Transverse acceleration"
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/analyse.py
      label: "Measure reversals and generate the chart data"
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/barrier.py
      label: "Separate Horizons energy calculation"
    - path: findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/barrier.csv
      label: "Energy estimates and barrier height"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/venus-companions-checked-2001-ck32-capture-2034/code/ck32-first-reversal-since-600/turn.csv", "x": "year", "line": ["nominal", "low", "high"]}
    mode: "scatter"
    x_label: "Year CE"
    y_label: "Nominal angle (degrees)"
    series:
      - label: "Nominal angle (degrees)"
        style: line
        points:
          [[600, 3197], [604, 3190], [620, 3148], [636, 3109], [656, 3071], [676, 3037], [696, 2997], [720, 2936],
           [736, 2903], [752, 2860], [768, 2825], [792, 2760], [808, 2724], [844, 2652], [860, 2612], [872, 2578],
           [884, 2552], [904, 2499], [920, 2467], [940, 2415], [952, 2387], [1000, 2298], [1016, 2263], [1036, 2214],
           [1052, 2185], [1072, 2137], [1080, 2122], [1088, 2112], [1092, 2104], [1108, 2063], [1124, 2026], [1164, 1951],
           [1180, 1917], [1204, 1856], [1220, 1824], [1240, 1774], [1256, 1742], [1284, 1668], [1328, 1573], [1356, 1497],
           [1372, 1462], [1392, 1410], [1404, 1388], [1432, 1316], [1444, 1290], [1480, 1217], [1496, 1179], [1512, 1135],
           [1524, 1111], [1548, 1051], [1564, 1025], [1592, 953], [1640, 849], [1668, 775], [1684, 740], [1704, 687],
           [1716, 665], [1736, 610], [1748, 581], [1792, 488], [1820, 415], [1832, 392], [1856, 332], [1860, 324],
           [1872, 309], [1892, 258], [1908, 220], [1948, 139], [1964, 102], [1980, 59], [1996, 28], [2016, -22],
           [2024, -38], [2028, -42], [2034, -44], [2040, -41], [2044, -36], [2072, 31], [2084, 51], [2088, 60],
           [2116, 129], [2164, 221], [2180, 257], [2196, 298], [2200, 307], [2204, 313], [2208, 314], [2212, 308],
           [2240, 240], [2256, 207], [2280, 165], [2300, 125], [2328, 57], [2344, 30], [2368, -27], [2376, -40],
           [2380, -42], [2384, -38], [2388, -32], [2412, 26], [2428, 55], [2448, 105], [2464, 141], [2508, 224],
           [2520, 251], [2540, 303], [2544, 311], [2548, 313], [2552, 307], [2556, 298], [2572, 256], [2584, 229],
           [2628, 145], [2644, 110], [2664, 59], [2668, 51], [2680, 32], [2704, -25], [2712, -39], [2716, -41],
           [2720, -38], [2724, -32], [2748, 26], [2764, 53], [2784, 104], [2796, 131], [2844, 223], [2860, 259],
           [2876, 300], [2880, 309], [2884, 312], [2888, 308], [2892, 300], [2912, 250], [2928, 216], [2976, 130],
           [3000, 74]]
      - label: "Lowest of 32 draws"
        style: line
        points:
          [[600, 3030], [620, 2999], [652, 2932], [672, 2910], [700, 2854], [708, 2842], [720, 2830], [744, 2776],
           [764, 2737], [792, 2693], [816, 2652], [828, 2626], [848, 2578], [852, 2570], [860, 2560], [868, 2547],
           [892, 2494], [900, 2482], [912, 2471], [916, 2464], [932, 2426], [952, 2382], [988, 2320], [1000, 2296],
           [1016, 2260], [1032, 2219], [1048, 2192], [1076, 2128], [1088, 2112], [1092, 2104], [1108, 2062], [1124, 2025],
           [1160, 1958], [1176, 1926], [1184, 1908], [1204, 1856], [1220, 1824], [1240, 1773], [1252, 1751], [1256, 1742],
           [1284, 1668], [1328, 1572], [1356, 1496], [1372, 1462], [1392, 1410], [1404, 1388], [1432, 1316], [1444, 1289],
           [1480, 1217], [1496, 1179], [1512, 1135], [1524, 1111], [1548, 1051], [1564, 1025], [1592, 953], [1640, 849],
           [1668, 775], [1684, 740], [1704, 687], [1716, 665], [1736, 610], [1748, 581], [1792, 488], [1820, 415],
           [1832, 392], [1856, 332], [1860, 324], [1872, 309], [1892, 258], [1908, 220], [1948, 139], [1964, 102],
           [1980, 59], [1996, 28], [2016, -22], [2024, -38], [2028, -42], [2034, -44], [2040, -41], [2044, -36],
           [2052, -18], [2072, 31], [2084, 51], [2088, 60], [2104, 101], [2116, 129], [2128, 153], [2164, 221],
           [2180, 257], [2196, 298], [2200, 307], [2204, 313], [2208, 314], [2212, 308], [2236, 249], [2244, 231],
           [2296, 133], [2308, 107], [2328, 57], [2344, 30], [2368, -27], [2376, -41], [2380, -42], [2384, -39],
           [2388, -32], [2412, 25], [2428, 54], [2448, 105], [2460, 132], [2508, 224], [2520, 251], [2540, 302],
           [2544, 310], [2548, 312], [2552, 306], [2572, 254], [2584, 226], [2628, 139], [2640, 112], [2664, 51],
           [2676, 29], [2700, -30], [2704, -37], [2708, -42], [2720, -40], [2728, -29], [2752, 27], [2756, 35],
           [2768, 52], [2772, 61], [2788, 101], [2804, 136], [2852, 228], [2864, 255], [2880, 294], [2884, 290],
           [2900, 249], [2912, 222], [2956, 135], [2968, 107], [2988, 55], [3000, 36]]
      - label: "Highest of 32 draws"
        style: line
        points:
          [[600, 3229], [608, 3206], [616, 3188], [644, 3108], [676, 3044], [692, 3009], [724, 2929], [736, 2904],
           [756, 2852], [768, 2828], [796, 2753], [808, 2726], [844, 2652], [860, 2612], [872, 2578], [884, 2552],
           [908, 2491], [924, 2462], [940, 2419], [956, 2382], [1000, 2299], [1016, 2265], [1036, 2216], [1052, 2186],
           [1076, 2129], [1088, 2112], [1092, 2104], [1108, 2064], [1124, 2027], [1160, 1959], [1180, 1917], [1204, 1856],
           [1220, 1824], [1240, 1774], [1256, 1743], [1284, 1668], [1328, 1573], [1356, 1497], [1372, 1462], [1392, 1410],
           [1404, 1388], [1432, 1316], [1444, 1290], [1480, 1217], [1496, 1179], [1512, 1135], [1524, 1111], [1548, 1051],
           [1564, 1025], [1592, 953], [1640, 849], [1668, 775], [1684, 740], [1704, 687], [1716, 665], [1736, 610],
           [1748, 581], [1792, 488], [1820, 415], [1832, 392], [1856, 332], [1860, 324], [1872, 309], [1892, 258],
           [1908, 220], [1948, 139], [1964, 102], [1980, 59], [1996, 28], [2016, -22], [2024, -38], [2028, -42],
           [2034, -44], [2040, -41], [2044, -36], [2072, 31], [2084, 51], [2088, 60], [2116, 129], [2164, 221],
           [2180, 257], [2196, 298], [2200, 307], [2204, 313], [2208, 314], [2212, 308], [2236, 249], [2244, 231],
           [2300, 126], [2328, 57], [2344, 30], [2368, -27], [2376, -40], [2380, -42], [2384, -38], [2388, -31],
           [2412, 26], [2428, 55], [2448, 106], [2464, 141], [2508, 225], [2520, 253], [2540, 305], [2544, 312],
           [2548, 313], [2552, 308], [2584, 230], [2636, 131], [2648, 105], [2668, 55], [2684, 28], [2704, -20],
           [2712, -36], [2716, -35], [2720, -27], [2744, 33], [2756, 54], [2776, 105], [2788, 133], [2832, 220],
           [2848, 257], [2864, 298], [2868, 308], [2872, 313], [2892, 312], [2896, 306], [2916, 259], [2928, 233],
           [2944, 204], [2980, 145], [3000, 104]]
---

## A long approach to the first turn

The parent finding placed the turn in 2034. Sampling every 0.2 years and fitting a parabola around the smoothed minimum places it in mid-2033. The nominal trajectory and all 32 covariance draws complete about nine relative circuits before the first reversal near −43.67° in mid-2033. The asteroid keeps orbiting the Sun throughout. The angle that reverses is its mean longitude minus that of Venus, tracked continuously across 360°.

The chart shows the nominal path and the lowest and highest values across the draws. Skydex rounds the plotted minimum to 2034. The source table includes mid-2033 alongside a four-year grid, and checks.csv gives the fitted times. Different draws can set the extremes at different dates.

Over the following millennium, the smoothed angle spans about 357.72°. No sampled path reaches a 360° span by 4600 CE. The timing of later turns is much less certain. By 3000 CE the sampled angles span about 68° at that epoch. These numerical results support an episode of libration. They do not determine the instant of capture.

## Why the barrier matters

From 1660 to 2080, the highest barrier in a reduced model rises by about 460 J/kg. Estimated resonance energy falls by about 430–640 J/kg depending on the estimator and endpoint averaging. Together these changes close the gap. The two estimates use the angular drift rate or the semimajor axis offset, with endpoint averages over half-widths of 0, 5 and 10 years.

## Scope

I used [JPL SBDB solution 64](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=322756&cov=mat&full-prec=1) and 32 joint Gaussian draws of six elements and the transverse acceleration coefficient A2. I propagated the offsets from the covariance epoch and centred them on the nominal state at JD 2461200.5. The integration uses IAS15, eight planets, a relativistic potential correction and massless test particles. The main runs combine Earth and Moon. Two nominal runs resolve the Moon with and without A2. Output every 0.2 years is unwrapped before Gaussian smoothing. Widths of 0.5, 1 and 1.5 years all give the first reversal in 2033. The main estimate uses one year.

The reduced energy dips below the highest barrier around 2002–09 and again around 2021–45 in the central estimate. A barrier crossing alone is insufficient to identify capture. The 600 CE cutoff is a reporting limit. Earlier circulation or libration remains open.

[Brasser et al. (2004)](https://doi.org/10.1016/j.icarus.2004.04.019) described the compound orbit. [De la Fuente Marcos & de la Fuente Marcos (2013), Fig. 4](https://arxiv.org/abs/1303.3705) plotted its nominal resonant angle over a longer interval. This follow-up tests the timing and sensitivity with the current orbit solution. No claim of priority is made.

To reproduce on Linux with GCC and Python 3.12, install the packages in requirements.txt and run reproduce.sh with Bash. The script prints the temporary output directory. For the separate energy check, run barrier.py in a fresh directory with network access. Horizons may update its orbit solution.

Made with AI assistance.
