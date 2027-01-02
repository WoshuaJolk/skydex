---
id: tic-93316328-triple
name: V1355 Aql (TIC 93316328)
short_description: One small third star may explain both the eclipse drift and the 423-day Gaia wobble of a known binary
claim: 'Provisional hierarchical triple candidate (converged: false). Eclipse times of the known 0.516-day binary V1355 Aql and its published 423-day Gaia orbit both fit one third star of about 0.34 solar masses.'
claim_type: link
status: candidate
kind: hierarchical triple star (eclipse timing and astrometry)
uat:
- Trinary stars
- Eclipsing binary stars
- Eclipsing binary minima timing method
- Astrometric binary stars
moving: false
discoverer: Saurabh Prakash (@lightninGod100)
discovered_date: '2027-01-02'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  scale_label: null
  figure: findings/assets/tic-93316328-triple/clock.webp
  figure_caption: Eclipse timing offsets and the 2027-2029 primary eclipse forecast.
coords:
  ra_deg: 293.46788923
  dec_deg: 15.94082861
  epoch_mjd: 57936.375
identifiers:
- V1355 Aql
- TIC 93316328
- Gaia DR4 4321412719641946496
- Gaia DR3 4321412719641946496
- 2MASS J19335228+1556274
- TYC 1601-1064-1
summary_rows:
- label: status
  value: Provisional triple candidate
  dim: Binary and Gaia orbit were already known
- label: convergence
  value: 'converged: false'
  dim: Split-walker R-hat above 1.05 for 19/21 (Mode 0) and 21/21 (Mode 1)
- label: outer orbit
  value: about 422 days
  dim: Period set by Gaia; eclipses alone also allow 200 and 132 days
- label: timing
  value: 361 eclipses in 4 sectors
  dim: Needs a free period change that 1995-2005 minima contradict
- label: velocity check
  value: None
  dim: 0 of 7 Gaia RVS epochs are valid
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-93316328-triple/chart.csv", "x": "btjd", "y": ["primary_oc_min", "secondary_oc_min"], "line": ["mode0_oc_min"], "err": "err_min"}
    mode: "scatter"
    x_label: "BTJD (days)"
    y_label: "Offset from linear clock (min)"
    series:
      - label: "Primary"
        style: points
        points:
          [[1683.7, 1.363, 0.141], [1684.2, 1.211, 0.142], [1684.7, 1.476, 0.139], [1685.2, 1.28, 0.131], [1685.7, 1.294, 0.134], [1686.3, 1.3, 0.127], [1686.8, 1.125, 0.131], [1687.3, 1.475, 0.148],
           [1687.8, 1.395, 0.141], [1688.3, 1.183, 0.133], [1688.8, 1.157, 0.131], [1689.4, 1.197, 0.138], [1689.9, 1.103, 0.131], [1690.4, 1.259, 0.134], [1694.5, 1.077, 0.141], [1695, 1.042, 0.138],
           [1695.5, 0.983, 0.128], [1696.1, 1.109, 0.141], [1697.6, 1.024, 0.137], [1698.1, 0.876, 0.136], [1698.6, 1.044, 0.126], [1699.2, 1.163, 0.133], [1699.7, 1.029, 0.125], [1700.2, 0.985, 0.132],
           [1700.7, 1.075, 0.127], [1701.2, 0.94, 0.126], [1701.7, 0.996, 0.124], [1702.3, 1.026, 0.131], [1702.8, 0.862, 0.131], [1703.3, 0.743, 0.124], [1703.8, 0.949, 0.13], [1704.3, 0.833, 0.124],
           [1704.8, 1.096, 0.128], [1708.4, 0.83, 0.131], [1709, 0.719, 0.128], [1709.5, 0.615, 0.12], [1710, 0.708, 0.135], [2390.8, -0.882, 0.151], [2391.3, -0.837, 0.154], [2391.9, -0.897, 0.154],
           [2392.4, -0.776, 0.149], [2392.9, -0.729, 0.152], [2393.4, -0.787, 0.151], [2393.9, -0.756, 0.151], [2394.4, -0.733, 0.153], [2395, -0.654, 0.15], [2395.5, -0.683, 0.151], [2396, -0.684, 0.156],
           [2396.5, -0.7, 0.151], [2397, -0.682, 0.151], [2397.5, -0.646, 0.158], [2398.1, -0.789, 0.144], [2398.6, -0.651, 0.144], [2399.1, -0.624, 0.142], [2399.6, -0.575, 0.143], [2400.1, -0.558, 0.141],
           [2400.6, -0.503, 0.142], [2401.1, -0.475, 0.146], [2401.7, -0.458, 0.142], [2402.2, -0.498, 0.146], [2402.7, -0.409, 0.14], [2403.2, -0.399, 0.143], [2403.7, -0.453, 0.14], [2404.2, -0.32, 0.148],
           [2405.8, -0.407, 0.143], [2406.3, -0.415, 0.136], [2406.8, -0.374, 0.136], [2407.3, -0.369, 0.139], [2407.9, -0.39, 0.14], [2408.4, -0.349, 0.136], [2408.9, -0.3, 0.137], [2409.4, -0.269, 0.134],
           [2409.9, -0.352, 0.139], [2410.4, -0.269, 0.136], [2410.9, -0.211, 0.135], [2411.5, -0.271, 0.138], [2412, -0.199, 0.141], [2412.5, -0.181, 0.139], [2413, -0.163, 0.138], [2413.5, -0.119, 0.136],
           [2414, -0.137, 0.132], [2414.6, -0.122, 0.138], [2415.1, -0.093, 0.133], [2415.6, -0.106, 0.133], [2416.1, -0.08, 0.132], [2416.6, -0.096, 0.134], [2417.1, -0.151, 0.134], [2417.7, -0.195, 0.137],
           [2418.2, -0.581, 0.136], [2418.7, -0.126, 0.138], [2770.5, -1.265, 0.131], [2771, -1.266, 0.132], [2771.5, -1.258, 0.134], [2772, -1.287, 0.135], [2772.5, -1.257, 0.139], [2773, -1.222, 0.132],
           [2773.5, -1.183, 0.132], [2774.1, -1.16, 0.135], [2774.6, -1.144, 0.137], [2775.1, -1.157, 0.134], [2775.6, -1.139, 0.133], [2776.1, -1.046, 0.138], [2776.6, -1.078, 0.135], [2777.2, -1.025, 0.137],
           [2777.7, -1.066, 0.137], [2778.2, -1.032, 0.131], [2778.7, -1.037, 0.132], [2779.2, -1.009, 0.134], [2779.7, -0.943, 0.132], [2780.3, -1.047, 0.132], [2780.8, -0.928, 0.13], [2781.3, -0.939, 0.132],
           [2781.8, -0.916, 0.131], [2783.9, -0.908, 0.131], [2784.4, -0.897, 0.13], [2784.9, -0.874, 0.132], [2785.4, -0.741, 0.148], [2785.9, -0.786, 0.127], [2786.4, -0.793, 0.13], [2787, -0.826, 0.131],
           [2787.5, -0.816, 0.129], [2788, -0.9, 0.133], [2788.5, -0.685, 0.126], [2789, -0.787, 0.133], [2789.5, -0.665, 0.127], [2790.1, -0.73, 0.13], [2790.6, -0.677, 0.127], [2791.1, -0.602, 0.126],
           [2791.6, -0.605, 0.131], [2792.1, -0.64, 0.127], [2792.6, -0.597, 0.138], [2793.1, -0.603, 0.133], [2793.7, -0.566, 0.127], [2794.2, -0.532, 0.13], [2794.7, -0.548, 0.13], [2795.2, -0.598, 0.129],
           [2795.7, -0.538, 0.126], [3507, 1.325, 0.179], [3507.5, 1.322, 0.181], [3508, 1.265, 0.183], [3508.6, 1.223, 0.182], [3509.1, 1.236, 0.184], [3509.6, 1.237, 0.181], [3510.1, 1.227, 0.18],
           [3510.6, 1.246, 0.191], [3511.1, 1.264, 0.187], [3511.6, 1.078, 0.184], [3512.2, 1.246, 0.193], [3512.7, 1.193, 0.197], [3513.2, 1.288, 0.196], [3513.7, 1.334, 0.181], [3516.8, 1.555, 0.154],
           [3517.3, 1.08, 0.192], [3517.8, 1.159, 0.201], [3518.4, 1.089, 0.199], [3518.9, 1.047, 0.199], [3519.9, 1.114, 0.19], [3520.4, 1.113, 0.204], [3520.9, 1.105, 0.208], [3521.4, 1.05, 0.203],
           [3522, 1.068, 0.202], [3522.5, 1.064, 0.207], [3523, 1.045, 0.201], [3523.5, 1.139, 0.21], [3524, 1.095, 0.205], [3524.5, 1.151, 0.211], [3525.1, 1.097, 0.211], [3525.6, 1.068, 0.206],
           [3526.6, 1.052, 0.214], [3527.1, 1.059, 0.211], [3527.6, 1.042, 0.215], [3528.2, 0.995, 0.21], [3528.7, 1.027, 0.215], [3529.2, 1.158, 0.22], [3529.7, 1.052, 0.224], [3530.2, 1.093, 0.223],
           [3530.7, 1.096, 0.224], [3531.2, 1.057, 0.226], [3531.8, 1.046, 0.225], [3532.3, 0.981, 0.231], [3532.8, 1.071, 0.231]]
      - label: "Secondary"
        style: points
        points:
          [[1683.4, 1.136], [1683.9, 0.813], [1684.5, 1.091], [1685, 1.165], [1685.5, 1.037], [1686, 1.157], [1686.5, 0.942], [1687, 1.067],
           [1687.6, 1.392], [1688.1, 1.164], [1688.6, 1.006], [1689.1, 1.044], [1689.6, 1.111], [1690.1, 1.062], [1690.6, 1.131], [1694.3, 1.351],
           [1694.8, 0.969], [1695.3, 1.088], [1695.8, 1.038], [1696.3, 0.497], [1697.9, 0.768], [1698.4, 1.011], [1698.9, 0.942], [1699.4, 1.007],
           [1699.9, 0.96], [1700.4, 0.881], [1701, 0.811], [1701.5, 0.984], [1702, 1.045], [1702.5, 0.807], [1703, 1.011], [1703.5, 0.875],
           [1704.1, 1.033], [1704.6, 0.927], [1708.7, 0.711], [1709.2, 0.685], [1709.7, 0.827], [2391.1, -0.707], [2391.6, -0.772], [2392.1, -0.663],
           [2392.6, -0.693], [2393.2, -0.638], [2393.7, -0.642], [2394.2, -0.643], [2394.7, -0.579], [2395.2, -0.615], [2395.7, -0.607], [2396.2, -0.697],
           [2396.8, -0.62], [2397.3, -0.582], [2397.8, -0.491], [2398.3, -0.52], [2398.8, -0.513], [2399.3, -0.577], [2399.9, -0.492], [2400.4, -0.548],
           [2400.9, -0.518], [2401.4, -0.509], [2401.9, -0.425], [2402.4, -0.472], [2403, -0.402], [2403.5, -0.352], [2404, -0.37], [2405.5, -0.314],
           [2406, -0.328], [2406.6, -0.294], [2407.1, -0.371], [2407.6, -0.408], [2408.1, -0.349], [2408.6, -0.395], [2409.1, -0.369], [2409.7, -0.358],
           [2410.2, -0.35], [2410.7, -0.259], [2411.2, -0.31], [2411.7, -0.337], [2412.2, -0.238], [2412.8, -0.256], [2413.3, -0.273], [2413.8, -0.212],
           [2414.3, -0.176], [2414.8, -0.257], [2415.3, -0.142], [2415.8, -0.239], [2416.4, -0.171], [2416.9, -0.129], [2417.4, -0.158], [2417.9, -0.091],
           [2418.4, -0.159], [2770.2, -1.576], [2770.7, -1.503], [2771.2, -1.54], [2771.7, -1.507], [2772.3, -1.554], [2772.8, -1.585], [2773.3, -1.467],
           [2773.8, -1.466], [2774.3, -1.454], [2774.8, -1.494], [2775.4, -1.486], [2775.9, -1.437], [2776.4, -1.452], [2776.9, -1.394], [2777.4, -1.407],
           [2777.9, -1.364], [2778.4, -1.299], [2779, -1.317], [2779.5, -1.324], [2780, -1.266], [2780.5, -1.279], [2781, -1.161], [2781.5, -1.223],
           [2782.1, -1.179], [2783.6, -1.122], [2784.1, -1.139], [2784.6, -1.091], [2785.2, -1.097], [2785.7, -1.017], [2786.2, -0.968], [2786.7, -0.94],
           [2787.2, -0.962], [2787.7, -0.89], [2788.2, -0.869], [2788.8, -0.863], [2789.3, -0.859], [2789.8, -0.802], [2790.3, -0.769], [2790.8, -0.8],
           [2791.3, -0.778], [2791.9, -0.669], [2792.4, -0.695], [2793.4, -0.664], [2793.9, -0.674], [2794.4, -0.598], [2795, -0.624], [2796, -0.582],
           [3506.7, 1.249], [3507.3, 1.22], [3507.8, 1.233], [3508.3, 1.261], [3508.8, 1.256], [3509.3, 1.209], [3509.8, 1.191], [3510.4, 1.265],
           [3510.9, 1.307], [3511.4, 1.302], [3511.9, 1.283], [3512.4, 1.275], [3512.9, 1.24], [3514, 1.165], [3517.1, 1.166], [3517.6, 1.161],
           [3518.1, 1.11], [3518.6, 1.144], [3519.1, 1.098], [3520.2, 1.062], [3520.7, 1.077], [3521.2, 1.103], [3521.7, 1.038], [3522.2, 0.985],
           [3522.7, 0.999], [3523.3, 1.029], [3523.8, 0.952], [3524.3, 0.981], [3524.8, 0.962], [3525.3, 0.912], [3525.8, 0.905], [3526.9, 0.901],
           [3527.4, 0.825], [3527.9, 0.823], [3528.4, 0.876], [3528.9, 0.868], [3529.4, 0.857], [3530, 0.797], [3530.5, 0.831], [3531, 0.846],
           [3531.5, 0.755], [3532, 0.799], [3532.5, 0.746], [3533.1, 0.724]]
      - label: "Mode 0 triple"
        style: line
        points:
          [[1683.7, 1.268], [1689.9, 1.187], [1696.1, 1.097], [1702.3, 1], [1710.5, 0.859], [1716.7, 0.745], [1724.9, 0.582], [1731.1, 0.452],
           [1739.4, 0.268], [1747.6, 0.074], [1755.9, -0.131], [1764.1, -0.345], [1772.4, -0.566], [1788.9, -1.03], [1821.9, -1.986], [1830.2, -2.214],
           [1836.4, -2.376], [1844.6, -2.574], [1848.7, -2.664], [1852.9, -2.745], [1857, -2.817], [1861.1, -2.879], [1867.3, -2.946], [1871.4, -2.973],
           [1875.6, -2.985], [1879.7, -2.979], [1883.8, -2.955], [1887.9, -2.913], [1892.1, -2.855], [1896.2, -2.779], [1900.3, -2.689], [1906.5, -2.531],
           [1910.6, -2.413], [1914.8, -2.287], [1923, -2.019], [1939.5, -1.462], [1947.8, -1.19], [1956, -0.931], [1964.3, -0.688], [1972.5, -0.465],
           [1980.8, -0.262], [1989, -0.08], [1997.3, 0.08], [2005.5, 0.219], [2013.8, 0.337], [2022, 0.433], [2030.3, 0.51], [2038.5, 0.567],
           [2046.8, 0.605], [2055.1, 0.625], [2065.4, 0.624], [2073.6, 0.605], [2083.9, 0.557], [2092.2, 0.501], [2102.5, 0.41], [2110.8, 0.321],
           [2121.1, 0.189], [2131.4, 0.036], [2141.7, -0.136], [2152, -0.328], [2162.3, -0.537], [2172.7, -0.763], [2183, -1.004], [2193.3, -1.258],
           [2203.6, -1.523], [2234.5, -2.35], [2244.9, -2.62], [2253.1, -2.825], [2261.4, -3.014], [2267.6, -3.14], [2271.7, -3.215], [2275.8, -3.281],
           [2279.9, -3.336], [2284.1, -3.379], [2288.2, -3.409], [2292.3, -3.423], [2294.4, -3.425], [2298.5, -3.414], [2302.6, -3.387], [2304.7, -3.366],
           [2308.8, -3.312], [2310.9, -3.278], [2315, -3.198], [2319.1, -3.103], [2323.3, -2.995], [2329.5, -2.811], [2335.6, -2.609], [2343.9, -2.321],
           [2358.3, -1.8], [2366.6, -1.508], [2374.8, -1.229], [2381, -1.029], [2389.3, -0.779], [2397.5, -0.549], [2405.8, -0.34], [2412, -0.198],
           [2418.2, -0.068], [2426.4, 0.087], [2434.7, 0.221], [2442.9, 0.335], [2451.2, 0.428], [2459.4, 0.501], [2467.7, 0.556], [2475.9, 0.592],
           [2484.2, 0.611], [2494.5, 0.61], [2504.8, 0.584], [2515.1, 0.533], [2525.5, 0.458], [2535.8, 0.361], [2546.1, 0.243], [2552.3, 0.161],
           [2558.5, 0.073], [2568.8, -0.09], [2579.1, -0.27], [2589.4, -0.468], [2601.8, -0.726], [2612.1, -0.955], [2622.4, -1.195], [2663.7, -2.2],
           [2671.9, -2.389], [2680.2, -2.562], [2688.4, -2.712], [2692.6, -2.776], [2696.7, -2.83], [2700.8, -2.874], [2704.9, -2.905], [2709.1, -2.922],
           [2711.1, -2.925], [2715.3, -2.919], [2719.4, -2.896], [2723.5, -2.856], [2725.6, -2.829], [2729.7, -2.761], [2733.8, -2.677], [2738, -2.577],
           [2742.1, -2.463], [2748.3, -2.27], [2752.4, -2.13], [2756.5, -1.983], [2762.7, -1.753], [2779.2, -1.121], [2787.5, -0.812], [2795.7, -0.515],
           [2801.9, -0.303], [2810.2, -0.037], [2818.4, 0.21], [2826.7, 0.435], [2834.9, 0.639], [2841.1, 0.777], [2849.4, 0.943], [2857.6, 1.088],
           [2865.9, 1.213], [2874.1, 1.318], [2882.4, 1.403], [2890.6, 1.47], [2898.9, 1.519], [2907.1, 1.55], [2917.5, 1.565], [2927.8, 1.555],
           [2938.1, 1.52], [2948.4, 1.462], [2958.7, 1.382], [2969, 1.281], [2975.2, 1.21], [2981.4, 1.132], [2991.7, 0.988], [3002, 0.825],
           [3012.4, 0.646], [3022.7, 0.452], [3033, 0.245], [3043.3, 0.027], [3074.3, -0.661], [3084.6, -0.885], [3092.8, -1.054], [3099, -1.17],
           [3107.3, -1.306], [3111.4, -1.363], [3115.5, -1.411], [3121.7, -1.463], [3125.8, -1.482], [3127.9, -1.486], [3132, -1.484], [3136.1, -1.465],
           [3140.3, -1.429], [3144.4, -1.376], [3148.5, -1.304], [3152.7, -1.216], [3156.8, -1.111], [3160.9, -0.992], [3167.1, -0.789], [3171.2, -0.642],
           [3175.3, -0.488], [3183.6, -0.163], [3206.3, 0.751], [3214.5, 1.069], [3222.8, 1.371], [3229, 1.585], [3233.1, 1.721], [3241.4, 1.979],
           [3249.6, 2.215], [3257.9, 2.43], [3266.1, 2.623], [3274.4, 2.795], [3282.6, 2.946], [3290.9, 3.077], [3299.1, 3.189], [3307.4, 3.282],
           [3315.6, 3.356], [3323.9, 3.413], [3332.2, 3.452], [3342.5, 3.478], [3352.8, 3.479], [3363.1, 3.456], [3373.4, 3.411], [3383.7, 3.343],
           [3394, 3.255], [3406.4, 3.123], [3414.7, 3.021], [3425, 2.876], [3435.3, 2.716], [3445.6, 2.541], [3453.9, 2.392], [3464.2, 2.197],
           [3501.3, 1.456], [3509.6, 1.302], [3515.8, 1.195], [3522, 1.097], [3528.2, 1.014], [3534.3, 0.949], [3538.5, 0.917]]
  export_pill: TIC 93316328 · TESS and Gaia DR4
reproduce:
  command: python3 findings/code/tic-93316328-triple/verify_93316328.py
  files:
  - path: findings/code/tic-93316328-triple/agreement.csv
    label: agreement.csv
  - path: findings/code/tic-93316328-triple/alias_minima.csv
    label: alias_minima.csv
  - path: findings/code/tic-93316328-triple/aliases.csv
    label: aliases.csv
  - path: findings/code/tic-93316328-triple/aliases.py
    label: aliases.py
  - path: findings/code/tic-93316328-triple/anchor.py
    label: anchor.py
  - path: findings/code/tic-93316328-triple/anchored.json
    label: anchored.json
  - path: findings/code/tic-93316328-triple/archive_minima.csv
    label: archive_minima.csv
  - path: findings/code/tic-93316328-triple/archive_test.csv
    label: archive_test.csv
  - path: findings/code/tic-93316328-triple/audit.py
    label: audit.py
  - path: findings/code/tic-93316328-triple/chains.py
    label: chains.py
  - path: findings/code/tic-93316328-triple/chart.csv
    label: chart.csv
  - path: findings/code/tic-93316328-triple/checksums.json
    label: checksums.json
  - path: findings/code/tic-93316328-triple/curve.csv
    label: curve.csv
  - path: findings/code/tic-93316328-triple/diagnostics.json
    label: diagnostics.json
  - path: findings/code/tic-93316328-triple/draws0.csv
    label: draws0.csv
  - path: findings/code/tic-93316328-triple/draws1.csv
    label: draws1.csv
  - path: findings/code/tic-93316328-triple/eclipses.csv
    label: eclipses.csv
  - path: findings/code/tic-93316328-triple/edges.json
    label: edges.json
  - path: findings/code/tic-93316328-triple/events.csv
    label: events.csv
  - path: findings/code/tic-93316328-triple/figures.py
    label: figures.py
  - path: findings/code/tic-93316328-triple/fit_triple.py
    label: fit_triple.py
  - path: findings/code/tic-93316328-triple/forecast.csv
    label: forecast.csv
  - path: findings/code/tic-93316328-triple/gaia_transits.csv
    label: gaia_transits.csv
  - path: findings/code/tic-93316328-triple/notes.md
    label: notes.md
  - path: findings/code/tic-93316328-triple/results.json
    label: results.json
  - path: findings/code/tic-93316328-triple/rvs_epochs.csv
    label: rvs_epochs.csv
  - path: findings/code/tic-93316328-triple/sky.csv
    label: sky.csv
  - path: findings/code/tic-93316328-triple/verify_93316328.py
    label: verify_93316328.py
credit:
  observed_by: NASA TESS and ESA Gaia
  measured_by: Gaia DPAC and Saurabh Prakash (@lightninGod100)
  found_by: Binary long known as V1355 Aql. 423-day orbit by Gaia DPAC. Light-time effect flagged by VarAstro. Joint triple model by Saurabh Prakash (@lightninGod100)
data:
  survey: TESS, Gaia
  release: TESS sectors 14, 40, 54 and 81 and Gaia DR4
  usage_rules: Public MAST and ESA Gaia Archive data
known_check:
  date: '2027-01-02'
  sources:
  - Skydex 328ed4b, Zenodo, DataCite, arXiv and OpenAlex
  - ExoFOP page and observing notes, TOI and CTOI lists
  - Gaia DR3 and DR4 binary tables
  - SIMBAD (CfA mirror), AAVSO VSX, VarAstro and the TESS EB catalog
  result: Known eclipsing binary V1355 Aql with a published 423-day Gaia DR4 orbit. VarAstro flagged a light-time effect on 2026-10-09. No earlier joint triple model found. SIMBAD's main site was down, its mirror worked. VizieR was down and remains unchecked.
reported_to: not yet
---

## Plain-language summary

V1355 Aql is a pair of stars that eclipse each other every 12.4 hours. The eclipses drift early and late by a minute or two. Gaia also sees the pair's light wobble every 423 days. One small third star could explain both.

**Provisional hierarchical triple candidate (`converged: false`).**

- Split-walker R-hat exceeds 1.05 for 19 of 21 parameters in Mode 0 (worst 1.174, `P_in`) and for 21 of 21 in Mode 1 (worst 2.940, `dnode`, the node difference between the two orbits). Definition: drop the first third of each run, cut each of the 48 walkers into two halves, treat the 96 half-walkers as chains and compute the classic Gelman-Rubin R-hat, without rank normalization.
- The fit needs a free period-change term (`Pdot`). It settles near 1.1e-9 days per cycle, but twelve published minima from 1995–2005 contradict that rate and allow only about 1.7e-10. The term is a local correction, not a measured secular change.
- Only four TESS sectors were timed. On their own they also allow outer periods near 200–201 d and 132 d, and even slightly prefer 200 d. Gaia alone selects 422 d.
- Gaia has 7 RVS velocity epochs for this star and flags all 7 as invalid (0 of 7 valid). They are kept for audit and confirm nothing.
- SIMBAD's main CDS site was down, but its CfA mirror answered. VizieR was down on every mirror tried and remains unchecked.
- Optional MCMC resampling with `fit_triple.py` requires `starts.npy`, and the full chain is `chain.npz`. Both are only in the Zenodo archive (excluded from Skydex).

## Introduction

The binary has been known for decades, and Gaia DR4 published the 423-day orbit. VarAstro marked the star for a possible light-time effect in October 2026. We tested whether one third star fits the eclipse times and the sky motion together.

## Methods

We fitted a three-body model to 361 TESS eclipses and 128 Gaia DR4 positions, starting from two mirrored sky orbits. We then tested it on minima published between 1995 and 2005.

## Results

Mode 0 gives an outer period of 422.2 days (68% range 421.4–423.1), an eccentricity of 0.34 and a third star of 0.34 solar masses. The masses rest partly on assumed values.

![Eclipse timing offsets with the Mode 0 triple, and the forecast for 2027 to 2029](assets/tic-93316328-triple/clock.webp)

|Model|ln L|ln P|Raw timing RMS (min)|
|---|---:|---:|---:|
|Mode 0 triple, best draw|796.93|784.00|0.10|
|Mode 1 triple, mirrored, best draw|708.88|685.12|12.62|
|Linear clock, same sky orbit|544.08|529.46|4.72|
|Quadratic clock, same sky orbit|544.13|529.50|4.75|

ln L is the likelihood and ln P adds the priors. These are not model odds. All four may shift each sector as a block, which inflates the raw RMS. Plain weighted clocks miss by 0.94 min (linear) and 0.30 min (quadratic).

![Gaia residuals with and without the orbit, and period scans for eclipses and Gaia](assets/tic-93316328-triple/evidence.webp)

**The old minima reject the fitted period change, but not the triple.** Run backward, the best draw misses the 2005 eclipses by 66–71 minutes. Refitted with the old minima, the orbit stays near 421.382 days and still beats a quadratic clock by 246.310 in ln L. About a minute of drift between sectors stays unexplained.

![Period change against outer period, and the test on minima from 1995 to 2005](assets/tic-93316328-triple/limits.webp)

## Discussion

The forecasts disagree, so one new eclipse time would help. Times are BJD (TDB) minus 2457000. Offsets are minutes after the linear clock.

|Date (TDB)|Linear clock|Quadratic clock|Mode 0 best draw (MAP)|Mode 0 68% of draws|Mode 0 tied to old minima|
|---|---:|---:|---:|---:|---:|
|2027-01-11 21:03|4417.3715|+6.4|+9.1|+6.1 to +10.9|+0.8|
|2027-07-02 02:58|4588.6138|+7.8|+14.8|+11.9 to +17.4|+4.9|
|2027-12-31 17:06|4771.2035|+9.5|+13.8|+11.1 to +17.8|+2.4|
|2028-12-30 09:09|5135.8671|+13.3|+20.5|+16.9 to +26.3|+4.8|
|2029-12-31 14:20|5502.0781|+17.7|+27.6|+23.1 to +35.3|+7.1|

The last column is the better planning guide, because the others ignore the old minima. It has no error bar. The [technical notes](code/tic-93316328-triple/notes.md) give the caveats, credits and full comparisons.
