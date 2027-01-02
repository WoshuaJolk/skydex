---
parent: at-2016aqe-luminous-nuclear-flare
id: hidden-peak-and-energy
title: AT 2016aqe peaked in March 2016 and gave off more light than a supernova without a magnetar can supply
kind: follow-up
author: James Guillochon (@guillochon)
date: 2027-01-01
summary: ASAS-SN fills Gaia's three-month gap. The flare peaked in March 2016, about 1.3 times brighter than Gaia's best visit. The light radiated exceeds published limits for supernovae without a magnetar. A star torn apart by a black hole of about 20 million Suns fits.
evidence:
  - label: Brightness in Gaia's gap
    value: 251 ± 36 µJy in V (20 February to 5 April), then 180 ± 37 µJy (5 April to 21 May); Gaia's brightest visit was 196 ± 4 µJy in G
  - label: Light radiated
    value: 2 to 10 × 10^52 erg in all; at least 7.4 × 10^51 erg between 330 and 1000 nm alone, at the nearest allowed redshift (0.34)
  - label: Black hole in the disruption fit
    value: 18 to 22 million Suns in four runs; the method adds a factor of 2 or more and may read low
  - label: Magnetar fit
    value: Needs a spin of 1.0 to 1.1 ms, a neutron star of about 1.9 Suns and 25 to 36 Suns of ejecta
  - label: Spectrum or redshift
    value: None found
reproduce:
  command: 'cd findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy && uv run --with numpy python measure.py'
  files:
    - path: findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy/chart.csv
      label: The numbers in the chart
    - path: findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy/README.md
      label: What each file is, how the fits were made, and every archive checked
    - path: findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy/measure.py
      label: ASAS-SN light curve, energy and black-hole mass
    - path: findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy/numbers.json
      label: Output of measure.py
    - path: findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy/asassn_v.csv
      label: ASAS-SN measurements of the flare and eight blank places
    - path: findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy/lightcurve.csv
      label: Light curve used in the fits
    - path: findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy/fits.csv
      label: Every model fit
    - path: findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy/mosfit_at2016aqe.json
      label: MOSFiT input, AT 2016aqe
    - path: findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy/mosfit_asassn15lh.json
      label: MOSFiT input, ASASSN-15lh
    - path: findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy/mosfit_priors.json
      label: Ranges allowed for each parameter
  data_inputs: 'Public data: ASAS-SN forced photometry, Gaia DR4 epoch photometry, VST ATLAS'
viewer_data:
  plot:
    made_from: {"file": "findings/followups/at-2016aqe-luminous-nuclear-flare/code/hidden-peak-and-energy/chart.csv", "x": "day", "y": ["asassn_V_uJy", "gaia_G_uJy"], "line": ["disruption_model", "interaction_model"], "err": "asassn_error_uJy"}
    mode: "scatter"
    x_label: "Days from 1 January 2016"
    y_label: "Added light (microjansky)"
    series:
      - label: "ASAS-SN (V)"
        style: points
        points:
          [[15.4, 49.9, 38.7], [40.4, 178.8, 30.7], [55.3, 208.1, 59], [72.8, 262.4, 51.5], [91.4, 237.2, 69.8], [101.9, 250.8, 72.3], [122.1, 154.5, 44], [151.9, 169.4, 55.3],
           [170.1, 35.8, 36.5], [201.8, 56.1, 59], [216.9, 14.7, 62.9]]
      - label: "Gaia (G)"
        style: points
        points:
          [[-37.8, 1], [3.7, 61.2], [40.5, 180.2], [49.5, 195.4], [140.7, 144.3], [150.3, 135.8], [232.2, 78.7], [331, 30],
           [346.3, 25.4], [379.1, 16.4], [532.7, -0.3]]
      - label: "Disruption model (G)"
        style: line
        points:
          [[-38.2, 0], [-30.5, 0.2], [-26.7, 0.9], [-22.8, 2.6], [-19, 6], [-15.2, 11.3], [-11.3, 19], [-7.5, 28.9],
           [-3.7, 40.8], [0.1, 54.3], [4, 68.8], [11.7, 98.9], [15.4, 113.3], [19.3, 127.4], [23.1, 140.5], [27, 152.5],
           [30.8, 163.3], [34.6, 172.8], [38.5, 181], [40.5, 184.8], [42.3, 187.9], [46.1, 193.5], [50, 198.1], [53.8, 201.8],
           [57.6, 204.6], [61.5, 206.5], [65.3, 207.5], [69.1, 207.8], [73, 207.4], [76.8, 206.4], [80.6, 204.9], [84.4, 202.9],
           [88.3, 200.6], [92.1, 197.8], [95.9, 194.8], [99.8, 191.5], [103.6, 188.1], [111.3, 180.6], [145.7, 144.4], [157.2, 132.8],
           [164.9, 125.3], [176.4, 114.6], [187.9, 104.5], [195.6, 98.1], [207, 89], [214.7, 83.4], [222.4, 78], [232.2, 71.5],
           [241.5, 65.8], [253, 59.2], [260.7, 55.2], [268.3, 51.4], [279.8, 46.2], [291.3, 41.5], [302.8, 37.2], [314.3, 33.4],
           [325.8, 30], [337.3, 26.9], [352.6, 23.3], [367.9, 20.2], [383.3, 17.5], [398.6, 15.2], [413.9, 13.2], [429.2, 11.4],
           [448.4, 9.6], [467.6, 8.1], [486.7, 6.9], [505.9, 5.8], [532.7, 4.7]]
      - label: "Circumstellar model (G)"
        style: line
        points:
          [[-26.7, 3.7], [-22.8, 9.8], [-19, 17.1], [-15.2, 25.2], [-11.3, 34], [-7.5, 43.4], [-3.7, 53.2], [0.1, 63.4],
           [3.7, 73.2], [11.7, 95.5], [19.3, 117.8], [30.8, 152.1], [34.6, 163], [72.2, 261], [72.9, 261.1], [80.6, 244.9],
           [88.3, 229.9], [95.9, 215.8], [101.9, 205.5], [107.4, 196.3], [115.1, 184.3], [118.9, 178.6], [126.6, 167.7], [134.2, 157.4],
           [145.7, 143.1], [157.2, 130.2], [161.1, 126.1], [168.7, 118.4], [176.4, 111.2], [187.9, 101.1], [199.4, 92], [210.9, 83.7],
           [218.5, 78.5], [233.9, 69.2], [245.3, 63], [256.9, 57.2], [272.2, 50.5], [287.5, 44.5], [302.8, 39.2], [322, 33.5],
           [337.3, 29.5], [352.6, 26], [371.8, 22.2], [390.9, 18.9], [413.9, 15.7], [433.1, 13.4], [459.9, 10.7], [482.9, 8.9],
           [505.9, 7.3], [532.7, 5.9]]
---

## Findings
Claude (Anthropic) did the analysis and the drafting, directed by James Guillochon.

- **The peak was in March 2016.** Gaia did not look for 91 days after 19 February. ASAS-SN did, and its averaged images show the flare at 251 ± 36 µJy until early April: about 1.3 times Gaia's brightest visit. A much brighter peak lasting weeks is ruled out. Eight blank places near the galaxy show nothing. We enlarged all errors by 1.25, the extra scatter seen before and after the flare. From June to August ASAS-SN reads lower than Gaia, by 2 to 3 errors in the worst bin; we do not know why.
- **It gave off too much light for most supernovae.** [Sukhbold & Woosley (2016)](https://arxiv.org/abs/1602.04865) put the limit without a magnetar at 3 × 10^51 erg. The light actually seen is at least about 2.5 times that, whatever the temperature. With a magnetar their limit is 4 × 10^52 erg, inside our range; [others allow 1 to 2 × 10^53](https://arxiv.org/abs/1508.02712).
- **Three models, fitted with MOSFiT.** A magnetar fits worst, and needs a neutron star spinning near the fastest possible rate. A disruption and an explosion into gas thrown out earlier fit equally well. But half to three quarters of the gas solutions radiate more energy than they contain, and the rest need at least 3 × 10^52 erg of motion. The disruption needs nothing extreme. Repeat runs of one model differ by up to 9 in log evidence, and three of four gas runs stopped early, so we do not rank these two by their fits.
- **The black hole need not spin.** The fit gives about 20 million Suns; forcing 100 million or more makes it much worse. The usual relations for a galaxy this bright suggest 300 to 700 million, which would swallow a Sun-like star whole. But without fast spin, only a light black hole can make such a flare. Allowing for that, four relations give 18 to 75 million. [Hosts of other disruptions](https://arxiv.org/abs/2201.02650) follow a lower relation, about 10 million here. The hole could also be [the lighter of a pair](https://arxiv.org/abs/2306.05510).
- **Control: ASASSN-15lh.** Gaia data alone fit a magnetar and a disruption about equally, neither closely. The disruption fit gives 5 to 7 million Suns, where the galaxy's stars indicate [about 500 million](https://arxiv.org/abs/1710.01045). So the method may read low for flares like these. AT 2016aqe faded faster: nothing was left after about 340 days in the galaxy's frame.

## What remains open
We judge a disruption most likely, then another outburst of the black hole, which these data cannot exclude. We found no spectrum in any archive we could search; Gemini's was not reachable. All energies rest on a redshift from colours.

**What would settle most of it:** a deep spectrum of the galaxy now. It would fix the distance, weigh the black hole from the motions of the stars, and show whether the nucleus is active.
