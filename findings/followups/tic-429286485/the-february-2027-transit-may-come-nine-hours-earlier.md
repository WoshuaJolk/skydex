---
parent: tic-429286485
id: the-february-2027-transit-may-come-nine-hours-earlier
title: "The February 2027 transit of TIC 429286485 may come almost nine hours earlier than forecast"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The nine transit times hold in our own TESS light curves. But three timing patterns fit them. Two agree with the forecast of 20 February, 04:25 UTC. The third puts the transit on 19 February at 19:42. One transit in January can decide."
reproduce:
  command: cd findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/mast.py
      label: "Lists the public light curves"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/mast.txt
      label: "Its output"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/nbl.py
      label: "Lists the neighbour stars"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/tt.py
      label: "Transit times"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/tt.txt
      label: "Its output"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/tt.json
      label: "All times"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/pat.py
      label: "Patterns that fit the times"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/pat_ours.txt
      label: "Its output, our times"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/pat_entry.txt
      label: "Its output, times of the entry"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/plan.py
      label: "Coming transits and fake planets"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/plan.txt
      label: "Its output"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/egress.py
      label: "What each pattern says for the start of sector 36"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/egress.txt
      label: "Its output"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/start.py
      label: "Start of sector 36 with neighbour stars"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/start.txt
      label: "Its output"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/pts.py
      label: "Points of the plot"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/pts_t.csv
      label: "Transit times"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/c_1070.csv
      label: "Curve, 1070 days"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/c_1358.csv
      label: "Curve, 1358 days"
    - path: findings/followups/tic-429286485/code/the-february-2027-transit-may-come-nine-hours-earlier/c_1581.csv
      label: "Curve, 1581 days"
  data_inputs: "TESS images (TESScut) and public light curves (QLP, TESS-SPOC, SPOC, TARS) of sectors 9, 36, 63, 90 and 100 (MAST)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Late (+) or early (−), minutes"
  series:
    - label: "Our transit times"
      color: "#C2410C"
      style: points
      points:
        - [2019.166, 34.3, 16.4]
        - [2019.211, 37.6, 6.0]
        - [2021.226, -125.0, 3.6]
        - [2023.197, 133.9, 2.5]
        - [2023.241, 119.3, 4.0]
        - [2025.212, -95.0, 3.5]
        - [2025.257, -86.5, 3.1]
        - [2026.108, 37.0, 3.1]
        - [2026.152, 37.4, 3.7]
    - label: "Wave of 1070 days"
      color: "#2855A7"
      style: line
      points:
        - [2018.942, -43.5]
        - [2018.987, -32.3]
        - [2019.032, -20.0]
        - [2019.076, -6.6]
        - [2019.121, 7.7]
        - [2019.166, 22.8]
        - [2019.211, 38.5]
        - [2019.255, 54.7]
        - [2019.3, 71.2]
        - [2019.345, 87.8]
        - [2019.39, 104.4]
        - [2019.435, 120.8]
        - [2019.479, 136.9]
        - [2019.524, 152.4]
        - [2019.569, 167.3]
        - [2019.614, 181.3]
        - [2019.659, 194.4]
        - [2019.703, 206.3]
        - [2019.748, 217.1]
        - [2019.793, 226.5]
        - [2019.838, 234.4]
        - [2019.882, 240.9]
        - [2019.927, 245.7]
        - [2019.972, 248.9]
        - [2020.017, 250.4]
        - [2020.062, 250.1]
        - [2020.106, 248.2]
        - [2020.151, 244.5]
        - [2020.196, 239.0]
        - [2020.241, 231.9]
        - [2020.286, 223.2]
        - [2020.33, 213.0]
        - [2020.375, 201.2]
        - [2020.42, 188.1]
        - [2020.465, 173.7]
        - [2020.509, 158.1]
        - [2020.554, 141.6]
        - [2020.599, 124.1]
        - [2020.644, 105.9]
        - [2020.689, 87.1]
        - [2020.733, 68.0]
        - [2020.778, 48.5]
        - [2020.823, 29.0]
        - [2020.868, 9.5]
        - [2020.913, -9.7]
        - [2020.957, -28.6]
        - [2021.002, -46.8]
        - [2021.047, -64.3]
        - [2021.092, -81.0]
        - [2021.136, -96.7]
        - [2021.181, -111.2]
        - [2021.226, -124.4]
        - [2021.271, -136.3]
        - [2021.316, -146.7]
        - [2021.36, -155.6]
        - [2021.405, -162.9]
        - [2021.45, -168.5]
        - [2021.495, -172.4]
        - [2021.54, -174.5]
        - [2021.584, -174.9]
        - [2021.629, -173.6]
        - [2021.674, -170.6]
        - [2021.719, -165.9]
        - [2021.763, -159.6]
        - [2021.808, -151.8]
        - [2021.853, -142.5]
        - [2021.898, -131.9]
        - [2021.943, -120.1]
        - [2021.987, -107.1]
        - [2022.032, -93.2]
        - [2022.077, -78.4]
        - [2022.122, -62.9]
        - [2022.167, -46.9]
        - [2022.211, -30.5]
        - [2022.256, -13.9]
        - [2022.301, 2.7]
        - [2022.346, 19.2]
        - [2022.39, 35.5]
        - [2022.435, 51.2]
        - [2022.48, 66.4]
        - [2022.525, 80.8]
        - [2022.57, 94.3]
        - [2022.614, 106.7]
        - [2022.659, 118.0]
        - [2022.704, 127.9]
        - [2022.749, 136.5]
        - [2022.794, 143.6]
        - [2022.838, 149.1]
        - [2022.883, 152.9]
        - [2022.928, 155.1]
        - [2022.973, 155.6]
        - [2023.017, 154.3]
        - [2023.062, 151.3]
        - [2023.107, 146.6]
        - [2023.152, 140.2]
        - [2023.197, 132.2]
        - [2023.241, 122.5]
        - [2023.286, 111.4]
        - [2023.331, 98.8]
        - [2023.376, 84.9]
        - [2023.421, 69.8]
        - [2023.465, 53.6]
        - [2023.51, 36.5]
        - [2023.555, 18.6]
        - [2023.6, 0.1]
        - [2023.644, -19.0]
        - [2023.689, -38.3]
        - [2023.734, -57.9]
        - [2023.779, -77.4]
        - [2023.824, -96.7]
        - [2023.868, -115.7]
        - [2023.913, -134.2]
        - [2023.958, -152.1]
        - [2024.003, -169.1]
        - [2024.048, -185.2]
        - [2024.092, -200.2]
        - [2024.137, -214.0]
        - [2024.182, -226.5]
        - [2024.227, -237.5]
        - [2024.271, -247.0]
        - [2024.316, -254.9]
        - [2024.361, -261.2]
        - [2024.406, -265.8]
        - [2024.451, -268.7]
        - [2024.495, -269.8]
        - [2024.54, -269.2]
        - [2024.585, -266.9]
        - [2024.63, -262.9]
        - [2024.675, -257.2]
        - [2024.719, -250.1]
        - [2024.764, -241.4]
        - [2024.809, -231.3]
        - [2024.854, -220.0]
        - [2024.898, -207.4]
        - [2024.943, -193.9]
        - [2024.988, -179.4]
        - [2025.033, -164.2]
        - [2025.078, -148.4]
        - [2025.122, -132.1]
        - [2025.167, -115.6]
        - [2025.212, -99.0]
        - [2025.257, -82.4]
        - [2025.302, -66.0]
        - [2025.346, -50.1]
        - [2025.391, -34.6]
        - [2025.436, -19.9]
        - [2025.481, -6.0]
        - [2025.525, 6.9]
        - [2025.57, 18.6]
        - [2025.615, 29.1]
        - [2025.66, 38.3]
        - [2025.705, 46.0]
        - [2025.749, 52.1]
        - [2025.794, 56.7]
        - [2025.839, 59.6]
        - [2025.884, 60.8]
        - [2025.929, 60.2]
        - [2025.973, 57.9]
        - [2026.018, 53.9]
        - [2026.063, 48.2]
        - [2026.108, 40.8]
        - [2026.152, 31.8]
        - [2026.197, 21.3]
        - [2026.242, 9.3]
        - [2026.287, -4.1]
        - [2026.332, -18.7]
        - [2026.376, -34.4]
        - [2026.421, -51.2]
        - [2026.466, -68.8]
        - [2026.511, -87.1]
        - [2026.556, -105.9]
        - [2026.6, -125.2]
        - [2026.645, -144.7]
        - [2026.69, -164.2]
        - [2026.735, -183.6]
        - [2026.779, -202.8]
        - [2026.824, -221.5]
        - [2026.869, -239.7]
        - [2026.914, -257.1]
        - [2026.959, -273.6]
        - [2027.003, -289.0]
        - [2027.048, -303.3]
        - [2027.093, -316.4]
        - [2027.138, -328.0]
        - [2027.183, -338.1]
        - [2027.227, -346.7]
        - [2027.272, -353.7]
        - [2027.317, -359.0]
        - [2027.362, -362.6]
        - [2027.406, -364.4]
        - [2027.451, -364.5]
        - [2027.496, -362.9]
        - [2027.541, -359.6]
        - [2027.586, -354.6]
        - [2027.63, -348.1]
        - [2027.675, -340.0]
        - [2027.72, -330.5]
        - [2027.765, -319.6]
        - [2027.81, -307.6]
        - [2027.854, -294.4]
    - label: "Wave of 1360 days"
      color: "#7C7C7C"
      style: line
      points:
        - [2018.942, -10.1]
        - [2018.987, -0.6]
        - [2019.032, 8.5]
        - [2019.076, 17.3]
        - [2019.121, 25.8]
        - [2019.166, 33.8]
        - [2019.211, 41.4]
        - [2019.255, 48.4]
        - [2019.3, 55.0]
        - [2019.345, 60.9]
        - [2019.39, 66.2]
        - [2019.435, 70.9]
        - [2019.479, 75.0]
        - [2019.524, 78.4]
        - [2019.569, 81.0]
        - [2019.614, 83.0]
        - [2019.659, 84.3]
        - [2019.703, 84.8]
        - [2019.748, 84.6]
        - [2019.793, 83.7]
        - [2019.838, 82.2]
        - [2019.882, 79.9]
        - [2019.927, 76.9]
        - [2019.972, 73.3]
        - [2020.017, 69.1]
        - [2020.062, 64.3]
        - [2020.106, 58.9]
        - [2020.151, 52.9]
        - [2020.196, 46.5]
        - [2020.241, 39.6]
        - [2020.286, 32.3]
        - [2020.33, 24.6]
        - [2020.375, 16.6]
        - [2020.42, 8.4]
        - [2020.465, -0.1]
        - [2020.509, -8.8]
        - [2020.554, -17.5]
        - [2020.599, -26.4]
        - [2020.644, -35.2]
        - [2020.689, -44.0]
        - [2020.733, -52.7]
        - [2020.778, -61.3]
        - [2020.823, -69.6]
        - [2020.868, -77.7]
        - [2020.913, -85.5]
        - [2020.957, -92.9]
        - [2021.002, -99.9]
        - [2021.047, -106.5]
        - [2021.092, -112.6]
        - [2021.136, -118.1]
        - [2021.181, -123.1]
        - [2021.226, -127.6]
        - [2021.271, -131.4]
        - [2021.316, -134.5]
        - [2021.36, -137.0]
        - [2021.405, -138.8]
        - [2021.45, -139.9]
        - [2021.495, -140.3]
        - [2021.54, -140.0]
        - [2021.584, -138.9]
        - [2021.629, -137.2]
        - [2021.674, -134.7]
        - [2021.719, -131.6]
        - [2021.763, -127.7]
        - [2021.808, -123.2]
        - [2021.853, -118.1]
        - [2021.898, -112.3]
        - [2021.943, -106.0]
        - [2021.987, -99.1]
        - [2022.032, -91.7]
        - [2022.077, -83.8]
        - [2022.122, -75.5]
        - [2022.167, -66.7]
        - [2022.211, -57.7]
        - [2022.256, -48.3]
        - [2022.301, -38.7]
        - [2022.346, -28.9]
        - [2022.39, -18.9]
        - [2022.435, -8.9]
        - [2022.48, 1.2]
        - [2022.525, 11.2]
        - [2022.57, 21.2]
        - [2022.614, 31.1]
        - [2022.659, 40.8]
        - [2022.704, 50.2]
        - [2022.749, 59.4]
        - [2022.794, 68.2]
        - [2022.838, 76.7]
        - [2022.883, 84.7]
        - [2022.928, 92.3]
        - [2022.973, 99.3]
        - [2023.017, 105.9]
        - [2023.062, 111.8]
        - [2023.107, 117.2]
        - [2023.152, 121.9]
        - [2023.197, 125.9]
        - [2023.241, 129.3]
        - [2023.286, 132.0]
        - [2023.331, 134.0]
        - [2023.376, 135.3]
        - [2023.421, 135.8]
        - [2023.465, 135.7]
        - [2023.51, 134.8]
        - [2023.555, 133.2]
        - [2023.6, 130.9]
        - [2023.644, 128.0]
        - [2023.689, 124.4]
        - [2023.734, 120.2]
        - [2023.779, 115.4]
        - [2023.824, 110.0]
        - [2023.868, 104.1]
        - [2023.913, 97.6]
        - [2023.958, 90.8]
        - [2024.003, 83.5]
        - [2024.048, 75.8]
        - [2024.092, 67.8]
        - [2024.137, 59.5]
        - [2024.182, 51.1]
        - [2024.227, 42.4]
        - [2024.271, 33.6]
        - [2024.316, 24.8]
        - [2024.361, 16.0]
        - [2024.406, 7.2]
        - [2024.451, -1.5]
        - [2024.495, -10.1]
        - [2024.54, -18.4]
        - [2024.585, -26.5]
        - [2024.63, -34.3]
        - [2024.675, -41.7]
        - [2024.719, -48.8]
        - [2024.764, -55.3]
        - [2024.809, -61.4]
        - [2024.854, -67.0]
        - [2024.898, -72.0]
        - [2024.943, -76.5]
        - [2024.988, -80.3]
        - [2025.033, -83.4]
        - [2025.078, -85.9]
        - [2025.122, -87.7]
        - [2025.167, -88.9]
        - [2025.212, -89.3]
        - [2025.257, -89.0]
        - [2025.302, -87.9]
        - [2025.346, -86.2]
        - [2025.391, -83.7]
        - [2025.436, -80.6]
        - [2025.481, -76.8]
        - [2025.525, -72.3]
        - [2025.57, -67.2]
        - [2025.615, -61.4]
        - [2025.66, -55.1]
        - [2025.705, -48.2]
        - [2025.749, -40.8]
        - [2025.794, -32.9]
        - [2025.839, -24.6]
        - [2025.884, -15.9]
        - [2025.929, -6.8]
        - [2025.973, 2.5]
        - [2026.018, 12.2]
        - [2026.063, 22.0]
        - [2026.108, 31.9]
        - [2026.152, 41.9]
        - [2026.197, 52.0]
        - [2026.242, 62.1]
        - [2026.287, 72.1]
        - [2026.332, 81.9]
        - [2026.376, 91.6]
        - [2026.421, 101.1]
        - [2026.466, 110.2]
        - [2026.511, 119.1]
        - [2026.556, 127.5]
        - [2026.6, 135.6]
        - [2026.645, 143.2]
        - [2026.69, 150.2]
        - [2026.735, 156.8]
        - [2026.779, 162.7]
        - [2026.824, 168.1]
        - [2026.869, 172.8]
        - [2026.914, 176.9]
        - [2026.959, 180.3]
        - [2027.003, 183.0]
        - [2027.048, 185.0]
        - [2027.093, 186.3]
        - [2027.138, 186.8]
        - [2027.183, 186.7]
        - [2027.227, 185.8]
        - [2027.272, 184.3]
        - [2027.317, 182.0]
        - [2027.362, 179.1]
        - [2027.406, 175.5]
        - [2027.451, 171.3]
        - [2027.496, 166.5]
        - [2027.541, 161.1]
        - [2027.586, 155.2]
        - [2027.63, 148.8]
        - [2027.675, 141.9]
        - [2027.72, 134.6]
        - [2027.765, 127.0]
        - [2027.81, 119.0]
        - [2027.854, 110.7]
    - label: "Wave of 1580 days"
      color: "#2E7D32"
      style: line
      points:
        - [2018.942, 62.7]
        - [2018.987, 59.3]
        - [2019.032, 55.4]
        - [2019.076, 51.1]
        - [2019.121, 46.3]
        - [2019.166, 41.2]
        - [2019.211, 35.6]
        - [2019.255, 29.7]
        - [2019.3, 23.4]
        - [2019.345, 16.9]
        - [2019.39, 10.1]
        - [2019.435, 3.0]
        - [2019.479, -4.3]
        - [2019.524, -11.7]
        - [2019.569, -19.3]
        - [2019.614, -27.0]
        - [2019.659, -34.7]
        - [2019.703, -42.5]
        - [2019.748, -50.3]
        - [2019.793, -58.0]
        - [2019.838, -65.7]
        - [2019.882, -73.3]
        - [2019.927, -80.7]
        - [2019.972, -88.0]
        - [2020.017, -95.0]
        - [2020.062, -101.8]
        - [2020.106, -108.3]
        - [2020.151, -114.6]
        - [2020.196, -120.5]
        - [2020.241, -126.0]
        - [2020.286, -131.1]
        - [2020.33, -135.9]
        - [2020.375, -140.2]
        - [2020.42, -144.0]
        - [2020.465, -147.4]
        - [2020.509, -150.3]
        - [2020.554, -152.6]
        - [2020.599, -154.5]
        - [2020.644, -155.8]
        - [2020.689, -156.6]
        - [2020.733, -156.9]
        - [2020.778, -156.6]
        - [2020.823, -155.7]
        - [2020.868, -154.3]
        - [2020.913, -152.4]
        - [2020.957, -149.9]
        - [2021.002, -146.9]
        - [2021.047, -143.4]
        - [2021.092, -139.4]
        - [2021.136, -134.8]
        - [2021.181, -129.8]
        - [2021.226, -124.4]
        - [2021.271, -118.5]
        - [2021.316, -112.1]
        - [2021.36, -105.4]
        - [2021.405, -98.3]
        - [2021.45, -90.9]
        - [2021.495, -83.2]
        - [2021.54, -75.2]
        - [2021.584, -66.9]
        - [2021.629, -58.4]
        - [2021.674, -49.7]
        - [2021.719, -40.9]
        - [2021.763, -32.0]
        - [2021.808, -23.0]
        - [2021.853, -13.9]
        - [2021.898, -4.8]
        - [2021.943, 4.2]
        - [2021.987, 13.2]
        - [2022.032, 22.1]
        - [2022.077, 30.8]
        - [2022.122, 39.4]
        - [2022.167, 47.8]
        - [2022.211, 56.0]
        - [2022.256, 63.9]
        - [2022.301, 71.5]
        - [2022.346, 78.8]
        - [2022.39, 85.7]
        - [2022.435, 92.3]
        - [2022.48, 98.4]
        - [2022.525, 104.1]
        - [2022.57, 109.4]
        - [2022.614, 114.2]
        - [2022.659, 118.5]
        - [2022.704, 122.3]
        - [2022.749, 125.7]
        - [2022.794, 128.4]
        - [2022.838, 130.7]
        - [2022.883, 132.4]
        - [2022.928, 133.6]
        - [2022.973, 134.2]
        - [2023.017, 134.2]
        - [2023.062, 133.7]
        - [2023.107, 132.7]
        - [2023.152, 131.2]
        - [2023.197, 129.1]
        - [2023.241, 126.5]
        - [2023.286, 123.4]
        - [2023.331, 119.8]
        - [2023.376, 115.8]
        - [2023.421, 111.3]
        - [2023.465, 106.4]
        - [2023.51, 101.1]
        - [2023.555, 95.4]
        - [2023.6, 89.4]
        - [2023.644, 83.0]
        - [2023.689, 76.4]
        - [2023.734, 69.5]
        - [2023.779, 62.3]
        - [2023.824, 55.0]
        - [2023.868, 47.5]
        - [2023.913, 39.9]
        - [2023.958, 32.2]
        - [2024.003, 24.4]
        - [2024.048, 16.6]
        - [2024.092, 8.8]
        - [2024.137, 1.1]
        - [2024.182, -6.6]
        - [2024.227, -14.1]
        - [2024.271, -21.4]
        - [2024.316, -28.6]
        - [2024.361, -35.6]
        - [2024.406, -42.3]
        - [2024.451, -48.7]
        - [2024.495, -54.8]
        - [2024.54, -60.6]
        - [2024.585, -66.0]
        - [2024.63, -71.0]
        - [2024.675, -75.6]
        - [2024.719, -79.7]
        - [2024.764, -83.4]
        - [2024.809, -86.6]
        - [2024.854, -89.3]
        - [2024.898, -91.5]
        - [2024.943, -93.2]
        - [2024.988, -94.3]
        - [2025.033, -94.9]
        - [2025.078, -95.0]
        - [2025.122, -94.5]
        - [2025.167, -93.5]
        - [2025.212, -91.9]
        - [2025.257, -89.8]
        - [2025.302, -87.1]
        - [2025.346, -83.9]
        - [2025.391, -80.2]
        - [2025.436, -76.0]
        - [2025.481, -71.3]
        - [2025.525, -66.1]
        - [2025.57, -60.5]
        - [2025.615, -54.5]
        - [2025.66, -48.0]
        - [2025.705, -41.1]
        - [2025.749, -33.9]
        - [2025.794, -26.4]
        - [2025.839, -18.6]
        - [2025.884, -10.5]
        - [2025.929, -2.1]
        - [2025.973, 6.4]
        - [2026.018, 15.2]
        - [2026.063, 24.0]
        - [2026.108, 33.0]
        - [2026.152, 42.0]
        - [2026.197, 51.1]
        - [2026.242, 60.2]
        - [2026.287, 69.2]
        - [2026.332, 78.1]
        - [2026.376, 87.0]
        - [2026.421, 95.7]
        - [2026.466, 104.2]
        - [2026.511, 112.5]
        - [2026.556, 120.6]
        - [2026.6, 128.4]
        - [2026.645, 135.9]
        - [2026.69, 143.1]
        - [2026.735, 149.9]
        - [2026.779, 156.3]
        - [2026.824, 162.3]
        - [2026.869, 167.9]
        - [2026.914, 173.0]
        - [2026.959, 177.6]
        - [2027.003, 181.8]
        - [2027.048, 185.4]
        - [2027.093, 188.5]
        - [2027.138, 191.1]
        - [2027.183, 193.2]
        - [2027.227, 194.7]
        - [2027.272, 195.7]
        - [2027.317, 196.1]
        - [2027.362, 196.0]
        - [2027.406, 195.3]
        - [2027.451, 194.1]
        - [2027.496, 192.3]
        - [2027.541, 190.1]
        - [2027.586, 187.3]
        - [2027.63, 184.1]
        - [2027.675, 180.3]
        - [2027.72, 176.1]
        - [2027.765, 171.5]
        - [2027.81, 166.4]
        - [2027.854, 161.0]
evidence:
  - label: "Our transit times against the entry"
    value: "within 3 minutes for seven of nine; 8 to 13 minutes for two"
  - label: "Patterns that fit"
    value: "waves of 1070, 1360 and 1580 days"
  - label: "Forecast, short wave"
    value: "19 February 2027, about 19:42 UTC"
  - label: "Forecast, longer waves"
    value: "20 February 2027, about 04:20 UTC; entry 04:25"
  - label: "chi2 of the three waves, our times"
    value: "3.8, 9.5, 5.0"
  - label: "chi2 of the three waves, times of the entry"
    value: "5.5, 2.0, 2.3"
  - label: "Fake planets with the same doubt"
    value: "28% of 400"
---

## Findings

**The nine transits are real and their times are right. But the forecast for February 2027 is not safe: a second pattern fits as well and puts the transit almost 9 hours earlier.** The entry says 20 February 2027, 04:25 UTC, give or take 25 minutes, "if the timing pattern holds". It does not say how it chose the pattern. It gives no code either, so we started again from the TESS images.

**1. We see the same transits at the same times.** We made our own light curves from the TESS images and also used up to three public ones. The transits come up to about two hours early or late, as the entry says.

| TESS sector | Our time (BJD − 2457000) | Error (min) | Minus the entry (min) |
|---|---|---|---|
| 9 | 1544.860 | 16 | +3 |
| 9 | 1561.220 | 6 | 0 |
| 36 | 2297.216 | 4 | +2 |
| 63 | 3017.146 | 3 | 0 |
| 63 | 3033.494 | 4 | −9 |
| 90 | 3753.097 | 4 | −8 to −13 |
| 90 | 3769.460 | 3 | −2 to −3 |
| 100 | 4080.346 | 3 | −1 |
| 100 | 4096.705 | 4 | 0 |

**2. Three patterns fit these times.** The usual pattern from a second planet is a wave: transits drift late, then early, and so on. TESS looked only five times in seven years, so the length of the wave is not fixed. The table gives chi2 for nine times and five free numbers. We allowed 4 extra minutes of scatter, because real patterns are not perfect waves.

| Length of the wave | Largest shift | chi2, our times | chi2, times of the entry | Transit of February 2027 (UTC) |
|---|---|---|---|---|
| 1070 days | 188 min | **3.8** | 5.5 | **19 Feb, about 19:42** |
| 1360 days | 126 min | 9.5 | **2.0** | 20 Feb, about 04:20 |
| 1580 days | 130 min | 5.0 | 2.3 | 20 Feb, about 04:20 |

The two longer waves agree with the forecast of the entry. The short wave does not. With our times it fits best, and with the times of the entry it is only 3.5 worse. The nine times cannot decide.

**3. This is no rare accident.** We made 400 fake planets with one wave of 130 minutes, seen at the same nine times. In 28% of them, patterns that fit almost equally well disagree by more than 2 hours about February 2027. In 12%, the best pattern is wrong by more than one hour.

## When to look

The waves can be told apart before February. One transit is enough, because the times differ by 8 to 9 hours. A dip of 0.19% needs a telescope of about one metre and good conditions.

| Transit | Short wave (UTC) | Can be seen from | Longer waves (UTC) | Can be seen from |
|---|---|---|---|---|
| 1 or 2 January 2027 | 1 Jan, 18:34 | Western Australia | 2 Jan, 02:26 | South Africa (near dawn) |
| 18 January | 02:55 | Canary Islands | 11:04 | Hawaii |
| 3 February | 11:18 | Hawaii | 19:41 | Western Australia |
| 19 or 20 February | 19 Feb, 19:42 | Western Australia, South Africa | 20 Feb, 04:20 | Chile, Canary Islands |

These are times on Earth for the middle of the transit. For each wave they are good to about 10 to 15 minutes. If no transit comes at either time, the pattern is not a single wave.

## A test that did not work

Sector 36 starts at the end of the transit before the one that TESS saw. The three waves put this end up to 19 minutes apart. So we looked for the last part of that transit. The telescope was still settling then. We used 119 neighbour stars on the same detector to remove this. The rest noise is 0.18%, as large as the transit itself. The test says nothing.

## How we did it

**Times.** Each transit got its own middle and depth, with the same length and shape for all. A smooth curve took out the star spots within 11 hours on both sides. Errors come from 60 fits with shifted residuals. The clock of our curves is the clock of the public light curves of this star.

**Waves.** We tried all lengths from 35 to 8000 days in fine steps. Only the three above come within 4 of the best chi2 with our times or with the times of the entry.

## Limits

- We left one public light curve (TARS) out of the final times. It is noisier than the others and is 32 minutes off for one transit.
- We assume one simple wave. Two waves, or orbits that are not round, allow more patterns and make the forecast less sure.
- We did not test if the object is a planet. The entry calls it a candidate, and this does not change.
- We did not look for transits of a second planet.

## Next steps

- One transit time from January or February 2027 fixes the pattern, and with it a first idea of the second planet.
- Anyone who watches on 20 February should also plan for the evening of 19 February.
