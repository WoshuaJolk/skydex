---
parent: roman-lmc-short-brightening-event-search
id: wfi18-11128-light-on-star
title: "The brightening of wfi18 star 11128 comes from the star itself, and looks more like a small flare than a simple lens"
kind: follow-up
author: Daniel Murphy (@spulet)
date: '2027-01-01'
summary: "The parent rejected this event because its extra light sat 0.60 pixel from the star. Lined up on 426 neighbors, it sits 0.25 pixel away, as close as brightenings planted on other stars. The shape favors a flare over a simple lens. It stays a candidate."
repo: https://github.com/spulet/roman-flares-2026
evidence:
  - label: Star
    value: RA 79.617479, Dec -69.881026, F146 20.43 (AB, Roman star lists); wfi18 star 11128 in the parent
  - label: Data checked
    value: The parent's own Roman F146 images, program 1018, 29-30 November 2026. This is not a second sighting
  - label: Place of the extra light
    value: 0.25 pixel from the star. The same rise planted on 40 other stars lands 0.27 pixel off (middle value), and 2% land more than 0.5 off
  - label: Movement of the star in the lists
    value: +0.0012 and -0.0004 pixel during the event, with a scatter of 0.0023 and 0.0019 for 154 like stars. Light 0.6 pixel away would move it by 0.010
  - label: Shape
    value: Flare ahead of a simple lens by 18 in BIC. None of 100 planted lenses did as well; 38 of 100 planted flares did
  - label: Size
    value: 1.73 +- 0.10% on average over 75 minutes, about 2.7% at the peak near 02:22 UTC on 30 November
reproduce:
  command: python3 findings/followups/roman-lmc-short-brightening-event-search/code/wfi18-11128-light-on-star/shape.py
  files:
    - path: findings/followups/roman-lmc-short-brightening-event-search/code/wfi18-11128-light-on-star/averages.csv
      label: The numbers in the chart
    - path: findings/followups/roman-lmc-short-brightening-event-search/code/wfi18-11128-light-on-star/shape.py
      label: Shape test, with its planted flares and lenses
    - path: findings/followups/roman-lmc-short-brightening-event-search/code/wfi18-11128-light-on-star/light-and-quiet-stars.csv
      label: Light of the star and of 100 quiet stars, every image, in percent
    - path: findings/followups/roman-lmc-short-brightening-event-search/code/wfi18-11128-light-on-star/shape-controls.csv
      label: Result of the shape test for each planted event
  data_inputs: "Public Roman program 1018 F146 images and star lists. The position test, lw-f3/where.py, is in the GitHub repository and downloads them."
viewer_data:
  plot:
    made_from: {"file": "findings/followups/roman-lmc-short-brightening-event-search/code/wfi18-11128-light-on-star/averages.csv", "x": "hours", "y": ["percent"], "line": ["best_flare", "best_lens"], "err": "error"}
    mode: "scatter"
    x_label: "Hours since 23:24:38 UTC, 29 November 2026"
    y_label: "Percent above the quiet level"
    series:
      - label: "Star, averages of 4 images"
        style: points
        points:
          [[0.05, -0.295, 0.304], [0.18, 0.13, 0.304], [0.31, 0.192, 0.304], [0.44, 0.03, 0.304], [0.57, -0.34, 0.304], [0.7, -0.15, 0.304], [0.84, 0.125, 0.304], [0.97, 0.345, 0.304],
           [1.1, 0.002, 0.304], [1.24, -0.45, 0.304], [1.37, 0.057, 0.304], [1.5, -0.288, 0.304], [1.63, 0.233, 0.304], [1.76, 0.252, 0.304], [1.89, -0.397, 0.304], [2.02, -0.208, 0.304],
           [2.15, 0.6, 0.304], [2.28, -0.21, 0.304], [2.41, 0.25, 0.304], [2.54, 1.46, 0.304], [2.68, 1.642, 0.304], [2.8, 2.598, 0.304], [2.96, 2.442, 0.304], [3.1, 2.06, 0.304],
           [3.23, 1.812, 0.304], [3.36, 1.752, 0.304], [3.49, 1.515, 0.304], [3.62, 0.462, 0.304], [3.75, 0.945, 0.304], [3.88, 0.53, 0.304], [4.02, 0.975, 0.304], [4.14, 0.598, 0.304],
           [4.27, 0.27, 0.304], [4.41, 0.312, 0.304], [4.54, 0.245, 0.304], [4.67, 0.1, 0.304], [4.8, 0.16, 0.304], [4.94, -0.24, 0.304], [5.07, 0.067, 0.304], [5.2, -0.188, 0.304],
           [5.33, -0.008, 0.304], [5.46, -0.19, 0.304], [5.6, -0.04, 0.304], [5.73, 0.57, 0.304], [5.86, 0.11, 0.304], [5.99, 0.505, 0.304], [6.12, -0.48, 0.304], [6.25, -0.105, 0.304],
           [6.39, 0.215, 0.304], [6.53, 0.11, 0.304], [6.66, -0.163, 0.304], [6.79, 0.25, 0.304], [6.92, -0.05, 0.304], [7.04, 0.178, 0.304], [7.17, 0.15, 0.304], [7.31, 0.055, 0.304],
           [7.44, -0.388, 0.304], [7.57, 0.472, 0.304], [7.7, -0.228, 0.304], [7.83, -0.125, 0.304], [7.96, 0.363, 0.304], [8.09, 0.225, 0.304], [8.22, -0.39, 0.304], [8.36, 0.722, 0.304],
           [8.49, 0.252, 0.304], [8.62, -0.425, 0.304], [8.75, -0.043, 0.304], [8.88, 0.335, 0.304], [9.02, -0.227, 0.304], [9.15, 0.348, 0.304], [9.28, -0.152, 0.304], [9.41, -0.468, 0.304],
           [9.55, -0.37, 0.304], [9.68, 0.112, 0.304], [9.81, -0.442, 0.304], [9.94, 0.1, 0.304], [10.07, -0.205, 0.304], [10.2, -0.195, 0.304], [10.33, -0.545, 0.304], [10.46, -0.025, 0.304],
           [10.6, 0.045, 0.304], [10.73, 0.415, 0.304], [10.86, -0.13, 0.304], [10.99, -0.055, 0.304], [11.12, -0.352, 0.304], [11.24, 0.42, 0.304], [11.37, -0.555, 0.304], [11.51, 0.032, 0.304],
           [11.64, 0.052, 0.304], [11.77, 0.05, 0.304], [11.9, -0.39, 0.304], [12.03, -0.178, 0.304], [12.16, -0.643, 0.304], [12.3, 0.082, 0.304], [12.43, -0.228, 0.304], [12.57, 0.01, 0.304],
           [12.72, 0.023, 0.304], [12.85, -0.21, 0.304], [12.98, 0.04, 0.304], [13.11, -0.17, 0.304], [13.24, -0.352, 0.304], [13.37, -0.148, 0.304], [13.5, -0.228, 0.304], [13.63, -0.27, 0.304],
           [13.76, 0.16, 0.304], [13.9, -0.21, 0.304], [14.04, -0.167, 0.304], [14.17, -0.068, 0.304], [14.3, 0.048, 0.304], [14.43, -0.332, 0.304], [14.56, 0.122, 0.304], [14.69, -0.092, 0.304],
           [14.82, -0.443, 0.304], [14.95, -0.595, 0.304], [15.08, 0.057, 0.304], [15.21, -0.147, 0.304], [15.35, -0.617, 0.304], [15.48, 0.175, 0.304], [15.61, -0.008, 0.304], [15.73, -0.35, 0.304],
           [15.87, 0.282, 0.304], [16, 0.012, 0.304], [16.13, -0.302, 0.304], [16.25, -0.052, 0.304], [16.39, 0.167, 0.304], [16.52, -1.365, 0.304], [16.66, -0.003, 0.304], [16.81, 0.035, 0.304],
           [16.95, -0.4, 0.304], [17.07, -0.108, 0.304], [17.21, 0.042, 0.304], [17.34, -0.06, 0.304], [17.47, 0.062, 0.304], [17.6, -0.388, 0.304], [17.73, 0.075, 0.304], [17.86, 0.008, 0.304],
           [18, -0.027, 0.304], [18.12, -0.438, 0.304], [18.26, 0.053, 0.304], [18.39, 0.52, 0.304], [18.53, 0.02, 0.304], [18.66, 0.262, 0.304], [18.79, -0.44, 0.304], [18.92, 0.085, 0.304],
           [19.04, -0.223, 0.304], [19.17, -0.467, 0.304], [19.3, -0.688, 0.304], [19.44, -0.05, 0.304], [19.57, -0.555, 0.304], [19.7, -0.05, 0.304], [19.83, 0.23, 0.304], [19.96, -0.605, 0.304],
           [20.09, -0.045, 0.304], [20.22, -0.095, 0.304], [20.35, -0.348, 0.304], [20.48, -0.365, 0.304], [20.61, -0.228, 0.304], [20.73, -0.392, 0.304], [20.87, -0.282, 0.304], [21, -0.247, 0.304],
           [21.13, 0.133, 0.351]]
      - label: "Best flare"
        style: line
        points:
          [[0.05, -0.096], [1.63, -0.096], [1.76, -0.094], [1.89, -0.089], [2.02, -0.066], [2.15, 0], [2.28, 0.162], [2.41, 0.494],
           [2.54, 1.046], [2.68, 1.73], [2.8, 2.341], [2.96, 2.636], [3.1, 2.152], [3.23, 1.781], [3.36, 1.473], [3.49, 1.214],
           [3.62, 0.997], [3.75, 0.81], [3.88, 0.659], [4.02, 0.532], [4.14, 0.429], [4.27, 0.343], [4.41, 0.27], [4.54, 0.21],
           [4.67, 0.158], [4.8, 0.115], [4.94, 0.079], [5.07, 0.05], [5.2, 0.025], [5.33, 0.005], [5.46, -0.012], [5.73, -0.038],
           [5.99, -0.055], [6.25, -0.068], [6.53, -0.077], [6.92, -0.085], [7.83, -0.093], [9.68, -0.096], [21.13, -0.096]]
      - label: "Best simple lens"
        style: line
        points:
          [[0.05, -0.08], [0.57, -0.07], [0.84, -0.06], [0.97, -0.053], [1.1, -0.043], [1.24, -0.03], [1.37, -0.013], [1.5, 0.01],
           [1.63, 0.04], [1.76, 0.084], [1.89, 0.145], [2.02, 0.236], [2.15, 0.363], [2.28, 0.54], [2.41, 0.79], [2.54, 1.13],
           [2.68, 1.538], [2.8, 1.951], [2.96, 2.299], [3.1, 2.314], [3.23, 2.059], [3.36, 1.661], [3.49, 1.242], [3.62, 0.884],
           [3.75, 0.601], [3.88, 0.403], [4.02, 0.262], [4.14, 0.167], [4.27, 0.1], [4.41, 0.052], [4.54, 0.017], [4.67, -0.008],
           [4.8, -0.027], [4.94, -0.04], [5.07, -0.05], [5.2, -0.058], [5.46, -0.069], [6.12, -0.081], [7.17, -0.087], [8.75, -0.089],
           [21.13, -0.089]]
---

## Background

P. M. Cao, Anna Cao and Alex Cao found and posted this event first. Their entry lists it among its 14 survivors and rejects it on test V4b, because the extra light was 0.60 pixel from the star and the limit was 0.5. An independent flare search of the same images also picked it out, under the name LW-F3. This follow-up asks whether that rejection holds.

## Findings

- **The extra light comes from the star, as far as these images can tell.** Each image was lined up on 426 neighboring stars before the images were added together. The extra light then lies 0.25 pixel (about 0.03 arcsec) from the star. That is normal for a rise this small: the same rise planted on 40 other stars lands 0.27 pixel off in the middle case, and 84% land within 0.36.
- **The star's listed position does not move.** This test needs no image stacking. It puts the extra light at +0.08 +- 0.15 and -0.03 +- 0.12 pixel from the star. The parent measured the same thing in its own way and also saw no movement.
- **The likely reason for the 0.60 pixel is image alignment.** The parent says its comparison images agree in position only to about 0.15 pixel, and that this can shift the center of a faint event on a bright star. It used that reason to excuse the moving-object test for this star, but not V4b. This is a reading of their text; their stacks were not rebuilt.
- **The shape favors a flare over a simple lens.** A flare (fast rise, slower fall) is ahead by 18 in BIC of the better of two simple lenses (a point-like star, or a dark body crossing a large star), and by 17 of an even bump. The best lens was planted in 100 quiet stars, and none favored a flare as much.
- **The star is quiet otherwise.** With the event left out, its slow changes over the 21 hours are ordinary for its brightness: stronger than 70% of about 1,500 like stars. The label "slow variable" in roman-lmc-short-period-variable-candidates seems to come mostly from this event.
- **It is unlike the slow brightenings in the other follow-up.** The event is not among the 54 in slow-brightenings-host-colours, which are all wider than 3 h. The star is also redder (F087 - F158 = 0.24) than all 47 hosts with a color there (-0.57 to 0.00), though those hosts are fainter.

## What this does not show

- It is one event, in one filter, in the same images the parent used. Nobody has seen this star flare twice.
- A flare is favored, not proven. One planted lens was tried, at random times; lenses with two bodies and other unusual shapes were not.
- A faint companion closer than about 0.3 pixel (0.03 arcsec) could be the source instead of the listed star.
- The star's distance is not measured. Its color and brightness fit a giant or subgiant in the Large Magellanic Cloud, but a star of the Milky Way is not ruled out.
- The parent's main result is not affected: this is not offered as a lensing event.

## Notes on the method

- Cosmic rays hit this star in several images, two of them during the event. Images more than 6 times the noise away from the images around them were dropped for every star in the shape test (4 for this star, 3 for a typical quiet star). Both of the images hit during the event were left out of the position test. Keeping them changes neither result.
- The tests here were written after the event and the parent's verdict were known. The planted events are the guard against choosing a test that suits the answer.
- The events were planted after the light had been cleaned, so any effect of the cleaning on a real flare is not included.

Analysis and writing were done with Super Intelligence (SI) assistance.
