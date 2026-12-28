---
parent: gaia-dr4-dark-compact-tier-a-11
id: corrected-weights-and-ultraviolet
title: "Eleven dark-companion candidates: weights drop with the parallax offset, and two show extra ultraviolet light"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry used raw Gaia parallaxes. With Gaia's own offset the sky orbits give up to 0.5 Suns less. The companion of 3071653034054312064 is probably not dark, and 5051423534905988480 is far too bright in the ultraviolet. The lead star stays the best candidate."
reproduce:
  command: cd findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet && python3 masses.py && python3 fit.py 1806 a && python3 fit.py 1806 b && python3 fit.py 1806 c && python3 uv.py
  files:
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/masses.py
      label: "Weights from the Gaia tables, raw and corrected"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/masses.txt
      label: "Output of masses.py"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/fit.py
      label: "Joint fit of the single passes and speeds of the lead star"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/fit1806.txt
      label: "Output of fit.py 1806 with a, b and c"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/uv.py
      label: "Ultraviolet light against 520 giants; pairs of normal stars"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/uv.txt
      label: "Output of uv.py"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/nss.csv
      label: "Gaia DR4 orbits"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/src.csv
      label: "Gaia DR4 source rows"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/nss_masses.csv
      label: "Gaia DR4 mass table rows"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/targets_nuv.csv
      label: "GALEX rows of the listed stars"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/targets_nuv2.txt
      label: "GALEX rows of four more stars, wider search"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/tg.csv
      label: "Positions of the listed stars"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gb10.csv
      label: "Comparison giants"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gb11.csv
      label: "Comparison giants"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gb12.csv
      label: "Comparison giants"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gb13.csv
      label: "Comparison giants"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gb14.csv
      label: "Comparison giants"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gb10_nuv.csv
      label: "GALEX rows of the giants"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gb11_nuv.csv
      label: "GALEX rows of the giants"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gb12_nuv.csv
      label: "GALEX rows of the giants"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gb13_nuv.csv
      label: "GALEX rows of the giants"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gb14_nuv.csv
      label: "GALEX rows of the giants"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/dwarfs.csv
      label: "Normal dwarfs of known weight"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/dwarfs_nuv.csv
      label: "GALEX rows of the dwarfs"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gal.py
      label: "GALEX query"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/gaia_queries.txt
      label: "Gaia queries"
    - path: findings/followups/gaia-dr4-dark-compact-tier-a-11/code/corrected-weights-and-ultraviolet/plot.json
      label: "Plot data"
  data_inputs: "Gaia DR4 nss_two_body_orbit, nss_masses, gaia_source; lead_1806_al.csv, lead_1806_rv.csv and catalog_11.csv of the entry; Gaia DR3 giants and dwarfs; GALEX catalogue at MAST"
plot:
  mode: scatter
  x_label: "Colour BP-RP without dust (mag)"
  y_label: "Ultraviolet minus G without dust (mag, low = bright in the ultraviolet)"
  series:
    - label: "Similar giants (250 of 520)"
      color: "#9ca3af"
      style: points
      points:
        - [1.274, 9.27]
        - [1.117, 7.63]
        - [1.318, 9.38]
        - [1.243, 8.91]
        - [1.272, 9.42]
        - [1.271, 9.06]
        - [1.183, 8.67]
        - [1.237, 8.25]
        - [1.02, 7.14]
        - [1.394, 9.98]
        - [1.29, 8.69]
        - [1.368, 9.76]
        - [1.333, 9.44]
        - [1.153, 8.0]
        - [1.157, 8.42]
        - [1.317, 9.6]
        - [1.149, 7.8]
        - [1.172, 8.59]
        - [1.21, 8.83]
        - [1.056, 7.15]
        - [1.276, 9.13]
        - [1.139, 8.01]
        - [1.038, 6.92]
        - [1.116, 7.6]
        - [1.192, 8.51]
        - [1.082, 7.44]
        - [1.068, 6.79]
        - [1.251, 9.41]
        - [1.133, 7.62]
        - [1.045, 7.51]
        - [1.093, 7.49]
        - [1.29, 9.28]
        - [1.159, 8.16]
        - [1.081, 7.2]
        - [1.265, 9.35]
        - [1.174, 8.27]
        - [1.147, 8.04]
        - [1.21, 8.66]
        - [1.253, 9.22]
        - [1.157, 8.05]
        - [1.064, 7.16]
        - [1.121, 8.21]
        - [1.169, 6.75]
        - [1.29, 9.53]
        - [1.25, 8.36]
        - [1.212, 8.81]
        - [1.143, 8.05]
        - [1.067, 7.12]
        - [1.258, 9.27]
        - [1.128, 7.9]
        - [1.118, 7.86]
        - [1.296, 9.34]
        - [1.129, 8.48]
        - [1.133, 8.21]
        - [1.138, 7.96]
        - [1.164, 8.16]
        - [1.113, 7.89]
        - [1.181, 8.54]
        - [1.188, 8.26]
        - [1.236, 8.33]
        - [1.087, 7.36]
        - [1.218, 9.11]
        - [1.095, 7.39]
        - [1.109, 7.64]
        - [1.262, 8.92]
        - [1.12, 8.01]
        - [1.119, 7.82]
        - [1.165, 8.25]
        - [1.169, 8.7]
        - [1.233, 9.0]
        - [1.219, 8.85]
        - [1.09, 7.48]
        - [1.309, 9.37]
        - [1.119, 7.42]
        - [1.288, 8.99]
        - [1.053, 7.33]
        - [1.221, 8.92]
        - [1.133, 7.96]
        - [1.082, 7.32]
        - [1.189, 8.44]
        - [1.419, 10.12]
        - [1.4, 8.81]
        - [1.134, 8.13]
        - [1.31, 9.76]
        - [1.076, 7.27]
        - [1.358, 9.51]
        - [1.152, 8.0]
        - [1.281, 9.01]
        - [1.077, 7.5]
        - [1.08, 7.75]
        - [1.06, 7.11]
        - [1.166, 8.51]
        - [1.18, 8.25]
        - [1.32, 9.25]
        - [1.072, 7.59]
        - [1.383, 10.01]
        - [1.28, 8.81]
        - [1.288, 9.48]
        - [1.104, 7.63]
        - [1.146, 7.51]
        - [1.111, 8.01]
        - [1.144, 7.59]
        - [1.091, 7.65]
        - [1.146, 8.28]
        - [1.346, 9.46]
        - [1.232, 8.93]
        - [1.22, 8.85]
        - [1.123, 7.7]
        - [1.219, 8.63]
        - [1.073, 7.4]
        - [1.181, 8.65]
        - [1.082, 7.45]
        - [1.125, 7.76]
        - [1.141, 8.25]
        - [1.269, 9.38]
        - [1.142, 8.28]
        - [1.106, 7.89]
        - [1.23, 9.12]
        - [1.138, 7.78]
        - [1.144, 6.29]
        - [1.269, 9.22]
        - [1.118, 7.83]
        - [1.066, 7.46]
        - [1.172, 8.44]
        - [1.07, 7.19]
        - [1.219, 8.71]
        - [1.142, 7.94]
        - [1.09, 7.38]
        - [1.149, 7.98]
        - [1.108, 7.49]
        - [1.286, 9.18]
        - [1.163, 8.24]
        - [1.149, 8.36]
        - [1.272, 9.23]
        - [1.218, 8.87]
        - [1.085, 7.41]
        - [1.043, 7.2]
        - [1.196, 8.86]
        - [1.104, 7.87]
        - [1.146, 8.27]
        - [1.207, 8.36]
        - [1.095, 7.67]
        - [1.164, 8.06]
        - [1.095, 7.39]
        - [1.132, 7.55]
        - [1.217, 8.77]
        - [1.1, 7.86]
        - [1.172, 6.08]
        - [1.048, 7.02]
        - [1.335, 9.46]
        - [1.229, 9.05]
        - [1.192, 8.67]
        - [1.202, 8.63]
        - [1.185, 8.33]
        - [1.11, 7.77]
        - [1.149, 8.02]
        - [1.301, 9.66]
        - [1.211, 8.87]
        - [1.079, 7.49]
        - [1.029, 6.51]
        - [1.176, 8.29]
        - [1.159, 8.29]
        - [1.065, 7.36]
        - [1.185, 8.31]
        - [1.132, 7.84]
        - [1.147, 8.22]
        - [1.203, 8.57]
        - [1.141, 8.15]
        - [1.197, 8.28]
        - [1.161, 8.46]
        - [1.128, 7.87]
        - [1.259, 8.98]
        - [1.152, 8.64]
        - [1.117, 7.72]
        - [1.106, 7.94]
        - [1.199, 8.8]
        - [1.315, 9.39]
        - [1.183, 8.4]
        - [1.163, 8.43]
        - [1.195, 8.57]
        - [1.15, 8.13]
        - [1.293, 9.51]
        - [1.125, 7.94]
        - [1.118, 7.48]
        - [1.386, 9.92]
        - [1.09, 7.52]
        - [1.29, 9.27]
        - [1.113, 7.83]
        - [1.198, 8.37]
        - [1.139, 8.08]
        - [1.304, 9.3]
        - [1.207, 8.88]
        - [1.218, 8.39]
        - [1.217, 9.06]
        - [1.15, 8.17]
        - [1.21, 8.71]
        - [1.2, 8.6]
        - [1.188, 8.47]
        - [1.171, 8.5]
        - [1.119, 7.81]
        - [1.129, 7.59]
        - [1.237, 9.06]
        - [1.098, 7.68]
        - [1.184, 8.64]
        - [1.175, 8.46]
        - [1.079, 7.11]
        - [1.316, 9.19]
        - [1.06, 7.52]
        - [1.243, 9.11]
        - [1.009, 6.52]
        - [1.171, 8.05]
        - [1.104, 7.84]
        - [1.252, 9.09]
        - [1.133, 7.67]
        - [1.177, 8.45]
        - [1.13, 7.85]
        - [1.356, 9.7]
        - [1.347, 9.37]
        - [1.261, 8.96]
        - [1.049, 7.02]
        - [1.364, 9.61]
        - [1.215, 8.79]
        - [1.184, 8.66]
        - [1.234, 9.08]
        - [1.084, 7.32]
        - [1.285, 9.13]
        - [1.193, 8.36]
        - [1.152, 8.17]
        - [1.371, 9.87]
        - [1.155, 8.44]
        - [1.29, 9.38]
        - [1.256, 9.21]
        - [1.086, 7.81]
        - [1.14, 8.08]
        - [1.16, 8.39]
        - [1.197, 8.61]
        - [1.084, 7.38]
        - [1.191, 8.57]
        - [1.185, 8.59]
        - [1.105, 7.88]
        - [1.355, 8.73]
        - [1.118, 7.94]
        - [1.186, 8.49]
        - [1.212, 8.7]
        - [1.095, 7.53]
        - [1.22, 8.78]
        - [1.145, 8.0]
        - [1.168, 8.34]
        - [1.146, 8.12]
        - [1.145, 8.23]
    - label: "Normal giants of solar metals"
      color: "#6b7280"
      style: line
      points:
        - [1.0, 6.85]
        - [1.03, 7.17]
        - [1.06, 7.48]
        - [1.09, 7.78]
        - [1.12, 8.06]
        - [1.15, 8.33]
        - [1.18, 8.59]
        - [1.21, 8.83]
        - [1.24, 9.06]
        - [1.27, 9.27]
        - [1.3, 9.47]
        - [1.33, 9.65]
        - [1.36, 9.83]
        - [1.39, 9.98]
        - [1.42, 10.13]
    - label: "Other listed giants"
      color: "#2563eb"
      style: points
      points:
        - [1.191, 8.32]
        - [1.152, 8.42]
        - [1.102, 7.71]
        - [1.203, 8.8]
        - [1.018, 6.75]
    - label: "Lead star 1806963939117958912"
      color: "#16a34a"
      style: points
      points:
        - [1.229, 9.01]
    - label: "3071653034054312064 and 5051423534905988480"
      color: "#dc2626"
      style: points
      points:
        - [1.048, 6.73]
        - [1.271, 7.97]
evidence:
  - label: "Lead star 1806963939117958912"
    value: "2.00 Suns with the offset (raw 2.13; entry 2.12)"
  - label: "5468674518174169984, sky orbit"
    value: "1.65 Suns with the offset (raw 2.12; entry 1.95)"
  - label: "3071653034054312064"
    value: "Companion gives 7 +- 3% of the light; 0.6 to 0.9 mag extra ultraviolet"
  - label: "5051423534905988480"
    value: "1.2 to 1.4 mag extra ultraviolet; about 1% of 520 giants are as bright"
  - label: "5413423616507348864"
    value: "GALEX detects it (NUV 20.24); the entry says not detected (above 22.2)"
---

The entry lists 11 binaries with dark companions of 1.45 to 2.37 Suns, maybe neutron stars. It says that 20 to 40% of them could be hidden pairs of normal stars. I checked the weights and the ultraviolet light, to see which ones remain good.

## Findings

**The entry used raw parallaxes.** Gaia parallaxes have a small known offset, and Gaia DR4 lists it for each star. Here it is -0.05 to -0.06 mas. Without it, distant orbits look too large and companions too heavy. Five of the stars have a complete test in the Gaia DR4 tables: the orbit on the sky, which needs the parallax, and the orbit from the speeds, which does not. All weights use the entry's giants and a dark companion.

| Star | Entry | Sky, raw | Sky, with offset | Speeds alone |
|---|---|---|---|---|
| 1806963939117958912 (lead) | 2.12 | 2.28 | 1.97 | 2.03 +- 0.09 |
| 3071653034054312064 | 2.16 | 2.06 | 1.71 | 2.03 +- 0.14 |
| 1293959713688877952 | 1.80 | 1.77 | 1.65 | 1.72 +- 0.05 |
| 5468674518174169984 | 1.95 | 2.12 | 1.65 | 1.86 +- 0.09 |
| 3535717137922819072 | 1.47 | 1.51 | 1.47 | 1.43 +- 0.07 |

With raw parallaxes, all five sky orbits are larger than the orbits from the speeds (ratios of 1.01 to 1.07). For a real binary this ratio cannot be above 1. Each excess alone is small, but the offset removes it in four stars and leaves 1.02 +- 0.04 in the fifth.

6221337682482337408 has the smallest parallax (0.268 mas) and so the largest change. The Gaia table gives 2.37 Suns with the raw parallax, like the entry, and 1.62 with the offset. The errors are large, because this orbit is poorly known.

**The companion of 3071653034054312064 is probably not dark.** Light of the companion makes the sky orbit smaller than the orbit from the speeds. Two separate tests see it:

- With the offset, the sky orbit is 0.90 +- 0.04 of the orbit from the speeds. The companion gives 7 +- 3% of the giant's light. The Gaia DR4 mass table has 5% (2 to 9%).
- The star is 0.6 to 0.9 mag brighter in the ultraviolet than similar giants. Only about 1% of them are as bright.

A pair of normal stars with 2.0 to 2.3 Suns together fits both. No neutron star is needed.

**5051423534905988480 has far too much ultraviolet light.** It is 1.2 to 1.4 mag brighter than similar giants, and about 1% of them are as bright. A normal pair of 2.1 to 2.2 Suns, or one hidden star, would explain it. The entry has at least 1.76 Suns for the companion. So a normal pair is a good explanation here too.

**5413423616507348864 is detected by GALEX.** The entry says it is not detected (fainter than 22.2) and limits hidden stars to 0.85 Suns, or a pair of 1.62. But the GALEX catalogue has it in three images, at 20.24 +- 0.18, 20.08 +- 0.23 and 20.62 +- 0.34 mag. With the real value, the limits rise to 0.97 Suns or a pair of 1.84. The entry's companion has 1.60 Suns, so a normal pair is no longer excluded by this test.

**Which stars can still be normal pairs?** I added a pair of the needed weight to a normal giant, and asked how often the sum is as faint as measured.

| Star | Pair (Suns) | Chance |
|---|---|---|
| 1806963939117958912 (lead) | 2.0 | 4% |
| 1293959713688877952 | 1.7 | 9 to 48% |
| 3535717137922819072 | 1.45 | 5 to 40% (giant alone: 6 to 44%) |
| 5468674518174169984 | 1.86 | 42 to 61% |
| 1589845095951299712 | 1.86 | 63 to 69% |
| 6221337682482337408 | 1.6 | 67 to 78% |

The two values are for two dust estimates. Only the lead star speaks against a pair. But this depends on its giant. If the giant has only 1.0 Suns, the companion has 1.85 Suns, and a pair of that weight has a chance of about 20 to 30%.

**The lead star remains the best candidate.** I fitted its 95 passes and 31 speeds with my own program. The raw parallax gives 2.13 Suns, as in the entry. With the offset it is 2.00 (1.95 to 2.05 for a giant of 1.24 Suns). The speeds are good, so the change is small. A giant of 1.0 Suns gives 1.85, and one of 1.44 gives 2.13.

## Controls

- **Is the offset real?** I tested it with 973 other Gaia DR4 binaries (see my follow-up on Gaia DR4 5597869062894792192). For parallaxes of 0.15 to 0.5 mas, the ratio of the two orbits is 1.156 with the raw values and 1.002 with the offset. The right value is 1.
- **Comparison giants.** They are 520 giants far from the plane of the Milky Way, with the ultraviolet light corrected for colour, dust and metals. The scatter is 0.10 mag. 5% are 0.43 mag too bright or more.
- **Dust.** I used two estimates, the dust map in GALEX and the value of Gaia DR4. The ranges above cover both.
- **Neighbours.** Gaia DR4 has no other star within 12 arcsec of 3071653034054312064 and 5051423534905988480. The closest one to 5413423616507348864 is at 4.6 arcsec and has G = 21.4.
- **Lead star, other assumptions.** An extra error of 0.03 mas per pass gives 1.95 to 2.07 Suns. Half of the offset gives 1.97 to 2.13.

## Limits

- Extra ultraviolet light is not proof of a hidden star. Active giants also have it. For 3071653034054312064 the orbit gives separate support, but at only 2.4 sigma.
- If a giant has far fewer metals than Gaia says, its normal ultraviolet light is higher. For 3071653034054312064 this could remove most of the excess with the Gaia dust value.
- The weights of pairs above 2.3 Suns lie outside my dwarf sample, so they are rough.
- The three GALEX images of 5413423616507348864 are near the edge of the field and have edge flags. They agree with each other.
- The passes of the lead star scatter 1.2 times more than their errors, so its range is a little too narrow.
- I did not test the weights of 1848188096066245120, 5413423616507348864, 1589845095951299712 and 5051423534905988480. Their orbits are not complete in the Gaia tables. For 2054513381467711232 the change is only 0.06 Suns.

## Next steps

- 3071653034054312064 (G = 11.5): one good blue spectrum should show the lines of the hidden stars, if they give 5 to 7% of the light.
- Lead star: measure the weight of the giant with a spectrum. This is now the largest error.
- Use the offset for all stars of the list.
