---
id: harvard-star-clock-and-site-errors
name: Corrected times or places for 1,320 Harvard plates
batch_count: 1320
short_description: "1,320 old Harvard sky photographs have a wrong time or place on record, and 559 others have an impossible time"
claim: "In DASCH DR7, 1,320 Harvard plates (mostly 1947 to 1984) have a wrong time or observatory, and we give corrections; 42 of them also have a correction in an earlier Skydex entry. For 284 red Damon plates of 1981 to 1984 the time is right but the site is not: Mount John, New Zealand, instead of Cerro Tololo, Chile. For 742 plates in four batches clock time was read as star time. For 248 plates the paper jacket gave the time, including five pairs with swapped pictures and eight pictures filed under a wrong plate number. 559 more plates have impossible times that we list without a corrected time."
claim_type: correction
kind: photographic plate times
uat:
  - Astronomy databases
  - Time domain astronomy
  - History of astronomy
moving: false
hunt: misdated-historical-images
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-28"
status: candidate
viewer: data-plot
images:
  cutout: null
identifiers:
  - Harvard plates dsr00436 to dsr00728
  - Harvard plates fa13691 to fa13884
  - Harvard plates mc39128 to mc39676
  - Harvard plates fa10765 to fa10950
  - Harvard plates ka00284 to ka00664
summary_rows:
  - label: Wrong observatory
    value: "284 plates"
    dim: "red Damon camera, 1981 to 1984; possible as listed 20 of 282 measured fields, corrected 282 of 282"
  - label: Clock time read as star time
    value: "742 plates"
    dim: "FA 1948-49 and 1958, KA 1947-48, MC 1974-76; median error 3 to 10 hours by batch"
  - label: Clock time written on the jacket
    value: "24 of 25 agree"
    dim: "within two minutes; MC plates, 1974 to 1976"
  - label: Corrected from the paper jackets
    value: "248 plates"
    dim: "190 confirmed, 58 probable; includes 5 swapped pairs and 8 wrong plate numbers"
  - label: Check against an independent entry
    value: "16 of 19 agree"
    dim: "within 75 minutes of the times Guillochon calls confirmed; the other 3 differ by 7 to 10 hours"
  - label: Impossible, no corrected time
    value: "559 plates"
    dim: "27 of them show another field than their jacket names"
reproduce:
  command: python3 findings/code/harvard-star-clock-and-site-errors/verify.py
  files:
    - path: findings/code/harvard-star-clock-and-site-errors/heights.csv
      label: The numbers in the chart
    - path: findings/code/harvard-star-clock-and-site-errors/corrections.csv
      label: Listed and corrected middle of each exposure, status and evidence
    - path: findings/code/harvard-star-clock-and-site-errors/impossible_times.csv
      label: Single plates whose listed time is impossible, as found in the first pass
    - path: findings/code/harvard-star-clock-and-site-errors/jacket_reads.csv
      label: Dates and clock times read from the jackets of batches B and C
    - path: findings/code/harvard-star-clock-and-site-errors/jacket_long.csv
      label: Dates, exposures and Julian dates read from jackets of batch F
    - path: findings/code/harvard-star-clock-and-site-errors/jacket_single.csv
      label: Times read from the jackets of single plates
    - path: findings/code/harvard-star-clock-and-site-errors/corrections_jackets.csv
      label: Second pass, result for each of the 804 plates first left open and 4 swap partners
    - path: findings/code/harvard-star-clock-and-site-errors/jacket_open.csv
      label: Dates, exposures, times and fields read from 537 jackets in the second pass
    - path: findings/code/harvard-star-clock-and-site-errors/overlap.csv
      label: Our times beside Guillochon's for the 64 plates in both entries
    - path: findings/code/harvard-star-clock-and-site-errors/verify.py
      label: Recomputes the counts and the darkness and horizon test
  repo: null
  data_inputs: "Exposure lists of about 420,000 plates from the public DASCH DR7 service, and plate jackets from Harvard Starglass, read 2026-12-28 and 2026-12-29"
credit:
  observed_by: "Harvard College Observatory; plates digitized by DASCH"
  measured_by: "Matt (@millarm) with Claude (Anthropic)"
  found_by: "Matt (@millarm) with Claude (Anthropic)"
data:
  survey: DASCH
  release: DR7
  usage_rules: "Public data; cite Grindlay et al. (2012), arXiv:1211.1051, and acknowledge NSF grants AST-0407380, AST-0909073 and AST-1313370"
known_check:
  date: "2026-12-29"
  sources:
    - "Skydex: all entries of this hunt, compared plate by plate"
  result: "64 of our plates also appear in James Guillochon's corrections: 42 that we correct and 22 that we list without a time. The other 1,278 corrected plates have no correction on Skydex. His entry had also flagged three of the batches (FA 1958, MC 1974-76, KA 1947-48) as wrong: the first without a correction, the other two as probably clock time read as star time."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/harvard-star-clock-and-site-errors/heights.csv", "x": "sun_height_deg", "y": ["field_height_deg"], "by": "time_used"}
    mode: "scatter"
    x_label: "Height of the Sun (degrees)"
    y_label: "Height of the photographed field (degrees)"
    highlight_x: [0.0, 90.0]
    series:
      - label: "As listed"
        style: points
        points:
          [[5.4, -3.9], [24.8, 57.6], [-7.4, -12.8], [17.7, -15.3], [6.3, 29.8], [49, 12.6], [30.5, 0.4], [54.1, -27.9],
           [63.8, 10], [26.3, -3.4], [35.6, 25.1], [44.6, -27.4], [53.7, -3.6], [62.5, 5.9], [5.7, -29.9], [14.4, -21.2],
           [23.4, 17.7], [-26.7, -4.7], [-10.9, -25.8], [4.4, -22.2], [-23.6, -33.6], [-0.1, 19.1], [17.3, -16.7], [38.2, -19.2],
           [-15.9, 16], [-5, -3.9], [-20.2, 8.3], [-10.2, 2.2], [3.4, 6.3], [21.9, 22.8], [30.4, 3.8], [45.8, 26.2],
           [-36.6, -10.8], [-27.7, -31.8], [-33.6, 0.6], [-24.5, 20], [-15.5, -27.4], [-29.9, -19.2], [-18.2, 3.7], [-4.7, 11.9],
           [4.3, 1.9], [12.9, -23.6], [-9.1, -25], [6, 16.9], [17.1, 29.7], [24.8, -24.4], [32.5, 14.6], [38.6, 29.7],
           [43.1, -15], [-37.2, -3.8], [-28.1, 18.5], [15.5, -15.7], [-53.3, -26.1], [-40.8, 2.3], [-31.8, 14.1], [-22.9, -36.3],
           [-46.9, -33.1], [-37.7, 29.5], [-17.2, -24.9], [-52.2, -29.9], [-43.1, -16.3], [-50.5, -33.2], [-41.4, -23.8], [-32, -5.8],
           [-23.1, 16.2], [-14.5, -31.9], [-6, -23.9], [2.1, 20.3], [10.2, -21.8], [17.4, -6.9], [23.7, -21.5], [29.1, -3.3],
           [33.2, 16.7], [35.7, -36.1], [36.4, -34.2], [-10, -7.9], [-1.4, 20], [6.8, -2.1], [15.1, -16], [22.3, 11.3],
           [28.6, -15.6], [33.8, 16.4], [37.4, -14.1], [-53.6, 5.2], [-44.4, -1.4], [-35.3, -21.3], [-26.3, 13.2], [-38.2, -29.9],
           [-28.9, -2.4], [-19.6, -29.8], [-10.2, -21.1], [-1.4, -3.3], [7.1, 16.7], [-33.2, 34.6], [8.1, -56.7], [16.4, -31.4],
           [24.2, -22.9], [39.7, 19.8], [43.8, -16.2], [45.9, -0.6], [-28.4, -43.1], [-10.7, -15.5], [-1.6, 4.9], [7.7, -40.6],
           [16.6, 12.4], [25.3, -22], [41.6, -21.3], [48.4, -5.5], [53.8, 9.7], [16, -22.5], [24.8, -42.7], [33.7, -17.7],
           [42.9, -42], [52, 5], [61, -41.1], [20.6, -19], [29.5, 1.2], [38.5, -12.1], [48.9, 24.2], [1.8, -37.6],
           [10.6, -27.6], [19.6, -10.8], [28.6, 7.7], [-0.6, -15.9], [8.2, 18.7], [17.1, -9.4], [25.7, 3.7], [34.8, 20.4],
           [43.8, -7], [52.6, -13.5], [58.5, 29.8], [5.1, -30.9], [14.1, 3.8], [23.1, 21.4], [32.2, -5.5], [40.3, 21.5],
           [38.1, 4], [46.9, -39], [59.6, -16], [-5.3, -9.8], [3.8, -30.5], [12.9, -22.1], [21.9, 33.9], [30.8, 18.4],
           [-28.2, -26.8], [-19.2, 31.9], [-10.2, -11.5], [-1.1, 0.4], [7.8, -24.8], [16.6, -14.2], [25, -0.7], [8.9, 20.5],
           [17.4, 1.7], [-47.4, -1.7], [-38.4, -23], [-49.4, -22.3], [-40.3, -6.4], [-31.3, -20.6], [-22.4, -3.2], [-13.7, 17.1],
           [-5.2, -10.7], [-53.8, 16.9], [-44.7, 34.5], [-35.7, 22.9], [-26.7, -8.5], [-17.9, 31.2], [-9.3, 21.9], [-0.9, 2.9],
           [7.1, 29.7], [14.7, 20.5], [-58.2, -10.9], [17, -6.6], [30.3, -7.6], [34.1, 9.5], [36.3, 23.8], [36.6, -14.7],
           [35, 9.2], [-44.5, -35.4], [-35.5, -16.9], [-26.5, -35.9], [-17.7, -10.9], [-9.1, 12.1], [-0.8, -22.7], [7.1, -12],
           [14.6, -21.8], [21.4, -6.5], [27.3, -20.2], [-44.9, -21.2], [-30.8, 1.7], [-21.8, -1.7], [-12.9, 21.8], [-4.1, -22.8],
           [4.4, -4.6], [18.4, 8.7], [27.3, 23.6], [-8.2, -27.9], [9.5, -32.7], [18.6, -22.4], [4.5, -9.5], [13.4, 3.5],
           [22.4, 23.4], [31.5, -16.9], [40.5, 3.4], [-5.7, -33.7], [0.2, -26.2], [9, -17.3], [20, 14.5], [-1.9, 29.8],
           [6.7, -14.6], [15.6, -1.4], [24.6, -14.4], [33.7, 4.8], [42.7, -13.5], [51.7, 17.5], [60.4, -12.4], [68.5, -3.7],
           [14.5, -24.3], [23, -16.4], [31.8, -5.9], [40.8, -17.7], [49.9, -1.7], [58.9, 17.7], [12.9, -31.9], [21.6, 9.3],
           [30.5, -30], [39.5, -16.7], [48.7, -28.7], [57.8, -11.6], [20.6, 17.3], [29.4, 34.9], [40.7, 21.7], [9.8, -46.3],
           [18.4, -20.3], [27.2, 24.9], [36.1, 1], [45.1, 19.8], [54.4, 30.9], [63.4, -6.5], [12.1, 31.2], [62.8, 22.7],
           [2.6, -37], [12, -31.2], [20.9, -23], [6.8, 7.2], [30.2, -17.2], [11, -9.7], [36.8, -6.6], [45.8, 3.6],
           [54.8, -5.7], [64, 3.1], [-4, -46.9], [4.7, -24.2], [13.5, -28.4], [22.5, -11.6], [31.5, -27.1], [40.6, -4.4],
           [49.6, -26.3], [58.3, 17.3], [66.4, -7.2], [-1.1, 21.3], [54.7, 20.6], [0.6, 38.7], [-31.5, -12.2], [-23, 6.8],
           [-14.1, 22.8], [-29.6, -8.3], [-20.7, -11.7], [-11.7, 11.4], [-2.4, -11.4], [6, 25.7], [12.9, -9], [21.6, 4.7],
           [29.9, -8.2], [37.6, 10.2], [44.4, 24], [49.9, -15.2], [53.3, 9.3], [54.2, -14.1], [-36.2, 17], [46.6, 31.6],
           [50.3, 25], [50.5, -6.9], [-63.1, 8.4], [35.7, 12.6], [33.4, -13.3], [19.6, -16], [44.6, -24.9], [37.7, -15.8],
           [31.3, -17.6], [15.8, -17.2], [7.3, -16.3], [44.5, -18.7], [44.4, -18.3], [28.3, -19.2], [20.5, -18.1], [53.4, -35.2],
           [41.1, -35.3], [50, -36.1], [54.9, -36.5], [50.9, -36], [36.7, -36.6], [58.3, -36.2], [48.1, -39.1], [41, -40.3],
           [48.5, -38.3], [65.2, -43.4], [65.1, -43.5], [57.1, -43.2], [65.6, -43.5], [53.6, -44.4], [26.1, -44], [25.9, -44.3],
           [38, -43.6], [50.1, -43.2], [61, -43.2], [58.3, -43.1], [60.2, -43.6], [71, -42.6], [23.1, -40.1], [46.8, -39.4],
           [7.2, -32.9], [35.3, -34.8], [57.3, -32.4], [68.9, -33.5], [37.9, -33], [7.4, -32.7], [18.6, -32.8], [31, -32.5],
           [43.6, -32.1], [56.1, -32.3], [17.8, -33.2], [30.2, -31.4], [42.8, -30.7], [67.1, -31.6], [66, -36.2], [61.8, -29.4],
           [63.7, -33.7], [2.2, -1.6], [16.6, -39], [22.4, -22.7], [4.8, 78.1], [-20.7, 16.5], [-29.2, -6.3], [-25.5, 26.2],
           [-28.9, 37.2], [-21.2, 24.1], [-18.8, 20.8], [-38.9, 44.4], [-33.3, 50.5], [-45.3, 66.9], [-49.6, 16.9], [-45.8, 18.1],
           [-60.3, 21.5], [-52.6, 20.9], [-65.1, 33.8], [18.5, 58.8], [9.6, 76.6], [11.8, -35], [38.4, 24.4], [31.9, 27.4],
           [41.2, 1.6], [43, 24.3], [29, -23.7], [23, -19.7], [38, -31.5], [0.7, -7.8], [-7.9, 10.3], [13.7, 26.1],
           [-34.3, 50.9], [-19.3, 45], [-28.5, 53.5], [-20.9, 58.7], [-38.1, 71.1], [-48.8, 69.2], [-51.6, 88.1], [-47.1, 31.7],
           [-34, 18.7], [-55.8, 61.8], [-33.6, 51.8], [-46.7, 75.8], [18.6, -7.7], [-22.3, 18.3], [-44.6, 69.7], [-64.6, 19.9],
           [-65.8, 10.2], [9.1, -4], [22.7, 17.6], [17.9, -5.4], [-12.2, -7.5], [30.2, 37.5], [52.5, -35.5], [41.6, -16.6],
           [18.9, 4.7], [-33.9, 28.6], [-29.2, 25.6], [-31.7, 48], [-32.9, 42.9], [-27.1, 28.7], [-60.6, 25.9], [2.2, 55.4],
           [-17, 58.6], [-6.4, 50.8], [21.5, 60.2], [2.3, 55.8], [24.6, -15.5], [22.8, 23.8], [61.5, -38.8], [62.3, -28.6]]
      - label: "Corrected"
        style: points
        points:
          [[-30.2, 74.5], [-35.7, 32.1], [-19.5, 26.2], [-31.1, 46.7], [-26.7, 45], [-28.2, 78.1], [-22.4, 86.1], [-19.8, 45.3],
           [-16.3, 73.9], [-26.3, 81], [-26.8, 59.1], [-25.8, 57.2], [-23.4, 79.9], [-19.8, 86.6], [-20.9, 56], [-24.5, 59.8],
           [-26.9, 58.5], [-20.3, 74.8], [-32, 45.5], [-40.6, 45.4], [-23.3, 44.1], [-38.9, 72.2], [-45.2, 45.3], [-43.4, 45.8],
           [-29.5, 56.1], [-36.6, 75.7], [-28.6, 72.1], [-35.7, 53.2], [-43.3, 68.5], [-48.2, 59.6], [-47.5, 70.6], [-40.6, 58.5],
           [-23.8, 67.9], [-31.1, 54.8], [-26.7, 85.8], [-33.9, 59.1], [-40.7, 57.5], [-31.6, 60.2], [-40.7, 88.9], [-49.8, 79.6],
           [-54.4, 53.8], [-57.1, 59.4], [-49.3, 58.7], [-57.4, 73.3], [-59.5, 44.2], [-58.1, 45.8], [-54, 76.6], [-48.4, 56.5],
           [-41.9, 60.8], [-28.2, 79.5], [-35.6, 58.2], [-65.2, 44.1], [-24.1, 46.2], [-34.5, 71], [-42, 74.5], [-49.4, 44.1],
           [-29.4, 45.4], [-37.2, 44.8], [-54.1, 46.3], [-25.1, 45.5], [-32.7, 70.9], [-26.7, 53.6], [-34.2, 59.8], [-42.1, 76.3],
           [-49.5, 55.2], [-56.5, 54.3], [-62.7, 58.3], [-67.4, 58.9], [-69.4, 60.1], [-67.8, 74.3], [-63.4, 59.9], [-57.3, 80.4],
           [-50.3, 56.1], [-42.9, 51], [-35.4, 52.9], [-56.4, 75.7], [-61.9, 71.5], [-65.5, 74.9], [-66.1, 44.6], [-63.4, 80],
           [-58.5, 44.4], [-52.3, 73.6], [-45.3, 44.2], [-21, 87.6], [-28.7, 74.1], [-36.2, 45.6], [-43.6, 74.1], [-29, 56.4],
           [-36.5, 81.8], [-43.8, 56.4], [-50.6, 60.6], [-56.1, 80.1], [-59.9, 56.2], [-31.4, 55.4], [-58.4, 30.1], [-59.8, 55],
           [-58.5, 59.6], [-47.1, 59.7], [-40.4, 60.8], [-33.3, 84.7], [-22.9, 41], [-35.9, 71.5], [-41.4, 68.2], [-45.6, 42.6],
           [-48.1, 74.8], [-48.6, 64.4], [-43.5, 45.3], [-38.6, 75.4], [-32.5, 73.2], [-19.6, 63.6], [-21.9, 41.3], [-22.8, 69.5],
           [-22.4, 41.4], [-20.6, 68.2], [-17.6, 41.7], [-22.7, 60.6], [-24.2, 87.6], [-24.4, 60.3], [-22.8, 66], [-22.6, 43.4],
           [-26.6, 46.2], [-29.5, 74.8], [-30.8, 71], [-22, 71.1], [-26.4, 58.5], [-29.5, 58.6], [-31.2, 73], [-31.5, 71.2],
           [-30.2, 75.1], [-27.5, 44.9], [-24.9, 44.4], [-28.9, 55.7], [-32.4, 89.1], [-34.5, 59.5], [-35, 57.7], [-34, 68.7],
           [-35, 88.8], [-32.8, 43.2], [-26.4, 60.9], [-31.7, 69.2], [-36.5, 55.8], [-40, 59.7], [-41.9, 58.8], [-42, 59],
           [-27.6, 45.3], [-34.6, 54.5], [-40.9, 74.9], [-46.3, 73.1], [-50.3, 46.3], [-52.5, 44.9], [-52.5, 73], [-54.8, 71.1],
           [-56.4, 62.2], [-21.4, 82.7], [-29, 59.2], [-26.5, 59.2], [-34, 74.5], [-41.6, 60.4], [-48.9, 80.8], [-55.9, 56.1],
           [-62, 58.8], [-23, 56.5], [-30.5, 52.5], [-38, 67.6], [-45.5, 58.4], [-52.7, 61.4], [-59.3, 68.4], [-64.7, 54.7],
           [-67.9, 56.5], [-68, 69.8], [-19.5, 66.2], [-67.8, 59.2], [-55.7, 59.6], [-48.6, 82.1], [-41.2, 59.5], [-33.7, 61.5],
           [-26.2, 82.7], [-31.1, 44.8], [-38.6, 70.2], [-46.1, 44.1], [-53.3, 74.7], [-59.8, 74.2], [-65.2, 46.3], [-68.4, 74.3],
           [-68.4, 45.8], [-65.1, 75.4], [-59.7, 45.6], [-25.5, 59.2], [-37.1, 87.2], [-44.3, 82.3], [-51, 59.3], [-56.9, 59.7],
           [-61.2, 78.4], [-43.5, 73.1], [-44.1, 68.4], [-30.9, 54.1], [-39.8, 45], [-42.3, 46.5], [-25.2, 59.6], [-28.9, 89.3],
           [-31.2, 59.5], [-32, 60.5], [-31.2, 89.1], [-19.2, 53.3], [-20.9, 58.4], [-25.1, 44.7], [-28.7, 74.4], [-18.9, 44.9],
           [-23.4, 72.3], [-26.8, 74.5], [-28.9, 44.4], [-29.5, 70.5], [-28.6, 44], [-26.2, 72.7], [-22.6, 43.7], [-17.9, 75.7],
           [-19, 61.9], [-21.4, 65.1], [-22.7, 76.5], [-22.5, 60.8], [-21, 83], [-18.3, 56.1], [-18.7, 44.6], [-21.4, 72.6],
           [-22.8, 45.2], [-22.9, 70.5], [-21.6, 45.6], [-18.9, 74.3], [-20.9, 56.5], [-22.5, 52.1], [-22.6, 68.6], [-17.5, 39.3],
           [-20.7, 66.5], [-22.6, 67.4], [-23.1, 38.3], [-22.3, 59.1], [-20.1, 61.8], [-16.8, 41.7], [-19.1, 43.8], [-17.5, 55],
           [-18.1, 50], [-22.4, 55.3], [-25.2, 59.6], [-21, 84.8], [-27.3, 60.4], [-23.1, 69.1], [-27.6, 58.2], [-26.4, 52.8],
           [-23.7, 75.7], [-19.7, 88.6], [-18.5, 38.9], [-23.2, 60.8], [-26.9, 46.1], [-29.3, 74.3], [-30.2, 45.3], [-29.6, 77],
           [-27.5, 45.9], [-24.1, 56.9], [-19.6, 59.9], [-20.5, 59.3], [-26, 69.7], [-27.8, 48], [-18.9, 60.2], [-25.8, 85.7],
           [-32.4, 59], [-24.2, 71.8], [-31.2, 60.5], [-37.6, 80.2], [-43.3, 59.7], [-47.3, 58.7], [-50.4, 59.3], [-51.5, 88],
           [-50.4, 58.7], [-47.3, 81.7], [-42.6, 58.7], [-36.7, 60.3], [-30.1, 82.7], [-23, 60.7], [-22.2, 55.6], [-40, 55.3],
           [-33.4, 65.2], [-19.2, 59.7], [-25.8, 76.2], [-27.7, 57.9], [-70.2, 62], [-63, 59.8], [-56.5, 68], [-68.5, 59.8],
           [-68.8, 60.4], [-57.5, 60.1], [-49.1, 59.3], [-44.6, 61.3], [-61.1, 61], [-65.8, 60.3], [-59.5, 60.7], [-56.5, 60.2],
           [-45.4, 60], [-48.7, 59.6], [-54.2, 61], [-53.5, 61.6], [-40.1, 60.9], [-55.9, 62.3], [-41.3, 57.9], [-34.1, 62],
           [-40.5, 59.2], [-45.1, 60.1], [-34.1, 58.5], [-46.2, 59.3], [-44.1, 58.8], [-19.9, 60], [-32.5, 59.1], [-32.7, 58.8],
           [-40.1, 59.3], [-44.5, 58.9], [-44.7, 58.9], [-21.1, 59.7], [-44, 58.9], [-31.3, 60.1], [-33.9, 58.8], [-39.7, 60.3],
           [-24.7, 65.3], [-38, 61.1], [-33.4, 61.5], [-26.4, 60.8], [-37.3, 60.9], [-26.7, 61.5], [-33, 60.7], [-36.7, 60.9],
           [-36.6, 61.1], [-32.9, 61.1], [-32.7, 59.6], [-36.4, 61.4], [-36.4, 62], [-25.9, 61.1], [-26.2, 57.3], [-28.2, 63.2],
           [-14.9, 35.2], [-17.1, 44.2], [-24.1, 33.3], [-25.5, 46.1], [-24.8, 42.2], [-21.5, 35.4], [-12.8, 20.7], [-32.6, 36],
           [-32.8, 59.7], [-32.6, 48.2], [-31.9, 45], [-37, 40.9], [-33.4, 50.4], [-33.5, 80], [-30.8, 38.4], [-25.8, 39.5],
           [-51.2, 45.2], [-57, 47], [-41.6, 40.5], [-29.9, 61.2], [-46, 41.7], [-61, 47.1], [-53.7, 61.5], [-49.7, 57.6],
           [-51.8, 83.6], [-48, 58.9], [-29.3, 60], [-26.2, 59.4], [-30.2, 51.3], [-20.4, 53.8], [-20.6, 58.1], [-23.4, 33],
           [-37.4, 55.2], [-27.3, 39.6], [-36.4, 48.3], [-31.6, 54.2], [-46.1, 60.5], [-51.6, 57.5], [-48.6, 77.7], [-37, 44.6],
           [-21, 31.4], [-23.8, 61.6], [-67.8, 75.2], [-58.9, 49.8], [-28.5, 43], [-69.6, 44.3], [-59.4, 53.5], [-37.9, 67.2],
           [-11.4, 63.6], [-63.6, 64.8], [-41.7, 87.8], [-52.4, 44.1], [-67, 65], [-51.2, 55], [-35.1, 53.4], [-31.5, 65.4],
           [-22, 58.1], [-29.5, 22], [-33.9, 27.3], [-35.7, 64.5], [-24, 56], [-53.4, 53.7], [-43.9, 44.4], [-27.4, 31.1],
           [-58.6, 76.9], [-52.7, 81.2], [-19.5, 44.1], [-57.9, 60.3], [-37.4, 70.8], [-18.8, 58.1], [-15.1, 36.1], [-19.2, 37.5]]
---

## Plain-language summary
Harvard's old sky photographs are used to see how stars changed long ago, so each needs the right time and place. We found 1,320 with a wrong one and worked out the right one, and 559 others that cannot be right as listed. A few pictures had even been filed under another plate's number.

## Introduction
[James Guillochon](https://skydex.org/harvard-plate-dates-and-times) and [Michael Coughlin](https://skydex.org/harvard-fa-plate-times-1949-1954) corrected about 4,000 Harvard plates. We tested nearly the whole catalogue in another way: was it dark, and was the field above the horizon?

## Methods
We computed the height of the Sun and of the field for each listed exposure, and looked for runs of plates that fail. For each run we tried simple mix-ups. A clock reading taken for star time leaves a trace: the listed start falls on a whole minute of star time, which happens by chance for about one plate in eight. We then read the paper jackets where photographs exist. In a second pass we read 537 jackets of the 804 plates still open. We did the analysis with Claude (Anthropic).

## Results
| Batch | Plates | What happened | Possible as listed | Corrected |
| --- | --- | --- | --- | --- |
| A: red Damon camera, 1981-84 | 284 | Site listed as Chile, was New Zealand | 20 of 282 | 282 of 282 |
| B: FA, 1958 | 182 | Mountain time read as star time, and the site's longitude is off by 34 degrees | 0 of 54 | 54 of 54 |
| C: MC, 1974-76 | 218 | Eastern time read as star time | 37 of 76 | 72 of 76 (4 left out) |
| D: FA, 1948-49 | 175 | Mountain time read as star time | 3 of 6 | 6 of 6 |
| E: KA, 1947-48 | 167 | Eastern time read as star time | not measured | not measured |
| F: impossible length | 36 | Start or end mistyped | 0 | 36 fit the jacket |
| G: single plates | 10 | Various | 0 | 10 fit the jacket |
| H: read from jackets | 248 | Mistyped times, dates and plate numbers | 3 swap partners | 248 fit the sky |

The last two columns count exposures, for A to D only those whose field was measured from its stars. Clock times drawn at random fit 35 of 100 fields in batches B and C.

- **A:** the times are right. Three jackets we read give Universal Time, but none names the observatory, so the site rests on the sky test.
- **B:** all 183 exposures start on a whole star minute, for the wrong longitude in the catalogue (139.54 instead of 105.82 degrees west).
- **C:** 25 jackets give a clock time; 24 agree within two minutes, and five say "EST". Five Julian dates agree within ten minutes, too.
- **F:** the catalogue lists exposures of 12 hours to several days. The jackets we could read say 3 to 132 minutes.
- **H:** 188 plates have a time or Julian date on the jacket. For 38 more, only one listed clock reading fits the jacket; for five the month was mistyped.
- **Swapped pictures:** MF 25561 and 25721, MF 31525 and 31539, B 18681 and 18690, BI 1969 and 2004, IR 830 and 1262. Each jacket names the field measured on the other. For BI 2004 only the night is known.
- **Wrong plate number:** the picture listed as MC 15579 is MC 15179, MF 3524 is MF 3549, MF 23752 is MF 23652, I 29800 is I 28900, MD 30902 is MD 30792, I 5876 is IR 5876, AM 14387 is AM 14587, and I 17557 is I 17357.
- **Do not use yet:** 27 pictures show another field than the jacket names, while the listed time suits the jacket's field. Either the wrong plate was scanned or the star match is wrong.
- **Test of the jacket times:** of 165 single plates with a time on the jacket, 149 were possible at that time. Times spread evenly over the same day fit 54 of 165.
- **Against Guillochon's entry:** 19 plates have a time in both that he calls confirmed. 16 agree within 75 minutes. For AM 2144 and AM 2271 the jacket's Julian date supports ours; AM 2145 rests on the jacket date and the sky. For the other 23 shared plates he marked the hour doubtful, and we give one.

## Discussion
- 622 plates are marked confirmed: a jacket, or a measured field that is impossible as listed and fits when corrected. The other 698 are probable, and batches D and E lean mostly on darkness and the whole star minutes.
- Corrected dates may be a day off where no jacket was read. In batches B and C, four of 86 jackets give a neighbouring date, and we used the jacket's for three of them.
- We left out plates in batches B to E that the rule does not fit.
- The 559 plates without a time need their logbooks read. For 16 the jacket gives the right night only, and for 67 we list two possible times. For 22, use the date or time in Guillochon's entry.
- We read each jacket once, so a few misreadings are possible.
- Swapped pictures can pass our test, so there may be more.

## Corrections
- 2026-12-29: Added 248 plates corrected from their jackets, and `corrections_jackets.csv`. The list without a corrected time falls from 804 plates to 559.
- 2026-12-29: The first version said that none of its 1,072 plates had a correction on Skydex. That was wrong: ten are in Guillochon's entry, and so are 54 of the plates we listed as open. Our comparison had missed plate numbers written without leading zeros. `overlap.csv` lists them all.
