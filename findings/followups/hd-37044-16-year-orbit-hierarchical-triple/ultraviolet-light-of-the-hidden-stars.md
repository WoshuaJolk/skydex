---
parent: hd-37044-16-year-orbit-hierarchical-triple
id: ultraviolet-light-of-the-hidden-stars
title: "HD 37044: the hidden companion shows up in ultraviolet light"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A normal giant like HD 37044 should be 0.47 mag fainter in the near ultraviolet than it is. Sun-like hidden stars giving about 5% of the visible light explain this. A new orbit fit without the 1987-1997 speeds gives the same orbit: 5828 +- 264 days."
reproduce:
  command: cd findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars && bash fetch.sh && python3 joint.py && python3 var.py && python3 final.py && python3 spec.py
  files:
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/orbit.py
      label: "Helper: Gaia scan positions"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/rv.py
      label: "Gaia speeds per visit"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/ep.py
      label: "Helper for the bulk files"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/galex.py
      label: "Ultraviolet brightness from MAST"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/joint.py
      label: "Orbit fit without the 1987-1997 speeds"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/joint.txt
      label: "Its output"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/var.py
      label: "Orbit fit variants and light share"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/var.txt
      label: "Its output"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/uv.py
      label: "First ultraviolet test"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/uv.txt
      label: "Its output"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/rich.py
      label: "Test with metal-rich giants"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/rich.txt
      label: "Its output"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/seis.py
      label: "Test with pulsating giants"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/seis.txt
      label: "Its output"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/dr4.py
      label: "Gaia DR4 values of the control giants"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/active.py
      label: "What sets the ultraviolet-bright giants apart"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/active.txt
      label: "Its output"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/bins.py
      label: "Companion signs of the controls"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/bins.txt
      label: "Its output"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/final.py
      label: "Final light share and planted tests"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/final.txt
      label: "Its output"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/spec.py
      label: "Metallicity from the Gaia spectra"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/spec.txt
      label: "Its output"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/points.py
      label: "Points of the plot"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/points_giants.csv
      label: "Control giants in the plot"
    - path: findings/followups/hd-37044-16-year-orbit-hierarchical-triple/code/ultraviolet-light-of-the-hidden-stars/points_line.csv
      label: "Line in the plot"
  data_inputs: "GALEX all-sky survey (MAST), Gaia DR3 and DR4 tables, Gaia DR4 scan positions, visit speeds and average spectra, Hipparcos-Gaia motion (Brandt 2021), pulsation frequencies (Hon et al. 2021)"
plot:
  mode: scatter
  x_label: "Gaia colour BP-RP"
  y_label: "Near ultraviolet minus Gaia G (mag, smaller is brighter)"
  series:
    - label: "Control giants, corrected to the metallicity of HD 37044"
      color: "#3aa0ff"
      style: points
      points:
        - [1.0514, 7.662]
        - [1.0549, 7.485]
        - [1.0708, 7.356]
        - [1.071, 7.61]
        - [1.0837, 7.913]
        - [1.0901, 7.86]
        - [1.0922, 7.845]
        - [1.0925, 7.79]
        - [1.0939, 7.793]
        - [1.0949, 7.762]
        - [1.0988, 7.865]
        - [1.0989, 7.922]
        - [1.1016, 7.948]
        - [1.1018, 7.942]
        - [1.103, 8.011]
        - [1.1038, 7.952]
        - [1.1045, 7.885]
        - [1.1051, 7.917]
        - [1.1105, 7.894]
        - [1.1115, 8.035]
        - [1.1144, 7.976]
        - [1.1165, 8.007]
        - [1.1165, 8.031]
        - [1.1171, 8.16]
        - [1.1185, 8.069]
        - [1.1213, 8.079]
        - [1.1214, 8.051]
        - [1.1217, 8.202]
        - [1.1221, 8.074]
        - [1.1231, 8.126]
        - [1.1238, 8.064]
        - [1.1244, 8.139]
        - [1.1252, 8.215]
        - [1.1258, 8.08]
        - [1.1263, 8.136]
        - [1.1271, 8.141]
        - [1.1298, 8.206]
        - [1.1328, 8.106]
        - [1.1331, 8.015]
        - [1.1332, 8.181]
        - [1.1333, 8.212]
        - [1.1339, 8.186]
        - [1.1345, 8.201]
        - [1.1356, 8.126]
        - [1.136, 8.241]
        - [1.1361, 8.123]
        - [1.1365, 8.085]
        - [1.1371, 7.701]
        - [1.1373, 8.196]
        - [1.1374, 8.233]
        - [1.1375, 8.156]
        - [1.1378, 8.368]
        - [1.1381, 8.19]
        - [1.1384, 8.18]
        - [1.1396, 8.214]
        - [1.1399, 7.8]
        - [1.1407, 8.325]
        - [1.1412, 8.287]
        - [1.142, 8.297]
        - [1.1423, 8.208]
        - [1.1425, 8.248]
        - [1.1434, 8.272]
        - [1.1438, 8.186]
        - [1.144, 8.267]
        - [1.1443, 8.287]
        - [1.1443, 8.316]
        - [1.1444, 8.366]
        - [1.1446, 8.313]
        - [1.1449, 8.258]
        - [1.1458, 8.341]
        - [1.1467, 8.306]
        - [1.1468, 8.201]
        - [1.1475, 8.226]
        - [1.1475, 8.254]
        - [1.1483, 8.284]
        - [1.1489, 8.24]
        - [1.1503, 8.323]
        - [1.1504, 8.321]
        - [1.1508, 8.292]
        - [1.151, 8.304]
        - [1.1511, 8.323]
        - [1.1517, 8.324]
        - [1.152, 8.274]
        - [1.1521, 8.244]
        - [1.1523, 8.424]
        - [1.153, 8.398]
        - [1.153, 8.323]
        - [1.1537, 8.356]
        - [1.1539, 8.222]
        - [1.1544, 8.33]
        - [1.1555, 8.29]
        - [1.1555, 8.372]
        - [1.1557, 8.261]
        - [1.1563, 8.326]
        - [1.1571, 8.312]
        - [1.1572, 8.39]
        - [1.1575, 8.356]
        - [1.1578, 8.448]
        - [1.1581, 8.338]
        - [1.1582, 8.283]
        - [1.1582, 8.363]
        - [1.1583, 8.419]
        - [1.159, 8.373]
        - [1.16, 8.391]
        - [1.1603, 8.417]
        - [1.1604, 8.37]
        - [1.1605, 8.319]
        - [1.1607, 8.429]
        - [1.1613, 8.42]
        - [1.1613, 8.397]
        - [1.1626, 8.504]
        - [1.1631, 8.369]
        - [1.1633, 8.492]
        - [1.1641, 8.372]
        - [1.1644, 8.371]
        - [1.1646, 8.461]
        - [1.1648, 8.393]
        - [1.165, 8.452]
        - [1.1651, 8.453]
        - [1.1657, 8.417]
        - [1.1661, 8.295]
        - [1.1662, 8.477]
        - [1.1663, 8.359]
        - [1.1664, 8.394]
        - [1.1671, 8.466]
        - [1.1675, 8.421]
        - [1.1679, 8.4]
        - [1.1679, 8.367]
        - [1.168, 8.422]
        - [1.1686, 8.435]
        - [1.1688, 8.379]
        - [1.1693, 8.431]
        - [1.1695, 8.493]
        - [1.1698, 8.483]
        - [1.1698, 8.541]
        - [1.1707, 8.588]
        - [1.1709, 8.462]
        - [1.1711, 7.831]
        - [1.1713, 8.4]
        - [1.1717, 8.702]
        - [1.1721, 8.523]
        - [1.1722, 8.514]
        - [1.1724, 8.441]
        - [1.1732, 8.497]
        - [1.1732, 8.453]
        - [1.1744, 8.73]
        - [1.1751, 8.524]
        - [1.1758, 8.51]
        - [1.1762, 8.597]
        - [1.1773, 8.62]
        - [1.1775, 8.677]
        - [1.1776, 8.567]
        - [1.1778, 8.697]
        - [1.1787, 8.527]
        - [1.179, 8.533]
        - [1.1797, 8.273]
        - [1.18, 8.549]
        - [1.1801, 8.549]
        - [1.1806, 8.522]
        - [1.1807, 8.597]
        - [1.1807, 8.578]
        - [1.182, 8.684]
        - [1.1824, 8.624]
        - [1.1834, 8.719]
        - [1.1834, 8.45]
        - [1.1834, 8.532]
        - [1.1835, 8.609]
        - [1.184, 8.398]
        - [1.1843, 8.64]
        - [1.1851, 8.503]
        - [1.1851, 8.513]
        - [1.1851, 8.353]
        - [1.1853, 8.489]
        - [1.1854, 8.543]
        - [1.1857, 8.465]
        - [1.1867, 8.549]
        - [1.187, 8.542]
        - [1.1871, 8.501]
        - [1.1874, 8.583]
        - [1.1878, 8.337]
        - [1.1881, 8.623]
        - [1.1882, 8.576]
        - [1.1883, 8.674]
        - [1.1887, 8.654]
        - [1.1891, 8.664]
        - [1.1893, 8.617]
        - [1.1898, 8.71]
        - [1.1899, 8.593]
        - [1.1902, 8.708]
        - [1.1907, 8.636]
        - [1.191, 8.622]
        - [1.191, 8.64]
        - [1.1911, 8.604]
        - [1.1917, 8.576]
        - [1.1919, 8.579]
        - [1.192, 8.697]
        - [1.1923, 8.589]
        - [1.1925, 8.639]
        - [1.1929, 8.7]
        - [1.1935, 8.709]
        - [1.1937, 8.783]
        - [1.1942, 8.629]
        - [1.1944, 8.624]
        - [1.1947, 8.71]
        - [1.1951, 8.59]
        - [1.1956, 8.489]
        - [1.1962, 8.607]
        - [1.1963, 8.692]
        - [1.1965, 8.711]
        - [1.1969, 8.64]
        - [1.1972, 8.637]
        - [1.1975, 8.683]
        - [1.1977, 8.775]
        - [1.1981, 8.726]
        - [1.1983, 8.653]
        - [1.1983, 8.645]
        - [1.1984, 8.675]
        - [1.1984, 8.696]
        - [1.1986, 8.746]
        - [1.1993, 8.711]
        - [1.1995, 8.688]
        - [1.1996, 8.672]
        - [1.2, 8.722]
        - [1.2005, 8.742]
        - [1.2008, 8.614]
        - [1.2008, 8.65]
        - [1.201, 8.597]
        - [1.2017, 8.579]
        - [1.2018, 8.653]
        - [1.2019, 8.754]
        - [1.2028, 8.732]
        - [1.2028, 8.748]
        - [1.203, 8.771]
        - [1.2032, 8.778]
        - [1.2035, 8.712]
        - [1.2036, 8.733]
        - [1.2037, 8.841]
        - [1.204, 8.803]
        - [1.2043, 8.738]
        - [1.2045, 8.708]
        - [1.2048, 8.756]
        - [1.2049, 8.692]
        - [1.2054, 7.849]
        - [1.2059, 8.66]
        - [1.206, 8.711]
        - [1.206, 8.691]
        - [1.2066, 8.707]
        - [1.2066, 8.679]
        - [1.2074, 8.732]
        - [1.2075, 8.739]
        - [1.2076, 8.705]
        - [1.2077, 8.766]
        - [1.2079, 8.857]
        - [1.208, 8.83]
        - [1.2084, 8.782]
        - [1.2089, 8.772]
        - [1.2091, 8.718]
        - [1.2092, 8.826]
        - [1.2093, 8.807]
        - [1.2094, 8.636]
        - [1.2094, 8.857]
        - [1.2096, 8.667]
        - [1.2099, 8.854]
        - [1.2101, 8.726]
        - [1.2101, 8.691]
        - [1.2105, 8.804]
        - [1.2105, 8.807]
        - [1.2108, 8.605]
        - [1.2112, 8.834]
        - [1.2113, 8.863]
        - [1.2117, 8.803]
        - [1.2117, 8.705]
        - [1.212, 8.927]
        - [1.2122, 8.782]
        - [1.2124, 8.844]
        - [1.213, 8.835]
        - [1.2131, 8.62]
        - [1.2134, 8.694]
        - [1.2135, 8.877]
        - [1.2135, 7.285]
        - [1.2135, 8.712]
        - [1.2137, 8.888]
        - [1.2138, 8.856]
        - [1.2139, 8.996]
        - [1.214, 8.776]
        - [1.214, 8.742]
        - [1.2141, 8.72]
        - [1.2142, 8.838]
        - [1.2144, 8.782]
        - [1.2147, 8.853]
        - [1.2153, 8.756]
        - [1.2161, 8.835]
        - [1.2165, 8.849]
        - [1.2166, 8.841]
        - [1.2168, 8.868]
        - [1.2168, 8.789]
        - [1.2173, 8.643]
        - [1.2175, 8.823]
        - [1.2178, 8.864]
        - [1.2185, 8.887]
        - [1.2186, 8.855]
        - [1.219, 8.873]
        - [1.2193, 8.78]
        - [1.2197, 8.831]
        - [1.2197, 8.611]
        - [1.2199, 8.766]
        - [1.2199, 8.813]
        - [1.2199, 8.801]
    - label: "Normal single giant"
      color: "#8a8f98"
      style: line
      points:
        - [1.05, 7.528]
        - [1.22, 8.847]
    - label: "HD 37044"
      color: "#ff9f43"
      style: points
      points:
        - [1.1296, 7.675]
evidence:
  - label: "Ultraviolet excess"
    value: "0.47 mag; scatter of 308 control giants 0.06 mag"
  - label: "Control giants as bright"
    value: "4 of 308 (1.3%)"
  - label: "Visible light needed, one star"
    value: "4.5% (68% range 3.2 to 6.5)"
  - label: "Visible light needed, two equal stars"
    value: "6.0% (68% range 4.5 to 7.8)"
  - label: "Light share from our orbit fit"
    value: "3.7 to 4.9%, each +- 0.6 to 0.9 (entry: 4.7 +- 0.7)"
  - label: "Period without the old speeds"
    value: "5828 +- 264 days (entry: 5888 +- 32)"
---

The entry finds a companion of 2.05 to 2.29 suns on a 16-year orbit around the K giant HD 37044. It gives only about 5% of the visible light, so the entry says it is most likely two stars, or a star and a white dwarf. The light share came only from the size of the orbit. We looked for this light directly, in the ultraviolet, and we fitted the orbit again.

## Findings

**The hidden light is there.** A K giant is faint in the ultraviolet, but a sun-like star is not. The GALEX satellite measured HD 37044 at 16.57 mag in the near ultraviolet. A normal giant with its colour, metal content and pulsation frequency should be at 17.03. The difference is 0.47 mag. The control giants scatter by 0.06 mag, and 4 of 308 are as bright (1.3%).

**The amount fits the entry.** This is how much visible light the hidden stars need to explain the ultraviolet:

| Hidden light comes from | Share of visible light | 68% range | 95% range |
|---|---|---|---|
| One sun-like star (plus a dark object) | 4.5% | 3.2 to 6.5% | 2.2 to 9.8% |
| Two equal stars | 6.0% | 4.5 to 7.8% | 3.2 to 10.8% |
| Three equal stars | 7.3% | 5.8 to 9.5% | 3.8 to 12.5% |
| Entry, from the orbit | 4.7% | 4.0 to 5.4% | |

One star and two stars both fit. The ultraviolet cannot choose between them. Three equal stars fit less well.

**The orbit holds without the old speeds.** We left out the 1987-1997 speeds, which the entry needed to fix the period. We used only the Gaia positions, the Gaia speeds and the Hipparcos-Gaia motion.

| Value | Our fit | Entry |
|---|---|---|
| Period (days) | 5828 +- 264 | 5888 +- 32 |
| Eccentricity | 0.220 +- 0.025 | 0.222 +- 0.006 |
| Speed of the giant (km/s) | 8.62 +- 0.11 | 8.63 +- 0.10 |
| Tilt (degrees) | 59.9 +- 0.6 | 60.3 +- 0.3 |
| Companion (suns), giant of 1.89 / 2.36 | 2.05 / 2.29 | 2.05 / 2.29 |
| Light share | 3.7 to 4.9% | 4.7 +- 0.7% |

Our light share depends on the correction to the Gaia distance (0 to 0.04 mas) and on the giant's mass. A dark companion fits worse by 35 to 53 in chi2.

**A white dwarf alone cannot be the source.** A white dwarf hot enough to give this near-ultraviolet light would be about 18 mag or brighter in the far ultraviolet. GALEX looked for 158 seconds and saw nothing there. So at least one normal star is hidden next to the giant.

## How we did it

- We took GALEX brightness for giants with similar colour and brightness from Gaia. We fitted the ultraviolet against colour, metal content, dust and pulsation frequency.
- 382 nearby dwarfs told us how bright a sun-like star is in the ultraviolet.
- We then added hidden stars to a normal giant until the total matched. The giant itself is a little redder than the blend, and we included this.

## Controls

- **A warning sign, and what solved it.** Our first test used all giants, and the excess looked clear. When we took only giants as metal-rich as HD 37044, 10 to 30% of them were as bright, depending on the version of the test. So we looked for what makes those giants different.
- **The bright controls mostly lack measured pulsations.** Pulsations are measured in 56% of the normal controls, but in only 13% of the ultraviolet-bright ones. HD 37044 does have them. Among the 50 pulsating giants with similar frequency (above 55 microhertz) and metal content, 1 is as bright. We do not know why the bright ones differ. They do not spin faster, and Gaia shows no more companions among them.
- **Wrong metal content?** A single giant would need a metal content of -0.35 to look like this. We read it from the Gaia spectrum, using 42 comparison giants. It is +0.07, with an error of 0.04. The Gaia catalogue says +0.10.
- **Closest spectra.** The six giants with the most similar spectra are 0.5 to 0.7 mag fainter in the ultraviolet, relative to their visible light.
- **Planted pairs.** We added pairs with 0, 3, 5 and 8% of the light to the control giants. We got back 0.0, 3.2, 5.3 and 8.0%.

## Limits

- We added the pulsation test after we saw the problem with metal-rich giants. We first checked if the bright giants have more companions (no), then the pulsations.
- 4 pulsating giants of 308 are as bright as HD 37044 without a known reason. The ultraviolet alone is therefore strong support, not proof. Together with the orbit, the case is good.
- Sun-like stars of the same visible brightness differ by about 0.3 mag in the ultraviolet. This sets most of the error of the light share.
- The white dwarf estimate uses a simple glowing sphere of 1 sun, not a real white dwarf model.
- We could not get the single 1987-1997 speeds, so we did not repeat the full fit of the entry.

## Next steps

- An ultraviolet spectrum would show the lines of the hidden stars and tell one star from two.
- The entry predicts that the giant and its companion are 14 thousandths of an arcsecond apart in 2027. An interferometer could split them and measure the companion's light directly.
