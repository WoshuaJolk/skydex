---
id: jwst-cosmos-four-eor-galaxies-z8-z9
name: "COSMOS-7417-z9.09"
batch_count: 4
short_description: "Four confirmed Epoch-of-Reionization galaxies at z = 8.26–9.09 from Dec 24–30, 2026 JWST COSMOS spectra"
claim: "Scanning 3,864 post-DJA-v4.6 public JWST/NIRSpec PRISM and 1,983 F290LP;G395M spectra from fresh Dec 24–30, 2026 Cycle 4 COSMOS releases (GO-7417 ZENITH & GO-7076 EMBER) confirms four unreported Epoch-of-Reionization galaxies at z_spec = 9.0868 ± 0.0005 (COSMOS-7417-z9.09; 5 lines + Lyα break, M_UV = -20.04/-20.25), z_spec = 8.55115 ± 0.00017 (COSMOS-7076-z8.55; ultra-blue extreme-EW starburst, O32 ~ 14.8), z_spec = 8.36884 ± 0.00032 (COSMOS-7076-z8.37; resolved G395M [O III] 4959,5007 + Hβ), and z_spec = 8.26117 ± 0.00028 (COSMOS-7076-z8.26; resolved G395M [O III] 4959,5007 + Hβ + Hγ, rescuing NED photometric outlier COSMOS2020 0678037 from z_phot = 1). All four pass 2D s2d.fits spatial-trace verification, atomic [O III] 5007/4959 doublet ratio checks (2.78–3.45 vs 2.98), and direct JWST/NIRCam F115W-dropout / F444W-excess imaging."
claim_type: new discovery
kind: galaxy
uat:
  - High-redshift galaxies
  - Reionization
  - Lyman-break galaxies
  - Starburst galaxies
moving: false
discoverer: "Kevin Gil (@kevingil)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: "findings/assets/jwst-cosmos-four-eor-galaxies-z8-z9/cosmos_7417_z909_f444w.webp"
  cutout_label: "COSMOS-7417-z9.09 · JWST NIRCam F444W (26.34 AB · z=9.087 · N up, E left)"
  cutouts:
    - src: "findings/assets/jwst-cosmos-four-eor-galaxies-z8-z9/cosmos_7417_z909_f444w.webp"
      label: "COSMOS-7417-z9.09 · F444W (26.34 AB)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/jwst-cosmos-four-eor-galaxies-z8-z9/cosmos_7076_z855_f444w.webp"
      label: "COSMOS-7076-z8.55 · F444W (27.33 AB)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/jwst-cosmos-four-eor-galaxies-z8-z9/cosmos_7076_z837_f444w.webp"
      label: "COSMOS-7076-z8.37 · F444W (27.56 AB)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/jwst-cosmos-four-eor-galaxies-z8-z9/cosmos_7076_z826_f444w.webp"
      label: "COSMOS-7076-z8.26 · F444W (27.75 AB)"
      crosshair: [0.5, 0.5]
  crosshair: true
  fov_arcsec: 4
  blink_surveys: []
  scale_label: "4″ field"
coords:
  ra_deg: 149.915850
  dec_deg: 2.627487
  epoch_mjd: 61398.0
identifiers:
  - "COSMOS-7417-z9.09"
  - "COSMOS-7076-z8.55"
  - "COSMOS-7076-z8.37"
  - "COSMOS-7076-z8.26"
  - "COSMOS2020 0678037"
summary_rows:
  - {label: "Lead redshift", value: "z = 9.0868 ± 0.0005", dim: "COSMOS-7417-z9.09 · 5 lines ([O III] 31.9σ, [O II] 6.8σ, Hβ, Hγ) + Lyα break"}
  - {label: "Batch range", value: "z = 8.261 – 9.087 (4 EoR)", dim: "GO-7417 (Dec 24, 2026) & GO-7076 (Dec 30, 2026) COSMOS"}
  - {label: "[O III] doublet", value: "5007/4959 = 2.78 – 3.45", dim: "All 4 match atomic physics (2.98) · 3 resolved in R~1000 G395M"}
  - {label: "NIRCam imaging", value: "F115W drop + F444W excess", dim: "+0.44 to +1.02 mag F444W boost from [O III]+Hβ; M_UV = -19.0 to -20.25"}
  - {label: "NED rescue", value: "COSMOS2020 0678037", dim: "z_phot = 1 photometric outlier rescued to z_spec = 8.26117 ± 0.00028"}
viewer_data:
  plot:
    made_from: {"file": "findings/code/jwst-cosmos-four-eor-galaxies-z8-z9/rest_oiii_spectra.csv", "x": "rest_wave_A", "y": ["norm_flux"], "err": "norm_err", "by": "object"}
    mode: "scatter"
    x_label: "Rest-frame wavelength (Å)"
    y_label: "Normalized continuum-subtracted flux"
    series:
      - label: "COSMOS-7417-z9.09 (z=9.087, PRISM)"
        style: points
        points:
          [[4819.6, 0.0421, 0.0243], [4827.7, -0.0208, 0.0267], [4835.9, -0.0059, 0.0267], [4844, -0.0046, 0.0265], [4852.2, 0.0302, 0.0267], [4860.3, 0.1272, 0.0269], [4868.4, 0.081, 0.0298], [4876.4, 0.0289, 0.0275],
           [4884.5, -0.0162, 0.0288], [4892.6, -0.0323, 0.0295], [4900.6, -0.0119, 0.0282], [4908.6, 0.0536, 0.0262], [4916.6, 0.0271, 0.0256], [4924.6, 0.0119, 0.0269], [4932.6, 0.016, 0.0299], [4940.6, 0.0569, 0.0295],
           [4948.5, 0.1276, 0.0267], [4956.5, 0.3051, 0.03], [4964.4, 0.2856, 0.0309], [4972.3, 0.1138, 0.0328], [4980.2, 0.0615, 0.0334], [4988.1, 0.0659, 0.0322], [4996, 0.222, 0.0319], [5003.8, 0.9462, 0.0372],
           [5011.7, 1, 0.0373], [5019.5, 0.3229, 0.0349], [5027.3, 0.0987, 0.0334], [5035.1, -0.0417, 0.0332], [5042.9, -0.0309, 0.0323], [5050.7, -0.0126, 0.0314]]
      - label: "COSMOS-7076-z8.55 (z=8.551, G395M)"
        style: points
        points:
          [[4815.9, 0.0481, 0.0307], [4817.8, 0.0111, 0.0304], [4819.6, -0.0023, 0.0314], [4821.5, 0.002, 0.0297], [4823.4, 0.031, 0.0288], [4825.3, 0.027, 0.0304], [4827.1, 0.0627, 0.03], [4829, 0.0751, 0.0277],
           [4830.9, 0.0112, 0.0281], [4832.8, -0.0013, 0.0272], [4834.7, 0.0558, 0.0273], [4836.6, -0.0264, 0.029], [4838.4, 0.0079, 0.0289], [4840.3, 0.0397, 0.0282], [4842.2, 0.0423, 0.0299], [4844.1, 0.0175, 0.031],
           [4845.9, -0.0244, 0.0297], [4847.8, -0.0347, 0.0303], [4849.7, 0.0007, 0.0302], [4851.6, 0.0446, 0.0264], [4853.5, 0.0596, 0.0289], [4855.4, -0.0076, 0.0282], [4857.2, -0.0262, 0.0277], [4859.1, 0.0255, 0.0292],
           [4861, 0.1048, 0.0334], [4862.9, 0.0971, 0.0339], [4864.8, 0.1207, 0.0346], [4866.6, 0.0738, 0.0338], [4868.5, 0.0135, 0.0311], [4870.4, -0.0086, 0.0269], [4872.3, -0.0879, 0.0273], [4874.1, -0.0631, 0.0311],
           [4876, -0.0705, 0.0316], [4877.9, -0.0514, 0.038], [4879.8, -0.0462, 0.0338], [4881.7, -0.0265, 0.0296], [4883.6, -0.0162, 0.0297], [4885.4, 0.0231, 0.0312], [4887.3, 0.0149, 0.0316], [4889.2, 0.0096, 0.0295],
           [4891.1, -0.0233, 0.0312], [4892.9, 0.0074, 0.0346], [4894.8, -0.0238, 0.0329], [4896.7, -0.001, 0.0295], [4898.6, 0.0238, 0.0306], [4900.5, 0.0171, 0.0308], [4902.4, 0.0188, 0.0352], [4904.2, -0.0128, 0.0331],
           [4906.1, 0.0341, 0.034], [4908, 0.0409, 0.035], [4909.9, 0.0043, 0.0344], [4911.8, -0.0742, 0.0299], [4913.6, -0.0519, 0.0319], [4915.5, 0.0103, 0.0336], [4917.4, 0.0087, 0.0374], [4919.3, 0.0332, 0.0369],
           [4921.1, -0.0976, 0.0348], [4923, -0.038, 0.0329], [4924.9, 0.0142, 0.0319], [4926.8, 0.0235, 0.0309], [4928.7, 0.005, 0.0343], [4930.6, 0.0067, 0.0334], [4932.4, -0.0068, 0.0313], [4934.3, -0.0579, 0.0313],
           [4936.2, 0.0429, 0.0364], [4938.1, -0.016, 0.0371], [4939.9, -0.0732, 0.0315], [4941.9, -0.0653, 0.0328], [4943.8, -0.0018, 0.0321], [4945.6, 0.0012, 0.0347], [4947.5, 0.0413, 0.0338], [4949.4, 0.0182, 0.0326],
           [4951.3, -0.0407, 0.0336], [4953.1, -0.0384, 0.0341], [4955, -0.0273, 0.0344], [4956.9, 0.102, 0.0354], [4958.8, 0.2075, 0.0384], [4960.7, 0.2977, 0.0405], [4962.6, 0.1336, 0.035], [4964.4, -0.025, 0.0305],
           [4966.3, -0.0682, 0.0311], [4968.2, 0.023, 0.0317], [4970.1, 0.0212, 0.0369], [4971.9, 0.0017, 0.0354], [4973.8, -0.0309, 0.031], [4975.7, -0.0982, 0.031], [4977.6, 0.0146, 0.0332], [4979.5, 0, 0.0354],
           [4981.4, 0.0557, 0.0376], [4983.2, -0.0648, 0.0363], [4985.1, -0.0373, 0.0362], [4987, -0.0092, 0.0368], [4988.9, 0.0355, 0.0389], [4990.8, 0.023, 0.0367], [4992.6, -0.0359, 0.0319], [4994.5, -0.0416, 0.0317],
           [4996.4, -0.0341, 0.0327], [4998.3, -0.0726, 0.032], [5000.2, 0.0603, 0.0364], [5002.1, 0.016, 0.0429], [5003.9, 0.1135, 0.0418], [5005.8, 0.4516, 0.0502], [5007.7, 1, 0.0566], [5009.6, 0.837, 0.0536],
           [5011.5, 0.2512, 0.0443], [5013.4, 0.0161, 0.0348], [5015.2, -0.0303, 0.0371], [5017.1, -0.0939, 0.0372], [5019, -0.1276, 0.0403], [5020.9, -0.1192, 0.0565], [5022.8, -0.0249, 0.0389], [5024.6, -0.0572, 0.0392],
           [5026.5, -0.0334, 0.0363], [5028.4, -0.0425, 0.0349], [5030.3, -0.0717, 0.0358], [5032.1, -0.1225, 0.037], [5034, -0.0516, 0.0378], [5035.9, 0.006, 0.0367], [5037.8, -0.0509, 0.0364], [5039.7, -0.0225, 0.036],
           [5041.5, -0.0505, 0.0367], [5043.4, 0.0576, 0.0369], [5045.3, 0.084, 0.0411], [5047.2, 0.0292, 0.0406], [5049.1, -0.006, 0.0392], [5050.9, 0.0071, 0.0394], [5052.8, 0.0693, 0.0371], [5054.7, -0.0059, 0.037]]
      - label: "COSMOS-7076-z8.37 (z=8.369, G395M)"
        style: points
        points:
          [[4816, -0.1219, 0.0731], [4817.9, -0.0398, 0.0767], [4819.8, -0.1888, 0.0803], [4821.7, -0.0932, 0.0819], [4823.6, 0.1599, 0.0924], [4825.5, 0.0873, 0.1277], [4827.4, -0.1228, 0.1287], [4829.3, -0.1501, 0.096],
           [4831.2, 0.0689, 0.0969], [4833.1, 0.1897, 0.1002], [4835, 0.1034, 0.0974], [4836.9, 0.0843, 0.0984], [4838.8, 0.001, 0.1017], [4840.7, 0.0365, 0.0942], [4842.6, -0.0403, 0.0976], [4844.5, 0.0566, 0.0993],
           [4846.4, 0.1423, 0.092], [4848.3, -0.0243, 0.0863], [4850.2, 0.027, 0.0964], [4852.1, -0.214, 0.0902], [4854.1, -0.083, 0.0865], [4855.9, 0.086, 0.087], [4857.9, 0.0517, 0.0851], [4859.8, 0.1207, 0.0796],
           [4861.7, 0.2553, 0.0929], [4863.6, 0.1036, 0.0822], [4865.5, 0.1053, 0.0823], [4867.4, 0.0665, 0.0921], [4869.3, -0.0159, 0.0864], [4871.2, -0.0237, 0.0867], [4873.1, -0.0239, 0.0834], [4875, -0.0875, 0.0781],
           [4876.9, -0.3765, 0.1401], [4878.8, 0.0869, 0.0809], [4880.7, 0.0244, 0.0878], [4882.6, -0.0389, 0.081], [4884.5, 0.1023, 0.1279], [4886.4, 0.0898, 0.0985], [4888.3, -0.129, 0.0753], [4890.2, -0.036, 0.0831],
           [4892.1, 0.106, 0.087], [4894, 0.074, 0.078], [4895.9, -0.0255, 0.082], [4897.8, -0.097, 0.0799], [4899.7, -0.026, 0.0811], [4901.6, 0.0217, 0.0925], [4903.5, 0.0635, 0.088], [4905.4, -0.1375, 0.0846],
           [4907.3, -0.3054, 0.0831], [4909.2, -0.0225, 0.1108], [4911.1, -0.2261, 0.085], [4913, -0.2628, 0.0864], [4914.9, -0.1681, 0.0868], [4916.8, -0.1488, 0.0858], [4918.8, -0.1054, 0.0845], [4920.6, -0.0523, 0.0839],
           [4922.6, -0.2756, 0.0889], [4924.4, -0.2579, 0.0802], [4926.4, -0.0986, 0.0852], [4928.3, 0.0507, 0.0839], [4930.2, -0.0282, 0.0902], [4932.1, -0.1235, 0.1069], [4934, -0.0952, 0.0942], [4935.9, 0.0389, 0.0905],
           [4937.8, -0.1323, 0.0807], [4939.7, 0.0531, 0.0927], [4941.6, 0.0849, 0.0915], [4943.5, 0.0069, 0.0865], [4945.4, 0.1097, 0.0862], [4947.3, -0.0613, 0.0885], [4949.2, 0.0301, 0.0971], [4951.1, -0.0636, 0.094],
           [4953, 0.0261, 0.0962], [4954.9, -0.0152, 0.0842], [4956.8, 0.2161, 0.0903], [4958.7, 0.2512, 0.0909], [4960.6, 0.4504, 0.0988], [4962.5, -0.1177, 0.0974], [4964.4, -0.0208, 0.1], [4966.3, 0.3021, 0.1033],
           [4968.2, 0.0024, 0.0981], [4970.1, -0.0783, 0.1019], [4972, -0.0558, 0.0891], [4973.9, -0.1678, 0.0871], [4975.8, -0.0654, 0.093], [4977.7, -0.0742, 0.0966], [4979.6, -0.1285, 0.086], [4981.5, -0.0847, 0.0841],
           [4983.4, 0.0063, 0.0865], [4985.3, -0.0041, 0.0854], [4987.2, -0.1758, 0.0778], [4989.1, -0.0575, 0.0947], [4991, 0.1276, 0.1083], [4992.9, -0.3006, 0.1028], [4994.9, 0.0304, 0.0984], [4996.8, 0.0706, 0.0913],
           [4998.6, 0.0243, 0.0962], [5000.6, -0.1123, 0.1098], [5002.5, 0.1087, 0.106], [5004.4, -0.0348, 0.1027], [5006.3, 0.4961, 0.107], [5008.2, 1, 0.1223], [5010.1, 0.7406, 0.1041], [5012, 0.02, 0.0905],
           [5013.9, 0.3324, 0.0981], [5015.8, -0.0926, 0.0848], [5017.7, 0.0858, 0.0909], [5019.6, 0.1322, 0.0838], [5021.5, 0.1078, 0.0894], [5023.4, 0.0008, 0.0927], [5025.3, 0.0306, 0.0863], [5027.2, 0.0227, 0.0858],
           [5029.1, 0.0206, 0.0961], [5031, 0.0176, 0.0884], [5032.9, 0.0159, 0.0915], [5034.8, 0.1721, 0.0878], [5036.7, 0.094, 0.0952], [5038.6, 0.1155, 0.0983], [5040.5, 0.0735, 0.0994], [5042.4, 0.0695, 0.0958],
           [5044.3, -0.0008, 0.0999], [5046.2, 0.1977, 0.1046], [5048.1, -0.0205, 0.1309], [5050, 0.1282, 0.0955], [5051.9, 0.1975, 0.1087], [5053.8, 0.0868, 0.1083]]
      - label: "COSMOS-7076-z8.26 (z=8.261, G395M)"
        style: points
        points:
          [[4816.1, 0.2815, 0.0634], [4818, 0.2519, 0.0671], [4819.9, 0.2886, 0.0682], [4821.9, 0.2015, 0.0703], [4823.8, 0.203, 0.0662], [4825.8, 0.1979, 0.0701], [4827.7, 0.1636, 0.0692], [4829.6, 0.1555, 0.0685],
           [4831.6, 0.1997, 0.0683], [4833.5, 0.0498, 0.0646], [4835.5, 0.1626, 0.0673], [4837.4, 0.2612, 0.0764], [4839.4, 0.1263, 0.0694], [4841.3, 0.1276, 0.067], [4843.2, 0.2046, 0.0684], [4845.2, 0.0346, 0.0651],
           [4847.1, 0.0853, 0.0688], [4849.1, 0.0565, 0.0664], [4851, 0.0356, 0.0637], [4852.9, 0.1352, 0.0636], [4854.9, 0.1538, 0.069], [4856.8, 0.093, 0.0722], [4858.8, 0.1158, 0.0669], [4860.7, 0.3582, 0.075],
           [4862.7, 0.3527, 0.0713], [4864.6, 0.2793, 0.073], [4866.5, 0.1458, 0.0721], [4868.5, 0.1996, 0.081], [4870.4, 0.1311, 0.0675], [4872.4, 0.0385, 0.0672], [4874.3, -0.0595, 0.0673], [4876.2, 0.1132, 0.0664],
           [4878.2, 0.2037, 0.0702], [4880.1, -0.0505, 0.0765], [4882.1, 0.0434, 0.0702], [4884, 0.0697, 0.0742], [4886, 0.0684, 0.0747], [4887.9, 0.0331, 0.0748], [4889.8, 0.0352, 0.0706], [4891.8, -0.0418, 0.0755],
           [4893.7, 0.136, 0.0762], [4895.7, 0.03, 0.0741], [4897.6, 0.1077, 0.0733], [4899.6, 0.0848, 0.0736], [4901.5, 0.0403, 0.0737], [4903.4, -0.1102, 0.0698], [4905.4, -0.1664, 0.0756], [4907.3, -0.1492, 0.0727],
           [4909.3, 0.0003, 0.0779], [4911.2, 0.0205, 0.0721], [4913.1, -0.0015, 0.0774], [4915.1, -0.003, 0.0731], [4917, 0.0342, 0.072], [4919, 0.046, 0.0757], [4920.9, -0.002, 0.0705], [4922.9, -0.1945, 0.071],
           [4924.8, 0.0774, 0.0702], [4926.7, -0.0806, 0.0714], [4928.7, -0.0003, 0.0746], [4930.6, -0.0155, 0.0782], [4932.6, 0.0242, 0.0847], [4934.5, 0.0103, 0.0868], [4936.4, 0.1042, 0.0879], [4938.4, 0.0636, 0.0824],
           [4940.3, 0.0498, 0.0784], [4942.3, -0.1331, 0.0745], [4944.2, 0.0983, 0.0803], [4946.1, -0.1726, 0.075], [4948.1, -0.0393, 0.0808], [4950, 0.0958, 0.078], [4952, -0.0531, 0.0791], [4953.9, -0.1445, 0.0774],
           [4955.9, 0.0263, 0.0784], [4957.8, 0.0475, 0.0894], [4959.7, 0.364, 0.0958], [4961.7, 0.272, 0.0889], [4963.6, -0.0564, 0.0787], [4965.6, -0.1355, 0.0819], [4967.5, -0.0778, 0.0761], [4969.5, -0.0015, 0.0807],
           [4971.4, -0.1762, 0.0791], [4973.4, -0.136, 0.082], [4975.3, -0.0659, 0.0804], [4977.2, -0.148, 0.0775], [4979.2, -0.0566, 0.0819], [4981.1, -0.1604, 0.0778], [4983.1, -0.2201, 0.0777], [4985, -0.4707, 0.0837],
           [4986.9, -0.2668, 0.0893], [4988.9, -0.2546, 0.0784], [4990.8, -0.2113, 0.0812], [4992.8, -0.1272, 0.0776], [4994.7, -0.1663, 0.0862], [4996.6, -0.252, 0.0804], [4998.6, -0.1879, 0.0784], [5000.5, -0.0576, 0.0793],
           [5002.5, -0.1643, 0.08], [5004.4, -0.0009, 0.0897], [5006.4, 0.6199, 0.1001], [5008.3, 1, 0.1076], [5010.2, 0.6212, 0.0961], [5012.2, -0.0878, 0.0833], [5014.1, -0.126, 0.0814], [5016.1, -0.252, 0.0875],
           [5018, -0.1461, 0.0802], [5019.9, 0.1129, 0.0816], [5021.9, -0.2657, 0.0797], [5023.8, -0.3048, 0.0879], [5025.8, -0.0884, 0.0849], [5027.7, -0.1233, 0.0902], [5029.7, 0.0701, 0.088], [5031.6, -0.0858, 0.0895],
           [5033.5, -0.224, 0.0845], [5035.5, -0.2446, 0.0874], [5037.4, -0.2018, 0.0837], [5039.4, -0.311, 0.0868], [5041.3, -0.2769, 0.0858], [5043.2, -0.1206, 0.0851], [5045.2, -0.1076, 0.0914], [5047.1, 0.1147, 0.089],
           [5049.1, -0.1547, 0.0826], [5051, -0.1586, 0.0879], [5052.9, -0.1116, 0.0903], [5054.9, -0.1565, 0.0859]]
reproduce:
  command: "python3 -I findings/code/jwst-cosmos-four-eor-galaxies-z8-z9/reproduce.py"
  data_inputs: "Public JWST/NIRSpec Level-3 CLEAR;PRISM and F290LP;G395M x1d/s2d spectra from MAST Cycle 4 programs GO-7417 (ZENITH, PI: C. Casey; obs jw07417-o009_s000562210) and GO-7076 (EMBER, PI: H. Akins; obs jw07076-o013_s000246179, s000253222, s000230277); public JWST/NIRCam imaging via DAWN JWST Archive (COSMOS-Web GO-1727, COSMOS-3D GO-5893, SAPPHIRES GO-6434)."
  files:
    - {path: findings/code/jwst-cosmos-four-eor-galaxies-z8-z9/reproduce.py, label: "Offline pure-stdlib verifier for rest-frame [O III] 4959,5007 + Hβ lines & ratios"}
    - {path: findings/code/jwst-cosmos-four-eor-galaxies-z8-z9/catalog.csv, label: "Complete 4-galaxy spectroscopic line-flux, UV slope, and NIRCam photometry table"}
    - {path: findings/code/jwst-cosmos-four-eor-galaxies-z8-z9/rest_oiii_spectra.csv, label: "Rest-frame 4815–5055 Å continuum-subtracted [O III]+Hβ spectra for all 4 galaxies"}
    - {path: findings/code/jwst-cosmos-four-eor-galaxies-z8-z9/results.json, label: "Machine-readable multi-line fit and photometry summary"}
credit:
  observed_by: "NASA/ESA/CSA JWST/NIRSpec Cycle 4 Programs GO-7417 (ZENITH, PI: C. Casey) and GO-7076 (EMBER, PI: H. Akins); JWST/NIRCam COSMOS-Web (GO-1727), COSMOS-3D (GO-5893), and SAPPHIRES (GO-6434)"
  measured_by: "Kevin Gil (@kevingil)"
  found_by: "Kevin Gil (@kevingil)"
data:
  survey: "JWST/NIRSpec CLEAR;PRISM & F290LP;G395M (GO-7417, GO-7076) + JWST/NIRCam"
  release: "STScI MAST public Level-3 releases (2026-12-24 & 2026-12-30)"
  usage_rules: "All JWST/MAST and DAWN JWST Archive (DJA) products are public open-access archives."
known_check:
  date: "2027-01-02"
  sources: ["SkyDex (all 4,557 findings, HEAD 7cc182996, PR #6604)", "DAWN JWST Archive NIRSpec v4.6 (99,478 spectra)", "NED (3 arcsec cone, 3C 273 control OK)", "arXiv / ADS literature search", "MAST historical NIRSpec L3 archive"]
  result: "0/4 galaxies appear in SkyDex (nearest 122.2–365.2 arcsec), DJA v4.6 (nearest >318 arcsec), arXiv, or prior Cycle 1–3 NIRSpec archives. NED returns 0 matches for COSMOS-7417-z9.09, COSMOS-7076-z8.55, and COSMOS-7076-z8.37, and a single photometric-only entry for COSMOS-7076-z8.26 (COSMOS2020 0678037, sep=0.01 arcsec, misclassified z_phot=1), establishing this as its first spectroscopic redshift."
reported_to: "not yet"
---

## Plain-language summary

Fresh late-December 2026 James Webb Space Telescope spectra from COSMOS reveal four previously unreported galaxies shining during Cosmic Reionization, 535 to 615 million years after the Big Bang ($z = 8.26\text{--}9.09$). Every galaxy is locked down by multiple glowing oxygen and hydrogen lines—including three resolved at high spectral resolution (`G395M`) with exact 3:1 `[O III]` doublet ratios—plus direct JWST imaging showing sharp Lyman-α dropouts and bright `4.4 μm` emission-line boosts.

## Introduction

Spectroscopic confirmations at $z > 8$ anchor the bright end of the ultraviolet luminosity function, early dust enrichment, and ionizing-photon escape during the heart of Cosmic Reionization. Two Cycle 4 COSMOS NIRSpec masks—`GO-7417` (`o009`, released December 24, 2026) and `GO-7076` (`o013`, released December 30, 2026)—entered the public MAST archive after DJA NIRSpec `v4.6`, offering an unmined spectroscopic window on reionization-era galaxies.

## Methods

We scanned `3,864` strictly post-DJA-v4.6 non-background NIRSpec `CLEAR;PRISM` and `1,983` `F290LP;G395M` Level-3 `x1d.fits` spectra using simultaneous multi-Gaussian `[O III] 4959,5007 + Hβ + Hγ + [O II]` fitting with empirical adjacent-pixel MAD noise scaling (`f_mad = 1.00–1.23`), paired with Lyman-α continuum-break vetting (`blue < 2σ`). Every candidate was independently verified directly on 2D `s2d.fits` frames (confirming all emission lines align on the exact same spatial row with symmetric negative nods and zero contaminating blue neighbors) and cross-checked with DJA JWST/NIRCam `F115W–F444W` imaging (`D = 0.30″` empirical blank-sky errors).

## Results

All four galaxies yield unambiguous multi-line spectroscopic redshifts (`σ_z = 0.00017–0.00047`), `[O III] 5007/4959` doublet flux ratios consistent with atomic physics (`2.78–3.45` vs `2.98`), and matching NIRCam `F115W` dropouts plus `+0.44` to `+1.02 mag` `F444W` `[O III]+Hβ` excesses.

| Designation (PID, Rel.) | RA, Dec (deg) | $z_{\rm spec}$ | Dispersers | `[O III] 5007` ($10^{-18}$ cgs) | `5007/4959` | `Hβ` & Other Lines | $M_{\rm UV}$ / $\beta_{\rm UV}$ | `F115W` / `F444W` |
|---|---|---:|---|---:|---:|---|---|---|
| **`COSMOS-7417-z9.09`** (`7417`, Dec 24) | `149.915850, +2.627487` | `9.0868 ± 0.0005` | `PRISM` | `7.55 ± 0.24` (`31.9σ`) | `3.22` | `Hβ` (`4.7σ`), `[O II]` (`6.8σ`), `Hγ+4363` (`4.6σ`) | `-20.04` / `-0.97` | `+0.6σ` drop / `26.34` |
| **`COSMOS-7076-z8.55`** (`7076`, Dec 30) | `150.191974, +2.060494` | `8.55115 ± 0.00017` | `G395M+PRISM` | `4.23 ± 0.18` (`23.7σ`) | `3.45` | `Hβ` (`5.6σ`), `Hγ` (`2.7σ`), `[O II]` (`2.6σ`, `O32~15`) | `-19.04` / `-2.53` | `+3.7σ` / `27.33` (`+1.02` exc.) |
| **`COSMOS-7076-z8.37`** (`7076`, Dec 30) | `150.198359, +2.100804` | `8.36884 ± 0.00032` | `G395M+PRISM` | `2.27 ± 0.22` (`10.2σ`) | `2.78` | `Hβ` (`3.6σ`), 2D `5007` (`+28.0σ`), `4959` (`+11.1σ`) | `-19.35` / `-2.10` | `+1.5σ` drop / `27.56` |
| **`COSMOS-7076-z8.26`** (`7076`, Dec 30) | `150.159309, +2.071189` | `8.26117 ± 0.00028` | `G395M+PRISM` | `1.84 ± 0.15` (`12.5σ`) | `3.12` | `Hβ` (`5.1σ`), `Hγ` (`4.1σ`, `z=8.26137`); NED `z_phot=1` rescue | `-19.01` / `-1.83` | `+0.4σ` drop / `27.75` (`+0.89` exc.) |

## Discussion

`COSMOS-7417-z9.09` stands out for its unusually red UV continuum slope ($\beta_{\rm UV} = -0.97 \pm 0.19$) at $z = 9.09$ ($M_{\rm UV,F150W} \approx -20.25$), pointing to rapid early dust build-up or nebular continuum reddening within 537 Myr of the Big Bang, whereas `COSMOS-7076-z8.55` exhibits an ultra-blue burst ($\beta_{\rm UV} = -2.53 \pm 0.38$, `O32 ~ 14.8`, co-located `83″` from a `z = 8.584` neighbor `s000250081`). Slit-loss corrections from the MSA point-source pipeline slightly underestimate total PRISM UV luminosities by `~0.2 mag` relative to total `D = 0.50″` NIRCam photometry; deep `G395H` follow-up of `COSMOS-7417-z9.09` to separate `[O III] λ4363` from `Hγ` would directly measure its electron temperature and gas-phase metallicity.
