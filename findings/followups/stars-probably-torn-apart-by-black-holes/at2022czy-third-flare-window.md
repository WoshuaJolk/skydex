---
parent: stars-probably-torn-apart-by-black-holes
id: at2022czy-third-flare-window
title: "AT 2022czy: no third flare seen, but one was due in August 2026, when the Sun hid the galaxy"
kind: follow-up
author: James Guillochon (@guillochon)
date: 2027-01-01
summary: "The two flares of AT 2022czy began 828 ± 5 days apart, so a third was due about 20 August 2026, behind the Sun. Images rule out a copy of the 2022 flare, not of the fainter 2024 one. XMM-Newton data, public on 9 January 2027, test the cycle."
reproduce:
  command: "python3 findings/followups/stars-probably-torn-apart-by-black-holes/code/at2022czy-third-flare-window/flares.py"
  files:
    - path: findings/followups/stars-probably-torn-apart-by-black-holes/code/at2022czy-third-flare-window/aligned.csv
      label: The numbers in the chart
    - path: findings/followups/stars-probably-torn-apart-by-black-holes/code/at2022czy-third-flare-window/README.md
      label: "What each file is, how the numbers come about, and the choices made"
    - path: findings/followups/stars-probably-torn-apart-by-black-holes/code/at2022czy-third-flare-window/flares.py
      label: "Recomputes dates, comparison, limits and rates from the tables (numpy only)"
    - path: findings/followups/stars-probably-torn-apart-by-black-holes/code/at2022czy-third-flare-window/images.csv
      label: "Brightness in single ATLAS and Catalina images, 2019 to 2026, with control objects"
    - path: findings/followups/stars-probably-torn-apart-by-black-holes/code/at2022czy-third-flare-window/third_flare_limits.csv
      label: "Limits on a third flare for each start date"
    - path: findings/followups/stars-probably-torn-apart-by-black-holes/code/at2022czy-third-flare-window/mosfit_summary.csv
      label: "MOSFiT fits of both flares, all five runs each (they disagree)"
    - path: findings/followups/stars-probably-torn-apart-by-black-holes/code/at2022czy-third-flare-window/xmm_9jan.py
      label: "Ready-made measurement of the XMM-Newton observation of 5 July 2026"
    - path: findings/followups/stars-probably-torn-apart-by-black-holes/code/at2022czy-third-flare-window/xmm_predictions.json
      label: "What each explanation predicts for it, written before the data are public"
  data_inputs: "ATLAS and Catalina images (CATCH, NASA PDS), ZTF, ASAS-SN, DECam, Swift UVOT and XRT, NICER, GALEX, VLT X-shooter, XMM-Newton calibration files"
evidence:
  - label: Third flare
    value: "none seen up to 28 December 2026; no useful images from 4 August to 28 October"
  - label: Interval
    value: "828 ± 5 days between the starts (February 2022, May 2024); the next start was due about 20 August 2026"
  - label: If it came on time
    value: "below 0.15 times the 2022 flare (95%); a copy of the 2024 flare is still allowed (below 1.3 times)"
  - label: One interval earlier
    value: "no flare in 84 ATLAS nights, November 2019 to July 2020; below 0.19 times the 2024 flare (95%)"
  - label: Second flare over first
    value: "0.37 times the light in the first 75 days, with the same rise: 20 ± 6 and 20 ± 2 days"
  - label: Ultraviolet between flares
    value: "11.4 ± 0.5 microjansky at 203 nm in mid-2023, 4.9 ± 0.3 in early 2025"
  - label: Galaxy
    value: "redshift 0.1079; stars move at 83 ± 5 km/s, which suggests a black hole of 1.5 to 7 million Suns"
  - label: MOSFiT fits
    value: "not settled: five runs per flare disagree, so no mass torn off is quoted"
  - label: XMM-Newton, 5 July 2026
    value: "about 1.0 count per second (pn, thin filter) if the X-rays are back as in 2023; limit about 0.002 if not"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/stars-probably-torn-apart-by-black-holes/code/at2022czy-third-flare-window/aligned.csv", "x": "days_since_start", "y": ["excess_uJy"], "err": "error_uJy", "by": "flare"}
    mode: "scatter"
    x_label: "Days since the flare began"
    y_label: "Orange light above the quiet level (microjansky)"
    series:
      - label: "2022 flare"
        style: points
        points:
          [[-26.8, 0.5, 8.6], [-22.9, 16.6, 18.2], [-18.9, -4.3, 14.3], [-12.9, 15.6, 13.3], [-9.7, 2.2, 6.7], [-6.7, 5.7, 8.5], [-1.7, -5, 9.8], [2.3, 19, 9],
           [5.2, 19.9, 7.2], [8.5, 38.7, 13.9], [14.9, 87.6, 16.4], [17.7, 105.7, 8.3], [22, 132.8, 8.5], [25.8, 121.2, 13.4], [33.7, 132.1, 8.1], [36.9, 117, 19.2],
           [42.7, 123.7, 16.7], [45, 101, 10.5], [50.1, 116.2, 8], [54.5, 112.3, 8.7], [57.6, 101.3, 9.7], [63.8, 114.4, 15.4], [73.3, 88.8, 10.5], [78.7, 93.5, 14.5],
           [80.6, 78.1, 15], [98.5, 79.2, 13.7], [101.4, 81.9, 9.3], [105, 85.4, 12.6], [108.2, 70.9, 8.3], [114.8, 66, 9.4], [117, 80, 12.9], [120.6, 70.7, 9.8],
           [125.2, 68.5, 11.7], [130.1, 73, 14.6], [133.1, 60, 8.5], [145.6, 45, 11.6], [148.4, 38.4, 11.8], [153.2, 40.1, 13.2], [161.8, 29.7, 9.8], [170.8, 32.8, 16.5]]
      - label: "2024 flare"
        style: points
        points:
          [[-43.9, -3, 9.1], [-37.9, 6.6, 7], [-26.6, -13.6, 12.2], [-19.8, -4.7, 16.3], [-18, -13.8, 16.7], [-13.6, 8.4, 7.7], [-11, -17.4, 6.2], [-7.1, -17.9, 13.2],
           [-6.2, -13.6, 7.2], [0.9, 5.7, 11.1], [7.6, 16.8, 9.9], [10, 20.6, 15.6], [12.8, 24.1, 7.7], [15.6, 42, 5.1], [18.8, 57.1, 6.3], [22.1, 58.1, 6.5],
           [24.8, 65, 6], [27.8, 64.6, 5.5], [30.1, 58.1, 15.2], [32.8, 62.9, 17.8], [43.5, 56.1, 13.3], [45.6, 36.3, 9], [48.6, 42.9, 8.6], [51.6, 40.2, 5.3],
           [54.5, 36.2, 12], [60.8, 13.7, 10.4]]
      - label: "2026, if a flare began on 20 August"
        style: points
        points:
          [[-49.2, -8.5, 17.1], [-48.3, 7.4, 18.7], [-48.2, -8.2, 15], [-45.8, 15, 12.6], [-42.2, -5.8, 15.1], [-38.2, -24.9, 23.9], [-36.2, 13.9, 27.8], [-26.2, -35.4, 23.2],
           [-25.2, -2.7, 24.3], [-24.2, -10, 27], [-23.2, -6.9, 29.6], [-18.2, 14.6, 20.1], [-17.2, -8.7, 14.7], [70.1, -16.4, 12], [82, 8, 15], [84, 4.8, 21.9]]
---

## Findings

**No third flare has been seen, but one may have been missed.** The parent entry noted that a third return was due near September 2026. We dated both flares in single ATLAS images with one method. They began on about 6 February 2022 and 14 May 2024, 828 ± 5 days apart; the interval stays the same for three assumed shapes of the rise. An exact repeat would have started about 20 August 2026 and peaked in mid-September, when the galaxy was 18 degrees from the Sun.

- **Before the gap:** ATLAS and Catalina show the quiet galaxy from January to 3 August 2026. Starts up to late July are excluded (95%) for a flare like that of 2024.
- **After the gap:** ZTF on 29 October and Catalina on 10 and 12 November 2026 show the quiet level; ASAS-SN adds weaker limits to 28 December. A flare as bright and long as that of 2022, begun on time, would still have shone at 65 to 75% of its peak. It is excluded: below 0.15 times that size. Without the single ZTF image the limit is 0.26.
- **Still allowed:** a flare like that of 2024, if it began between about 29 July and 25 August, or after about 10 November 2026.

**The flares compared.** The second rose as fast as the first, reached half its orange light and faded sooner. Both reached about 5 × 10^43 erg/s at 15,000 to 20,000 K. In 2022 the ultraviolet dipped in late March and was brighter again in May, while the visible light only faded.

**X-rays and ultraviolet.** Our own count of the Swift photons confirms the parent entry: 49.2 ± 1.1 counts per 1000 s between the flares, 0.06 ± 0.26 in the second. The visible rise began between 1 and 23 May 2024 (90%, all three shapes); NICER saw the X-rays end between 12 and 26 May. The galaxy also kept an ultraviolet glow in 2023, which had faded by early 2025 to the level GALEX saw in 2010, while the X-rays stayed off. Gas that only covers the X-ray source would not remove this glow, so the inner disc itself probably faded.

**Was the star there before?** One interval before 2022, in November 2019, ATLAS saw no flare. If one star returns, 2022 was its first close passage, as expected for a star newly captured when a pair was split.

**The galaxy.** A public VLT X-shooter spectrum of 7 March 2022 gives redshift 0.1079 (0.109 is listed) and stellar motions of 83 ± 5 km/s. The usual relations then give 1.5 to 7 million Suns, with a scatter of about 2.5 times. Narrow [O III] is 12 times as bright as Hβ, as in weak active nuclei, so a change in an old disc stays possible.

**Model fits did not settle the question.** We fitted each flare with the MOSFiT model `tde_shock` by nested sampling, five runs with different random seeds. Before the last three runs we fixed a rule: a flare counts as settled only if a second run comes close to the best one in evidence and agrees on the masses of the black hole and the star. Neither flare passed. The runs reach evidences that differ by factors of thousands or more, with typical black holes of 0.4 to 0.9 million Suns for 2022 and 0.4 to 4 million for 2024. So we quote no mass torn off, and the fits do not say whether one star and one black hole made both flares. All runs are in the table.

**What it probably is.** These odds are our judgment, not a calculation: one star returning and losing gas each time, about 50%; a change in an older disc, about 35%; two unrelated stars, about 10%; something else, about 5%. The equal rise times and the X-rays ending as the second flare began favour a link between the flares. The quiet of November 2019, the missing copy of the 2022 flare and the active-nucleus lines keep the disc explanation open.

**Forecast.** If each passage kicks the star by no more than the star's own escape speed, the interval should change by only a few per cent. A returning star should then have come between 20 July and 24 September 2026 (90%). Larger changes are known. eRASSt J0456-2037 shortened its interval from about 300 to 190 days and then seemed to hold it ([Liu et al. 2024](https://arxiv.org/abs/2401.14091)). AT 2022dbl showed no third flare when due; its authors suggest that a kick delayed the star ([Guo et al. 2026](https://arxiv.org/abs/2610.18840)). So a later flare remains possible. If the star did come in August 2026, the next start is near 25 November 2028.

**Test on 9 January 2027.** XMM-Newton observed the galaxy for 52.8 ks on 5 July 2026 (0991802401), 782 days after the second flare began. In the last cycle the X-rays were on at this stage. We wrote the predictions down first: about 1.0 count per second means the cycle repeated; none, to a limit of about 0.002, means it did not. Two unrelated stars could also leave the X-rays on. A short X-ray look now would then tell whether a third flare hid behind the Sun: off again would mean yes.

**Limits.** Only one interval is measured. The limits assume the shape of the earlier flares. A flare fainter than about a third of that of 2024 could have been missed at most dates near the gap. Further ATLAS photometry for November and December 2026 was requested but had not arrived. No spectrum of the second flare exists in the archives we searched.

Claude (Anthropic) did the analysis and the drafting for James Guillochon.
