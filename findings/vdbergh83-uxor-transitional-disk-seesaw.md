---
id: vdbergh83-uxor-transitional-disk-seesaw
name: "Gaia DR4 2919882251457757184 (ZTF19aaakemc) Transitional-Disk UXor Seesaw in vdBergh 83"
short_description: "Young star in cluster vdBergh 83 dimmed 4.9 mag for 5.5 years while its cleared inner disk lit up in the mid-infrared"
claim: "Gaia DR4 2919882251457757184 (ZTF19aaakemc, AllWISE J063908.25-271032.1), a 6.3 Myr K7/M0 pre-main-sequence member of open cluster vdBergh 83 (d = 878-923 pc, RUWE = 0.995), is a candidate extreme transitional-disk UXor seesaw variable that underwent a 5.5-year, 3.5-4.9 mag optical occultation from 2014.8 to August 2020 (Delta G = 3.756 mag in 109 Gaia DR4 transits; Delta r = +4.94 mag in 394 ALeRCE ZTF detections; Delta g = +3.59 to +3.84 mag and Delta i = +2.76 to +3.385 mag in SkyMapper DR4) accompanied by synchronized mid-IR hot-dust re-ignition inside a cleared inner cavity (Delta W1 = -0.933 mag at 1026 K and Delta W2 = -1.491 mag at 767-823 K, reaching 22-25% L_*), sharp mid-IR cooling at the August 2020 optical recovery, and recurrent 2021-2025 dips with gray large-grain reddening (d(g-r)/dr = +0.240, Rv ~ 4.5-5.5)."
claim_type: new discovery
kind: dipper
status: candidate
uat:
  - "Young stellar objects"
  - "Protoplanetary disks"
  - "Circumstellar dust"
  - "Open star clusters"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/vdbergh83-uxor-transitional-disk-seesaw/seesaw_diagnostics.png"
  figure_caption: "Gaia DR4 2919882251457757184 in vdBergh 83: 2010-2026 optical vs mid-IR seesaw light curve, ZTF same-night reddening slope (+0.240 vs ISM +0.38), and 2010 vs 2016/2018 transitional-disk SED."
coords:
  ra_deg: 99.784377
  dec_deg: -27.175569
  epoch_mjd: null
identifiers:
  - "Gaia DR4 2919882251457757184"
  - "Gaia DR3 2919882251457757184"
  - "ZTF19aaakemc"
  - "SkyMapper DR4 33180500"
  - "AllWISE J063908.25-271032.1"
  - "CatWISE2020 J063908.25-271032.0"
  - "2MASS J06390825-2710320"
  - "TIC 172366851"
summary_rows:
  - label: "optical fade (5.5 yr)"
    value: "3.5 to 4.9 mag"
    dim: "2014.8 to Aug 2020; recurrent dips 2021, 2022, 2023, late 2025"
  - label: "mid-IR seesaw"
    value: "dW1 -0.933, dW2 -1.491"
    dim: "Hot dust 767-1026 K (22-25% L_*); cooled at Aug 2020 recovery"
  - label: "ZTF grain slope"
    value: "d(g-r)/dr = +0.240"
    dim: "N = 128 pairs (r = +0.757); 7.6 sigma flatter than ISM (+0.38)"
  - label: "transitional disk"
    value: "(W2-W3)0 = +3.09"
    dim: "Cleared cavity (K-W1)0 = 0.12-0.14; L_IR/L_* >= 11-30%"
  - label: "host cluster & star"
    value: "vdBergh 83 (6.3 Myr)"
    dim: "K7/M0 PMS, d = 878-923 pc, Plx = 1.083 mas (1.139 ZP), RUWE 0.995"
  - label: "isolation & control"
    value: "8.0\" CatWISE nearest"
    dim: "Neighbor 50-80x fainter; Ref1 W1 RMS = 0.012 mag (2010-2024)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/vdbergh83-uxor-transitional-disk-seesaw/seesaw_lightcurve.csv", "x": "year", "y": ["delta_mag"], "err": "err_mag", "by": "series"}
    mode: "scatter"
    x_label: "Year (UTC)"
    y_label: "Delta mag from quiescence"
    invert_y: true
    highlight_x: [2014.78, 2020.66]
    series:
      - label: "Gaia DR4 G (optical fade)"
        style: points
        points:
          [[2014.724, 0.795, 0.005], [2014.825, 0.238, 0.004], [2014.825, 0.201, 0.004], [2014.937, 0, 0.004], [2014.987, 0.119, 0.003], [2014.987, 0.116, 0.004], [2014.988, 0.15, 0.004], [2014.988, 0.148, 0.003],
           [2015.124, 0.348, 0.004], [2015.125, 0.329, 0.004], [2015.198, 0.659, 0.005], [2015.28, 0.753, 0.004], [2015.28, 0.826, 0.004], [2015.555, 0.492, 0.005], [2015.555, 0.503, 0.004], [2015.587, 0.489, 0.003],
           [2015.587, 0.493, 0.004], [2015.702, 0.582, 0.006], [2015.774, 0.115, 0.002], [2015.774, 0.118, 0.003], [2015.856, 0.116, 0.004], [2015.982, 0.125, 0.002], [2015.982, 0.124, 0.003], [2015.982, 0.136, 0.008],
           [2015.983, 0.155, 0.004], [2016.026, 1.194, 0.008], [2016.027, 1.089, 0.006], [2016.027, 1.06, 0.005], [2016.027, 0.985, 0.004], [2016.156, 3.229, 0.022], [2016.156, 3.309, 0.031], [2016.236, 2.299, 0.01],
           [2016.31, 3.312, 0.037], [2016.31, 3.429, 0.041], [2016.424, 3.394, 0.02], [2016.424, 3.482, 0.036], [2016.457, 3.193, 0.022], [2016.457, 3.136, 0.024], [2016.458, 3.017, 0.024], [2016.584, 3.263, 0.024],
           [2016.623, 3.755, 0.027], [2016.812, 1.563, 0.011], [2016.812, 1.644, 0.007], [2016.888, 1.986, 0.011], [2017.023, 1.685, 0.005], [2017.023, 1.527, 0.005], [2017.024, 1.367, 0.004], [2017.024, 1.38, 0.002],
           [2017.071, 3.047, 0.013], [2017.071, 2.953, 0.014], [2017.071, 2.49, 0.02], [2017.187, 2.4, 0.014], [2017.187, 2.274, 0.013], [2017.275, 0.445, 0.004], [2017.275, 0.442, 0.005], [2017.341, 1.021, 0.006],
           [2017.459, 2.488, 0.01], [2017.46, 2.507, 0.01], [2017.487, 2.607, 0.03], [2017.487, 2.582, 0.043], [2017.488, 2.672, 0.016], [2017.613, 2.784, 0.017], [2017.614, 2.614, 0.027], [2017.66, 3.34, 0.015],
           [2017.661, 3.305, 0.015], [2017.763, 2.563, 0.019], [2017.919, 0.577, 0.003], [2017.92, 0.614, 0.003], [2018.059, 3.659, 0.019], [2018.115, 3.547, 0.015], [2018.116, 3.535, 0.029], [2018.116, 3.606, 0.032],
           [2018.218, 2.774, 0.026], [2018.312, 3.379, 0.02], [2018.313, 3.356, 0.029], [2018.37, 3.541, 0.021], [2018.37, 3.51, 0.023], [2018.493, 3.714, 0.026], [2018.494, 3.722, 0.04], [2018.518, 3.515, 0.015],
           [2018.643, 2.674, 0.01], [2018.643, 2.401, 0.01], [2018.698, 3.243, 0.03], [2018.893, 3.373, 0.022], [2018.893, 3.553, 0.052], [2018.952, 3.074, 0.016], [2018.953, 3.133, 0.046], [2019.092, 3.388, 0.028],
           [2019.092, 3.454, 0.014], [2019.157, 3.357, 0.119], [2019.249, 2.702, 0.023], [2019.35, 3.117, 0.016], [2019.525, 3.212, 0.014], [2019.525, 3.36, 0.087], [2019.525, 3.212, 0.033], [2019.6, 3.131, 0.015],
           [2019.6, 3.086, 0.019], [2019.6, 3.085, 0.037], [2019.669, 3.353, 0.012], [2019.762, 3.276, 0.029], [2019.762, 3.232, 0.026], [2019.861, 3.135, 0.022], [2019.862, 3.145, 0.005], [2019.908, 2.901, 0.008],
           [2019.908, 2.958, 0.024], [2020.026, 3.263, 0.021], [2020.026, 3.278, 0.024], [2020.052, 3.051, 0.012], [2020.052, 3.095, 0.021]]
      - label: "SkyMapper DR4 i (optical)"
        style: points
        points:
          [[2014.852, 0, 0.035], [2014.855, 0.202, 0.028], [2014.857, 0.263, 0.017], [2015.18, 0.536, 0.012], [2015.18, 0.553, 0.005], [2017.724, 2.947, 0.03], [2018.211, 3.385, 0.034], [2019.706, 3.007, 0.065],
           [2019.928, 3.119, 0.026], [2020.662, 0.213, 0.006], [2020.837, 0.761, 0.083]]
      - label: "ZTF r (optical fade/dips)"
        style: points
        points:
          [[2019.07, 4.945, 1.314], [2019.152, 4.633, 0.821], [2020.034, 4.332, 1.089], [2020.064, 3.479, 0.343], [2020.072, 4.472, 0.789], [2020.08, 4.344, 0.932], [2020.116, 4.395, 0.992], [2020.124, 4.586, 1.032],
           [2020.795, 1.268, 0.088], [2020.804, 1.145, 0.06], [2020.804, 1.145, 0.06], [2020.809, 0.678, 0.056], [2020.828, 1.045, 0.061], [2020.831, 0.907, 0.062], [2020.834, 0.775, 0.058], [2020.839, 0.657, 0.062],
           [2020.847, 0.704, 0.044], [2020.866, 0.6, 0.059], [2020.869, 0.551, 0.043], [2020.874, 0.474, 0.054], [2020.877, 0.494, 0.048], [2020.883, 0.537, 0.046], [2020.896, 0.494, 0.045], [2020.913, 0.727, 0.065],
           [2020.918, 0.989, 0.061], [2020.957, 1.086, 0.055], [2020.962, 0.832, 0.167], [2020.97, 0.654, 0.064], [2020.976, 0.612, 0.033], [2021.003, 0.774, 0.073], [2021.006, 0.518, 0.057], [2021.008, 0.611, 0.051],
           [2021.025, 0.657, 0.046], [2021.03, 0.664, 0.056], [2021.036, 0.609, 0.061], [2021.047, 0.637, 0.054], [2021.052, 0.555, 0.054], [2021.101, 0.619, 0.06], [2021.107, 0.692, 0.056], [2021.118, 0.545, 0.055],
           [2021.131, 0.783, 0.062], [2021.137, 0.886, 0.059], [2021.142, 0.676, 0.061], [2021.148, 0.639, 0.051], [2021.159, 0.553, 0.057], [2021.167, 0.51, 0.044], [2021.175, 1.199, 0.066], [2021.833, 3.394, 0.278],
           [2021.844, 3.182, 0.266], [2021.855, 2.004, 0.098], [2021.86, 2.158, 0.05], [2021.868, 1.832, 0.084], [2022.117, 0.889, 0.062], [2022.122, 0.638, 0.064], [2022.136, 1.002, 0.081], [2022.161, 0.989, 0.173],
           [2022.166, 1.349, 0.062], [2022.797, 1.171, 0.068], [2022.802, 1.631, 0.084], [2022.821, 2.176, 0.077], [2022.89, 2.944, 0.16], [2022.9, 1.423, 0.06], [2022.906, 0.752, 0.051], [2022.917, 0.865, 0.058],
           [2022.941, 1.405, 0.075], [2022.955, 0.956, 0.052], [2022.958, 0.936, 0.105], [2022.966, 1.622, 0.074], [2022.972, 1.559, 0.069], [2022.977, 1.141, 0.07], [2023.023, 0.966, 0.167], [2023.056, 0.327, 0.049],
           [2023.064, 0.343, 0.047], [2023.067, 0.364, 0.041], [2023.075, 0.319, 0.042], [2023.094, 0.256, 0.047], [2023.102, 0.273, 0.045], [2023.135, 0.339, 0.043], [2023.187, 0.26, 0.048], [2023.802, 1.425, 0.077],
           [2023.807, 1.992, 0.093], [2023.826, 0.521, 0.049], [2023.834, 0.572, 0.045], [2023.84, 1.179, 0.074], [2023.843, 0.89, 0.051], [2023.848, 0.877, 0.059], [2023.864, 1.344, 0.072], [2023.87, 1.824, 0.074],
           [2023.938, 0.637, 0.046], [2023.941, 0.667, 0.049], [2023.943, 0.379, 0.062], [2023.946, 0.489, 0.03], [2024.039, 0.428, 0.027], [2024.066, 0.484, 0.046], [2024.08, 1.134, 0.064], [2024.121, 1.676, 0.071],
           [2024.214, 0.48, 0.05], [2024.795, 0.24, 0.052], [2024.806, 0.189, 0.053], [2024.812, 0.144, 0.049], [2024.817, 0.159, 0.046], [2024.833, 0.126, 0.115], [2024.839, 0.168, 0.049], [2024.853, 0.199, 0.042],
           [2024.855, 0.249, 0.041], [2024.88, 0.211, 0.044], [2024.886, 0.322, 0.051], [2024.891, 0.092, 0.028], [2024.894, 0.23, 0.054], [2024.896, 0.185, 0.05], [2024.902, 0.089, 0.036], [2024.905, 0.174, 0.04],
           [2024.905, 0.174, 0.04], [2024.913, 0.208, 0.103], [2024.916, 0.16, 0.042], [2024.918, 0.541, 0.426], [2024.927, 0.196, 0.05], [2024.929, 0.223, 0.045], [2024.932, 0.232, 0.05], [2024.935, 0.227, 0.05],
           [2024.946, 0.226, 0.03], [2024.954, 0.169, 0.069], [2024.957, 0.096, 0.054], [2024.959, 0.368, 0.051], [2024.962, 0.213, 0.067], [2024.97, 0.324, 0.058], [2024.973, 0.308, 0.059], [2024.976, 0.307, 0.054],
           [2024.978, 0.446, 0.096], [2024.981, 0.942, 0.065], [2024.995, 0.257, 0.038], [2025, 0.148, 0.046], [2025.003, 0, 0.039], [2025.011, 0.169, 0.04], [2025.016, 0.137, 0.051], [2025.025, 0.241, 0.043],
           [2025.03, 0.227, 0.055], [2025.033, 0.264, 0.059], [2025.044, 0.206, 0.037], [2025.047, 0.198, 0.041], [2025.052, 0.222, 0.051], [2025.085, 0.283, 0.05], [2025.129, 0.443, 0.074], [2025.131, 0.218, 0.093],
           [2025.137, 0.233, 0.037], [2025.142, 0.312, 0.062], [2025.145, 0.276, 0.049], [2025.153, 0.137, 0.049], [2025.156, 0.117, 0.046], [2025.186, 0.231, 0.036], [2025.191, 0.23, 0.042], [2025.224, 0.172, 0.045],
           [2025.803, 0.393, 0.041], [2025.806, 0.638, 0.049], [2025.814, 1.303, 0.068], [2025.819, 1.6, 0.08], [2025.827, 1.243, 0.059], [2025.83, 1.004, 0.065], [2025.833, 1.675, 0.089], [2025.839, 1.74, 0.106],
           [2025.841, 1.787, 0.11], [2025.852, 1.153, 0.065], [2025.855, 1.613, 0.091], [2025.858, 1.266, 0.073], [2025.86, 1.104, 0.059], [2025.863, 1.72, 0.087], [2025.866, 1.674, 0.083], [2025.901, 1.758, 0.084],
           [2025.928, 1.365, 0.079], [2025.931, 1.583, 0.086], [2025.934, 1.389, 0.074], [2025.937, 1.194, 0.088], [2025.948, 1.366, 0.066], [2025.95, 1.62, 0.078], [2025.956, 1.035, 0.063], [2025.961, 1.194, 0.065],
           [2025.964, 1.16, 0.066], [2025.969, 0.989, 0.051], [2025.972, 1.288, 0.065], [2025.994, 0.676, 0.048], [2026.032, 0.419, 0.055], [2026.041, 0.382, 0.045], [2026.043, 0.474, 0.042], [2026.046, 0.5, 0.05],
           [2026.051, 0.369, 0.048], [2026.054, 0.352, 0.044], [2026.057, 0.31, 0.043], [2026.084, 0.57, 0.051], [2026.09, 0.918, 0.069], [2026.092, 0.889, 0.069], [2026.095, 0.732, 0.053], [2026.101, 0.466, 0.046],
           [2026.152, 0.453, 0.037], [2026.152, 0.453, 0.037], [2026.161, 0.65, 0.038], [2026.18, 0.537, 0.047], [2026.903, 0.476, 0.045], [2026.906, 0.487, 0.05], [2026.98, 0.349, 0.049], [2026.988, 0.374, 0.047]]
      - label: "WISE W1 3.4 um (hot dust)"
        style: points
        points:
          [[2010.243, 0.001, 0.004], [2010.768, -0.043, 0.003], [2014.246, -0.024, 0.004], [2014.777, -0.314, 0.003], [2015.233, -0.46, 0.003], [2015.765, -0.639, 0.002], [2016.215, -0.933, 0.002], [2016.766, -0.79, 0.002],
           [2017.208, -0.466, 0.003], [2017.77, -0.521, 0.003], [2018.194, -0.667, 0.002], [2018.768, -0.825, 0.002], [2019.195, -0.208, 0.003], [2019.765, -0.174, 0.003], [2020.196, -0.743, 0.002], [2020.766, -0.257, 0.003],
           [2021.5, -0.557, 0.06], [2022.5, -0.333, 0.051], [2023.95, -0.106, 0.052]]
      - label: "Ref1 control star W1"
        style: points
        points:
          [[2010.243, -0.018, 0.015], [2010.768, -0.03, 0.015], [2014.246, -0.004, 0.015], [2014.777, 0.002, 0.015], [2015.233, 0.007, 0.015], [2015.765, -0.027, 0.015], [2016.215, -0.005, 0.015], [2016.766, 0.001, 0.015],
           [2017.208, 0.002, 0.015], [2017.77, -0.001, 0.015], [2018.194, 0.013, 0.015], [2018.768, -0.008, 0.015], [2019.195, -0.008, 0.015], [2019.765, 0.005, 0.015], [2020.196, 0.001, 0.015], [2020.766, 0.001, 0.015],
           [2021.5, -0.015, 0.015], [2022.5, -0.017, 0.015], [2023.95, -0.015, 0.015]]
      - label: "WISE W2 4.6 um (hot dust)"
        style: points
        points:
          [[2010.243, 0, 0.009], [2010.768, -0.081, 0.007], [2014.246, -0.089, 0.009], [2014.777, -0.552, 0.007], [2015.233, -0.791, 0.005], [2015.765, -1.009, 0.004], [2016.215, -1.346, 0.003], [2016.766, -1.372, 0.003],
           [2017.208, -1.123, 0.004], [2017.77, -1.046, 0.005], [2018.194, -1.272, 0.004], [2018.768, -1.491, 0.003], [2019.195, -1.034, 0.004], [2019.765, -0.979, 0.005], [2020.196, -1.347, 0.004], [2020.766, -0.625, 0.006],
           [2021.5, -1.049, 0.06], [2022.5, -0.737, 0.054], [2023.95, -0.332, 0.052]]
reproduce:
  command: "python3 findings/code/vdbergh83-uxor-transitional-disk-seesaw/verify_vdbergh83_uxor.py"
  files:
    - path: findings/code/vdbergh83-uxor-transitional-disk-seesaw/verify_vdbergh83_uxor.py
      label: "Standalone verification, live public-archive fetcher (--fetch), blackbody/CMD fits, and figure generator"
    - path: findings/code/vdbergh83-uxor-transitional-disk-seesaw/seesaw_lightcurve.csv
      label: "Synchronized 2010-2026 optical and mid-IR Delta-mag light curve with Ref1 control star (chart data)"
    - path: findings/code/vdbergh83-uxor-transitional-disk-seesaw/midir_untimely_unwise.csv
      label: "32-epoch NERSC unTimely (2010-2020) and differential unWISE neo8-neo11 (2021-2024) target and control photometry"
    - path: findings/code/vdbergh83-uxor-transitional-disk-seesaw/optical_ztf_gaia_skymapper.csv
      label: "Multi-survey optical light curve (109 Gaia DR4 transits, 32 SkyMapper DR4 epochs, 392 corrected ALeRCE ZTF detections)"
    - path: findings/code/vdbergh83-uxor-transitional-disk-seesaw/ztf_cmd_same_night.csv
      label: "128 same-night ZTF (g, r, g-r) pairs for circumstellar grain-size slope analysis"
    - path: findings/code/vdbergh83-uxor-transitional-disk-seesaw/sed_quiescent_vs_outburst.csv
      label: "Broadband quiescent (2010) and hot-dust outburst (2016.21, 2018.77) SED measurements"
  repo: null
  data_inputs: "ESA Gaia DR4 (gaia_source, vari_summary, vari_classifier_result, 109-transit epoch photometry) and DR3; ALeRCE ZTF alert photometry (ZTF19aaakemc, 394 detections); SkyMapper DR4 TAP photometry and FITS frames (object 33180500); NERSC unTimely 32-epoch catalogs and unWISE neo7-neo11 coadds (tile 0997m273); AllWISE, CatWISE2020, and 2MASS via VizieR."
credit:
  observed_by: "ESA Gaia; Zwicky Transient Facility (ZTF / ALeRCE); SkyMapper Southern Survey (DR4); NASA WISE and NEOWISE (unTimely / unWISE); 2MASS"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "Gaia DR4 / ZTF / SkyMapper DR4 / WISE / NEOWISE"
  release: "Gaia DR4; ALeRCE ZTF (2019-2026); SkyMapper DR4; NERSC unTimely (2010-2020) & unWISE neo11 (2021-2024)"
  usage_rules: "Public ESA Gaia Archive, ALeRCE/ZTF, SkyMapper NCI TAP, NERSC unWISE/unTimely, and CDS VizieR archive data."
known_check:
  date: "2026-12-29"
  sources:
    - "Unfiltered 26,000-catalog VizieR cone search, SIMBAD, NED, and AAVSO VSX"
    - "ASAS-SN Variable Stars, Gaia Science Alerts, and Chen et al. (2020) ZTF-V"
    - "Gaia DR2 (I/345/lpv, I/345/varres), Mowlavi et al. (2021, A&A 648, A44), Gaia DR3 (I/356/qsocand, I/361/lenscand), and Gaia DR4 vari_classifier_result"
    - "Open-cluster and YSO catalogs (Cantat-Gaudin et al. 2018, 2020; Marton et al. 2016, 2019; Kallimanis et al. 2026)"
    - "ALeRCE ZTF broker, OpenAlex, arXiv, and Skydex existing findings"
  result: "Previously cataloged as a member of open cluster vdBergh_83 by Cantat-Gaudin et al. (2018, A&A 618, A93; 2020, A&A 633, A99 & 640, A1) and Kallimanis et al. (2026, A&A 713, A82, ClDetRate = 0.86), with marginal YSO probability below the 0.90 high-confidence cut in Marton et al. (2019, MNRAS 487, 2522; LY = 0.7186, SY = 0.6672; absent from Marton et al. 2016) and an automated AllWISE entry in NED (WISEA J063908.25-271032.1). Prior variability pipelines misclassified it as an LPV/Mira in Gaia DR2 (I/345/lpv, I/345/varres) and Mowlavi et al. (2021, A&A 648, A44, Table D.1, AmpG = 0.95, LPV = 1) and as a quasar in Gaia DR3 (I/356/qsocand, I/361/lenscand; QSO p = 0.999). Automated classifiers report YSO tags in ALeRCE (ZTF19aaakemc, p = 0.87-0.93) and Gaia DR4 vari_classifier_result (prob_yso = 0.523, in_vari_yso = False). Zero entries exist in AAVSO VSX, ASAS-SN Variables, Gaia Science Alerts, Chen et al. (2020) ZTF-V, Skydex, or published literature identifying this star as an extreme transitional-disk UXor seesaw variable."
reported_to: "not yet"
---

## Plain-language summary
A 6.3-million-year-old star in open cluster vdBergh 83 dimmed by up to 99% in visible light for 5.5 years (2014.8 to August 2020) while brightening sharply in the mid-infrared. This anti-correlated "seesaw" traces large processed dust grains entering a cleared inner disk cavity, eclipsing the star and glowing at 770 to 1,030 K before cooling in lockstep with the optical recovery.

## Introduction
Extreme multi-year UX Orionis (UXor) occultations paired with anti-correlated mid-IR brightening directly probe inner-disk dust walls in evolving protoplanetary disks. Gaia DR4 2919882251457757184 (ZTF19aaakemc, SkyMapper DR4 33180500, AllWISE J063908.25-271032.1, TIC 172366851) is a K7/M0 pre-main-sequence member of the 6.3 Myr cluster vdBergh 83 (d = 878-923 pc; Gaia DR4 Plx = 1.0828 +/- 0.0630 mas raw, 1.139 mas ZP-corrected, RUWE = 0.995, R_* = 1.5-1.7 R_sun, A_V = 0.17-0.22 mag), confirmed by Cantat-Gaudin et al. (2018, 2020) and Kallimanis et al. (2026, ClDetRate = 0.86), with marginal YSO scores below the 0.90 cut in Marton et al. (2019; LY = 0.7186, SY = 0.6672; absent from Marton et al. 2016). Prior pipelines misclassified it as a Mira/LPV (Gaia DR2 I/345/lpv, I/345/varres; Mowlavi et al. 2021, Table D.1, AmpG = 0.95, LPV = 1) or a quasar (Gaia DR3 I/356/qsocand, I/361/lenscand, p_QSO = 0.999), while automated tags in ALeRCE (p_YSO = 0.87-0.93) and Gaia DR4 vari_classifier_result (prob_yso = 0.523, in_vari_yso = False) never linked its optical occultations to its mid-IR transitional-disk eruption.

## Methods
We compiled 16-year photometry (2010 to 2026) from ESA Gaia DR4 (109-transit epoch photometry and vari_summary), SkyMapper DR4 TAP and FITS differential photometry (object 33180500), ALeRCE ZTF (394 detections; 200 r and 192 g corrected), 2MASS, AllWISE, CatWISE2020, 32 NERSC unTimely epochs (2010-2020, tile 0997m273), and differential NERSC unWISE coadd slices (neo8-neo7, neo9-neo8, neo11-neo9 for 2021-2024). Stability and isolation were audited via CatWISE2020 and four steady comparison stars (Ref1 at 158", W1 = 12.81 mag, 16-epoch unTimely RMS = 0.012 mag in W1 and 0.028 mag in W2). Grain reddening was fit across 128 same-night ZTF (g, r) pairs (|dt| <= 0.5 d), and mid-IR excesses above the 2010 baseline were fit with two-band Planck blackbody curves.

## Results
| Epoch | Optical State | Mid-IR W1 / W2 (mag) | Interpretation |
|---|---|---|---|
| 2010.2 to 2014.2 | Quiescent baseline | 12.79 / 12.56 (AllWISE, unTimely) | Cleared cavity ((K-W1)0 = 0.12-0.14); outer disk (W2-W3)0 = +3.09 |
| 2014.8 to 2016.2 | Fade onset (G -> 20.16) | W1 peak 11.860 (-0.933) | Inner hot dust ignites: T_dust ~ 1026 K, L_dust ~ 22-23% L_* |
| 2018.2 to 2020.2 | Deep fade (r = 20.90; di +3.385) | W2 peak 11.065 (-1.491) | Cooler dust wall: T_dust = 767-823 K, L_dust = 24-25% L_* |
| Aug to Oct 2020 | Optical recovery (i = 15.79, r = 16.43) | Sharp cooling: 12.54 / 11.93 | Synchronized screen clearance and dust cooling (2020.77) |
| 2021 to late 2025 | Recurrent dips (2021, 2022, 2023, 2025) | neo8 12.24 / 11.51 -> neo11 12.69 / 12.22 | Secondary 2021 seesaw eruption, then cooling to quiescence |

During 2014.8 to August 2020, Gaia DR4 spans G = 16.403 to 20.159 (Delta G = 3.756 mag, median 19.105), SkyMapper DR4 FITS differential photometry measures Delta g = +3.59 to +3.84 mag and Delta i = +2.76 to +3.385 mag, and ZTF spans r = 15.96 to 20.90 (Delta r = +4.94 mag), recovering in August 2020 before recurrent dips in 2021 (r = 19.35), 2022 (18.90), 2023 (17.95), and late 2025 (17.75). Same-night ZTF pairs (N = 128) give d(g-r)/dr = +0.240 +/- 0.018 (r = +0.757, p = 5.3e-25), 7.6 sigma flatter than ISM Rv = 3.1 (+0.38), diagnosing large circumstellar grains (Rv ~ 4.5-5.5). Quiescent 2010 photometry is nearly photospheric through W2 ((K-W1)0 = 0.12-0.14, (W1-W2)0 = 0.20-0.21) with a massive outer transitional disk ((W2-W3)0 = +3.09, (W3-W4)0 = +2.56, L_IR/L_* >= 11-30%). Synchronized with the 2014.8 optical fade, unTimely W1/W2 surged -0.933 and -1.491 mag (75x and 54x Ref1 RMS), dropped sharply at 2020.77 upon optical recovery, re-brightened during the 2021 dip (neo8), and cooled to 12.68-12.69 / 12.22-12.25 in neo11 (2023-2024).

![Gaia DR4 2919882251457757184 transitional-disk UXor seesaw diagnostics](findings/assets/vdbergh83-uxor-transitional-disk-seesaw/seesaw_diagnostics.png)

## Discussion
CatWISE2020 confirms clean isolation (nearest neighbor 8.0" away, 50-80x fainter), and Gaia DR4 cluster astrometry (RUWE = 0.995) refutes the DR2 Mira/LPV and DR3 QSO misclassifications. An unfiltered 26,000-catalog VizieR search plus AAVSO VSX, ASAS-SN Variables, Gaia Science Alerts, Chen et al. (2020) ZTF-V, OpenAlex, arXiv, and Skydex reveal zero prior reports of this transitional-disk UXor seesaw. Broad-band photometry alone cannot separate a warped dusty inner wall from a dusty disk wind or impact plume inside the cavity, and ZTF same-night pairs omit the deepest r > 18.5 epochs where g falls below detection; optical/NIR spectroscopy (H-alpha, Ca II, silicate/CO bands) and ALMA imaging will decisively resolve the inner cavity and accretion geometry.
