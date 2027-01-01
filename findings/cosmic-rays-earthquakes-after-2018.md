---
id: cosmic-rays-earthquakes-after-2018
name: "The 15-Day Link between Cosmic Rays and Earthquakes Is Not Seen after 2018"
short_description: "A reported link between cosmic rays and earthquakes two weeks later does not pass the same test in newer data"
claim: "Homola et al. (2023) reported that changes in the cosmic-ray rate match the world's earthquake activity 15 days later. Their statistic gives a matching share of 0.65 in the Oulu window of 2014 to 2018 when we repeat it. In seven windows after 2018 from three stations the best share is 0.599, and none passes our line. An effect with a mean share of 0.66 would have passed in 287 of 300 trials. An effect of 0.62, or one lasting half the window, could have been missed, and a later return is not excluded."
claim_type: null-result
kind: solar-terrestrial-null-result
uat:
  - "Secondary cosmic rays"
  - "Solar-terrestrial interactions"
  - "Solar cycle"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "arXiv:2204.12310"
  - "doi:10.1016/j.jastp.2023.106068"
summary_rows:
  - label: "Old result, Oulu 2014 to 2018"
    value: "218 of 334 bins match (0.653)"
    dim: "published: 220 of 332"
  - label: "Best window after 2018"
    value: "200 of 334 (0.599), Oulu from 2019"
    dim: "3% of shifted earthquake series do as well; Moscow on the same dates: 0.533"
  - label: "Latest complete window, Oulu 2022 to 2026"
    value: "171 of 331 (0.517)"
    dim: "61% of shifted series do as well"
  - label: "Would the old effect have been seen?"
    value: "287 of 300 trials"
    dim: "for a share of 0.66; 174 of 300 for 0.62"
reproduce:
  command: "python3 findings/code/cosmic-rays-earthquakes-after-2018/check.py"
  files:
    - path: findings/code/cosmic-rays-earthquakes-after-2018/chart.csv
      label: The numbers in the chart
    - path: findings/code/cosmic-rays-earthquakes-after-2018/check.py
      label: "Recomputes every number (Python with numpy and scipy, about a minute)"
    - path: findings/code/cosmic-rays-earthquakes-after-2018/six_hours.csv
      label: "Oulu and Moscow rates and summed earthquake magnitudes, every 6 hours from 2013-10-01"
    - path: findings/code/cosmic-rays-earthquakes-after-2018/auger_daily.csv
      label: "Auger counting rate, daily from 2013-10-01"
    - path: findings/code/cosmic-rays-earthquakes-after-2018/old_windows.csv
      label: "The published windows, in 5-day bins"
  data_inputs: "Oulu neutron monitor (cosmicrays.oulu.fi), Moscow neutron monitor (NMDB), Pierre Auger Observatory open scaler data, USGS earthquake catalogue (magnitude 4 and above), all public."
credit:
  observed_by: "Oulu neutron monitor (Sodankyla Geophysical Observatory); Moscow neutron monitor (IZMIRAN); Pierre Auger Observatory; USGS"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "The link and the method are by Homola et al. (2023, JASTP 247, 106068). A talk by P. Homola (IFJ PAN, 2026-07-17) already shows the statistic for 9-year windows with shorter bins that reach into the 2020s. J. Duda (2026, Zenodo 25704388) reports a different test with monthly Oulu rates and stronger earthquakes. Test of the later data by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "NMDB; Oulu; Pierre Auger Observatory; USGS"
  release: "As served on 2027-01-01; Auger open data to December 2020"
  usage_rules: "Public data. Oulu and NMDB ask users to credit the stations."
known_check:
  date: "2027-01-01"
  sources:
    - "arXiv, four searches, and the full text of arXiv:2204.12310"
    - "OpenAlex (17 works that cite the paper) and Semantic Scholar (14), by title, and topic searches in OpenAlex"
    - "Zenodo, four searches, and the text of record 25704388"
    - "Slides of talks by P. Homola of 2024-06-04, 2025-02-21 and 2026-07-17, and by M. Bochnak (Corfu, 2026)"
    - "Skydex list of findings"
  result: "We found no published test of the 15-day statistic in separate windows after 2018. The slides of July 2026 show 9-year running windows without giving a result for the later years alone; one slide says the effect occurs from about 2014 until 2019. The SSRN page of one citing work could not be opened, and ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/cosmic-rays-earthquakes-after-2018/chart.csv", "x": "start_year", "y": ["oulu", "moscow"], "line": ["line"]}
    mode: "scatter"
    x_label: "Start of the 4.6-year window"
    y_label: "Share of bins that match"
    highlight_x: [2019.0, 2022.4]
    series:
      - label: "Oulu"
        style: points
        points:
          [[2013.747, 0.6108], [2013.775, 0.6108], [2013.802, 0.6168], [2013.83, 0.6287], [2013.857, 0.6287], [2013.884, 0.6347], [2013.912, 0.6347], [2013.939, 0.6467],
           [2013.966, 0.6467], [2013.994, 0.6527], [2014.021, 0.6527], [2014.049, 0.6467], [2014.076, 0.6407], [2014.103, 0.6347], [2014.131, 0.6347], [2014.158, 0.6347],
           [2014.185, 0.6228], [2014.213, 0.6228], [2014.24, 0.6287], [2014.268, 0.6287], [2014.295, 0.6228], [2014.322, 0.6168], [2014.35, 0.6168], [2014.377, 0.6228],
           [2014.405, 0.6228], [2014.432, 0.6228], [2014.459, 0.6228], [2014.487, 0.6228], [2014.514, 0.6228], [2014.541, 0.6168], [2014.569, 0.6228], [2014.596, 0.6168],
           [2014.624, 0.6168], [2014.651, 0.6168], [2014.678, 0.6228], [2014.706, 0.6228], [2014.733, 0.6168], [2014.76, 0.6168], [2014.788, 0.6108], [2014.815, 0.6048],
           [2014.843, 0.5988], [2014.87, 0.5988], [2014.897, 0.5928], [2014.925, 0.5928], [2014.952, 0.5868], [2014.979, 0.5928], [2015.007, 0.5868], [2015.034, 0.5988],
           [2015.062, 0.6048], [2015.089, 0.5988], [2015.116, 0.5928], [2015.144, 0.5928], [2015.171, 0.5928], [2015.198, 0.5928], [2015.226, 0.5988], [2015.253, 0.5988],
           [2015.281, 0.5928], [2015.308, 0.5988], [2015.335, 0.5964], [2015.363, 0.5964], [2015.39, 0.5928], [2015.418, 0.5928], [2015.445, 0.5928], [2015.472, 0.5868],
           [2015.5, 0.5868], [2015.527, 0.5868], [2015.554, 0.5868], [2015.582, 0.5868], [2015.609, 0.5868], [2015.637, 0.5749], [2015.664, 0.5749], [2015.691, 0.5689],
           [2015.719, 0.5689], [2015.746, 0.5689], [2015.773, 0.5689], [2015.801, 0.5629], [2015.828, 0.5689], [2015.856, 0.5689], [2015.883, 0.5689], [2015.91, 0.5749],
           [2015.938, 0.5749], [2015.965, 0.5689], [2015.992, 0.5749], [2016.02, 0.5749], [2016.047, 0.5689], [2016.075, 0.5689], [2016.102, 0.5749], [2016.129, 0.5749],
           [2016.157, 0.5723], [2016.184, 0.5689], [2016.211, 0.5663], [2016.239, 0.5629], [2016.266, 0.5569], [2016.294, 0.5569], [2016.321, 0.5629], [2016.348, 0.5629],
           [2016.376, 0.5629], [2016.403, 0.5689], [2016.431, 0.5689], [2016.458, 0.5663], [2016.485, 0.5629], [2016.513, 0.5629], [2016.54, 0.5629], [2016.567, 0.5629],
           [2016.595, 0.5629], [2016.622, 0.5569], [2016.65, 0.5542], [2016.677, 0.5542], [2016.704, 0.5509], [2016.732, 0.5509], [2016.759, 0.5449], [2016.786, 0.5569],
           [2016.814, 0.5509], [2016.841, 0.5449], [2016.869, 0.5449], [2016.896, 0.5449], [2016.923, 0.5449], [2016.951, 0.5449], [2016.978, 0.5449], [2017.005, 0.5449],
           [2017.033, 0.5449], [2017.06, 0.5449], [2017.088, 0.5449], [2017.115, 0.5449], [2017.142, 0.5509], [2017.17, 0.5509], [2017.197, 0.5509], [2017.225, 0.5569],
           [2017.252, 0.5569], [2017.279, 0.5569], [2017.307, 0.5509], [2017.334, 0.5569], [2017.361, 0.5569], [2017.389, 0.5569], [2017.416, 0.5509], [2017.444, 0.5629],
           [2017.471, 0.5569], [2017.498, 0.5569], [2017.526, 0.5569], [2017.553, 0.5569], [2017.58, 0.5569], [2017.608, 0.5449], [2017.635, 0.5569], [2017.663, 0.5569],
           [2017.69, 0.5509], [2017.717, 0.5509], [2017.745, 0.5509], [2017.772, 0.5509], [2017.799, 0.5509], [2017.827, 0.5569], [2017.854, 0.5569], [2017.882, 0.5629],
           [2017.909, 0.5629], [2017.936, 0.5569], [2017.964, 0.5602], [2017.991, 0.5629], [2018.018, 0.5629], [2018.046, 0.5569], [2018.073, 0.5689], [2018.101, 0.5749],
           [2018.128, 0.5749], [2018.155, 0.5749], [2018.183, 0.5749], [2018.21, 0.5723], [2018.238, 0.5808], [2018.265, 0.5843], [2018.292, 0.5868], [2018.32, 0.5868],
           [2018.347, 0.5808], [2018.374, 0.5749], [2018.402, 0.5808], [2018.429, 0.5928], [2018.457, 0.5928], [2018.484, 0.5868], [2018.511, 0.5934], [2018.539, 0.5868],
           [2018.566, 0.5808], [2018.593, 0.5868], [2018.621, 0.5928], [2018.648, 0.5994], [2018.676, 0.5928], [2018.703, 0.5928], [2018.73, 0.5988], [2018.758, 0.6048],
           [2018.785, 0.6108], [2018.812, 0.6108], [2018.84, 0.6108], [2018.867, 0.6108], [2018.895, 0.6108], [2018.922, 0.6108], [2018.949, 0.6048], [2018.977, 0.6048],
           [2019.004, 0.5988], [2019.031, 0.5988], [2019.059, 0.5988], [2019.086, 0.5928], [2019.114, 0.5928], [2019.141, 0.5928], [2019.168, 0.5928], [2019.196, 0.5928],
           [2019.223, 0.5868], [2019.251, 0.5868], [2019.278, 0.5808], [2019.305, 0.5693], [2019.333, 0.5749], [2019.36, 0.5813], [2019.387, 0.5808], [2019.415, 0.5808],
           [2019.442, 0.5808], [2019.47, 0.5808], [2019.497, 0.5808], [2019.524, 0.5808], [2019.552, 0.5753], [2019.579, 0.5753], [2019.606, 0.5749], [2019.634, 0.5689],
           [2019.661, 0.5749], [2019.689, 0.5689], [2019.716, 0.5629], [2019.743, 0.5629], [2019.771, 0.5689], [2019.798, 0.5689], [2019.825, 0.5689], [2019.853, 0.5749],
           [2019.88, 0.5629], [2019.908, 0.5689], [2019.935, 0.5689], [2019.962, 0.5749], [2019.99, 0.5629], [2020.017, 0.5629], [2020.044, 0.5569], [2020.072, 0.5569],
           [2020.099, 0.5569], [2020.127, 0.5602], [2020.154, 0.5569], [2020.181, 0.5569], [2020.209, 0.5509], [2020.236, 0.5569], [2020.264, 0.5509], [2020.291, 0.5449],
           [2020.318, 0.5389], [2020.346, 0.5389], [2020.373, 0.5329], [2020.4, 0.5329], [2020.428, 0.5269], [2020.455, 0.521], [2020.483, 0.521], [2020.51, 0.5257],
           [2020.537, 0.5227], [2020.565, 0.5196], [2020.592, 0.5196], [2020.619, 0.5166], [2020.647, 0.5106], [2020.674, 0.5136], [2020.702, 0.5166], [2020.729, 0.5136],
           [2020.756, 0.5136], [2020.784, 0.5076], [2020.811, 0.5045], [2020.838, 0.5121], [2020.866, 0.5091], [2020.893, 0.5136], [2020.921, 0.5152], [2020.948, 0.5136],
           [2020.975, 0.5106], [2021.003, 0.5166], [2021.03, 0.5166], [2021.057, 0.5166], [2021.085, 0.5196], [2021.112, 0.5166], [2021.14, 0.5166], [2021.167, 0.5166],
           [2021.194, 0.5106], [2021.222, 0.5136], [2021.249, 0.5106], [2021.277, 0.5106], [2021.304, 0.5045], [2021.331, 0.5076], [2021.359, 0.5076], [2021.386, 0.5015],
           [2021.413, 0.5045], [2021.441, 0.5076], [2021.468, 0.5015], [2021.496, 0.5045], [2021.523, 0.5045], [2021.55, 0.5045], [2021.578, 0.5106], [2021.605, 0.5136],
           [2021.632, 0.5106], [2021.66, 0.5136], [2021.687, 0.5076], [2021.715, 0.5076], [2021.742, 0.5015], [2021.769, 0.5015], [2021.797, 0.5045], [2021.824, 0.5106],
           [2021.851, 0.5136], [2021.879, 0.5136], [2021.906, 0.5166], [2021.934, 0.5196], [2021.961, 0.5181], [2021.988, 0.5196], [2022.016, 0.5196], [2022.043, 0.5227],
           [2022.07, 0.5136], [2022.098, 0.5136], [2022.125, 0.5196], [2022.153, 0.5196], [2022.18, 0.5196], [2022.207, 0.5196], [2022.235, 0.5166], [2022.262, 0.5136],
           [2022.29, 0.5136], [2022.317, 0.5136], [2022.344, 0.5136]]
      - label: "Moscow"
        style: points
        points:
          [[2013.747, 0.6287], [2013.775, 0.6287], [2013.802, 0.6287], [2013.83, 0.6287], [2013.857, 0.6228], [2013.884, 0.6168], [2013.912, 0.6228], [2013.939, 0.6228],
           [2013.966, 0.6228], [2013.994, 0.6228], [2014.021, 0.6168], [2014.049, 0.6168], [2014.076, 0.6168], [2014.103, 0.6108], [2014.131, 0.6048], [2014.158, 0.5988],
           [2014.185, 0.5988], [2014.213, 0.6048], [2014.24, 0.6048], [2014.268, 0.5928], [2014.295, 0.5808], [2014.322, 0.5808], [2014.35, 0.5808], [2014.377, 0.5749],
           [2014.405, 0.5689], [2014.432, 0.5629], [2014.459, 0.5569], [2014.487, 0.5629], [2014.514, 0.5629], [2014.541, 0.5629], [2014.569, 0.5689], [2014.596, 0.5689],
           [2014.624, 0.5749], [2014.651, 0.5749], [2014.678, 0.5749], [2014.706, 0.5749], [2014.733, 0.5689], [2014.76, 0.5689], [2014.788, 0.5569], [2014.815, 0.5569],
           [2014.843, 0.5509], [2014.87, 0.5389], [2014.897, 0.5389], [2014.925, 0.5509], [2014.952, 0.5509], [2014.979, 0.5569], [2015.007, 0.5569], [2015.034, 0.5629],
           [2015.062, 0.5569], [2015.089, 0.5569], [2015.116, 0.5526], [2015.144, 0.5526], [2015.171, 0.5569], [2015.198, 0.5509], [2015.226, 0.5569], [2015.253, 0.5509],
           [2015.281, 0.5509], [2015.308, 0.5526], [2015.335, 0.5509], [2015.363, 0.5509], [2015.39, 0.5509], [2015.418, 0.5449], [2015.445, 0.5449], [2015.472, 0.5329],
           [2015.5, 0.5449], [2015.527, 0.5509], [2015.554, 0.5509], [2015.582, 0.5509], [2015.609, 0.5509], [2015.637, 0.5509], [2015.664, 0.5509], [2015.691, 0.5509],
           [2015.719, 0.5509], [2015.746, 0.5449], [2015.773, 0.5509], [2015.801, 0.5449], [2015.828, 0.5509], [2015.856, 0.5509], [2015.883, 0.5509], [2015.91, 0.5509],
           [2015.938, 0.5569], [2015.965, 0.5509], [2015.992, 0.5569], [2016.02, 0.5569], [2016.047, 0.5509], [2016.075, 0.5389], [2016.102, 0.5389], [2016.129, 0.5329],
           [2016.157, 0.5329], [2016.184, 0.5329], [2016.211, 0.5389], [2016.239, 0.5329], [2016.266, 0.5329], [2016.294, 0.5329], [2016.321, 0.5389], [2016.348, 0.5389],
           [2016.376, 0.5389], [2016.403, 0.5389], [2016.431, 0.5389], [2016.458, 0.5389], [2016.485, 0.5449], [2016.513, 0.5449], [2016.54, 0.5449], [2016.567, 0.5389],
           [2016.595, 0.5389], [2016.622, 0.5329], [2016.65, 0.5271], [2016.677, 0.5271], [2016.704, 0.515], [2016.732, 0.515], [2016.759, 0.509], [2016.786, 0.503],
           [2016.814, 0.509], [2016.841, 0.503], [2016.869, 0.515], [2016.896, 0.509], [2016.923, 0.509], [2016.951, 0.497], [2016.978, 0.497], [2017.005, 0.497],
           [2017.033, 0.497], [2017.06, 0.497], [2017.088, 0.497], [2017.115, 0.509], [2017.142, 0.509], [2017.17, 0.515], [2017.197, 0.509], [2017.225, 0.509],
           [2017.252, 0.509], [2017.279, 0.509], [2017.307, 0.503], [2017.334, 0.509], [2017.361, 0.509], [2017.389, 0.509], [2017.416, 0.509], [2017.444, 0.515],
           [2017.471, 0.521], [2017.498, 0.521], [2017.526, 0.5269], [2017.553, 0.5269], [2017.58, 0.5269], [2017.608, 0.521], [2017.635, 0.521], [2017.663, 0.521],
           [2017.69, 0.515], [2017.717, 0.521], [2017.745, 0.521], [2017.772, 0.515], [2017.799, 0.515], [2017.827, 0.515], [2017.854, 0.509], [2017.882, 0.515],
           [2017.909, 0.515], [2017.936, 0.515], [2017.964, 0.5269], [2017.991, 0.521], [2018.018, 0.521], [2018.046, 0.5269], [2018.073, 0.5389], [2018.101, 0.5449],
           [2018.128, 0.5449], [2018.155, 0.5449], [2018.183, 0.5449], [2018.21, 0.5449], [2018.238, 0.5509], [2018.265, 0.5509], [2018.292, 0.5569], [2018.32, 0.5509],
           [2018.347, 0.5509], [2018.374, 0.5509], [2018.402, 0.5569], [2018.429, 0.5569], [2018.457, 0.5569], [2018.484, 0.5629], [2018.511, 0.5569], [2018.539, 0.5509],
           [2018.566, 0.5509], [2018.593, 0.5509], [2018.621, 0.5509], [2018.648, 0.5509], [2018.676, 0.5449], [2018.703, 0.5509], [2018.73, 0.5449], [2018.758, 0.5509],
           [2018.785, 0.5509], [2018.812, 0.5509], [2018.84, 0.5509], [2018.867, 0.5509], [2018.895, 0.5569], [2018.922, 0.5509], [2018.949, 0.5509], [2018.977, 0.5449],
           [2019.004, 0.5329], [2019.031, 0.5329], [2019.059, 0.5329], [2019.086, 0.5329], [2019.114, 0.5329], [2019.141, 0.5389], [2019.168, 0.5389], [2019.196, 0.5389],
           [2019.223, 0.5389], [2019.251, 0.5389], [2019.278, 0.5329], [2019.305, 0.5329], [2019.333, 0.5389], [2019.36, 0.5389], [2019.387, 0.5389], [2019.415, 0.5389],
           [2019.442, 0.5449], [2019.47, 0.5389], [2019.497, 0.5449], [2019.524, 0.5389], [2019.552, 0.5389], [2019.579, 0.5389], [2019.606, 0.5389], [2019.634, 0.5449],
           [2019.661, 0.5389], [2019.689, 0.5449], [2019.716, 0.5389], [2019.743, 0.5329], [2019.771, 0.5269], [2019.798, 0.5329], [2019.825, 0.5329], [2019.853, 0.5329],
           [2019.88, 0.5329], [2019.908, 0.5389], [2019.935, 0.5389], [2019.962, 0.5389], [2019.99, 0.5389], [2020.017, 0.5389], [2020.044, 0.5389], [2020.072, 0.5389],
           [2020.099, 0.5329], [2020.127, 0.5329], [2020.154, 0.5269], [2020.181, 0.5269], [2020.209, 0.515], [2020.236, 0.5269], [2020.264, 0.521], [2020.291, 0.521],
           [2020.318, 0.515], [2020.346, 0.521], [2020.373, 0.515], [2020.4, 0.515], [2020.428, 0.515], [2020.455, 0.515], [2020.483, 0.509], [2020.51, 0.515],
           [2020.537, 0.509], [2020.565, 0.509], [2020.592, 0.509], [2020.619, 0.503]]
      - label: "Share needed for a link (one of three conditions)"
        style: line
        points:
          [[2013.747, 0.6], [2022.344, 0.6]]
---

## Plain-language summary
A 2023 paper reported that jumps in the cosmic-ray rate go with more earthquakes two weeks later. We repeated the method on newer data and did not find a clear link.

## Introduction
Homola et al. split the data into 335 bins of five days. For each bin they ask whether the change of the cosmic-ray rate, and the summed magnitudes of all earthquakes 15 days later, lie above or below their medians. By chance half of the bins match. For windows starting around 2014 they found about two thirds. They also report a cycle of about ten years.

## Methods
We rebuilt the statistic for the Oulu and Moscow neutron monitors and the Auger detectors. We set the line for a link beforehand: a share of at least 0.60, binomial p below 0.01, and a share above 99% of controls. The controls shift the earthquakes in time by 30 days or more and repeat the same search over bin starts.

## Results
The old windows come back: 218 matches against 116 for Oulu (published 220 and 112) and 198 against 93 for Auger (202 and 92). They also pass the control. Moscow's best window gives 204 against 130, or 208 against 126 with a slightly different start, where the paper has 218 and 113. We could not explain the gap.

None of seven windows after 2018 passes. Six have shares of 0.503 to 0.533. Oulu from 2019 comes closest, with 0.599. Its binomial p is 0.0004, but 3% of the shifted series do as well: they scatter more than the binomial rule allows. Moscow gives 0.533 for the same dates. Four repeats with 20 bin starts, and a scan of every window starting from 2019, also show no link.

We put an artificial effect into shifted earthquakes. With a mean share of 0.66 it passed in 287 of 300 trials, and with 0.62 in 174.

## Discussion
The 0.66 was the best of many windows, so a real effect could be weaker, and our test misses about four in ten effects at 0.62. An effect lasting half of the window would pass in only a third of trials (95 of 300). After seeing the chart we also scanned windows from August 2018. Oulu reaches 0.611, above the line for the share, but about 3% of shifted series do as well; Moscow reaches 0.557. The windows overlap and both monitors see the same Sun, so these tests are not independent.

A quiet stretch fits the authors' picture: a July 2026 slide says the effect occurs from about 2014 until 2019. The paper gives no dated forecast. Its strongest 9-year windows are 9 to 11 years apart. If the 4.6-year windows follow the same spacing, the next strong one starts between 2023 and 2025 and is complete between late 2027 and 2029, so a return is not ruled out. It could also have the opposite sign, since the slides show fewer matches than half in the older episodes. The smallest shares in our scans are within chance too. Moscow data end in March 2025 and Auger data in December 2020 (140 bins).

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic; other models through Freebuff) under the author's direction; the author takes responsibility for all claims.*
