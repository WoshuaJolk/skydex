---
parent: gaia-ztf-j0526-5934-moderate-chirp
id: pan-starrs-2010-2015-confirms-the-shrinking-orbit
title: "Pan-STARRS images from 2010 to 2015 confirm that the orbit shrinks"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "Older Pan-STARRS images, not used in the entry, show the brightness wave within 1 ± 10 seconds of the forecast. A constant period misses by 89 seconds. All data give -6.78 ± 0.41, the entry -7.00 ± 0.47. A companion on an orbit of 20 years or more is still possible."
reproduce:
  command: cd findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/data.py
      label: "Reads Gaia, ZTF and Pan-STARRS, one time scale"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/psi.py
      label: "Reads the own photometry"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/fit.py
      label: "The clock model"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/joint.py
      label: "All data together, models"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/joint_mean.txt
      label: "Its output"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/joint_catalogue.txt
      label: "Its output, catalogue only"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/joint_images.txt
      label: "Its output, own photometry only"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/parts.py
      label: "Forecast test, surveys left out, 2027"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/parts_mean.txt
      label: "Its output"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/parts_catalogue.txt
      label: "Its output, catalogue only"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/parts_images.txt
      label: "Its output, own photometry only"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/offset.py
      label: "ZTF with its own time error and drift"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/offset.txt
      label: "Its output"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/astclock.py
      label: "Time scale of Pan-STARRS from asteroids"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/astclock.txt
      label: "Its output"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/warp.py
      label: "Cuts the star out of the single images"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/phot.py
      label: "Brightness in the single images"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/phot.txt
      label: "Its output"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/near.csv
      label: "Neighbour stars"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/ps1_images.csv
      label: "Own photometry"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/ps1.csv
      label: "Pan-STARRS catalogue"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/compare.py
      label: "Catalogue against own photometry"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/compare.txt
      label: "Its output"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/plot.py
      label: "Points of the plot"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/plot.txt
      label: "Its output"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/pts_curve.csv
      label: "Curve of the plot"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/pts_ps1.csv
      label: "Points, Pan-STARRS"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/pts_gaia.csv
      label: "Points, Gaia"
    - path: findings/followups/gaia-ztf-j0526-5934-moderate-chirp/code/pan-starrs-2010-2015-confirms-the-shrinking-orbit/pts_ztf.csv
      label: "Points, ZTF"
  data_inputs: "Gaia DR4 epoch photometry; ZTF light curves (IRSA); Pan-STARRS DR2 detections and single images (MAST); Minor Planet Center observations of station F51"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Late against a constant period (seconds)"
  series:
    - label: "Pan-STARRS"
      color: "#C2410C"
      style: points
      points:
        - [2011.71, -179.7]
        - [2014.48, -58.2]
    - label: "Gaia"
      color: "#0F766E"
      style: points
      points:
        - [2015.8, -15.6]
        - [2017.48, 8.1]
        - [2019.09, 24.0]
    - label: "ZTF"
      color: "#7C3AED"
      style: points
      points:
        - [2019.4, 32.7]
        - [2020.64, 14.1]
        - [2021.48, 1.6]
        - [2022.68, 1.5]
        - [2023.61, -22.4]
        - [2024.55, -37.3]
        - [2025.24, -61.2]
    - label: "Steady rate, all data"
      color: "#2855A7"
      style: line
      points:
        - [2010.012, -229.61]
        - [2010.286, -215.34]
        - [2010.559, -201.48]
        - [2010.833, -188.04]
        - [2011.107, -175.0]
        - [2011.381, -162.38]
        - [2011.655, -150.17]
        - [2011.928, -138.37]
        - [2012.202, -126.98]
        - [2012.476, -116.01]
        - [2012.75, -105.44]
        - [2013.024, -95.29]
        - [2013.297, -85.55]
        - [2013.571, -76.22]
        - [2013.845, -67.3]
        - [2014.119, -58.8]
        - [2014.392, -50.7]
        - [2014.666, -43.02]
        - [2014.94, -35.75]
        - [2015.214, -28.89]
        - [2015.488, -22.44]
        - [2015.761, -16.41]
        - [2016.035, -10.78]
        - [2016.309, -5.57]
        - [2016.583, -0.77]
        - [2016.856, 3.62]
        - [2017.13, 7.6]
        - [2017.404, 11.16]
        - [2017.678, 14.32]
        - [2017.952, 17.06]
        - [2018.225, 19.39]
        - [2018.499, 21.31]
        - [2018.773, 22.82]
        - [2019.047, 23.92]
        - [2019.321, 24.6]
        - [2019.594, 24.88]
        - [2019.868, 24.74]
        - [2020.142, 24.19]
        - [2020.416, 23.23]
        - [2020.689, 21.85]
        - [2020.963, 20.07]
        - [2021.237, 17.87]
        - [2021.511, 15.26]
        - [2021.785, 12.24]
        - [2022.058, 8.81]
        - [2022.332, 4.97]
        - [2022.606, 0.71]
        - [2022.88, -3.95]
        - [2023.154, -9.03]
        - [2023.427, -14.52]
        - [2023.701, -20.42]
        - [2023.975, -26.73]
        - [2024.249, -33.46]
        - [2024.522, -40.6]
        - [2024.796, -48.14]
        - [2025.07, -56.1]
        - [2025.344, -64.47]
        - [2025.618, -73.26]
        - [2025.891, -82.45]
        - [2026.165, -92.06]
        - [2026.439, -102.07]
        - [2026.713, -112.5]
        - [2026.987, -123.34]
        - [2027.26, -134.6]
evidence:
  - label: "Rate of the period"
    value: "−6.78 ± 0.41 × 10⁻¹² s/s; entry −7.00 ± 0.47"
  - label: "Pan-STARRS 2010 to 2015 against the forecast"
    value: "1 ± 10 s early; constant period: 89 ± 8 s off"
  - label: "ZTF allowed to drift"
    value: "−5.74 ± 0.64; entry −3.96 ± 1.34"
  - label: "Pan-STARRS time scale"
    value: "TAI, checked with asteroid sightings"
  - label: "Third object instead of a shrinking orbit"
    value: "fits worse up to about 15 years, still possible from 20 years"
---

## Findings

**The entry holds, and data from before Gaia agree with it.** The two white dwarfs of ZTF J0526+5934 circle each other every 20.5 minutes. The entry finds that this period gets shorter. We added images of the Pan-STARRS telescope from 2010 to 2015, which the entry did not use. They show the same wave in the brightness, at the time that the entry's clock predicts.

| | Rate of the period (10⁻¹² s/s) |
|---|---|
| Entry (Gaia and ZTF) | −7.00 ± 0.47 |
| Our own fit of the same data | −6.87 ± 0.47 |
| **With Pan-STARRS** | **−6.78 ± 0.41** |
| Predicted from the masses (Kosakowski et al. 2023) | −8.25 ± 2.88 |

**The forecast works.** We fitted Gaia and ZTF alone and calculated the times for 2010 to 2015. The Pan-STARRS wave comes 1 ± 10 seconds early. A clock with a constant period misses it by 89 ± 8 seconds.

**One open point of the entry is now much smaller.** The entry warned that a slow drift of ZTF against Gaia would change the rate to −3.96 ± 1.34. With Pan-STARRS this test gives −5.74 ± 0.64. Even if ZTF has both a time error and a drift of its own, the rate is −6.30 ± 0.51.

**The other open point stays.** A third object could also make the clock run early and late, with no change of the period at all.

| Constant period and a wide companion on a circular orbit of | chi2 against the steady rate | Half swing (s) |
|---|---|---|
| 10 years | +78 | 32 |
| 12 years | +38 | 40 |
| 15 years (the example in the entry) | +10 | 52 |
| 20 years | 0 | 75 |
| 30 years | −2 | 143 |

So an orbit of 15 years or less now fits worse. An orbit of 20 years or more still fits as well. It would need an object of at least about 25 Jupiter masses. Nothing else points to such an object, and the measured rate is what the masses predict. The plain reading is a pair that slowly spirals in.

## How we did it

**Pan-STARRS.** The catalogue has 44 measurements of this star. We also measured the star ourselves in the single images, against neighbours in the same image (39 usable images). The two methods differ by about 1.2% per image, so we used the mean of both and an error of at least 1.2%. That gives 49 measurements. The wave is about 4% high.

**Clock.** All bands share one clock and the wave has two maxima per orbit. We changed the Gaia times from TCB to TDB and all ground times to the centre of the solar system.

## Controls

**Is the Pan-STARRS clock right?** This matters: the catalogue does not say clearly if its times are UTC or TAI. The difference is 34 to 35 seconds. Pan-STARRS also reports asteroids to the Minor Planet Center, in UTC. We compared the same asteroid sightings in both lists. In 31 of 33 sightings the catalogue times are 34 seconds ahead of UTC before July 2012 and 35 seconds after it, to within half a second. So they are TAI, and even the leap second of 2012 is visible.

**Is it chance?** If we shift the wave by random times, 1% of the shifts fit as well as the forecast. Without a wave the Pan-STARRS fit is much worse (chi2 182 against 30 for 49 points). Waves planted in copies of the data come back at the right time, with a scatter of 11 seconds.

**Catalogue or images?** The answer depends a little on the method.

| Pan-STARRS data | Rate with all data | Late against the forecast (s) | Constant period (chi2) | 15-year companion (chi2) |
|---|---|---|---|---|
| Mean of both | −6.78 ± 0.41 | −1 ± 10 | +274 | +10 |
| Catalogue only | −6.42 ± 0.42 | +25 ± 13 | +221 | −3 |
| Own photometry only | −7.02 ± 0.41 | −11 ± 11 | +280 | +16 |

The rate is safe in all three. The limit on a 15-year companion is not: with the catalogue alone it disappears.

**Leaving out surveys.** Without Gaia the rate is −6.81 ± 0.49. Without ZTF it is −4.53 ± 0.72. That is lower than the full fit, but a rate of −6.4 costs only 1.7 in chi2. A constant period costs 10.9.

## Limits

- Pan-STARRS has only 49 points, and most of the timing comes from 2013 to 2015. The 22 points of 2010 to early 2013 alone give an error of 33 seconds.
- Without ZTF the rate is less certain than its formal error says.
- We assume that the wave keeps its shape. Its maxima come from the stretched shape of the larger star, which should not move.
- We tried only circular orbits for a third object.

## Next steps

- The entry forecasts a minimum on 31 January 2027 at BJD(TDB) 2461436.503066 ± 8.8 s. With Pan-STARRS we get 2461436.503120 ± 8.9 s, 5 seconds later. A constant period gives a minimum about 128 seconds later. One night on a 1- to 2-metre telescope can test this.
- To separate a spiral from a 20-year companion, timings are needed until about 2030.
