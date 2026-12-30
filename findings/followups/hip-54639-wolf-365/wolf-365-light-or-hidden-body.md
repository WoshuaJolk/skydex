---
parent: hip-54639-wolf-365
id: wolf-365-light-or-hidden-body
title: "Is the faint light beside Wolf 365 the body that pulls at it? Not excluded, and not shown"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "The light in Gemini's pictures stands 0.205 arcseconds from Wolf 365 at 315° (or 135°). The hidden body needs that direction there. But only 4 to 7 of 100 orbits reach that far, and a camera fault could stand there, too. A picture with the camera turned could settle it."
images:
  figure: findings/followups/hip-54639-wolf-365/assets/wolf-365-light-or-hidden-body/figure.webp
  figure_caption: "Average of 6,000 very short pictures in each color, 18 February 2025. Solid orange: the light. Dashed: its mirror point, which this method can't tell from it. Blue circle: where a pattern of the telescope would stand. Each map has its own scale. Data: Gemini North, program GN-2025A-Q-311"
evidence:
  - label: "Place, 18 February 2025"
    value: "205 mas (thousandths of an arcsecond) from the star at 315°, or at the mirror point, 135°"
  - label: "For it: direction"
    value: "Orbits made without Gemini want 301° to 322° at this distance"
  - label: "Against it: distance and diagonal"
    value: "4 to 7 of 100 orbits reach 185 to 215 mas. The light lies on the camera's diagonal, so a camera fault would fit one time in two"
  - label: "Red, 832 nm"
    value: "4.79 magnitudes fainter than the star (4.62 to 4.89), in 6 of 6 recordings"
  - label: "Blue, 562 nm"
    value: "Highest spot at the same place, but weak: 4.6 times the scatter, highest in 2 of 6 recordings, below our own rule for a light"
  - label: "Mass of the hidden body"
    value: "0.023 to 0.42 suns from the star's motion alone. If the light is the body: 0.09 to 0.49 from its place, 0.10 to 0.18 with its brightness"
  - label: Data
    value: "Gemini North, 'Alopeke, program GN-2025A-Q-311 (principal investigator Z. Hartman), from the Canadian Astronomy Data Centre. ESA Gaia DR4 and DR3, ESA Hipparcos, speeds of Latham and others 2002"
reproduce:
  command: python3 findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/check.py
  data_inputs: "The attached tables are enough. make_maps.py loads Gemini's raw pictures (1.6 GB)"
  files:
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/chart.csv
      label: "The numbers in the chart: 1,000 orbits, the light, its mirror point"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/README.md
      label: "Files, method, tests, what can't be counted again from here, sources"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/check.py
      label: "Counts the numbers of this follow-up again (numpy, scipy)"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/orbit-counts.csv
      label: "72,000 orbits made without Gemini: distance, mass and direction, counted"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/orbits.csv
      label: "4,000 of these orbits one by one"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/orbits-with-the-light.csv
      label: "Mass, period and places if the light is the body"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/red-map.csv
      label: "The red map"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/blue-map.csv
      label: "The blue map"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/pairs.csv
      label: "Known pairs of stars that give the camera's scale and direction"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/recordings.csv
      label: "Highest spot in each of the twelve recordings"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/blue-average.csv
      label: "Averaged blue spectrum, for the one-line test"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/make_maps.py
      label: "From Gemini's raw pictures to the two maps"
    - path: findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/speckle.py
      label: "The functions behind it"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hip-54639-wolf-365/code/wolf-365-light-or-hidden-body/chart.csv", "x": "east_mas", "y": ["north_mas"], "by": "what"}
    mode: "scatter"
    x_label: "East of the star (mas)"
    y_label: "North of the star (mas)"
    invert_x: true
    series:
      - label: "Hidden body, one orbit each"
        style: points
        points:
          [[-124, 114], [36, -36], [-133, 122], [-20, 43], [-140, 97], [-2, 19], [-31, 51], [-90, 91],
           [-55, -3], [-132, 122], [-126, 106], [26, 5], [-28, 57], [-3, 29], [-47, 61], [-122, 118],
           [45, -72], [-100, 93], [-18, 24], [-149, 132], [37, 24], [13, 18], [22, 2], [-58, 71],
           [-64, -6], [-6, 40], [68, -40], [-34, 83], [-103, 104], [-15, 41], [-14, 60], [-36, -4],
           [23, -48], [-6, 36], [-35, 68], [34, -59], [-43, -29], [76, -48], [59, 47], [-125, 91],
           [-83, 9], [32, 37], [-85, 86], [-130, 94], [47, -67], [-17, 43], [62, -64], [-48, 40],
           [-41, -35], [-77, 1], [-27, 51], [-106, 76], [-167, 125], [-64, -49], [13, 18], [-48, -35],
           [-121, 90], [0, 17], [23, 8], [36, -17], [19, 17], [-48, 78], [17, -82], [-41, 73],
           [-118, 106], [-47, -71], [30, -11], [-34, -39], [10, 38], [-36, 56], [39, -13], [34, 18],
           [-128, 116], [-110, 100], [-84, -4], [8, 32], [43, 21], [-80, -12], [40, -59], [-59, -13],
           [45, -41], [-18, 58], [-81, 16], [-26, 110], [-95, 1], [-18, 39], [10, 29], [31, 29],
           [-111, 80], [28, -13], [69, -8], [-89, 104], [42, -18], [-99, 99], [-135, 95], [76, -46],
           [-8, 61], [-51, -34], [4, 34], [58, -32], [-30, 40], [-41, 48], [-175, 144], [-143, 127],
           [-92, 91], [52, -33], [71, -25], [3, 22], [-21, 73], [-50, -14], [-49, 122], [47, 66],
           [-155, 139], [-73, 17], [-62, 78], [-28, 40], [-32, 64], [7, 20], [18, 40], [-7, -36],
           [-83, 12], [-55, -4], [-84, -4], [-21, -12], [-180, 140], [-113, 80], [-30, 50], [39, -40],
           [-81, -31], [53, -34], [42, -69], [37, -45], [-160, 131], [-69, 88], [-94, 92], [8, 24],
           [-44, -6], [-50, 75], [-65, -8], [20, 0], [-4, 23], [-16, -34], [-6, 14], [-91, 107],
           [-112, 127], [-63, -6], [54, 7], [-96, 94], [-37, -43], [-138, 98], [34, -46], [-38, -15],
           [-35, 64], [-87, 138], [-23, 52], [66, 2], [-116, 101], [-105, 129], [-102, 90], [-68, 58],
           [-82, 69], [-89, 94], [-110, 86], [-55, -49], [-67, 58], [-162, 118], [27, 4], [66, -26],
           [-5, 41], [-7, 75], [-92, 68], [-133, 102], [-92, 30], [-95, 88], [-153, 137], [20, 29],
           [-7, 44], [-75, 19], [12, -29], [-122, 96], [60, -49], [-39, 64], [-217, 150], [8, -23],
           [66, -35], [-103, 104], [-27, 67], [9, 24], [15, 48], [-18, 30], [-13, 46], [38, 5],
           [-94, 100], [-74, 28], [-20, 60], [16, 19], [-68, -3], [-145, 138], [12, 22], [78, -32],
           [-100, 73], [-41, 42], [-75, -56], [39, -66], [-69, 75], [-9, 30], [-18, 44], [-65, -6],
           [-101, 92], [97, 6], [-63, 105], [-88, 78], [-80, 99], [72, -10], [-7, 30], [-13, 62],
           [42, 28], [36, 27], [17, 3], [-26, 37], [17, 40], [71, -18], [34, 17], [-74, -10],
           [-41, 74], [42, -38], [-16, -35], [10, -31], [45, -34], [58, -40], [-60, 118], [-13, 46],
           [-13, 47], [-63, -18], [-6, 51], [33, -91], [-123, 94], [10, 15], [-4, 40], [-74, 84],
           [-93, 95], [-104, 104], [47, -2], [-29, -32], [30, -11], [-82, 141], [-32, 43], [-30, -8],
           [-52, 61], [-88, 94], [-48, 68], [27, -35], [59, -14], [-166, 134], [29, -49], [-22, 61],
           [-148, 142], [-18, 43], [42, 7], [-179, 126], [-204, 205], [-99, 112], [20, 16], [-104, -13],
           [-104, 112], [-91, 19], [-12, 55], [50, -1], [16, -36], [-175, 92], [30, 10], [26, -3],
           [-65, 79], [-32, 62], [-78, 117], [28, 0], [-111, 117], [-86, 105], [-74, 21], [-135, 116],
           [-153, 141], [-143, 128], [-13, 55], [-147, 100], [33, -45], [31, 7], [4, 13], [-67, -26],
           [41, -33], [-15, 69], [-165, 112], [-196, 158], [-47, 4], [-79, 61], [-61, 94], [-84, 1],
           [-9, 34], [39, 4], [-10, 33], [-110, 95], [-176, 136], [-40, 69], [71, 38], [-79, 79],
           [-15, 55], [-62, -18], [48, -23], [-57, 74], [-8, 24], [-131, 114], [-118, 147], [-61, 79],
           [27, -8], [-157, 135], [56, -34], [-10, 41], [-36, 40], [53, -50], [-42, 78], [52, 41],
           [-60, 7], [-40, 69], [-144, 124], [-171, 133], [45, -62], [-64, 89], [-45, 13], [-102, 77],
           [2, 58], [-51, 44], [33, -25], [-183, 146], [38, 2], [-145, 136], [-38, 34], [41, -61],
           [-168, 130], [59, -42], [36, 8], [-62, -25], [71, -38], [-62, 64], [-84, 1], [-232, 127],
           [-15, 25], [6, 13], [-86, 84], [-74, -24], [-161, 114], [-63, -4], [-122, 121], [-127, 164],
           [-158, 115], [-120, 99], [34, -54], [-121, 112], [52, -28], [2, 26], [10, 43], [-77, 85],
           [45, 51], [-78, 112], [-118, 105], [88, -31], [-79, 94], [7, 27], [-116, 98], [-29, 52],
           [-59, 82], [-135, 125], [-131, 104], [-62, 73], [-9, 16], [-6, 26], [-163, 143], [-7, 26],
           [-89, 20], [18, -7], [36, -27], [-90, 92], [-64, 57], [-91, 20], [-77, 9], [-47, 70],
           [17, 19], [-35, 52], [-123, 129], [-166, 138], [-96, 88], [86, -27], [-179, 151], [3, -107],
           [7, 43], [-52, 13], [-142, 128], [-47, 59], [-55, 131], [-46, 78], [-79, 3], [-165, 132],
           [17, -82], [65, -35], [-27, 36], [-111, 96], [-68, 71], [-74, -14], [-26, 64], [-136, 160],
           [6, 27], [-64, -36], [25, -50], [-57, 134], [-74, 95], [-37, 64], [-153, 131], [17, 26],
           [-35, 55], [24, 26], [-85, 122], [-64, -24], [34, -7], [22, 19], [-21, 59], [-50, 70],
           [-88, 70], [-65, 61], [-118, 122], [-73, -21], [32, 5], [-131, 125], [29, -65], [-83, -19],
           [45, -36], [-92, 106], [-6, 35], [-42, 57], [-122, 94], [-7, 38], [13, 15], [-63, -4],
           [-93, -11], [32, 9], [-131, 153], [-82, -12], [-153, 173], [-108, 122], [-114, 124], [37, -31],
           [-27, 60], [-48, 69], [-22, 40], [15, 28], [-80, 23], [-82, 23], [-145, 101], [-44, 73],
           [44, -36], [-178, 134], [22, -60], [-14, 91], [-153, 131], [-95, 93], [-78, 75], [-83, 19],
           [-114, 115], [10, 30], [-132, 127], [28, 8], [24, -59], [-95, 76], [-42, 78], [-64, 0],
           [-144, 103], [1, 42], [-159, 128], [-66, -26], [-129, 116], [-137, 119], [-56, 101], [3, 77],
           [-77, 73], [-10, 33], [-82, 133], [-69, 79], [-55, -37], [-106, 110], [-53, 13], [-87, -15],
           [24, -59], [-54, 81], [42, 2], [-62, 66], [11, 30], [-129, 116], [-53, 121], [-103, 81],
           [-116, 79], [33, -74], [-125, 128], [-79, 136], [-80, 26], [-54, 84], [-45, -13], [-16, -78],
           [75, -18], [-96, 64], [-60, 75], [43, -33], [-77, 92], [-81, 85], [-114, 129], [-100, 112],
           [15, 0], [-65, 66], [-125, 101], [53, -54], [48, -5], [61, -14], [21, 32], [-51, -5],
           [-27, -16], [-50, -6], [-35, 62], [1, 18], [3, 46], [-45, 63], [61, -16], [23, -13],
           [-128, 118], [-79, -9], [-139, 92], [-22, 36], [-9, 62], [-6, 54], [-168, 123], [-79, -12],
           [83, -19], [-160, 140], [42, -60], [-155, 126], [-141, 144], [-36, 98], [1, -41], [-89, 116],
           [-11, 22], [38, -28], [41, -54], [-75, -28], [-138, 144], [48, -54], [79, 4], [-36, 57],
           [-69, 73], [-50, 63], [-79, 0], [36, -71], [9, 38], [-69, -101], [-108, 83], [27, -43],
           [-155, 140], [-100, 92], [-132, 94], [-10, 66], [75, -46], [-56, -34], [-131, 126], [-166, 107],
           [-112, 101], [-97, 81], [-56, -10], [26, 38], [-65, -39], [-11, 67], [74, -52], [43, -52],
           [-41, 56], [-83, 70], [44, -54], [-106, 95], [-28, -18], [-79, 22], [-84, -15], [-89, -2],
           [-17, 40], [-89, 83], [-74, 16], [-103, 109], [-76, 7], [-75, 107], [-49, 71], [-84, -10],
           [21, -79], [-112, 96], [-62, -17], [-5, 32], [-33, -30], [25, -79], [21, -79], [25, 18],
           [-19, 70], [15, 59], [-49, 61], [82, -39], [56, 30], [-126, 126], [29, -76], [-43, 97],
           [-31, 51], [-6, 65], [-11, -86], [90, -46], [-74, 67], [4, 29], [111, -44], [50, -49],
           [-64, -11], [-139, 92], [-44, 53], [-6, 41], [-80, 20], [-29, 62], [-106, 1], [41, -18],
           [-38, 90], [18, 17], [-45, 77], [-66, 89], [81, 6], [-80, 75], [-50, 115], [56, -14],
           [-66, 92], [-150, 129], [-192, 128], [-140, 97], [-2, 32], [-67, 63], [-82, 0], [2, -25],
           [46, -64], [-75, -5], [41, -6], [43, -32], [-8, 33], [-149, 132], [-69, 84], [17, 25],
           [-19, 77], [-60, 100], [49, -49], [-40, -17], [-63, 62], [-9, 54], [-74, 15], [-66, -93],
           [-69, 78], [-212, 142], [73, -53], [-128, 136], [-60, -4], [58, 16], [-108, -6], [11, 4],
           [33, 26], [-190, 141], [-17, 59], [-67, -44], [-62, 82], [-57, 3], [22, -1], [-157, 140],
           [-95, 90], [-2, 36], [-74, 9], [-5, 67], [33, 26], [7, 21], [-171, 139], [-58, 99],
           [-34, -51], [-80, 101], [-78, 0], [-88, -2], [-85, 96], [-160, 125], [12, 64], [19, 33],
           [39, 31], [-75, 10], [-54, 81], [-106, -3], [36, -83], [-84, 108], [-74, 66], [48, -10],
           [23, 2], [-23, 50], [-84, 3], [65, 12], [68, -28], [49, -9], [52, -69], [-65, 14],
           [-69, 70], [-56, -12], [-38, -26], [37, -31], [109, -41], [12, 17], [1, 37], [-43, -73],
           [-68, 118], [0, 90], [-84, 15], [-18, 54], [26, 57], [18, -4], [44, 3], [-14, 47],
           [-99, 29], [-38, 51], [-53, 88], [-48, 77], [21, 22], [-19, 42], [-55, 61], [-93, 81],
           [-79, 81], [0, 27], [19, 28], [-42, 66], [-81, 74], [-127, 106], [-47, 54], [-40, 72],
           [44, -22], [-81, 26], [40, 21], [-136, 115], [-12, 23], [-85, 72], [-61, 79], [-74, -9],
           [-112, 108], [-75, -36], [28, 4], [10, 79], [15, 40], [5, 19], [23, -2], [-72, 69],
           [-136, 130], [-55, 92], [41, -50], [-106, 121], [-129, 119], [-135, 125], [39, 9], [-105, 126],
           [-12, 32], [-56, 86], [48, 1], [6, 27], [-41, -9], [42, -20], [-22, -26], [-5, 46],
           [-15, 37], [-130, 99], [36, -11], [6, 21], [-97, 95], [-73, -29], [54, -55], [-68, 89],
           [13, -62], [45, -16], [-15, 48], [-99, 100], [-148, 139], [-105, 107], [-77, 86], [34, -61],
           [-158, 107], [-159, 147], [10, 23], [6, 22], [11, -58], [15, -12], [35, -31], [-1, 39],
           [-70, 88], [-83, 66], [12, -112], [33, -65], [6, 47], [-110, 127], [-112, 87], [37, -8],
           [-49, 44], [-90, 14], [-61, 71], [-90, -2], [22, 7], [-72, 80], [16, 30], [-8, 27],
           [-93, 95], [-54, 70], [-67, 73], [-67, 75], [-67, 65], [82, -40], [-47, 60], [9, 70],
           [58, -20], [-157, 121], [-91, 124], [-66, 69], [-51, 110], [43, -62], [-6, 54], [38, -38],
           [-13, 56], [-28, 47], [-70, 96], [-39, -33], [35, 2], [-81, 87], [-43, 108], [5, 23],
           [-143, 147], [-18, 33], [-92, 85], [-112, 134], [-50, 86], [-69, 72], [-69, 90], [51, -17],
           [20, 18], [-88, 100], [-66, 74], [-118, 98], [-25, 63], [1, 53], [52, -32], [-108, 93],
           [40, 9], [54, -18], [-117, 107], [-8, 43], [49, 34], [-80, 118], [-104, 101], [-104, 7],
           [-24, 31], [-61, 64], [60, -36], [-57, 84], [-18, -101], [7, 15], [-41, -10], [-16, 37],
           [-13, 49], [-81, -2], [38, -40], [-121, 113], [-107, 118], [21, 17], [-132, 137], [-12, 52],
           [26, 5], [-42, 60], [-115, 96], [21, 8], [-44, 88], [-95, 97], [-86, 90], [-10, 75],
           [36, 1], [59, -43], [-11, 48], [-61, 10], [15, 10], [-1, 21], [-30, 58], [-119, 108],
           [-23, 106], [-26, 57], [-83, 106], [-47, 66], [-77, 86], [-66, 5], [-174, 154], [-126, 121],
           [-141, 132], [0, 60], [15, 26], [-91, 84], [-71, 77], [-139, 126], [9, 11], [-66, 62],
           [12, 2], [-27, 64], [-71, 25], [-140, 100], [-70, 79], [-118, 125], [51, -37], [-34, -25],
           [17, 3], [-51, -82], [29, -3], [-21, 42], [-45, -18], [-62, 86], [-44, -22], [-139, 115],
           [-63, 8], [-29, 35], [-117, 137], [-59, 72], [-172, 148], [-59, -3], [26, 61], [-84, 91],
           [16, 22], [-44, 100], [-45, 67], [-41, 41], [47, -37], [37, -20], [43, 5], [49, -49],
           [-62, -6], [-18, 35], [-17, 46], [-10, 35], [-116, 114], [8, 7], [-120, 123], [-129, 120],
           [-75, 84], [-135, 131], [39, -49], [21, 12], [-107, 121], [-66, -31], [20, 11], [-136, 126],
           [-146, 127], [61, 8], [24, 5], [-58, 124], [42, -89], [-105, 84], [36, -11], [25, -10],
           [-115, 108], [-124, 123], [2, 45], [-122, 111], [-106, 86], [-125, 142], [-31, 66], [-113, 91],
           [-49, 109], [-16, 43], [-113, 112], [-105, 103], [32, -8], [26, 3], [-112, 124], [-145, 102],
           [-142, 120], [-174, 164], [-1, 69], [9, 33], [-23, 49], [-1, 32], [-28, -90], [3, 32],
           [-23, 37], [-115, 122], [-89, 59], [-131, 112], [-117, 107], [48, 13], [-77, -39], [22, 34],
           [99, -46], [-54, 46], [-158, 140], [-76, 86], [-53, 70], [-1, 30], [31, -43], [-70, 113]]
      - label: "The light"
        style: points
        points:
          [[-144, 146]]
      - label: "Its mirror point"
        style: points
        points:
          [[144, -146]]
---

Wolf 365 is a small, very old star, 268 light-years away. Something that nobody has seen pulls at it: Joel Kronander showed here that its path across the sky bends. A day later they found a faint light beside the star, in very short pictures from the Gemini North telescope. **Is this light the body that pulls?**

**Our answer: not excluded, and not shown.** The light stands in the right direction. But few orbits reach as far out as it stands, and a fault of the camera could stand there, too.

## What speaks for it

- **The light is in the pictures.** In red it is there in six of six recordings of 1,000 pictures each, 11.5 times as high as the scatter (the usual ups and downs around it). Beside eight other stars seen with the same camera there is nothing at this place. One of the eight shows a faint light of its own, elsewhere. We haven't looked into it further.
- **The direction fits.** The light stands at 315 degrees, in the northwest. Orbits worked out without Gemini want the hidden body at 301 to 322 degrees at this distance.
- **A second camera agrees.** It took blue pictures in the same minutes. Their highest spot stands at the same place. By our estimate luck would do that in 0.3 of 100 cases, or in 1.3 if false spots keep to the camera's diagonals.
- **It is hardly a star far behind.** Wolf 365 moves, so older surveys show the sky behind it. Gaia, Pan-STARRS and Sloan list no star of this brightness there.

## What speaks against it

- **The distance is rare.** The light stands 205 mas from the star. (A mas is a thousandth of an arcsecond. 205 mas is a small coin, 2 centimeters wide, seen from 20 kilometers.) Only 4 to 7 of 100 orbits put the hidden body at 185 to 215 mas on that day, and 6 to 12 of 100 there or farther. In the typical orbit it is 70 to 90 mas. Closer than 85 mas, where 49 to 63 of 100 orbits put it, our program doesn't look.
- **The light lies on the camera's diagonal,** within half a degree. One of the camera's two diagonals crosses the allowed directions. So a camera fault along a diagonal would fit one time in two. A light in any direction would fit one time in six. (A reflection in front of both cameras could show in both colors, but should then stand beside the other stars, too.)
- **Blue is weak.** The spot is 4.6 times the scatter, and we ask for 6. It is the highest in 2 of 6 recordings, and we ask for 4. By itself it wouldn't pass our rule for a light. The second highest spot, two thirds as high, stands near the place where a pattern of the telescope would be (135 against 138 mas).
- **It is one night only.** Nobody has seen the light move along with the star.

## Where the light stands

The first follow-up, also by Kronander, gave about 0.19 to 0.21 arcseconds and asked for the direction on the sky. Four pairs of stars that Gaia knows, seen with the same camera, give it (for blue only two of them). Left out one at a time, each pair comes back within 2.7 percent and 0.8 degrees.

This method can't tell a light from its **mirror point**, the same place on the other side of the star. So the light stands at 315 or at 135 degrees. Only the first fits the orbits.

The chart shows 1,000 of our 72,000 orbits. They fit the bend, the star's motion since 1991 and its speeds since 1987, and they know nothing of the light. Each dot is one place for the hidden body on 18 February 2025. The light lies at the thin end of the band.

## How bright, and how heavy?

Astronomers count brightness in **magnitudes**: five magnitudes fainter means 100 times less light. In red the light is 4.8 magnitudes fainter than Wolf 365, 1/82 of its light. In blue it is about 5.5 to 5.9 magnitudes fainter, so it is redder than the star. Star models of 1997 want 5.7 for a small old star that gives the red light.

| From | Mass of the hidden body, 95 percent |
|---|---|
| The star's motion alone | 0.023 to 0.42 suns |
| The motion and the light's place, if they belong together | 0.09 to 0.49 suns |
| The same with the light's brightness, by star models of 1997 | 0.10 to 0.18 suns |

The first row leaves two kinds of body open: a small star, or a **brown dwarf**, a body too light to shine like a star. With so few heavy elements the border is at about 0.083 suns. The other rows aren't evidence for the light: any light in the allowed area narrows the range. One turn would take 55 to 276 years.

The page's bend holds in our own calculation: 0.226 ± 0.013 mas/yr². The page has 0.229.

## An offer: one line for the blue map

The first follow-up called its blue pictures inconclusive. By our rule they are, too. The highest spot of its averaged blue map lies at (16.5, 0.0) pixels, on the star's own row of the camera, where the electronics can leave traces. The program already leaves out the middle row and column of the spectrum. If it leaves out their neighbors, too, the highest spot is (14, 15). That is within one pixel of the place where the first follow-up expects the red light in blue. The line in `whiten` would be

```
w[(abs(Y) <= 1) | (abs(X) <= 1)] = 0
```

We tried it on a copy, with our own average of the same six recordings. It doesn't make blue strong. The second highest spot of the new map, at (9, 10.5), is 78 percent as high and stands near the place of a telescope pattern. And taken one by one, still only one of the six recordings shows the light's spot in that program. We couldn't try the version with the two reference stars taken off.

## How it was tested

- **Planted lights.** We added lights 5 magnitudes fainter beside the eight other stars. The program found 31 of 32.
- **Known masses.** For 20 of 20 invented companions and for two real pairs the true mass lay inside our range. For two of five invented pairs of nearly equal stars it didn't. With a light in the picture it was 9 of 10.
- **Without names.** Two other agents got nameless files and wrote programs of their own. They found the same bend, the red light at the same place and the same highest spot in blue. Their range of masses is wider (0.020 to 0.59 suns). They started from our averages, so a fault of the camera would be in theirs, too.
- **Three things went wrong.** Our first calibration of the camera missed its mark: distances were up to 9.6 percent off, and 3 were allowed. The one repeat, with four fresh pairs, passed. We looked at blue before a mark was set. (The nameless repeat of blue had its marks first.) And on the Keck telescope's pictures of 2005 our program found only 12 of 40 planted lights and needed 32. So we didn't open those of Wolf 365.

AI agents of one model made and checked this. No astronomer has checked it.

## What this doesn't show

- **That the light and the hidden body are the same.**
- **What the spot in Gaia's own leftover picture is** (148.5 mas, 315 degrees). We didn't check it. If the light is the body, it stood at 133 to 195 mas and 300 to 310 degrees in the middle of 2017. So the distance fits, and the direction is at least 5 degrees off, 10 from the middle value.
- **That the light wasn't there in 2006.** [Rastegaev, Balega and Malogolovets (2007)](https://arxiv.org/abs/0707.2903) looked at this star, under the name G 10-4, in December 2006 and saw no second one down to 4 magnitudes fainter. This light is fainter, and as the hidden body it would have stood only 27 to 83 mas away.

## What would settle it

One more picture, **with the camera turned or from another telescope**. If the light is the hidden body, it has to stand at 191 to 217 mas and 315 to 320 degrees in spring 2027. A star far behind would then be 1.6 arcseconds away. But if the camera isn't turned, a fault on its diagonal would stand at 205 mas and 316 degrees again, just like the hidden body.

Old public spectra would help, too (see the README).

Made with AI agents. No journal has reviewed it.
