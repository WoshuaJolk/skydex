---
parent: gaia-dr4-5601383548728752128-black-hole-candidate
id: harvard-pipeline-positions
title: "Black hole candidate Gaia DR4 5601383548728752128: Harvard's own plate positions confirm the shift of 1.2 arcsec"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The weight of the unseen body rests on old plates. I used positions from Harvard's own pipeline, not the entry's measurements, and my own orbit fit. The star is 1.2 arcsec off its Gaia path in 1902, more than any of 87 neighbours. The body weighs at least 4.9 Suns (99.7%)."
reproduce:
  command: cd findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions && python3 pos2.py && python3 orb.py all_plates 4 && python3 ctl.py
  files:
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/fetch.py
      label: "Loads plate positions from DASCH"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/fetch_gaia.txt
      label: "Gaia query for the neighbours"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/pos.py
      label: "Offset of every star on every plate"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/split.py
      label: "Makes the small tables"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/load.py
      label: "Reads the small tables"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/offsets_a.csv
      label: "Offsets, series a (24-inch)"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/offsets_b.csv
      label: "Offsets, series b and bi (8-inch)"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/offsets_mf.csv
      label: "Offsets, series mf (10-inch)"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/offsets_small.csv
      label: "Offsets, small cameras (not used)"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/stars.csv
      label: "The stars"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/pos2.py
      label: "Mean offsets by series and time"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/pos2.txt
      label: "Output of pos2.py"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb.py
      label: "Orbit fit for each weight"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb.txt
      label: "Output of orb.py, all runs"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_all_plates.json
      label: "Best orbits, all plates"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_a_series.json
      label: "Best orbits, series a"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_other_series.json
      label: "Best orbits, series b and mf"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_all_doubled.json
      label: "Best orbits, errors doubled"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_star_080.json
      label: "Best orbits, star of 0.80 Msun"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/orb_star_110.json
      label: "Best orbits, star of 1.10 Msun"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/ctl.py
      label: "Controls, speeds, plot data"
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/harvard-pipeline-positions/ctl.txt
      label: "Output of ctl.py"
  data_inputs: "Harvard plates, DASCH DR7 light curve service (positions per plate); Gaia DR3 gaia_source; Gaia DR4 nss_acceleration_astro"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Distance from the straight Gaia DR3 path (thousandths of an arcsecond)"
  series:
    - label: "Unseen body of 8 Suns (fit)"
      color: "#dc2626"
      style: line
      points:
        - [1890.0, 1378]
        - [1892.0, 1355]
        - [1894.0, 1332]
        - [1896.0, 1308]
        - [1898.0, 1284]
        - [1900.0, 1260]
        - [1902.0, 1236]
        - [1904.0, 1212]
        - [1906.0, 1187]
        - [1908.0, 1163]
        - [1910.0, 1138]
        - [1912.0, 1114]
        - [1914.0, 1089]
        - [1916.0, 1065]
        - [1918.0, 1040]
        - [1920.0, 1016]
        - [1922.0, 991]
        - [1924.0, 967]
        - [1926.0, 942]
        - [1928.0, 918]
        - [1930.0, 893]
        - [1932.0, 869]
        - [1934.0, 844]
        - [1936.0, 820]
        - [1938.0, 795]
        - [1940.0, 771]
        - [1942.0, 747]
        - [1944.0, 722]
        - [1946.0, 698]
        - [1948.0, 674]
        - [1950.0, 650]
        - [1952.0, 626]
        - [1954.0, 602]
        - [1956.0, 578]
        - [1958.0, 555]
        - [1960.0, 531]
        - [1962.0, 507]
        - [1964.0, 484]
        - [1966.0, 461]
        - [1968.0, 438]
        - [1970.0, 414]
        - [1972.0, 392]
        - [1974.0, 369]
        - [1976.0, 346]
        - [1978.0, 324]
        - [1980.0, 302]
        - [1982.0, 280]
        - [1984.0, 258]
        - [1986.0, 236]
        - [1988.0, 215]
        - [1990.0, 194]
        - [1992.0, 174]
        - [1994.0, 154]
        - [1996.0, 134]
        - [1998.0, 115]
        - [2000.0, 96]
        - [2002.0, 79]
        - [2004.0, 62]
        - [2006.0, 46]
        - [2008.0, 31]
        - [2010.0, 19]
        - [2012.0, 8]
        - [2014.0, 1]
        - [2016.0, 1]
        - [2018.0, 3]
        - [2020.0, 14]
    - label: "Unseen body of 1.4 Suns (fit)"
      color: "#9ca3af"
      style: line
      points:
        - [1890.0, 431]
        - [1892.0, 428]
        - [1894.0, 425]
        - [1896.0, 420]
        - [1898.0, 414]
        - [1900.0, 408]
        - [1902.0, 402]
        - [1904.0, 396]
        - [1906.0, 389]
        - [1908.0, 383]
        - [1910.0, 376]
        - [1912.0, 369]
        - [1914.0, 362]
        - [1916.0, 355]
        - [1918.0, 348]
        - [1920.0, 341]
        - [1922.0, 333]
        - [1924.0, 326]
        - [1926.0, 319]
        - [1928.0, 311]
        - [1930.0, 304]
        - [1932.0, 296]
        - [1934.0, 289]
        - [1936.0, 281]
        - [1938.0, 274]
        - [1940.0, 266]
        - [1942.0, 259]
        - [1944.0, 251]
        - [1946.0, 244]
        - [1948.0, 236]
        - [1950.0, 228]
        - [1952.0, 221]
        - [1954.0, 213]
        - [1956.0, 206]
        - [1958.0, 198]
        - [1960.0, 190]
        - [1962.0, 183]
        - [1964.0, 175]
        - [1966.0, 167]
        - [1968.0, 160]
        - [1970.0, 152]
        - [1972.0, 145]
        - [1974.0, 137]
        - [1976.0, 129]
        - [1978.0, 122]
        - [1980.0, 114]
        - [1982.0, 107]
        - [1984.0, 99]
        - [1986.0, 92]
        - [1988.0, 84]
        - [1990.0, 77]
        - [1992.0, 70]
        - [1994.0, 63]
        - [1996.0, 55]
        - [1998.0, 48]
        - [2000.0, 41]
        - [2002.0, 34]
        - [2004.0, 28]
        - [2006.0, 21]
        - [2008.0, 15]
        - [2010.0, 10]
        - [2012.0, 5]
        - [2014.0, 1]
        - [2016.0, 1]
        - [2018.0, 3]
        - [2020.0, 13]
    - label: "Harvard 24-inch, pipeline positions"
      color: "#2563eb"
      style: points
      points:
        - [1902.3, 1200, 136]
        - [1924.4, 1024, 206]
        - [1933.1, 863, 102]
    - label: "Harvard 8-inch and 10-inch, pipeline positions"
      color: "#f59e0b"
      style: points
      points:
        - [1901.0, 1280, 391]
        - [1941.6, 827, 329]
        - [1924.1, 1162, 613]
        - [1943.2, 850, 286]
evidence:
  - label: "Offset in 1902 from the Gaia DR3 path"
    value: "1.20 arcsec (entry: 1.25); farthest of 87 neighbours 0.74"
  - label: "Offset in 1924 and 1933"
    value: "1.02 and 0.86 arcsec; none of 103 neighbours is as far"
  - label: "Weight of the unseen body"
    value: "At least 5.8 Suns (95%), 4.9 (99.7%); no upper limit from my fit"
  - label: "With all plate errors doubled"
    value: "At least 4.4 (95%), 3.2 (99.7%)"
  - label: "Without the plates of the entry's telescope"
    value: "At least 3.8 (95%), 2.3 (99.7%)"
  - label: "Palomar 1956, not used in my fit"
    value: "Forecast +176 / -551 mas; the entry measured +189 / -527"
---

The entry says that an ordinary star is pulled by an unseen body of 5.7 to 15.6 Suns. Gaia alone cannot tell the weight. All depends on where the star stood on old photographs, and only the entry's own AI programs have measured them. So I tested this step with positions that others made.

## Findings

**Harvard's own pipeline shows the same shift.** The DASCH project scanned the plates and published a position for each star on each plate. These positions come from different software. I compared the star with its straight path in Gaia DR3. I removed the errors of each plate with neighbours of similar brightness.

| Plates | Mean year | East / north (mas) | Entry, east / north (mas) | Neighbours farther off |
|---|---|---|---|---|
| Series a, 4 plates | 1902 | +535 / -1074 (+- 183 / 122) | +681 / -1051 (1901) | 0 of 87 |
| Series a, 15 plates | 1924 | +344 / -964 (+- 105 / 215) | +454 / -826 | 0 of 103 |
| Series a, 10 plates | 1933 | +388 / -771 (+- 107 / 101) | +371 / -803 (1934) | 0 of 103 |

The errors are the scatter of the neighbours after the same steps. The unit is one thousandth of an arcsecond (mas).

**Two other telescopes agree, with larger errors.** The entry used only the 24-inch telescope (series a).

| Plates | Mean year | East / north (mas) | Neighbours farther off |
|---|---|---|---|
| Series b and bi (8-inch), 11 plates | 1901 | +624 / -1118 (+- 535 / 330) | 5 of 86 |
| Series b and bi, 35 plates | 1942 | +170 / -809 (+- 211 / 333) | 18 of 100 |
| Series mf (10-inch), 5 plates | 1924 | -302 / -1123 (+- 663 / 609) | 20 of 99 |
| Series mf, 20 plates | 1943 | +298 / -796 (+- 239 / 292) | 13 of 97 |

None of these four is strong alone. But all four are shifted to the south, by about the amount that the heavy orbit needs.

**The body is heavy.** I fitted one orbit to the acceleration of Gaia DR4, its change, and the pipeline positions. I did this for each weight from 0.5 to 45 Suns.

| Data | At least (95%) | At least (99.7%) | Cost of 1.4 Suns, in chi2 |
|---|---|---|---|
| Gaia acceleration only | no limit | no limit | 0 |
| Gaia and series a | 5.7 | 4.7 | 88 |
| Gaia and the other two telescopes | 3.8 | 2.3 | 15 |
| **Gaia and all plates** | **5.8** | **4.9** | **102** |
| The same, all plate errors doubled | 4.4 | 3.2 | 26 |

The entry has at least 5.7 Suns (99.7%), and 5.2 with doubled errors. My limit is a little lower, but the conclusion is the same. The heaviest known neutron stars have about 2.3 Suns, which costs 56 in chi2.

**The Palomar photographs fit too.** I did not use them. My orbit with 8 Suns puts the star at +176 / -551 mas in 1956. The entry measured +189 / -527, and its blind checker +200 / -530. An orbit with 1.4 Suns gives +42 / -201.

## Controls

- **Neighbours as test stars.** Each neighbour went through the same steps. In series a, the farthest is at 736, 618 and 633 mas in the three time ranges. The star is at 1200, 1024 and 863.
- **Similar stars.** The 16 neighbours closest in brightness and colour are 44 to 417 mas off.
- **Colour, brightness and place.** I looked for trends of the offset with each of these. A normal star with the values of this one should show less than 12 mas.
- **Plate by plate.** 28 of the 29 plates of series a are nearer to the 8-Sun orbit than to the 1.4-Sun orbit. The entry finds the same number.
- **Mass of the star.** With 0.80 or 1.10 Suns for the visible star, the limit (99.7%) is 4.7 or 5.1 Suns.

## Limits

- The plates of series a are the same glass that the entry used. Only the measurement and the analysis are independent. A real flaw of the plates would affect both.
- I have no upper limit. The entry gets one from the single Gaia passes. The Gaia server did not deliver these to me, so I used the published acceleration and its change.
- I could not test the speeds of single passes for the same reason.
- With all errors doubled, a pair of two very heavy neutron stars (4.6 Suns together) costs only 3 in chi2. My data alone do not exclude it firmly.
- Plates of the small Harvard cameras are too coarse for this star. I did not use them.
- I did not test if the unseen side is one body or several.

## Next steps

- Take one spectrum. My orbits with 6 to 14 Suns put the star at 43 to 50 km/s in January 2027. The entry says 43 (37 to 45.5). My values start from the mean speed in Gaia DR4 (29.2 +- 0.8 km/s) and are less exact.
- Measure the original plates of series a again by hand or with other software, above all the four from 1897 to 1908.

## Corrections

- 2026-12-27: The first version used the raw Gaia parallax. Gaia DR4 lists an offset of -0.064 mas for this star, and I left it out. With it the weight limits drop by about 5%, for example from 5.2 to 4.9 Suns. The conclusion does not change.
