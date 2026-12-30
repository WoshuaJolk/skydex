---
parent: gaia-dr4-long-orbits-hipparcos-test
id: true-periods-from-the-ground-show-which-are-safe
title: "True periods from the ground confirm the problem with long Gaia orbits, and show which ones are safe"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We compared Gaia periods with ground-based ones for 758 stars. Between 1500 and 2200 days, wrong periods are nearly always too short, typically by a factor of 2. Orbits with speeds, or with a period error below 3%, were all right (96 of 96)."
reproduce:
  command: cd findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/compared.csv
      label: "758 stars with Gaia and ground periods"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/tap.py
      label: "Client of the Gaia archive"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/pos.py
      label: "Gaia rows of the stars of the entry"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/truth.py
      label: "Reads the catalogs of ground orbits"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/big.py
      label: "Comparison of all orbits"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/big.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/why.py
      label: "What tells right from wrong"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/why.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/p_sp.csv
      label: "Plot: with speeds"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/p_good.csv
      label: "Plot: small period error"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/p_poor.csv
      label: "Plot: larger period error"
    - path: findings/followups/gaia-dr4-long-orbits-hipparcos-test/code/true-periods-from-the-ground-show-which-are-safe/p_one.csv
      label: "Plot: equal periods"
  data_inputs: "Gaia DR4 orbits (ESA archive); SB9 catalog of spectroscopic orbits (VizieR B/sb9); ORB6 catalog of visual orbits; NASA Exoplanet Archive; Feng et al. 2022 (VizieR J/ApJS/262/21); tables of the entry"
plot:
  mode: scatter
  x_label: "Gaia period (days)"
  y_label: "Period from the ground (days)"
  series:
    - label: "Positions and speeds (63)"
      color: "#15803D"
      style: points
      points:
        - [2198.0, 2151.0]
        - [1973.0, 1977.0]
        - [1708.0, 1731.0]
        - [1517.0, 1520.0]
        - [1599.0, 1593.0]
        - [1548.0, 1551.0]
        - [1697.0, 1710.0]
        - [1634.0, 1623.0]
        - [1632.0, 1641.0]
        - [1707.0, 1707.0]
        - [1988.0, 1978.0]
        - [2162.0, 2224.0]
        - [1530.0, 1530.0]
        - [1688.0, 1689.0]
        - [1673.0, 1694.0]
        - [1835.0, 1828.0]
        - [2186.0, 2302.0]
        - [1836.0, 1810.0]
        - [1937.0, 1943.0]
        - [1714.0, 1718.0]
        - [1624.0, 1629.0]
        - [1720.0, 1768.0]
        - [1541.0, 1541.0]
        - [1522.0, 1514.0]
        - [1841.0, 1836.0]
        - [1753.0, 1740.0]
        - [2072.0, 2101.0]
        - [1653.0, 1654.0]
        - [1771.0, 1754.0]
        - [1667.0, 1698.0]
        - [1828.0, 1808.0]
        - [1561.0, 1566.0]
        - [2035.0, 2002.0]
        - [1901.0, 1901.0]
        - [1670.0, 1668.0]
        - [1509.0, 1510.0]
        - [1768.0, 1790.0]
        - [2089.0, 2074.0]
        - [1586.0, 1593.0]
        - [1584.0, 1584.0]
        - [1533.0, 1536.0]
        - [2056.0, 2064.0]
        - [1849.0, 1892.0]
        - [1918.0, 1882.0]
        - [1536.0, 1539.0]
        - [1757.0, 1756.0]
        - [1755.0, 1824.0]
        - [1618.0, 1620.0]
        - [1612.0, 1612.0]
        - [1995.0, 1991.0]
        - [1860.0, 1870.0]
        - [2010.0, 2001.0]
        - [1655.0, 1630.0]
        - [1706.0, 1680.0]
        - [1631.0, 1620.0]
        - [1824.0, 1898.0]
        - [1503.0, 1508.0]
        - [1679.0, 1697.0]
        - [1893.0, 1907.0]
        - [1582.0, 1585.0]
        - [1808.0, 1753.0]
        - [1821.0, 1841.0]
        - [1901.0, 1956.0]
    - label: "Positions only, error below 3% (33)"
      color: "#2855A7"
      style: points
      points:
        - [1816.0, 1779.0]
        - [1813.0, 1815.0]
        - [1963.0, 1938.0]
        - [1695.0, 1735.0]
        - [1940.0, 1785.0]
        - [1976.0, 2006.0]
        - [1665.0, 1743.0]
        - [1733.0, 1765.0]
        - [1949.0, 1969.0]
        - [1887.0, 1885.0]
        - [1571.0, 1576.0]
        - [1959.0, 1791.0]
        - [1533.0, 1547.0]
        - [1544.0, 1548.0]
        - [1638.0, 1653.0]
        - [1562.0, 1564.0]
        - [1565.0, 1572.0]
        - [1511.0, 1498.0]
        - [1966.0, 1967.0]
        - [1957.0, 1983.0]
        - [1825.0, 1894.0]
        - [1507.0, 1506.0]
        - [1527.0, 1467.0]
        - [1619.0, 1607.0]
        - [2191.0, 2173.0]
        - [1505.0, 1513.0]
        - [2017.0, 2008.0]
        - [1795.0, 1796.0]
        - [1719.0, 1678.0]
        - [1516.0, 1516.0]
        - [1750.0, 1779.0]
        - [1880.0, 2076.0]
        - [1763.0, 1659.0]
    - label: "Positions only, larger error (51)"
      color: "#C2410C"
      style: points
      points:
        - [1654.0, 2042.0]
        - [1849.0, 1603.0]
        - [1889.0, 2871.0]
        - [1864.0, 3770.0]
        - [2107.0, 2041.0]
        - [1977.0, 5614.0]
        - [1914.0, 2136.0]
        - [1956.0, 1510.0]
        - [1653.0, 1530.0]
        - [1916.0, 1373.0]
        - [1808.0, 3068.0]
        - [1775.0, 1687.0]
        - [2115.0, 1273.0]
        - [1941.0, 1827.0]
        - [2119.0, 3244.0]
        - [1906.0, 2193.0]
        - [2032.0, 1855.0]
        - [1507.0, 1387.0]
        - [2149.0, 2226.0]
        - [1763.0, 1679.0]
        - [1856.0, 1757.0]
        - [2059.0, 4717.0]
        - [1876.0, 1489.0]
        - [1608.0, 1753.0]
        - [1510.0, 1515.0]
        - [1761.0, 1535.0]
        - [1787.0, 2270.0]
        - [1993.0, 2056.0]
        - [2093.0, 2866.0]
        - [1699.0, 1867.0]
        - [1891.0, 2515.0]
        - [1916.0, 5074.0]
        - [1806.0, 1928.0]
        - [1608.0, 3391.0]
        - [1807.0, 3280.0]
        - [1540.0, 1198.0]
        - [1741.0, 6748.0]
        - [1981.0, 2763.0]
        - [1955.0, 6134.0]
        - [1683.0, 3146.0]
        - [2089.0, 1918.0]
        - [1937.0, 1969.0]
        - [1876.0, 1919.0]
        - [2084.0, 5311.0]
        - [2021.0, 8410.0]
        - [2106.0, 2227.0]
        - [2083.0, 5142.0]
        - [1609.0, 1670.0]
        - [2194.0, 2083.0]
        - [2082.0, 2321.0]
        - [1580.0, 3531.0]
    - label: "Equal periods"
      color: "#7C7C7C"
      style: line
      points:
        - [1500.0, 1500.0]
        - [2200.0, 2200.0]
evidence:
  - label: "Stars with a comparable ground period"
    value: "758; 147 with a Gaia period of 1500 to 2200 days"
  - label: "Wrong by more than 25%, 1500 to 2200 days"
    value: "22 of 147; in 20 the true period is longer (median factor 2.1)"
  - label: "Solutions with positions and speeds"
    value: "63 of 63 right"
  - label: "Positions only, period error below 3%"
    value: "33 of 33 right"
  - label: "Positions only, larger period error"
    value: "29 of 51 right"
  - label: "Expected wrong among the 855 orbits of the entry"
    value: "39% (29 to 51%); the entry rejects 52%"
---

## Findings

**The entry finds that about half of the Gaia orbits of 1500 to 2200 days conflict with positions from 1991, but says that its test does not give the true period. For some stars, spectra and visual measurements from the ground do give it. They confirm the problem, and show which orbits are safe: those with a small period error in Gaia itself.**

We compared 100,222 bright Gaia DR4 orbits (longer than 300 days, G below 10.8) with periods measured from the ground. 758 stars have a ground period that can belong to the same companion.

| Gaia period (days) | Stars | Right within 25% | True period longer |
|---|---|---|---|
| 300 to 800 | 235 | 98% | 3 |
| 800 to 1300 | 179 | 99% | 1 |
| 1300 to 1500 | 62 | 100% | 0 |
| 1500 to 1700 | 53 | 94% | 3 |
| 1700 to 1900 | 45 | 84% | 7 |
| 1900 to 2200 | 49 | 76% | 10 |
| 2200 to 3000 | 71 | 77% | 14 |

**1. The entry is right about the direction.** Between 1500 and 2200 days, 22 of 147 periods are wrong. In 20 of them the true orbit is longer, by a factor of 1.3 to 4.2 (median 2.1). This fits the result of the entry that most conflicts go away when periods up to three times longer are allowed.

**2. Gaia's own numbers show which periods are safe.**

| Gaia solution, 1500 to 2200 days | Stars | Right |
|---|---|---|
| Positions and speeds together (AstroSpectroSB1) | 63 | 63 (100%) |
| Positions only, period error below 3% | 33 | 33 (100%) |
| Positions only, error 3 to 6% | 13 | 9 (69%) |
| Positions only, error 6 to 10% | 15 | 9 (60%) |
| Positions only, error 10 to 20% | 16 | 8 (50%) |
| Positions only, error above 20% | 7 | 3 (43%) |

The listed errors are too small: with positions only, 30% of the true periods are more than 3 errors away. But their size still sorts good from bad.

**3. The test of the entry works, but it also flags correct periods.** 23 of its 855 stars have a ground period.

| | Rejected by the new fit of the entry | Kept |
|---|---|---|
| Period is wrong (8) | 6 | 2 |
| Period is right (15) | 2 | 13 |

The simpler test with catalog values finds only 3 of the 8 wrong ones.

**4. How many of the 855 are wrong?** All of them use positions only. If we apply the shares from point 2 to their period errors, 39% should be wrong (29% to 51%). The entry rejects 52%.

The difference is largest where the period error is small. For 112 of the 855 the error is below 3%. From the ground, all 33 such periods are right, so at most 9% should be wrong. The entry rejects 40% of them. The entry names a second reason for a conflict: a further companion, which moves the star slowly. We think that this is the main reason for these 45 stars. Their periods are probably right, and they are good places to look for a third body.

## Controls

- **Short periods.** 8 stars of the entry's own control sample have a ground period. All 8 Gaia periods are right, and the entry rejects none.
- **Independent data.** The ground periods come from the catalog of spectroscopic orbits (SB9), the catalog of visual orbits (ORB6, only grades 1 to 3), known planets, and Feng et al. (2022). Of the 758 periods, 627 are from SB9. 567 of these were published before 2018, and only 7 in 2022 or later, when the first Gaia orbits came out. The 17 periods from Feng et al. use Gaia and Hipparcos positions together with speeds, and some recent planet periods may do so too.

## Limits

- **Stars with a ground orbit are not a fair sample.** They are bright, and short orbits are easier to finish from the ground. A very long true period is less likely to be in the catalogs. So the real share of wrong periods may be higher than ours.
- We dropped ground periods shorter than a third or longer than six times the Gaia period, because they can belong to another companion. Seven stars of the 1500 to 2200 day range in the entry have a close inner pair of 1 to 25 days. True periods longer than six times are missed in this way.
- When a star had more than one ground period, we took the one closest to Gaia. This helps Gaia a little.
- The groups by period error have only 7 to 17 stars each. This is why the range for 39% is wide.
- Some ground orbits may be wrong too.
- Point 4 is an inference. We did not search the 45 stars for third bodies.

## Next steps

- Use Gaia periods of 1500 to 2200 days freely if the solution includes speeds, or if the period error is below 3%. Treat the others as lower limits.
- Masses of unseen companions from the other orbits need care, because they depend on the period.
- `compared.csv` lists all 758 stars with both periods.
