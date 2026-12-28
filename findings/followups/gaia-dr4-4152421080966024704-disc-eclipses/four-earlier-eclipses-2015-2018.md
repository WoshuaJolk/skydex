---
parent: gaia-dr4-4152421080966024704-disc-eclipses
id: four-earlier-eclipses-2015-2018
title: "Gaia DR4 4152421080966024704: ASAS-SN shows four earlier eclipses, 2015 to 2018, and the first one was weaker"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry has four eclipses, from 2019 to 2022. ASAS-SN also caught the four before them, on the same 386-day clock. The one of 2015 was clearly weaker, and the one of 2017 came 3.5 days early. So the clock is steady to days, but the dust that causes the eclipses changes."
reproduce:
  command: cd findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018 && python3 prep.py && python3 ecl.py && python3 ctl.py && python3 plotdata.py
  files:
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/prep.py
      label: "Light relative to normal, per night"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/prep.txt
      label: "Output of prep.py"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/ecl.py
      label: "Time, depth and width of each eclipse"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/ecl.txt
      label: "Output of ecl.py"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/ctl.py
      label: "Controls"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/ctl.txt
      label: "Output of ctl.py"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/plotdata.py
      label: "Plot data"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/plotdata.txt
      label: "Nights near each new eclipse"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/eclipses.csv
      label: "Fitted eclipses"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/nights.csv
      label: "ASAS-SN night values"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/asassn_all.csv
      label: "ASAS-SN readings"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/src/ztf_dr24_photometry.csv
      label: "ZTF readings of the entry"
    - path: findings/followups/gaia-dr4-4152421080966024704-disc-eclipses/code/four-earlier-eclipses-2015-2018/src/gaia_panstarrs_epochs.csv
      label: "Gaia and Pan-STARRS readings of the entry"
  data_inputs: "ASAS-SN Sky Patrol V3 (Shappee et al. 2014; Kochanek et al. 2017); ZTF DR24, Gaia DR4 and Pan-STARRS1 values from the entry; Oddsky case OS-0015"
plot:
  mode: scatter
  x_label: "Days from the eclipse date predicted by the entry"
  y_label: "Light in the ASAS-SN pixel (1 = normal)"
  series:
    - label: "2019 to 2022, g band (known eclipses)"
      color: "#9ca3af"
      style: points
      points:
        - [-14.06, 1.025]
        - [-13.08, 0.993]
        - [-12.31, 0.994]
        - [-12.88, 1.046]
        - [-11.88, 1.019]
        - [-11.32, 1.037]
        - [-10.87, 1.049]
        - [-9.96, 0.923]
        - [-9.23, 1.044]
        - [-9.95, 1.024]
        - [-8.79, 0.965]
        - [-7.95, 0.9]
        - [-4.92, 0.764]
        - [-3.31, 0.483]
        - [-2.81, 0.59]
        - [-1.81, 0.534]
        - [-0.44, 0.449]
        - [-0.89, 0.414]
        - [2.04, 0.498]
        - [2.1, 0.532]
        - [9.85, 0.952]
        - [10.88, 0.994]
        - [12.75, 0.964]
        - [13.12, 0.962]
        - [12.97, 0.987]
        - [14.0, 0.973]
        - [14.02, 1.092]
        - [15.03, 0.966]
        - [15.92, 1.026]
        - [-14.43, 0.993]
        - [-12.41, 1.016]
        - [-8.48, 0.984]
        - [-3.5, 0.623]
        - [-2.55, 0.451]
        - [-1.52, 0.418]
        - [-0.58, 0.434]
        - [7.01, 0.87]
        - [10.47, 1.071]
        - [12.51, 0.968]
        - [14.51, 0.919]
        - [-14.52, 1.047]
        - [-13.26, 0.918]
        - [-11.01, 1.026]
        - [-8.17, 1.103]
        - [-7.21, 1.097]
        - [-6.2, 1.001]
        - [-3.48, 0.275]
        - [-3.16, 0.478]
        - [0.74, 0.386]
        - [1.73, 0.226]
        - [3.54, 0.458]
        - [6.92, 0.792]
        - [9.91, 0.97]
        - [10.77, 0.922]
        - [11.8, 1.102]
        - [12.83, 0.956]
        - [13.83, 0.991]
        - [-15.77, 1.01]
        - [-14.71, 1.016]
        - [-13.13, 1.034]
        - [-9.67, 1.06]
        - [-8.66, 0.987]
        - [-7.84, 1.021]
        - [-6.84, 0.957]
        - [-5.84, 0.995]
        - [0.13, 0.543]
        - [1.13, 0.396]
        - [2.13, 0.518]
        - [3.13, 0.386]
        - [4.15, 0.665]
        - [6.26, 0.769]
        - [8.12, 0.97]
        - [10.13, 0.892]
        - [11.14, 0.898]
        - [12.14, 0.877]
        - [13.14, 0.814]
        - [14.13, 0.922]
    - label: "2015 (new)"
      color: "#dc2626"
      style: points
      points:
        - [-6.52, 0.77]
        - [1.52, 0.685]
        - [6.52, 0.9]
        - [12.43, 0.932]
    - label: "2016 (new)"
      color: "#f59e0b"
      style: points
      points:
        - [-9.19, 0.977]
        - [-4.03, 0.503]
        - [9.56, 1.021]
    - label: "2017 (new)"
      color: "#2563eb"
      style: points
      points:
        - [-13.85, 1.027]
        - [-7.66, 0.792]
        - [-6.62, 0.767]
        - [-6.85, 0.621]
        - [-3.59, 0.516]
        - [-0.66, 0.578]
        - [0.29, 0.75]
        - [3.33, 1.134]
        - [4.16, 0.96]
        - [5.95, 1.068]
        - [14.37, 1.062]
    - label: "2018 (new)"
      color: "#16a34a"
      style: points
      points:
        - [-13.16, 0.956]
        - [-11.17, 1.046]
        - [-9.17, 0.998]
        - [-8.18, 0.966]
        - [-7.19, 0.834]
        - [-7.64, 0.876]
        - [-5.18, 0.609]
        - [-5.53, 0.583]
        - [-3.21, 0.588]
        - [-0.34, 0.573]
        - [-0.54, 0.575]
        - [1.76, 0.624]
        - [2.62, 0.618]
        - [5.62, 0.795]
        - [11.73, 0.92]
        - [12.62, 0.874]
        - [15.76, 1.093]
evidence:
  - label: "New eclipses in ASAS-SN"
    value: "May 2015, June 2016, June 2017, July 2018"
  - label: "Light left (ASAS-SN, with neighbours)"
    value: "0.69 in 2015; 0.50 to 0.57 in 2016 to 2018"
  - label: "Period from 2016 to 2022"
    value: "386.1 +- 0.3 days (entry: 385.56 +- 0.16)"
  - label: "Eclipse of June 2017"
    value: "Middle 3.5 +- 0.3 days early, over by day +3.3"
  - label: "Search in ASAS-SN V alone, 2015 to 2018"
    value: "385.7 days, signal 33; shuffled data at most 14.7"
  - label: "Next eclipses"
    value: "About 20 January 2028 and 9 February 2029, +- 3 days"
---

The entry finds four deep eclipses of a dusty star, in 2019, 2020, 2021 and 2022, 385.6 days apart. The public project Oddsky (case OS-0015) found the same four. Neither has an eclipse before 2019. I looked in ASAS-SN, which has observed this star since 2015.

## Findings

**ASAS-SN caught the four eclipses before the known ones.** I went back from the entry's first date in steps of 385.56 days. Each step has a dimming in ASAS-SN.

| Eclipse | Predicted date | Light left (1 = normal), and days from that date |
|---|---|---|
| 2015 | May 17 | 0.77 at -6.5; 0.69 at +1.5; 0.90 at +6.5 |
| 2016 | June 6 | 0.98 at -9.2; 0.50 at -4.0; 1.02 at +9.6 |
| 2017 | June 27 | 0.62 at -6.9; 0.52 at -3.6; 0.75 at +0.3; 1.13 at +3.3 |
| 2018 | July 17 | 1.00 at -9.2; 0.61 at -5.2; 0.57 at -0.3; 0.62 at +1.8; 0.80 at +5.6 |

The errors are about 0.04 to 0.06 (0.08 for the last value). The ASAS-SN pixels also hold light from neighbours, so the star itself lost more than the table shows. In 2017 and 2018 both the fall and the rise were seen.

**The clock runs for at least eight orbits.** A period search in the ASAS-SN V data alone (2015 to 2018, before the entry's first eclipse) gives 385.7 days. The seven eclipses from 2016 to 2022 give 386.1 +- 0.3 days. The entry has 385.56 +- 0.16, which agrees within two errors.

**Single eclipses come early or late by days.** The middle of the 2017 eclipse was 3.5 +- 0.3 days before the entry's date, and the light was back to normal by day +3.3. At that time in 2019 to 2022, the star was still deep in eclipse. The scatter around a steady clock is about 1.3 days, much more than the measuring errors. So the star is probably hidden by a cloud or disc that changes its shape, not by a solid body. This fits the late end in 2023 that the entry describes.

**The 2015 eclipse was weaker.** At day +1.5 the ASAS-SN pixel kept 69% of its light. In 2019 to 2022 it kept about 46% at the same moment. In my fit the star lost 0.6 to 0.95 mag in r in 2015, against 1.5 to 1.7 mag in 2019 to 2022. The range comes from the unknown share of neighbour light. The entry says that Pan-STARRS saw no eclipse near the predicted date in April 2013. This is a weak test. With my period the image was taken about 6 days after the middle, when the later eclipses were almost over (0.3 mag in r, and less in the y filter of that image). So the entry's "no eclipse in 2013" does not show that the cloud was absent then.

**The 2023 eclipse began on time.** ASAS-SN kept 0.66 +- 0.08 of the light 1.7 days before the predicted date. ZTF has no images there. Oddsky reports the same from ATLAS.

**Next eclipses.** With my period, the current one is centred near 30 December 2026, when the star is behind the Sun. The next ones are about 20 January 2028 and 9 February 2029, each +- 3 days. In January 2028 the star is still very low in the morning sky.

## Controls

- **Quiet nights.** In V, none of 199 nights outside eclipses is below 0.80. In g, 6 of 1,003 are, all with errors above 0.10. The four new eclipses have 17 such readings (one per camera and night).
- **Shuffled data.** The search signal at 385.7 days is 33. Ten shuffled copies reach at most 14.7. Half the period gives the same signal, because V images cover only one of the two halves well. The entry excludes half the period with ZTF.
- **Known eclipses.** ASAS-SN also shows the eclipses of 2019 to 2022 at the times ZTF gives.
- **Share of neighbour light.** I repeated the fit with 55% to 75% of the V light from this star. The dates change by less than 0.6 days, and 2015 stays weaker each time.

## Limits

- I cannot say if the eclipses of 2016 to 2018 were weaker too. With 70% of the V light from the star, 2017 and 2018 lost about 1 mag in r. With 55% they lost about 1.5 mag, like the later ones.
- The eclipse of 2016 has one night inside it (three images), and 2015 has three nights. All are from single cameras.
- Most 2017 images carry a mild ASAS-SN quality flag. Images with the same kind of flag outside eclipses are normal: the median is 0.99, with a scatter of 0.08.
- The period error includes the scatter of 1.3 days. If the cloud drifts along its orbit, the true period can differ more.

## Next steps

- Ask for ATLAS data from 2015 to 2018. They have smaller pixels and can settle the depth of the early eclipses.
- Add the 2015 to 2018 eclipses to the entry.
- Watch the star from January to March 2029, every night if possible.
