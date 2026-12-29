---
id: venus-companions-checked-2001-ck32-capture-2034
name: "Venus is only now catching 2001 CK32, one of its first known companions; 12 of 25 listed companions share its orbit today"
batch_count: 25
short_description: "Of 25 asteroids listed as companions of Venus, 12 share its orbit now. A long-known one is only being caught now."
claim: "We tested all 25 asteroids that published lists name as present, past or future companions of Venus with one rule. Twelve share its orbit today, nine don't, and four can't be decided from the data. (322756) 2001 CK32, one of the first two recognized, has only been passing Venus since at least 1650. It turns back for the first time in 2034, in all 60 orbit variants and in JPL's own ephemeris. 2023 QS7, listed since 2024, passes by without turning over the whole 1,000 years."
claim_type: confirmation
kind: Venus co-orbital asteroids
uat:
- Near-Earth objects
- Asteroid dynamics
moving: true
discoverer: "jobiweiss (@jobiweiss)"
discovered_date: "2026-12-29"
status: candidate
viewer: data-plot
images:
  cutout: null
identifiers:
- "(322756) 2001 CK32"
- "2023 QS7"
- "(469445) 2002 LT24"
- "2012 XE133"
- "2025 TV10"
- "2015 WZ12"
summary_rows:
- label: Share Venus's orbit today
  value: "12 of 25"
  dim: "9 don't, 4 can't be decided"
- label: 2001 CK32
  value: "first turn in 2034"
  dim: "60 of 60 variants; JPL's ephemeris gives the same year"
- label: False alarms
  value: "0 of 49"
  dim: "other asteroids with nearly the same orbit size, same rule"
- label: Thin records
  value: "13 of 25 were followed for 16 days or less"
reproduce:
  command: python3 findings/code/venus-companions-checked-2001-ck32-capture-2034/companions.py .
  files:
  - path: findings/code/venus-companions-checked-2001-ck32-capture-2034/angles.csv
    label: The numbers in the chart
  - path: findings/code/venus-companions-checked-2001-ck32-capture-2034/companions-25.csv
    label: Result for each of the 25
  - path: findings/code/venus-companions-checked-2001-ck32-capture-2034/companions.py
    label: Orbit variants, integration, rule and control
  - path: findings/code/venus-companions-checked-2001-ck32-capture-2034/orbits.py
    label: Planets and orbital elements
  data_inputs: "JPL Small-Body Database, orbits and covariances, 29 December 2026; JPL Horizons elements 1600 to 2500; JPL DE421"
credit:
  observed_by: "The observers who report to the Minor Planet Center"
  measured_by: "JPL Small-Body Database and Horizons"
  found_by: "The companions: the authors of the lists named below. This test: jobiweiss (@jobiweiss), with Claude (Anthropic)"
data:
  survey: "JPL Small-Body Database, JPL Horizons"
  release: "Queried 29 December 2026"
  usage_rules: "Public"
known_check:
  date: "2026-12-29"
  sources:
  - "Brasser and others 2004, Icarus 171, 102 (2001 CK32)"
  - "de la Fuente Marcos and de la Fuente Marcos 2013, arXiv 1303.3705"
  - "Di Ruzza and others, arXiv 2209.05219"
  - "Carruba and others 2024, RNAAS 8, 213"
  - "Pan and Gallardo, arXiv 2410.20015"
  - "2025 TV10: arXiv 2601.21554; 2026 LO4 and 2024 YM5: arXiv 2612.00135"
  - "Skydex texts; web search"
  result: "All 25 come from these lists. The paper of 2004 that recognized 2001 CK32 gives no date for its capture, and we found none elsewhere. That 2012 XE133 will leave within a few hundred years, and that 2002 LT24 shares the orbit only briefly, was known."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/venus-companions-checked-2001-ck32-capture-2034/angles.csv", "x": "year", "line": ["ck32", "ck32_jpl", "lo4", "qs7"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Ahead of Venus (degrees)"
    series:
      - label: "2001 CK32, just being caught"
        style: line
        points:
          [[1650, 824], [1665, 783], [1670, 770], [1680, 750], [1685, 737], [1700, 697], [1705, 685], [1715, 667],
           [1720, 654], [1735, 613], [1745, 588], [1755, 566], [1770, 535], [1790, 492], [1800, 468], [1815, 427],
           [1820, 414], [1825, 405], [1830, 396], [1835, 385], [1850, 346], [1855, 334], [1860, 324], [1865, 317],
           [1870, 312], [1875, 302], [1890, 263], [1900, 238], [1905, 227], [1915, 206], [1945, 146], [1950, 135],
           [1955, 123], [1965, 99], [1980, 59], [1985, 48], [1990, 40], [1995, 30], [2000, 18], [2015, -19],
           [2020, -31], [2025, -39], [2030, -43], [2035, -44], [2040, -41], [2045, -34], [2050, -23], [2065, 14],
           [2070, 26], [2075, 37], [2080, 44], [2085, 53], [2090, 65], [2105, 103], [2115, 127], [2125, 147],
           [2130, 157], [2155, 203], [2165, 223], [2170, 234], [2180, 257], [2195, 296], [2200, 307], [2205, 314],
           [2210, 311], [2215, 301], [2235, 251], [2245, 229], [2255, 209], [2280, 164], [2290, 145], [2300, 125],
           [2310, 102], [2325, 64], [2330, 52], [2340, 37], [2345, 27], [2350, 16], [2365, -21], [2370, -32],
           [2375, -40], [2380, -42], [2385, -37], [2390, -27], [2395, -16], [2410, 22], [2415, 33], [2420, 41],
           [2425, 49], [2430, 60], [2445, 98], [2450, 110]]
      - label: "2001 CK32, JPL ephemeris"
        style: line
        points:
          [[1650, 824], [1670, 770], [1675, 760], [1680, 750], [1685, 737], [1700, 696], [1705, 685], [1715, 667],
           [1735, 613], [1745, 588], [1750, 577], [1755, 566], [1770, 535], [1790, 493], [1800, 468], [1820, 414],
           [1825, 405], [1830, 396], [1835, 385], [1850, 346], [1855, 334], [1860, 324], [1865, 317], [1870, 313],
           [1875, 302], [1890, 263], [1900, 239], [1905, 227], [1910, 216], [1945, 146], [1950, 135], [1955, 124],
           [1965, 99], [1980, 59], [1985, 48], [1990, 40], [1995, 30], [2000, 18], [2015, -19], [2020, -31],
           [2025, -39], [2030, -43], [2035, -44], [2040, -41], [2045, -34], [2050, -23], [2070, 26], [2075, 37],
           [2080, 44], [2085, 53], [2090, 65], [2105, 103], [2115, 126], [2125, 147], [2135, 166], [2155, 203],
           [2165, 223], [2175, 245], [2180, 257], [2195, 296], [2200, 307], [2205, 314], [2210, 312], [2215, 301],
           [2235, 251], [2245, 229], [2255, 209], [2260, 200], [2280, 164], [2290, 146], [2300, 125], [2310, 102],
           [2325, 64], [2330, 52], [2335, 44], [2340, 37], [2345, 28], [2350, 16], [2365, -20], [2370, -32],
           [2375, -40], [2380, -42], [2385, -37], [2390, -27], [2395, -16], [2410, 22], [2415, 32], [2420, 41],
           [2425, 49], [2430, 59], [2445, 98], [2450, 110]]
      - label: "2026 LO4, held"
        style: line
        points:
          [[1650, -108], [1655, -95], [1660, -82], [1670, -54], [1675, -41], [1680, -28], [1685, -19], [1690, -11],
           [1700, 7], [1705, 14], [1710, 18], [1715, 15], [1720, 8], [1730, -10], [1735, -18], [1740, -27],
           [1745, -38], [1750, -52], [1760, -79], [1765, -93], [1770, -106], [1775, -118], [1780, -129], [1785, -140],
           [1790, -150], [1795, -160], [1815, -197], [1820, -207], [1825, -217], [1830, -227], [1835, -238], [1840, -250],
           [1845, -262], [1850, -276], [1865, -317], [1870, -329], [1875, -336], [1880, -335], [1885, -326], [1890, -313],
           [1905, -272], [1910, -259], [1915, -246], [1920, -235], [1925, -224], [1930, -214], [1935, -204], [1945, -185],
           [1955, -166], [1965, -147], [1970, -136], [1975, -126], [1980, -114], [1985, -102], [1990, -88], [1995, -75],
           [2005, -47], [2010, -34], [2015, -23], [2025, -7], [2030, 3], [2035, 12], [2040, 17], [2045, 18],
           [2050, 12], [2055, 3], [2060, -6], [2065, -15], [2070, -23], [2075, -33], [2080, -46], [2090, -74],
           [2095, -87], [2100, -100], [2105, -112], [2110, -124], [2115, -135], [2120, -146], [2125, -156], [2150, -202],
           [2155, -212], [2160, -223], [2165, -233], [2170, -245], [2175, -257], [2180, -270], [2185, -283], [2195, -311],
           [2200, -324], [2205, -334], [2210, -336], [2215, -329], [2220, -317], [2235, -276], [2240, -263], [2245, -250],
           [2250, -239], [2255, -228], [2260, -217], [2265, -207], [2275, -188], [2290, -160], [2295, -150], [2300, -140],
           [2305, -129], [2310, -118], [2315, -106], [2320, -93], [2325, -79], [2335, -51], [2340, -38], [2345, -26],
           [2355, -10], [2365, 9], [2370, 16], [2375, 18], [2380, 14], [2385, 6], [2390, -4], [2395, -13],
           [2400, -21], [2405, -30], [2410, -42], [2425, -83], [2430, -96], [2435, -109], [2440, -121], [2445, -132],
           [2450, -143]]
      - label: "2023 QS7, passing by"
        style: line
        points:
          [[1650, 1293], [1680, 1200], [1695, 1150], [1730, 1016], [1780, 843], [1800, 767], [1820, 684], [1830, 645],
           [1870, 502], [1885, 446], [1920, 304], [1980, 93], [2020, -60], [2080, -254], [2095, -307], [2125, -422],
           [2190, -642], [2225, -775], [2275, -937], [2290, -987], [2330, -1135], [2395, -1335], [2410, -1385], [2440, -1495],
           [2450, -1527]]
---

## Plain-language summary

Some asteroids need as long as Venus to circle the Sun and stay near its path for a while. We checked all 25 that were ever listed as such companions. **Only 12 share the orbit today, and one of the first two recognized, 2001 CK32, is just being caught.**

## Introduction

A true companion doesn't drift past Venus. It moves ahead or falls behind, slows down and turns back. The lists were made by different groups with different rules, and many entries rest on a few days of observations. We put all of them through the same test.

## Methods

For each asteroid we made 60 orbit variants from JPL's uncertainties and followed them 500 years back and forward with eight planets and relativity. The angle is the asteroid's mean longitude minus that of Venus. From today, each way, we asked whether it turns back by at least 20 degrees before it has moved a full circle. An asteroid is **held** if it turns back, or never gets that far, on both sides. We call it held at 80% of the variants or more, not held at 20% or less. The rule was written down before the runs.

As a check, none of 49 other asteroids with nearly the same orbit size passes the test. For twelve of the 25 we compared the angle with JPL's own ephemeris from 1650 to 2450. Seven agree within one degree all the way, 2001 CK32 and 2023 QS7 among them. The others part from it at some point, as chaotic orbits do.

## Results

| Result | Asteroids |
|---|---|
| **Held now (12)** | 2002 VE68 (Zoozve), 2013 ND15, 2020 BT2, 2020 CL1, 2020 QU5, 2020 SB, 2021 XA1, 2021 XO3, 2022 BL5, 2022 CD, 2024 AF6, 2026 LO4 |
| **Can't be decided (4)** | 2020 SV5, 2022 UA13, 2023 BB1, 2024 YM5 |
| **Not held now (9)** | 2001 CK32, 2002 LT24, 2012 XE133, 2014 JU15, 2015 WZ12, 2019 HH3, 2022 AP1, 2023 QS7, 2025 TV10 |

**2001 CK32 is just being caught.** From 1650 until today it drifts past Venus, more than two full circles, without turning. In 2034 it turns for the first time and in 2206 again. JPL's ephemeris gives 2034 and 2207.

**2002 LT24 has left.** It turned for the last time in 1794 and has drifted past Venus ever since.

**2012 XE133 is held so far** and leaves in the later 2100s, as was known.

**2023 QS7 never turns** in the 1,000 years, in any variant. Its orbit was poor when it was listed (condition code 8) and is better now (code 4).

## Discussion

**This doesn't say that the lists are wrong.** Of the nine, 2014 JU15 was listed only for the future, 2019 HH3 for the future or as "sticking", a looser bond, like 2025 TV10. 2002 LT24 and 2022 AP1 were listed for other centuries. The lists use broader meanings of "companion" than our rule. We differ on today's state only for 2001 CK32, 2015 WZ12 and 2023 QS7.

**What speaks against it**

- **One of our own checks failed.** Beforehand we named four well-known companions that should come out as held. Three did, 2001 CK32 did not. We then compared it with JPL's ephemeris, which shows the same path.
- **Our second test is blunt.** We repeated the runs with a Venus without mass. Six of the twelve (2002 VE68, 2013 ND15, 2020 BT2, 2021 XA1, 2021 XO3, 2022 BL5) still pass often, because an orbit that close to Venus's drifts very slowly. For these six the test can't show that Venus is the cause. For the other six it does.
- **Thin records.** Thirteen of the 25 were followed for 16 days or less. New positions can change their result.
- We left out the push from sunlight and heat, and the Moon counts as part of the Earth.

**What would settle it.** New positions of the four undecided asteroids.

Made with AI help. No journal has reviewed it.
