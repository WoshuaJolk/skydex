---
parent: symbiotic-eclipse-2026-hendrik
id: eclipses-on-harvard-plates-since-1928
title: "Gaia DR4 4115182335811596928: Harvard plates show the same eclipses in 1928, 1939, 1944 and 1949, and the blue light should return about now"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "Old blue plates show this star gone or very faint in four more eclipses, 1928 to 1949, and Pan-STARRS caught one in 2011. The average period is 1880.5 days. The current eclipse should end between 17 December 2026 and 10 January 2027."
reproduce:
  command: cd findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928 && sh fetch.sh && python3 times.py && python3 dfetch.py && python3 praw.py && python3 century.py && python3 control.py
  files:
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/fetch.sh
      label: "Gets the ASAS-SN and Pan-STARRS data"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/asn.py
      label: "ASAS-SN nights"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/times.py
      label: "Start and end times from ASAS-SN"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/times.txt
      label: "Output of times.py"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/times.json
      label: "Values read by the next scripts"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/e_ztf_g.csv
      label: "ZTF g of the entry, used again"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/dfetch.py
      label: "Gets the plate data of the comparison stars"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/praw.py
      label: "Gets all plates of the star"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/century.py
      label: "Star seen or missing on each plate night; period search"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/century.txt
      label: "Output of century.py"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/nights_plates.csv
      label: "Plate nights used"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/control.py
      label: "Same search for comparison stars; average period; forecast"
    - path: findings/followups/symbiotic-eclipse-2026-hendrik/code/eclipses-on-harvard-plates-since-1928/control.txt
      label: "Output of control.py"
  data_inputs: "DASCH DR7 Harvard plates (Starglass); ASAS-SN Sky Patrol V3; Pan-STARRS DR2 detections (MAST); Gaia DR4 epoch photometry (ESA); ZTF points of the entry"
plot:
  mode: scatter
  x_label: "Days from the middle of the eclipse (period 1880.5 days)"
  y_label: "Magnitude (down = fainter)"
  series:
    - label: "ASAS-SN g, 2018 to 2026"
      color: "#16a34a"
      style: points
      points:
        - [-418.1, 14.77]
        - [-418.0, 14.34]
        - [-412.0, 14.39]
        - [-411.4, 14.79]
        - [-407.3, 14.83]
        - [-404.6, 14.45]
        - [-402.8, 14.9]
        - [-400.0, 14.55]
        - [-396.4, 14.75]
        - [-396.1, 14.36]
        - [-390.8, 14.76]
        - [-390.3, 14.39]
        - [-386.7, 14.45]
        - [-385.2, 14.82]
        - [-382.4, 14.76]
        - [-380.8, 14.48]
        - [-376.3, 14.86]
        - [-376.1, 14.6]
        - [-372.7, 14.62]
        - [-371.8, 14.83]
        - [-368.6, 14.63]
        - [-366.4, 14.86]
        - [-362.4, 14.49]
        - [-356.1, 14.57]
        - [-355.6, 14.83]
        - [-351.6, 14.56]
        - [-351.3, 14.94]
        - [-347.3, 14.43]
        - [-346.6, 14.84]
        - [-343.3, 14.85]
        - [-342.4, 14.52]
        - [-337.5, 14.84]
        - [-334.6, 14.34]
        - [-331.1, 14.43]
        - [-330.6, 14.66]
        - [-327.2, 14.47]
        - [-327.1, 14.79]
        - [-321.7, 14.22]
        - [-321.1, 14.95]
        - [-316.4, 14.87]
        - [-313.8, 14.06]
        - [-302.8, 14.13]
        - [-297.1, 14.29]
        - [-289.1, 14.15]
        - [-279.6, 14.17]
        - [-278.1, 14.23]
        - [-271.3, 14.36]
        - [-265.1, 14.31]
        - [-212.7, 14.52]
        - [-208.0, 14.7]
        - [-202.0, 14.72]
        - [-199.1, 14.82]
        - [-192.0, 14.57]
        - [-187.1, 14.7]
        - [-181.9, 14.66]
        - [-177.0, 14.55]
        - [-174.1, 14.54]
        - [-166.2, 14.63]
        - [-162.1, 14.72]
        - [-160.5, 14.33]
        - [-159.1, 14.69]
        - [-157.5, 14.51]
        - [-152.1, 14.6]
        - [-151.5, 14.43]
        - [-148.5, 14.32]
        - [-146.9, 14.53]
        - [-144.1, 14.6]
        - [-139.6, 14.4]
        - [-136.8, 14.71]
        - [-136.3, 14.45]
        - [-131.8, 14.61]
        - [-130.8, 14.47]
        - [-126.9, 14.54]
        - [-125.7, 14.43]
        - [-123.6, 14.58]
        - [-122.3, 14.61]
        - [-117.7, 14.59]
        - [-117.1, 14.73]
        - [-110.8, 14.65]
        - [-110.4, 15.87]
        - [-107.3, 14.8]
        - [-105.8, 16.53]
        - [-102.9, 16.62]
        - [-102.1, 15.38]
        - [-97.5, 16.5]
        - [-94.1, 16.79]
        - [-86.1, 16.85]
        - [-83.0, 16.82]
        - [-81.7, 16.28]
        - [-74.7, 16.85]
        - [-60.1, 16.9]
        - [-54.6, 16.58]
        - [-50.5, 16.97]
        - [-48.2, 16.98]
        - [-33.7, 16.51]
        - [-12.6, 16.79]
        - [54.2, 16.82]
        - [205.0, 14.82]
        - [210.5, 14.86]
        - [215.2, 14.94]
        - [220.6, 14.83]
        - [229.1, 14.71]
        - [232.9, 14.76]
        - [238.8, 14.69]
        - [243.7, 14.7]
        - [248.5, 14.69]
        - [254.2, 14.66]
        - [259.8, 14.76]
        - [263.6, 14.68]
        - [268.7, 14.7]
        - [274.0, 14.8]
        - [278.2, 14.76]
        - [283.4, 14.67]
        - [286.5, 14.83]
        - [294.0, 14.8]
        - [297.9, 14.85]
        - [303.9, 14.98]
        - [308.4, 14.94]
        - [313.8, 15.03]
        - [323.8, 15.1]
        - [328.1, 15.02]
        - [333.6, 15.07]
        - [339.0, 15.02]
        - [342.3, 14.95]
        - [349.1, 15.05]
        - [353.0, 15.1]
        - [358.6, 15.1]
        - [362.3, 15.09]
        - [368.3, 15.05]
        - [374.9, 14.98]
        - [378.9, 15.02]
        - [384.3, 14.97]
        - [388.8, 15.14]
        - [393.8, 15.23]
        - [397.3, 15.25]
        - [403.5, 15.1]
        - [408.6, 15.15]
        - [413.6, 15.03]
        - [418.2, 15.07]
    - label: "ASAS-SN V, 2012 to 2018"
      color: "#ca8a04"
      style: points
      points:
        - [-414.8, 14.61]
        - [-410.8, 14.63]
        - [-406.1, 14.63]
        - [-385.9, 14.49]
        - [-381.4, 14.53]
        - [-362.9, 14.32]
        - [-355.4, 14.45]
        - [-350.0, 14.44]
        - [-345.0, 14.4]
        - [-339.5, 14.44]
        - [-334.0, 14.48]
        - [-329.0, 14.46]
        - [-326.3, 14.46]
        - [-318.1, 14.46]
        - [-310.6, 14.46]
        - [-302.1, 14.52]
        - [-296.1, 14.51]
        - [-290.1, 14.53]
        - [-283.1, 14.57]
        - [-276.6, 14.53]
        - [-61.6, 16.14]
        - [-55.8, 16.0]
        - [-36.1, 16.15]
        - [-32.6, 16.19]
        - [-24.4, 16.11]
        - [83.9, 16.55]
        - [87.9, 16.26]
        - [105.2, 15.78]
        - [110.7, 15.56]
        - [115.2, 15.09]
        - [116.6, 14.8]
        - [125.1, 14.86]
        - [129.6, 14.81]
        - [134.2, 14.75]
        - [138.6, 14.73]
        - [144.1, 14.77]
        - [152.6, 14.76]
        - [265.0, 14.55]
        - [269.0, 14.48]
        - [274.0, 14.53]
        - [278.3, 14.46]
        - [282.0, 14.46]
        - [289.5, 14.47]
        - [295.0, 14.46]
        - [302.9, 14.46]
        - [308.7, 14.42]
        - [318.2, 14.53]
        - [324.2, 14.43]
        - [328.1, 14.49]
        - [333.0, 14.44]
        - [336.8, 14.58]
        - [345.0, 14.66]
        - [348.9, 14.63]
        - [352.8, 14.58]
        - [358.9, 14.66]
        - [362.1, 14.59]
        - [370.8, 14.57]
        - [373.3, 14.61]
        - [378.7, 14.9]
        - [379.0, 14.56]
        - [384.0, 14.57]
        - [388.8, 14.69]
        - [398.8, 14.7]
        - [408.5, 14.66]
        - [414.4, 14.56]
        - [418.7, 14.66]
    - label: "Pan-STARRS g, 2010 to 2013"
      color: "#dc2626"
      style: points
      points:
        - [-273.5, 15.06]
        - [-273.5, 15.07]
        - [73.5, 17.28]
        - [73.5, 17.28]
        - [73.5, 17.29]
        - [73.5, 17.3]
    - label: "Harvard plates, star seen"
      color: "#6b7280"
      style: points
      points:
        - [-389.8, 16.06]
        - [-366.1, 16.25]
        - [-342.8, 15.85]
        - [-342.1, 15.83]
        - [-332.2, 15.85]
        - [-311.4, 15.48]
        - [-293.8, 15.49]
        - [-278.6, 16.11]
        - [-268.9, 15.98]
        - [-237.9, 15.25]
        - [-188.9, 15.59]
        - [-183.1, 15.74]
        - [-165.9, 15.69]
        - [-153.1, 15.53]
        - [-136.9, 16.0]
        - [-132.0, 15.98]
        - [97.0, 16.91]
        - [152.1, 15.76]
        - [164.2, 16.04]
        - [171.7, 16.21]
        - [208.9, 15.87]
        - [238.9, 15.99]
        - [277.8, 16.12]
        - [278.3, 16.23]
        - [297.8, 16.05]
        - [353.7, 16.07]
        - [364.6, 16.35]
        - [392.5, 16.0]
        - [419.1, 15.68]
    - label: "Harvard plates, star missing (limit)"
      color: "#7c3aed"
      style: points
      points:
        - [-336.5, 16.36]
        - [-113.0, 16.33]
        - [-85.1, 16.81]
        - [-57.9, 17.3]
        - [-45.9, 16.19]
        - [-38.9, 17.37]
        - [-19.4, 16.5]
        - [-10.0, 17.15]
        - [18.9, 17.65]
        - [26.0, 17.4]
        - [38.1, 16.7]
        - [42.5, 16.93]
        - [52.0, 17.06]
        - [52.9, 17.33]
        - [53.9, 17.03]
        - [64.0, 17.27]
        - [96.3, 16.45]
        - [157.2, 16.56]
        - [390.7, 16.56]
evidence:
  - label: "Average period, 1928 to 2026"
    value: "1880.5 +- 1 d (5.15 yr)"
  - label: "Period from the plates alone"
    value: "1876 to 1900 d; no other period between 1000 and 3000 d comes close"
  - label: "Plate nights inside eclipses"
    value: "17 of 17 with the star missing or faint; outside 10 of 121"
  - label: "Same search on 72 comparison stars"
    value: "best score 13.0; our star 33.7"
  - label: "New eclipses"
    value: "1928, 1939, 1944, 1949 (plates), 2011 (Pan-STARRS)"
  - label: "Edges from ASAS-SN"
    value: "end 31 August 2016, starts 11 March 2021 and 16 May 2026"
  - label: "End of the current eclipse (forecast)"
    value: "17 December 2026 to 10 January 2027"
---

The entry shows that the blue light of this star vanished for months in 2016, 2021 and 2026. **I looked for the same eclipses on Harvard photographic plates, and they are there: in 1928, 1939, 1944 and 1949. Pan-STARRS caught another one in 2011. So the clock has run for almost a century. The blue light should come back between 17 December 2026 and 10 January 2027. It may already be on its way back.**

## Findings

**1. The star is missing on old plates when it should be.** I used 138 plate nights from 1897 to 1951. On each of them at least 60% of the comparison stars are seen. The star is normally at about 15.8 mag in blue light on the plates.

| Eclipse | Plate nights inside | Star |
|---|---|---|
| 1928 | 9 July, 6 August | missing on both |
| 1938/39 | 27 March, 21 April, 24 May 1939 | missing, missing, very faint (16.9) |
| 1943/44 | 23 March, 23 May, 16 July 1944 | missing on all three |
| 1949 | 8 nights, 7 April to 28 July | missing on all eight, limits 17.0 to 17.7 |

Just before and after, the star is back to normal: 15.5 mag on 16 September 1938 and 15.8 mag on 18 July 1939.

**2. The plates alone give the same period.** I searched the plates without any modern data, for periods from 1000 to 3000 days and any starting time. Only periods from 1876 to 1900 days stand out. With them, all 17 plate nights inside eclipses have the star missing or faint. Outside it is 10 of 121.

**3. Pan-STARRS caught the eclipse of 2011.** On 30 May 2011 g was 17.29. In 2010, 2012 and 2013 it was 14.9 to 15.1.

**4. Exact edges from ASAS-SN.** The entry had gaps at most starts and ends. ASAS-SN fills some. The date is the moment when half of the blue light is gone or back.

| Edge | Date |
|---|---|
| End 2016 | 31 August 2016 +- 2 days |
| Start 2021 | 11 March 2021 +- 2 days |
| Start 2026 | 16 May 2026 +- 1 day |

**5. The average period is 1880.5 +- 1 days.** The star was still bright on 20 June 1928 and missing by 6 August 1928. Counting from there to the starts of 2021 and 2026 gives 1879 to 1882 days. The end of the 1939 eclipse gives the same.

**The clock is not perfect.** The last two starts are 1891.9 +- 1.6 days apart, 11 days more than the average. So single edges can come early or late by about 10 days. If I use 1891.9 days for the whole century, the plates do not fit: then only 2 of 10 nights inside eclipses are faint or missing.

**6. When does the blue light come back?**

| Counted from | Half of the light back |
|---|---|
| End of 2016 plus two average periods | 17 to 20 December 2026 |
| Start of 2026 plus the longest length (239 days) | 10 January 2027 |

ASAS-SN did not see the star on 9 October 2026 (limit g 16.6, normal about 14.6). So the eclipse was still going on then. The entry gave a window from November 2026 to April 2027.

## What this means

- Something hides the blue source every 5.15 years, for at least 98 years. An orbit does this well.
- The red giant must be large. On a round orbit, an eclipse of 217 to 239 days needs a radius of at least 0.35 to 0.39 of the distance between the stars. That is close to the size at which a star spills gas onto its partner.
- The edges may move because the giant pulsates or its outer layers change. This is only an idea.

## Controls

- **Comparison stars, same search.** For 72 stars of similar blue brightness I ran the same period search. Their best scores are 4.7 (middle) and 13.0 (highest). Our star has 33.7.
- **Shuffled nights.** I gave the missing nights to random plate nights 500 times. The best score was 10.3.
- **The plates are good.** On the 16 nights when the star is missing or faint in 1928 to 1949 inside eclipses, 75% to 100% of the comparison stars are seen.
- **The middle of the eclipses fits too,** but this is a weaker test. About 15% of random starting times would do as well for periods near 1880 days.

## Limits

- The star is also missing on 10 nights outside eclipses, mostly on weaker plates. So one missing night alone proves nothing. The strength is in the full set.
- The 17th night inside an eclipse is from 1897, on a weak plate (61% of the comparison stars).
- There are no useful plates of this star after 1951 in my set, so the eclipses between 1954 and 2006 are not checked.
- The length comes from edges of different eclipses.

## Next steps

- **Look now, at dawn.** On 10 January the star is about 31 degrees from the Sun. Southern observers have the best chance. If the blue light is already back at the first look, the shorter clock is right.
- Look at plates from other archives for the eclipses of 1954 to 2006.
- Velocities of the giant would show the orbit directly.
