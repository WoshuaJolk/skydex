---
id: gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple
name: "Gaia DR4 6240909779729601792 (TIC 12431632)"
short_description: "Eclipses every 20 hours in TIC 12431632 suggest a close binary in a candidate hierarchical triple"
claim: "TIC 12431632 shows eclipses every 0.8400170(2) d in ZTF, TESS and Gaia photometry. A reported 1,153 +/- 17 d Gaia DR4 astrometric orbit for the same source makes it a candidate hierarchical triple. We report the eclipse spacing and possible association. ATLAS and Gaia previously flagged variability."
claim_type: link
kind: eclipsing-binary
uat:
  - "Eclipsing binary stars"
  - "Trinary stars"
  - "M dwarf stars"
  - "Astrometric binary stars"
moving: false
discoverer: "Jobiweiss (@jobiweiss)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  fov_arcsec: 40
  survey: ps1
coords:
  ra_deg: 235.458569
  dec_deg: -22.695676
  epoch_mjd: 57936.375
identifiers:
  - "Gaia DR4 6240909779729601792"
  - "TIC 12431632"
  - "ATO J235.4586-22.6956"
summary_rows:
  - label: "Time between eclipses"
    value: "0.8400170 d"
    dim: "+/- 0.0000002 d; the orbit is this long, or twice as long"
  - label: "Eclipse depth"
    value: "21.4% in TESS, 30% in ZTF red"
    dim: "+/- 0.5% and 1.0%, fit errors only"
  - label: "Eclipse length"
    value: "62 min"
    dim: "+/- 1 min"
  - label: "Wide orbit (Gaia DR4)"
    value: "1,153 d, eccentricity 0.67"
    dim: "+/- 17 d and 0.13; significance 6.0"
  - label: "Distance"
    value: "106 pc"
    dim: "Gaia DR4 parallax 9.42 +/- 0.08 mas"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/folded.csv", "x": "phase", "y": ["ztf_red", "gaia"], "line": ["tess"]}
    mode: "scatter"
    x_label: "Fraction of 0.84 days, from mid-eclipse"
    y_label: "Relative brightness"
    series:
      - label: "ZTF red"
        style: points
        points:
          [[-0.2436, 0.9536], [-0.2431, 1.0437], [-0.2394, 0.9785], [-0.2304, 1.0171], [-0.2286, 0.9889], [-0.2278, 1.0032], [-0.2151, 1.0228], [-0.2054, 1.0882],
           [-0.2017, 1.0251], [-0.2007, 0.9955], [-0.1902, 0.9914], [-0.1855, 1.0208], [-0.1763, 0.9953], [-0.1703, 1.0116], [-0.1677, 1.0087], [-0.1674, 1.0368],
           [-0.1646, 0.9153], [-0.1645, 0.9986], [-0.1558, 0.9844], [-0.1466, 1.0028], [-0.1397, 1.0008], [-0.1382, 0.9715], [-0.1359, 0.9961], [-0.1347, 0.9939],
           [-0.1294, 1.0455], [-0.108, 1.0335], [-0.0987, 0.9916], [-0.0974, 1.0982], [-0.0959, 0.9952], [-0.0778, 1.0365], [-0.0616, 0.9807], [-0.052, 0.9889],
           [-0.0277, 1.002], [-0.0215, 0.996], [-0.0085, 0.825], [-0.003, 0.6916], [-0.0026, 0.6891], [-0.0014, 0.7169], [0.0041, 0.6799], [0.005, 0.6581],
           [0.0075, 0.7689], [0.0125, 0.8646], [0.0212, 0.9055], [0.0306, 0.978], [0.0431, 1.0265], [0.0445, 1.022], [0.048, 1.0699], [0.0493, 1.0574],
           [0.055, 0.9373], [0.0573, 1.0165], [0.0621, 0.98], [0.0694, 1.0176], [0.0742, 1.0457], [0.0745, 1.0011], [0.077, 0.9902], [0.0773, 1.0202],
           [0.0781, 1.0211], [0.0847, 0.9575], [0.1066, 1.0674], [0.1121, 0.972], [0.1178, 0.9869], [0.1203, 0.9276], [0.122, 1.0394], [0.1409, 0.9712],
           [0.1414, 0.9994], [0.142, 0.9673], [0.146, 1.0129], [0.1503, 1.162], [0.1563, 1.0083], [0.1576, 1.0024], [0.1602, 0.9644], [0.1608, 0.9551],
           [0.1625, 0.9891], [0.1675, 1.0086], [0.168, 0.9893], [0.1744, 1.0354], [0.1881, 0.9929], [0.1909, 0.9959], [0.2223, 1.0197], [0.2229, 0.9826],
           [0.2297, 1.0171], [0.2426, 1.0494], [0.245, 1.0138], [0.2458, 0.9553], [0.2599, 0.9701], [0.2633, 0.986], [0.2833, 1.0272], [0.2847, 0.9763],
           [0.2886, 0.9526], [0.2905, 1.0279], [0.2995, 0.9639], [0.3048, 1.0503], [0.3053, 0.9855], [0.3074, 1.0119], [0.3159, 1.0175], [0.326, 1.0324],
           [0.3262, 1.0178], [0.3276, 0.9581], [0.334, 0.9754], [0.3356, 0.9991], [0.3371, 0.9994], [0.3551, 1.0376], [0.3592, 0.9908], [0.3639, 0.9953],
           [0.3642, 0.9893], [0.3732, 0.9777], [0.3744, 0.9907], [0.3884, 1.0019], [0.3906, 0.9914], [0.3917, 1.0098], [0.3922, 0.9875], [0.3929, 1.0079],
           [0.3993, 0.9719], [0.4134, 1.0041], [0.4143, 1.0188], [0.42, 0.934], [0.4236, 0.972], [0.4356, 1.0221], [0.4397, 0.9494], [0.4448, 1.0364],
           [0.4548, 0.9875], [0.4588, 1.0297], [0.4693, 0.9656], [0.4776, 0.9942], [0.4788, 1.0005], [0.5053, 1.016], [0.5184, 0.9793], [0.5186, 1.0172],
           [0.5291, 0.9763], [0.5292, 1.0027], [0.5332, 0.9758], [0.5335, 0.9685], [0.5464, 0.9752], [0.5629, 0.9963], [0.5655, 1.0224], [0.5658, 1.0248],
           [0.568, 1.038], [0.5722, 1.0092], [0.5735, 1.0539], [0.5815, 1.0301], [0.591, 1], [0.5988, 1.0681], [0.5992, 0.9932], [0.6026, 0.9998],
           [0.6078, 0.9756], [0.6118, 1.0383], [0.6153, 1.0266], [0.6185, 1.0162], [0.622, 0.9863], [0.624, 1.0659], [0.635, 1.0129], [0.6516, 0.969],
           [0.6571, 1.0172], [0.6696, 1.0554], [0.6725, 0.9879], [0.6773, 1.0227], [0.6813, 1.0301], [0.6852, 1.0519], [0.6882, 1.0454], [0.6899, 1.0015],
           [0.6905, 1.0176], [0.6906, 0.9789], [0.6919, 1.0123], [0.6951, 1.0092], [0.7244, 1.0186], [0.7245, 0.9919], [0.7255, 1.0268], [0.7257, 0.9927],
           [0.7268, 0.9713], [0.7271, 1.0203]]
      - label: "Gaia"
        style: points
        points:
          [[-0.1866, 1.009], [-0.1749, 1.0014], [-0.1675, 1.0144], [-0.1425, 0.9925], [-0.0988, 1.0158], [-0.0601, 0.979], [-0.058, 0.9865], [-0.0457, 1.0012],
           [-0.0208, 0.9497], [-0.0107, 0.778], [0.0067, 0.7859], [0.0136, 0.8317], [0.0231, 0.967], [0.028, 0.9883], [0.0367, 1.0071], [0.0424, 0.9872],
           [0.0673, 0.9941], [0.0906, 1.0045], [0.11, 1.0041], [0.1113, 1.0068], [0.1248, 1.0108], [0.1519, 1.0239], [0.1589, 1.0135], [0.1982, 1.0033],
           [0.2164, 0.9913], [0.2401, 1.0111], [0.247, 0.9972], [0.3149, 1.0098], [0.3175, 1.0032], [0.3228, 0.9944], [0.3257, 1.0046], [0.3282, 1.0114],
           [0.3323, 0.9933], [0.3654, 0.9943], [0.3967, 1.0095], [0.4056, 1.0141], [0.4109, 1], [0.4138, 1.0013], [0.4204, 0.989], [0.4245, 1.0046],
           [0.4535, 0.9893], [0.4618, 0.9969], [0.5499, 0.9925], [0.5855, 0.9924], [0.6421, 0.9971], [0.7302, 0.9954], [0.7444, 1.022]]
      - label: "TESS average"
        style: line
        points:
          [[-0.2475, 1.0025], [-0.2425, 1.0105], [-0.2375, 1.0046], [-0.2325, 0.9977], [-0.2275, 1.015], [-0.2225, 0.9983], [-0.2175, 1.0129], [-0.2125, 1.0032],
           [-0.2075, 1.0016], [-0.2025, 0.9933], [-0.1975, 1.0016], [-0.1925, 1.0175], [-0.1875, 1.0089], [-0.1825, 1.0104], [-0.1775, 0.9924], [-0.1725, 1.0005],
           [-0.1675, 1.0052], [-0.1625, 0.9962], [-0.1575, 1.0073], [-0.1525, 0.9993], [-0.1475, 1.0104], [-0.1425, 1.0054], [-0.1375, 1.0015], [-0.1325, 1.0082],
           [-0.1275, 1.0071], [-0.1225, 0.9976], [-0.1175, 0.9986], [-0.1125, 1.0164], [-0.1075, 1.0072], [-0.1025, 1.0059], [-0.0975, 0.9986], [-0.0925, 1.0012],
           [-0.0875, 1.0005], [-0.0825, 0.9994], [-0.0775, 1.002], [-0.0725, 1.003], [-0.0675, 1.0032], [-0.0625, 0.9931], [-0.0575, 1.0055], [-0.0525, 1.0046],
           [-0.0475, 1.0017], [-0.0425, 1.0008], [-0.0375, 0.9973], [-0.0325, 1.008], [-0.0275, 1.0084], [-0.0225, 0.9567], [-0.0175, 0.9162], [-0.0125, 0.8744],
           [-0.0075, 0.8135], [-0.0025, 0.7844], [0.0025, 0.7963], [0.0075, 0.8119], [0.0125, 0.8665], [0.0175, 0.9261], [0.0225, 0.9706], [0.0275, 0.992],
           [0.0325, 1.0107], [0.0375, 1.0074], [0.0425, 1.0007], [0.0475, 1.0087], [0.0525, 0.9998], [0.0575, 1.0087], [0.0625, 1.0161], [0.0675, 1.002],
           [0.0725, 0.9964], [0.0775, 1.015], [0.0825, 1.0001], [0.0875, 1.0035], [0.0925, 1.0088], [0.0975, 1.0017], [0.1025, 1.0092], [0.1075, 1.0026],
           [0.1125, 1.0066], [0.1175, 1.0122], [0.1225, 0.9983], [0.1275, 1.006], [0.1325, 1.0044], [0.1375, 1.0009], [0.1425, 0.999], [0.1475, 1.0085],
           [0.1525, 0.9996], [0.1575, 1.0066], [0.1625, 1.0144], [0.1675, 0.998], [0.1725, 1.0019], [0.1775, 1.0045], [0.1825, 1.0019], [0.1875, 1.0064],
           [0.1925, 1.0001], [0.1975, 1.0047], [0.2025, 1.0109], [0.2075, 1.0001], [0.2125, 1.0028], [0.2175, 1.0041], [0.2225, 1.012], [0.2275, 1.0021],
           [0.2325, 1.0009], [0.2375, 1.003], [0.2425, 1.0026], [0.2475, 1.0109], [0.2525, 1.0067], [0.2575, 1.0118], [0.2625, 0.9969], [0.2675, 0.999],
           [0.2725, 1.0014], [0.2775, 1.0026], [0.2825, 0.9945], [0.2875, 1.0027], [0.2925, 1.0022], [0.2975, 1.0012], [0.3025, 1.0103], [0.3075, 0.9918],
           [0.3125, 1.003], [0.3175, 1.0015], [0.3225, 1.0049], [0.3275, 0.9952], [0.3325, 1.0072], [0.3375, 0.9998], [0.3425, 0.991], [0.3475, 1.0026],
           [0.3525, 0.9983], [0.3575, 0.9946], [0.3625, 1.0074], [0.3675, 1.0018], [0.3725, 0.9959], [0.3775, 0.9926], [0.3825, 0.9922], [0.3875, 1.0053],
           [0.3925, 1.0063], [0.3975, 1.0028], [0.4025, 1.0012], [0.4075, 0.9927], [0.4125, 1.0046], [0.4175, 1.0009], [0.4225, 0.9952], [0.4275, 0.9878],
           [0.4325, 0.9932], [0.4375, 1.0003], [0.4425, 0.9993], [0.4475, 1.0027], [0.4575, 0.9919], [0.4625, 1.0007], [0.4675, 1.0066], [0.4725, 0.9985],
           [0.4775, 1.0131], [0.4825, 0.9939], [0.4875, 1.0044], [0.4925, 1.0046], [0.4975, 0.9992], [0.5025, 0.9956], [0.5075, 1.0057], [0.5125, 0.9867],
           [0.5175, 1.0049], [0.5225, 1.0077], [0.5275, 0.996], [0.5325, 0.9937], [0.5375, 1.0049], [0.5425, 0.9993], [0.5475, 0.9968], [0.5525, 0.9952],
           [0.5575, 0.9917], [0.5625, 1.0014], [0.5675, 0.9987], [0.5725, 0.9993], [0.5775, 0.994], [0.5825, 1.0031], [0.5875, 1.008], [0.5925, 1.0008],
           [0.5975, 1.0061], [0.6025, 1.0058], [0.6075, 1.0119], [0.6125, 0.9995], [0.6175, 0.9962], [0.6225, 0.9993], [0.6275, 1.0052], [0.6325, 1.0031],
           [0.6375, 0.9983], [0.6425, 0.9999], [0.6475, 0.9975], [0.6525, 1.0086], [0.6625, 0.9952], [0.6675, 1.003], [0.6725, 0.9989], [0.6775, 0.9971],
           [0.6825, 1.004], [0.6875, 1.0072], [0.6925, 1.0114], [0.6975, 1.0054], [0.7025, 1.0128], [0.7075, 0.9971], [0.7125, 0.9965], [0.7175, 0.9926],
           [0.7225, 1.01], [0.7275, 1.0043], [0.7325, 1.0035], [0.7375, 1.0013], [0.7425, 1.0053], [0.7475, 0.9951]]
reproduce:
  command: "python3 findings/code/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/analyze.py"
  files:
    - path: findings/code/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/folded.csv
      label: The numbers in the chart
    - path: findings/code/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/analyze.py
      label: "Fits the light curves, runs controls and builds the chart table (numpy, scipy, astropy)"
    - path: findings/code/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/fetch.py
      label: "Retrieves light curves and the Gaia orbit from public archives"
    - path: findings/code/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/results.json
      label: "All results of analyze.py"
    - path: findings/code/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/ztf.csv
      label: "ZTF light curve, g and r"
    - path: findings/code/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/gaia_g.csv
      label: "Gaia DR4 epoch photometry, G"
    - path: findings/code/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/tess_s91.csv
      label: "TESS sector 91 light curve"
  data_inputs: "ZTF light curves (IRSA); Gaia DR4 epoch photometry and nss_two_body_orbit (ESA); TESS full-frame images, sector 91 (MAST TESScut)"
credit:
  observed_by: "Zwicky Transient Facility; ESA Gaia/DPAC; NASA TESS"
  measured_by: "Claude (Anthropic), from public archive data"
  found_by: "Claude (Anthropic), run at the request of the submitter"
data:
  survey: "ZTF, Gaia, TESS"
  release: "ZTF public light curves, Gaia DR4, TESS sector 91"
  usage_rules: "Public data"
known_check:
  date: "2027-01-01"
  sources:
    - "AAVSO VSX (VizieR copy of 2026-10-19, Cape Town mirror)"
    - "SIMBAD (Cape Town mirror)"
    - "Gaia DR4 variability tables"
    - "TESS Ten Thousand eclipsing binaries (Kostov et al. 2025)"
    - "TESS eclipsing binaries (Prsa et al. 2022; IJspeert et al. 2021, 2024)"
    - "ATLAS variable stars (Heinze et al. 2018) and ASAS-SN (Jayasinghe et al. 2018)"
    - "EMONT (Zenodo 24886983), SearchChev (Zenodo 24867256), gaia-tess-eb-atlas (GitHub)"
    - "Skydex findings and attached files, by Gaia and TIC number"
  result: "No eclipse period found. Two earlier flags: Gaia DR4's automatic classifier calls the star an eclipsing binary (probability 0.50) without a period, and it isn't in Gaia's eclipsing binary table. ATLAS lists it as a 'dubious' variable with periods of 29.69 and 0.4456 d, which we don't see. The wide orbit is Gaia's own result. Not checked because we couldn't get the full tables: Oddo et al. 2025 (TESS red-dwarf pairs) and Pawar et al. 2026 (arXiv:2612.47172); the latter covers sectors 1-26, and TESScut lists only sector 91 for this star."
reported_to: "not yet"
---

## Plain-language summary
Every 20 hours, TIC 12431632 fades by about a fifth in TESS for roughly an hour. Two stars may be eclipsing each other. Gaia also reports a much slower motion on the sky. If both signals come from the same system, a third star could orbit the pair.

## Introduction
Gaia flagged this red source as a possible eclipsing binary. The earlier ATLAS periods differ from the eclipse spacing measured here. We asked whether the short dips repeat across surveys and whether they could come from a pair in a wider orbit.

## Methods
We selected nearby red stars with dips in Gaia DR4 photometry. We searched ZTF and TESS separately using box least squares, then compared Gaia with the ZTF prediction. Gaia contributed to target selection. We shuffled ZTF within each filter and TESS in blocks of about 25 samples. These tests concern this target only. We fitted one trapezoid with a separate depth per band.

## Results
ZTF gives 0.840015 d and TESS gives 0.840102 d. None of 200 ZTF or 100 TESS shuffles reached the respective control statistic. All three Gaia dips deeper than 10% lie within 0.022 cycles of the ZTF prediction.

The joint fit gives a spacing of 0.8400170 +/- 0.0000002 d and a reference minimum at BJD TDB 2460775.31398 +/- 0.00019. Errors are formal. TESS covers 19 events. Alternating depths agree at 21.8 +/- 0.5% and 22.0 +/- 0.5%. At half spacing the fitted depth is consistent with zero.

## Discussion
The orbital period could be 1.68 d with similar eclipses or 0.84 d with a faint or unseen secondary eclipse. TESS depths depend on the assumed target brightness. Blending remains possible.

The submitter retrieved the Gaia DR4 Orbital solution on 2027-01-01 with `SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id = 6240909779729601792`. The supplied extract gives a period of 1152.534 +/- 16.595 d, eccentricity 0.673 +/- 0.129 and inclination 86.95 +/- 4.00 degrees. The photocentre semimajor axis is 1.363 +/- 0.227 mas with catalogue significance 5.99. The parallax is 9.423 +/- 0.084 mas. We did not independently retrieve the row during review.

The outer orbit is consistent with an edge-on view. The mutual inclination remains unknown. The fitted timing amplitude is 3.2 +/- 0.7 min, but 3 of 40 random orientations and phases fit at least as well. Timing alone does not establish a triple. Resolved imaging and radial velocities could test the association.

*AI disclosure. Claude (Anthropic) performed the original search and analysis. ChatGPT (OpenAI) checked the supplied light curves and revised the submission.*
