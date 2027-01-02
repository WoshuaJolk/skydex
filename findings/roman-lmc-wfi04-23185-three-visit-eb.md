---
id: roman-lmc-wfi04-23185-three-visit-eb
name: "Roman J052248.99-692033.1 (WFI04-23185): eclipsing binary candidate toward the LMC"
short_description: "An earlier eclipse narrows the possible orbits of a binary candidate toward the Large Magellanic Cloud"
claim: "An eclipse in Roman Program 1006 on 2026-11-10 predates the two already listed for the eclipsing-binary candidate Roman J052248.99-692033.1. Eclipses repeating every 2.5463 ± 0.0006 d, or every half of that, fit all three. This suggests an orbital period of 2.546 d, or 5.093 d if two near-twin stars take turns."
claim_type: precovery
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Detached binary stars
  - Large Magellanic Cloud
moving: false

discoverer: "bingbangboom-lab (@bingbangboom-lab)"
github: [bingbangboom-lab]
discovered_date: "2027-01-01"

viewer: data-plot

images:
  cutout: "findings/assets/roman-lmc-wfi04-23185-three-visit-eb/cutout.webp"
  cutout_label: "Roman WFI F146, 2026-11-30, outside eclipse"
  crosshair: true
  fov_arcsec: 5.0

coords:
  ra_deg: 80.70414183
  dec_deg: -69.34254627
  epoch_mjd: 61374.74

identifiers:
  - "Roman J052248.99-692033.1"
  - "WFI04-23185"
  - "Gaia DR4 4658083867370846080"
  - "OGLE-III LMC161.7.11360"
  - "RLMC-0053"
  - "R1018_WFI04_024246"

summary_rows:
  - label: "Eclipse recurrence"
    value: "2.5463 d or half that"
    dim: "±0.0006 d"
  - label: "Inferred orbital period"
    value: "2.546 or 5.093 d"
    dim: "depends on the model"
  - label: "Eclipse depth (F146)"
    value: "31.2%"
    dim: "±0.3%"
  - label: "Eclipse duration"
    value: "6.61 h"
    dim: "±0.09 h, symmetric shape assumed"
  - label: "Gaia DR4 brightness"
    value: "G = 20.92"

viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-lmc-wfi04-23185-three-visit-eb/chart_data.csv", "x": "hours_from_mid_eclipse", "y": ["pid1006", "visit1", "visit2"], "line": ["model_rel_flux"]}
    mode: "scatter"
    x_label: "Hours from mid-eclipse"
    y_label: "Relative brightness"
    series:
      - label: "Nov 10 (Program 1006, several filters)"
        style: points
        points:
          [[2.193, 0.9891], [2.593, 0.9569], [2.66, 0.9596], [-3.58, 1.0128], [-3.183, 1.0018], [-3.116, 0.9964], [0.565, 0.7361], [0.942, 0.7107],
           [1.476, 0.778], [-2.12, 0.8779], [-1.724, 0.8618], [-1.659, 0.8475], [-0.956, 0.7609], [-0.558, 0.7468], [0.072, 0.6409]]
      - label: "Nov 17 ingress (Program 1018, fitted min Nov 18)"
        style: points
        points:
          [[-7.995, 1.0072], [-7.963, 1.0131], [-7.932, 0.9968], [-7.899, 0.9863], [-7.868, 1.0149], [-7.836, 1.0112], [-7.804, 0.9925], [-7.772, 1.0055],
           [-7.741, 0.9716], [-7.709, 1.0107], [-7.677, 1.0037], [-7.645, 1.01], [-7.614, 1.0026], [-7.582, 1.0113], [-7.519, 1.013], [-7.486, 1.0162],
           [-7.455, 1.0044], [-7.423, 1.0129], [-7.391, 0.9946], [-7.359, 0.9953], [-7.328, 0.9962], [-7.296, 1.0197], [-7.264, 0.9984], [-7.232, 1.0041],
           [-7.2, 0.9929], [-7.168, 1.0011], [-7.136, 0.997], [-7.104, 1.0061], [-7.072, 0.9969], [-7.04, 1.0107], [-7.008, 0.9838], [-6.976, 1.0147],
           [-6.944, 1.0139], [-6.913, 1.0002], [-6.881, 1.0071], [-6.85, 1.006], [-6.818, 0.9933], [-6.786, 0.9981], [-6.755, 1.0133], [-6.722, 0.9997],
           [-6.691, 0.9987], [-6.658, 1], [-6.627, 0.9917], [-6.594, 0.9933], [-6.563, 0.9983], [-6.531, 0.9977], [-6.5, 1.0041], [-6.468, 0.989],
           [-6.435, 0.9981], [-6.403, 1.005], [-6.372, 0.9986], [-6.34, 0.9975], [-6.309, 1.0198], [-6.277, 1.0021], [-6.244, 0.9996], [-6.213, 1.0106],
           [-6.181, 1.0117], [-6.15, 0.9983], [-6.118, 0.9912], [-6.086, 1.004], [-6.053, 1.0178], [-6.021, 1.023], [-5.989, 1.0089], [-5.958, 0.9918],
           [-5.925, 1.0031], [-5.893, 0.9987], [-5.86, 1.001], [-5.829, 1.0208], [-5.796, 1.0025], [-5.732, 1.0071], [-5.701, 0.9926], [-5.668, 1.0004],
           [-5.637, 1.0108], [-5.605, 0.9935], [-5.573, 0.9929], [-5.54, 1.0046], [-5.508, 0.9955], [-5.475, 0.9867], [-5.444, 0.9966], [-5.411, 0.9981],
           [-5.379, 0.9974], [-5.347, 0.9961], [-5.315, 1.002], [-5.282, 1.0137], [-5.25, 1.0139], [-5.217, 1.0005], [-5.185, 0.9965], [-5.153, 0.9942],
           [-5.121, 1.0129], [-5.089, 0.9954], [-5.056, 0.9889], [-5.023, 0.9928], [-4.99, 1.0126], [-4.959, 0.9969], [-4.926, 0.9951], [-4.894, 0.9859],
           [-4.862, 0.9959], [-4.831, 0.9921], [-4.798, 0.9981], [-4.766, 0.9983], [-4.734, 0.9941], [-4.703, 0.9994], [-4.671, 1.0077], [-4.64, 0.99],
           [-4.608, 1.0078], [-4.576, 1.0022], [-4.545, 1], [-4.513, 1.0112], [-4.481, 1.0081], [-4.448, 1.0001], [-4.416, 0.9977], [-4.384, 1.0043],
           [-4.352, 1.0023], [-4.319, 0.9885], [-4.287, 1.0122], [-4.255, 1.0077], [-4.223, 0.9975], [-4.191, 0.9828], [-4.158, 1.0077], [-4.127, 0.997],
           [-4.095, 1.0066], [-4.062, 1.007], [-4.03, 0.9914], [-3.998, 0.9685], [-3.965, 1.018], [-3.934, 1.0124], [-3.902, 0.9926], [-3.87, 1.0174],
           [-3.839, 1], [-3.806, 1.0083], [-3.775, 0.993], [-3.743, 0.9935], [-3.711, 0.9921], [-3.678, 0.9892], [-3.646, 1.0138], [-3.614, 0.9922],
           [-3.583, 0.987], [-3.55, 0.983], [-3.518, 0.9908], [-3.486, 0.9831], [-3.454, 0.9801], [-3.421, 0.986], [-3.39, 0.9934], [-3.359, 0.972],
           [-3.327, 0.979], [-3.296, 0.9675], [-3.264, 0.9833], [-3.233, 0.9698], [-3.199, 0.9677], [-3.167, 0.9574], [-3.135, 0.9753], [-3.104, 0.9562],
           [-3.072, 0.972], [-3.041, 0.9535], [-3.01, 0.9527], [-2.978, 0.9595], [-2.947, 0.9479], [-2.914, 0.9373], [-2.881, 0.9475], [-2.849, 0.9396],
           [-2.817, 0.9466], [-2.785, 0.9418], [-2.754, 0.9431], [-2.721, 0.9235], [-2.689, 0.9241], [-2.657, 0.9147], [-2.625, 0.9265], [-2.593, 0.9153],
           [-2.561, 0.9176], [-2.529, 0.91], [-2.496, 0.9164], [-2.464, 0.898], [-2.398, 0.9096], [-2.365, 0.8909], [-2.334, 0.8888], [-2.302, 0.8923],
           [-2.27, 0.8785], [-2.237, 0.8804], [-2.206, 0.8672], [-2.174, 0.8675], [-2.143, 0.8758], [-2.11, 0.88], [-2.079, 0.8598], [-2.046, 0.8636],
           [-2.015, 0.8559], [-1.98, 0.8584], [-1.949, 0.8509], [-1.915, 0.8456], [-1.882, 0.8449], [-1.851, 0.8304], [-1.819, 0.8506], [-1.787, 0.8219],
           [-1.754, 0.8338], [-1.722, 0.8296], [-1.688, 0.8278], [-1.656, 0.8192], [-1.624, 0.807], [-1.592, 0.8148], [-1.56, 0.8028], [-1.529, 0.8016],
           [-1.497, 0.7958], [-1.466, 0.8028], [-1.432, 0.7963], [-1.401, 0.7887], [-1.369, 0.8033], [-1.337, 0.7818], [-1.305, 0.7849], [-1.271, 0.7637],
           [-1.239, 0.7798]]
      - label: "Nov 30 (Program 1018, F146)"
        style: points
        points:
          [[-8, 1.0131], [-7.966, 1.0118], [-7.933, 0.9934], [-7.897, 0.9942], [-7.864, 1.0121], [-7.832, 0.9887], [-7.798, 0.9994], [-7.767, 0.9946],
           [-7.736, 0.9951], [-7.702, 1], [-7.67, 0.9968], [-7.638, 1.0079], [-7.603, 0.9995], [-7.571, 1.0111], [-7.54, 0.9964], [-7.507, 1.0026],
           [-7.475, 1.0066], [-7.442, 1.0036], [-7.41, 1.0037], [-7.379, 0.9968], [-7.346, 1.0015], [-7.314, 0.9941], [-7.281, 0.9981], [-7.25, 1.0072],
           [-7.215, 0.9934], [-7.184, 1.0137], [-7.152, 1.0233], [-7.12, 0.9951], [-7.089, 0.9974], [-7.056, 1.0086], [-7.02, 1.0163], [-6.987, 0.9825],
           [-6.954, 0.9993], [-6.921, 0.9877], [-6.89, 0.9987], [-6.857, 1.0016], [-6.823, 0.9875], [-6.789, 1.0005], [-6.758, 0.99], [-6.723, 1.011],
           [-6.691, 0.9967], [-6.659, 1.0044], [-6.624, 1.0072], [-6.593, 0.9948], [-6.56, 0.9877], [-6.527, 1.0045], [-6.495, 1.0011], [-6.463, 1.0193],
           [-6.431, 1.0205], [-6.399, 1.0003], [-6.368, 0.9933], [-6.331, 1.003], [-6.298, 0.9866], [-6.266, 1.0167], [-6.232, 1.0054], [-6.198, 1.0038],
           [-6.166, 0.9948], [-6.127, 1.0051], [-6.096, 1], [-6.063, 0.9994], [-6.032, 0.9891], [-6, 1.0132], [-5.967, 0.9856], [-5.935, 0.9974],
           [-5.902, 1.0018], [-5.87, 1.0024], [-5.835, 0.9909], [-5.802, 0.9924], [-5.769, 0.9942], [-5.737, 0.9951], [-5.704, 0.9882], [-5.672, 0.996],
           [-5.64, 1.0044], [-5.608, 0.9936], [-5.576, 1.0005], [-5.545, 1.0152], [-5.512, 0.9822], [-5.481, 0.9992], [-5.445, 0.9957], [-5.413, 0.9962],
           [-5.381, 0.982], [-5.348, 0.9911], [-5.317, 0.9855], [-5.284, 1.0032], [-5.25, 1.0049], [-5.216, 0.9957], [-5.184, 0.9929], [-5.152, 1.0012],
           [-5.121, 0.9959], [-5.089, 1.0077], [-5.056, 1.0052], [-5.025, 1.0071], [-4.993, 1.0003], [-4.961, 1.0063], [-4.929, 0.992], [-4.897, 1.0015],
           [-4.861, 1.0087], [-4.83, 0.9799], [-4.798, 0.9925], [-4.762, 1.0097], [-4.731, 0.9932], [-4.698, 1.0081], [-4.663, 0.9891], [-4.631, 0.9873],
           [-4.598, 0.9916], [-4.561, 0.9994], [-4.53, 0.998], [-4.494, 1.003], [-4.458, 1.0034], [-4.426, 0.9979], [-4.393, 0.9941], [-4.357, 1.0225],
           [-4.322, 1.0074], [-4.291, 1.0002], [-4.259, 1.0096], [-4.226, 0.9986], [-4.194, 1.0001], [-4.161, 0.9885], [-4.126, 0.9947], [-4.095, 0.9741],
           [-4.062, 0.9817], [-4.03, 0.997], [-3.998, 1.0002], [-3.965, 0.9857], [-3.93, 1.0116], [-3.899, 0.9921], [-3.866, 0.9989], [-3.835, 1.0076],
           [-3.803, 0.9915], [-3.771, 0.9968], [-3.736, 1.0055], [-3.704, 0.9992], [-3.671, 1.0044], [-3.639, 1.0034], [-3.607, 1.0049], [-3.575, 0.9939],
           [-3.542, 0.9865], [-3.511, 0.9968], [-3.478, 0.9921], [-3.444, 0.9814], [-3.41, 0.9927], [-3.377, 0.9809], [-3.345, 0.9725], [-3.313, 0.9768],
           [-3.282, 0.9728], [-3.249, 0.9692], [-3.217, 0.9772], [-3.185, 0.9542], [-3.148, 0.9799], [-3.115, 0.9647], [-3.083, 0.9671], [-3.051, 0.9645],
           [-3.019, 0.9554], [-2.986, 0.9497], [-2.952, 0.9543], [-2.918, 0.9573], [-2.887, 0.9505], [-2.855, 0.9372], [-2.823, 0.9596], [-2.791, 0.9274],
           [-2.759, 0.9438], [-2.727, 0.9272], [-2.692, 0.9306], [-2.657, 0.9245], [-2.625, 0.929], [-2.593, 0.9024], [-2.562, 0.9112], [-2.53, 0.9201],
           [-2.498, 0.9109], [-2.463, 0.9095], [-2.431, 0.9061], [-2.399, 0.8987], [-2.367, 0.9007], [-2.335, 0.8906], [-2.304, 0.8954], [-2.272, 0.8801],
           [-2.239, 0.8834], [-2.207, 0.8671], [-2.17, 0.8688], [-2.138, 0.8778], [-2.105, 0.8723], [-2.074, 0.8665], [-2.041, 0.8568], [-2.007, 0.8643],
           [-1.971, 0.8625], [-1.939, 0.8415], [-1.908, 0.8478], [-1.876, 0.8343], [-1.843, 0.8401], [-1.812, 0.8351], [-1.779, 0.8256], [-1.747, 0.8347],
           [-1.714, 0.8224], [-1.68, 0.8201], [-1.647, 0.8122], [-1.615, 0.7994], [-1.58, 0.8091], [-1.549, 0.8066], [-1.517, 0.8053], [-1.484, 0.79],
           [-1.452, 0.8055], [-1.42, 0.7889], [-1.387, 0.7741], [-1.354, 0.7987], [-1.322, 0.7863], [-1.287, 0.7696], [-1.255, 0.7693], [-1.222, 0.7765],
           [-1.188, 0.7689], [-1.155, 0.7705], [-1.123, 0.766], [-1.091, 0.7596], [-1.06, 0.7464], [-1.028, 0.7434], [-0.995, 0.7547], [-0.963, 0.7407],
           [-0.93, 0.7416], [-0.898, 0.7399], [-0.866, 0.7452], [-0.832, 0.7417], [-0.797, 0.7239], [-0.766, 0.7242], [-0.734, 0.7238], [-0.696, 0.724],
           [-0.665, 0.7319], [-0.633, 0.7099], [-0.596, 0.7114], [-0.564, 0.7186], [-0.531, 0.7007], [-0.499, 0.7049], [-0.467, 0.723], [-0.435, 0.7054],
           [-0.402, 0.7013], [-0.37, 0.6992], [-0.337, 0.7014], [-0.302, 0.7087], [-0.269, 0.6932], [-0.235, 0.6922], [-0.198, 0.7], [-0.166, 0.6971],
           [-0.135, 0.7115], [-0.1, 0.6919], [-0.068, 0.6991], [-0.036, 0.7107], [-0.001, 0.6881], [0.032, 0.7013], [0.065, 0.7091], [0.096, 0.7103],
           [0.129, 0.6996], [0.161, 0.7009], [0.196, 0.7035], [0.228, 0.6911], [0.259, 0.7137], [0.292, 0.7032], [0.323, 0.7038], [0.355, 0.709],
           [0.39, 0.7191], [0.422, 0.6918], [0.455, 0.7123], [0.486, 0.7019], [0.518, 0.7118], [0.55, 0.7128], [0.583, 0.7134], [0.615, 0.7203],
           [0.647, 0.7218], [0.679, 0.7145], [0.711, 0.7224], [0.743, 0.7208], [0.778, 0.7355], [0.812, 0.7285], [0.845, 0.7319], [0.876, 0.7404],
           [0.91, 0.7342], [0.941, 0.7321], [0.976, 0.7331], [1.007, 0.7414], [1.04, 0.7431], [1.075, 0.7469], [1.107, 0.7594], [1.139, 0.7553],
           [1.171, 0.7678], [1.202, 0.757], [1.237, 0.7811], [1.268, 0.7687], [1.301, 0.7661], [1.332, 0.7811], [1.365, 0.7855], [1.397, 0.7935],
           [1.429, 0.7931], [1.462, 0.7782], [1.495, 0.7949], [1.528, 0.8015], [1.563, 0.8084], [1.596, 0.8124], [1.627, 0.8176], [1.66, 0.8201],
           [1.692, 0.8141], [1.724, 0.8156], [1.756, 0.829], [1.79, 0.8253], [1.822, 0.8352], [1.854, 0.8412], [1.886, 0.8445], [1.918, 0.8375],
           [1.95, 0.8371], [1.983, 0.8538], [2.015, 0.8438], [2.047, 0.8559], [2.079, 0.8712], [2.112, 0.8537], [2.146, 0.8666], [2.178, 0.8731],
           [2.21, 0.8663], [2.241, 0.8864], [2.274, 0.8918], [2.307, 0.8814], [2.342, 0.8927], [2.375, 0.8885], [2.407, 0.9018], [2.44, 0.9073],
           [2.471, 0.9145], [2.504, 0.908], [2.537, 0.9183], [2.568, 0.9153], [2.601, 0.9185], [2.633, 0.9118], [2.665, 0.9188], [2.697, 0.943]]
      - label: "Eclipse model"
        style: line
        points:
          [[-8, 1], [-3.35, 1], [-3.3, 0.9995], [-3.05, 0.9688], [-2.8, 0.939], [-2.55, 0.91], [-2.3, 0.8818], [-2.05, 0.8546],
           [-1.85, 0.8335], [-1.6, 0.8082], [-1.4, 0.7889], [-1.2, 0.7703], [-1, 0.7527], [-0.8, 0.7362], [-0.7, 0.7284], [-0.6, 0.7209],
           [-0.5, 0.7139], [-0.4, 0.7072], [-0.25, 0.6982], [-0.15, 0.6931], [-0.1, 0.6908], [-0.05, 0.689], [0, 0.6877], [0.05, 0.689],
           [0.1, 0.6908], [0.15, 0.6931], [0.25, 0.6982], [0.4, 0.7072], [0.5, 0.7139], [0.6, 0.7209], [0.7, 0.7284], [0.8, 0.7362],
           [1, 0.7527], [1.2, 0.7703], [1.4, 0.7889], [1.6, 0.8082], [1.85, 0.8335], [2.05, 0.8546], [2.3, 0.8818], [2.55, 0.91],
           [2.8, 0.939], [3.05, 0.9688], [3.3, 0.9995], [3.35, 1], [8, 1]]
reproduce:
  command: "python3 -I findings/code/roman-lmc-wfi04-23185-three-visit-eb/analyze.py"
  files:
    - path: findings/code/roman-lmc-wfi04-23185-three-visit-eb/chart_data.csv
      label: The numbers in the chart
    - path: findings/code/roman-lmc-wfi04-23185-three-visit-eb/analyze.py
      label: "Repeats the fits and controls from the attached tables and checks them against measurements.json"
    - path: findings/code/roman-lmc-wfi04-23185-three-visit-eb/lightcurves_p1006_p1008_p1018.csv
      label: "Archive-extracted target and control light curves (BJD_TDB) with source file, fit flag and rejection reason"
    - path: findings/code/roman-lmc-wfi04-23185-three-visit-eb/multiband_sed_p1006.csv
      label: "Median out-of-eclipse brightness in eight filters"
    - path: findings/code/roman-lmc-wfi04-23185-three-visit-eb/l2_pixels_p1018.csv
      label: "Level-2 pixels around the target, Program 1018"
    - path: findings/code/roman-lmc-wfi04-23185-three-visit-eb/l2_pixels_p1006.csv
      label: "Level-2 pixels around the target, Program 1006"
    - path: findings/code/roman-lmc-wfi04-23185-three-visit-eb/l2_frames.csv
      label: "Target position and orientation in those exposures"
    - path: findings/code/roman-lmc-wfi04-23185-three-visit-eb/measurements.json
      label: "All results, including the recurrence and sensitivity tests"
    - path: findings/code/roman-lmc-wfi04-23185-three-visit-eb/archive_provenance.json
      label: "Archive files, selection rules, comparison stars and timing"
  repo: null
  data_inputs: "The attached tables were extracted from the public Roman WFI commissioning archive at MAST/STScI: Level-4 single-exposure source catalogues and calibrated Level-2 images of Programs 1006, 1008 and 1018. The script starts from these tables, not from the archive; archive_provenance.json lists the exact files and selection rules. Times: BJD_TDB with the barycentric correction for the center of the Earth (Roman at L2 differs by at most about 5 s, 6e-5 d). Program 1006 times are time_first + 33.2 s, half of the 66.4 s exposure; F146 exposures in that program last 60.1 s (half is 30.04 s), so those times are about 3.2 s late. Both offsets are small against the 25 to 436 s errors of the eclipse times."

credit:
  observed_by: "NASA/STScI Nancy Grace Roman Space Telescope commissioning team (Programs 1006, 1008 and 1018)"
  measured_by: "bingbangboom-lab (@bingbangboom-lab)"
  found_by: "bingbangboom-lab (@bingbangboom-lab)"

data:
  survey: "Nancy Grace Roman Space Telescope WFI"
  release: "MAST/STScI public commissioning archive (Programs 1006, 1008 and 1018)"
  usage_rules: "Public, non-embargoed NASA/STScI archive data."

known_check:
  date: "2027-01-01"
  sources:
    - "scope-ml/roman (GitHub, eyelabels/m_eye_labels.csv, 2026-12-11)"
    - "vishnu597/roman-wfi-lmc-timeseries-variables (Hugging Face, CC0)"
    - "nichher/roman-lmc-eclipses (Zenodo 10.5281/zenodo.25522370, 2026-12-22)"
    - "OGLE-IV eclipsing binaries, VSX (12,202 entries in the field), Gaia DR4 variability and Skydex (4,290+ findings)"
    - "SIMBAD (Cape Town mirror, 5 arcsec)"
  result: "Three public lists already contain the two Program 1018 dips, none with an orbital period: scope-ml/roman (Roman-J052248.99-692033.1, class EA, period 'none'), vishnu597 (R1018_WFI04_024246, eclipse_candidate, automatic Lomb-Scargle peak at 1.5 d) and nichher (RLMC-0053, in the supplementary list of stars that failed a shape cut its authors call too strict). No match in OGLE-IV eclipsing binaries, VSX, Gaia DR4 variability or Skydex. On 2027-01-01 the main SIMBAD TAP service returned HTTP 404 and the Harvard mirror timed out, which we do not count as a non-match; the Cape Town mirror answered and lists nothing within 5 arcsec. The star itself is Gaia DR4 4658083867370846080 (0.037 arcsec, G = 20.924) and OGLE-III LMC161.7.11360 (V = 20.651, I = 20.233)."

reported_to: "not yet"
---

## Plain-language summary
Two stars toward the Large Magellanic Cloud, a small galaxy next to our own, appear to pass in front of each other and block almost a third of their combined light for nearly seven hours. We found an earlier eclipse in Roman test images, and the three together suggest an orbit of about two and a half days, or twice that.

## Introduction
Eclipsing binaries give direct stellar sizes and distances, but only once the period is known. Three public lists (`scope-ml/roman`, `vishnu597` and `nichher`, entry RLMC-0053) had already found this star's two dips in Program 1018, without an orbital period.

## Methods
In Program 1006 we measured 8 exposures in each of five filters, evenly spaced in time order, against about 30 nearby stars. We left out 2 of the 40: one without comparison stars, and one F087 exposure (2026-11-09 23:07:09 UTC) at 0.655 of normal brightness. The raw flux rises from 11,303 to 20,118 nJy in the next exposure two minutes later, too fast for an eclipse lasting hours. We fitted the eclipse shape to the 2026-11-30 minimum, timed the other two with that shape, and tested every spacing between eclipses from 0.509 to 20.370 d against the dips and the flat stretches. A control star and Level-2 pixels were checked too.

## Results
The eclipse is 31.2 ± 0.3% deep and lasts 6.61 ± 0.09 h. With its depth left free, the Program 1006 eclipse is 29.7 ± 1.9% deep.

| Eclipse | Mid-time (BJD_TDB) | Coverage |
|---|---|---|
| Program 1006, 2026-11-10 | 2461354.8762 ± 0.0050 | 14 exposures, 5 filters |
| Program 1018, 2026-11-17 ingress (fitted minimum Nov 18) | 2461362.5156 ± 0.0008 | ends 1.24 h before the minimum |
| Program 1018, 2026-11-30 | 2461375.2464 ± 0.0003 | minimum and partial egress, to +2.70 h |

The gaps are in the ratio 3 to 5 (3.000 and 5.000 cycles). Only recurrences of 2.546 d and half that (1.273 d) fit; the next best, which miss the Program 1006 eclipse, are at Δχ² = 318. With the rejected F087 exposure put back and the scatter raised to match, the same two win by Δχ² = 108. The 1.5 d Lomb–Scargle peak is excluded as a recurrence.

In the middle of the Program 1006 eclipse (±2.2 h, 6 exposures) the control star stayed at 1.01–1.09 of its normal level. Over the whole eclipse (10 exposures) its range is 0.946–1.09. In Program 1018 the fading light lies 7.9 ± 4.5 mas (0.07 pixel) from the star, with no flagged core pixels. In Program 1006 it lies 27.1 ± 6.9 mas (0.25 pixel) away with three core pixels flagged DQ = 4 (`JUMP_DET`), which we counted and did not mask; masking them gives 12.0 ± 5.5 mas (0.11 pixel).

## Discussion
The recurrence is measured; the orbital period depends on the model. An orbit of 1.273 d is disfavored: two equal stars with the radius from the brightness fit and an adopted amplitude coefficient of 1.1 would vary by about 1.8–2.4% as they stretch each other, and we find less than ~0.20% (0.203%) at 95% confidence under the fitted trend model.

Assuming the LMC distance, the eight-filter brightness suggests 6.4–6.9 kK and, for twins, about 1.8–1.9 solar radii each. Two identical uniform disks with a total of 2.4–3.2 solar masses would eclipse for 6.0–6.7 h in a 2.546 d orbit and 7.5–8.3 h in a 5.093 d orbit, which favors the shorter. Equal stars at 2.546 d would also show a second eclipse half an orbit later, which the existing coverage permits. An eccentric orbit would allow other periods.

The last data end before the fitted last contact (+3.30 h), so the duration assumes a symmetric eclipse. The pixel errors are approximate formal scatters that ignore resampling covariance and registration errors, and the Program 1006 images come from different detectors. Two Program 1008 points were left out because they lack a reliable calibration. An observation 1.273 d after a predicted eclipse would test for a second eclipse, and one 2.546 d after would compare depths.
