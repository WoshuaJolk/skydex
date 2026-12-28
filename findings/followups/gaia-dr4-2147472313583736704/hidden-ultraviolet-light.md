---
parent: gaia-dr4-2147472313583736704
id: hidden-ultraviolet-light
title: "Neutron star candidate Gaia DR4 2147472313583736704: extra ultraviolet light points to a hidden normal star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry calls the companion dark. But the giant is about 0.5 mag brighter in the ultraviolet than similar giants. Two normal stars of 0.91 Suns would explain it. Together they have 1.82 Suns, and with the corrected parallax the orbit needs 1.8. So no neutron star is needed."
reproduce:
  command: cd findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light && python3 fit.py && python3 uv.py && python3 uv2.py && python3 lightcurve.py && python3 runs.py sim && python3 force.py
  files:
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/fit.py
      label: "Orbit fit for each weight"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/fit.txt
      label: "Output of fit.py"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/runs.py
      label: "Other assumptions and simulations"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/assumptions.txt
      label: "Output of runs.py var 0 and var 1"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/simulation.txt
      label: "Output of runs.py sim"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/force.py
      label: "Speeds in 2024, 2027 and 2028 that each weight allows"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/force.txt
      label: "Output of force.py"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/uv.py
      label: "Ultraviolet light of giants and dwarfs"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/uv.txt
      label: "Output of uv.py"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/uv2.py
      label: "Controls for the ultraviolet light, plot data"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/uv2.txt
      label: "Output of uv2.py"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/gal.py
      label: "Loads GALEX values from MAST"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/gaia_queries.txt
      label: "Gaia queries for the samples"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/giants.csv
      label: "330 similar giants"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/giants_nuv.csv
      label: "GALEX values of the giants"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/dwarfs.csv
      label: "500 normal dwarfs"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/dwarfs_nuv.csv
      label: "GALEX values of the dwarfs"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/tm.csv
      label: "2MASS values of the giants"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/rv.csv
      label: "Gaia DR3 speed data of the giants"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/n_two_body_orbit.csv
      label: "Giants in a Gaia DR4 binary table"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/n_acceleration_astro.csv
      label: "Giants in a Gaia DR4 binary table"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/n_non_linear_spectro.csv
      label: "Giants in a Gaia DR4 binary table"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/nb.csv
      label: "Gaia neighbours of the target"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/lightcurve.py
      label: "Search for the 12-day signal"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/lightcurve.txt
      label: "Output of lightcurve.py"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/asassn.csv
      label: "ASAS-SN light curve"
    - path: findings/followups/gaia-dr4-2147472313583736704/code/hidden-ultraviolet-light/plot.json
      label: "Plot data"
  data_inputs: "epoch_al.csv and epoch_rv.csv of the entry; GALEX catalogue at MAST; Gaia DR3 and DR4 tables; 2MASS; ASAS-SN light curve"
plot:
  mode: scatter
  x_label: "Colour BP-RP, without dust"
  y_label: "Ultraviolet minus G brightness (mag, smaller = more ultraviolet light)"
  series:
    - label: "Similar giants, set to the metals of the target"
      color: "#9ca3af"
      style: points
      points:
        - [1.247, 9.36]
        - [1.274, 9.48]
        - [1.338, 9.85]
        - [1.267, 9.38]
        - [1.266, 9.47]
        - [1.248, 9.4]
        - [1.279, 9.58]
        - [1.238, 9.26]
        - [1.319, 9.82]
        - [1.275, 9.62]
        - [1.272, 9.47]
        - [1.288, 9.71]
        - [1.326, 9.84]
        - [1.263, 9.4]
        - [1.234, 9.39]
        - [1.316, 9.28]
        - [1.254, 9.45]
        - [1.247, 9.33]
        - [1.29, 9.44]
        - [1.249, 9.23]
        - [1.226, 9.15]
        - [1.24, 9.29]
        - [1.244, 9.47]
        - [1.252, 9.1]
        - [1.215, 9.12]
        - [1.285, 9.45]
        - [1.295, 9.6]
        - [1.297, 9.68]
        - [1.257, 9.44]
        - [1.298, 9.58]
        - [1.216, 8.94]
        - [1.237, 9.23]
        - [1.298, 9.81]
        - [1.298, 9.51]
        - [1.279, 9.54]
        - [1.247, 9.35]
        - [1.287, 9.7]
        - [1.261, 9.39]
        - [1.262, 9.46]
        - [1.242, 9.31]
        - [1.273, 9.46]
        - [1.312, 9.76]
        - [1.312, 9.67]
        - [1.3, 9.8]
        - [1.23, 9.25]
        - [1.301, 9.79]
        - [1.299, 9.82]
        - [1.252, 9.39]
        - [1.276, 9.53]
        - [1.28, 9.56]
        - [1.242, 9.18]
        - [1.25, 9.32]
        - [1.27, 9.39]
        - [1.308, 9.73]
        - [1.317, 9.39]
        - [1.256, 9.42]
        - [1.23, 9.27]
        - [1.28, 9.47]
        - [1.32, 9.7]
        - [1.223, 9.21]
        - [1.23, 9.22]
        - [1.248, 9.13]
        - [1.282, 9.67]
        - [1.33, 9.79]
        - [1.23, 9.13]
        - [1.217, 9.2]
        - [1.333, 8.62]
        - [1.275, 9.57]
        - [1.328, 9.83]
        - [1.285, 9.76]
        - [1.345, 9.65]
        - [1.288, 9.66]
        - [1.309, 9.7]
        - [1.299, 9.69]
        - [1.241, 9.11]
        - [1.308, 9.75]
        - [1.307, 9.67]
        - [1.341, 10.03]
        - [1.239, 9.28]
        - [1.235, 9.18]
        - [1.267, 9.41]
        - [1.247, 9.29]
        - [1.304, 8.98]
        - [1.292, 9.64]
        - [1.341, 9.24]
        - [1.297, 9.74]
        - [1.24, 9.22]
        - [1.319, 9.89]
        - [1.232, 9.27]
        - [1.284, 9.9]
        - [1.245, 9.25]
        - [1.246, 9.32]
        - [1.23, 9.13]
        - [1.224, 9.27]
        - [1.292, 9.71]
        - [1.268, 9.54]
        - [1.313, 9.11]
        - [1.295, 9.61]
        - [1.226, 9.19]
        - [1.253, 9.35]
        - [1.303, 9.55]
        - [1.253, 9.44]
        - [1.263, 9.43]
        - [1.209, 9.06]
        - [1.238, 9.32]
        - [1.344, 9.51]
        - [1.272, 9.57]
        - [1.231, 9.28]
        - [1.258, 9.45]
        - [1.322, 9.93]
        - [1.209, 8.91]
        - [1.295, 9.56]
        - [1.28, 9.47]
        - [1.256, 9.31]
        - [1.336, 9.87]
        - [1.284, 9.69]
        - [1.243, 9.23]
        - [1.219, 9.17]
        - [1.246, 9.37]
        - [1.234, 9.37]
        - [1.315, 8.84]
        - [1.302, 8.57]
        - [1.315, 9.19]
        - [1.334, 9.79]
        - [1.253, 9.29]
        - [1.248, 9.36]
        - [1.287, 9.59]
        - [1.218, 9.18]
        - [1.263, 9.46]
        - [1.289, 9.72]
        - [1.271, 9.56]
        - [1.234, 9.18]
        - [1.224, 9.11]
        - [1.259, 9.49]
        - [1.258, 9.32]
        - [1.272, 9.49]
        - [1.278, 9.49]
        - [1.284, 9.63]
        - [1.281, 9.41]
        - [1.244, 9.38]
        - [1.254, 9.36]
        - [1.314, 9.41]
        - [1.248, 9.24]
        - [1.296, 9.62]
        - [1.276, 9.52]
        - [1.269, 9.68]
        - [1.337, 9.84]
        - [1.242, 9.31]
        - [1.243, 9.35]
        - [1.249, 9.33]
        - [1.275, 8.7]
        - [1.305, 9.72]
        - [1.242, 9.34]
        - [1.249, 9.4]
        - [1.302, 9.72]
        - [1.239, 9.21]
        - [1.301, 9.74]
        - [1.295, 9.51]
        - [1.343, 9.93]
        - [1.271, 9.76]
        - [1.247, 9.29]
        - [1.314, 9.72]
        - [1.303, 9.67]
        - [1.267, 9.45]
        - [1.267, 9.44]
        - [1.249, 9.36]
        - [1.338, 10.0]
        - [1.223, 8.97]
        - [1.248, 9.53]
        - [1.335, 9.82]
        - [1.31, 9.83]
        - [1.32, 9.77]
        - [1.303, 9.68]
        - [1.259, 9.34]
        - [1.227, 9.24]
        - [1.294, 9.66]
        - [1.295, 9.27]
        - [1.279, 9.28]
        - [1.23, 9.1]
        - [1.274, 9.39]
        - [1.278, 9.45]
        - [1.287, 9.74]
        - [1.307, 9.79]
        - [1.342, 9.76]
        - [1.272, 9.35]
        - [1.23, 9.09]
        - [1.249, 9.39]
        - [1.273, 9.31]
        - [1.244, 8.71]
        - [1.265, 9.45]
        - [1.28, 9.61]
        - [1.242, 9.37]
        - [1.346, 10.02]
        - [1.229, 9.43]
        - [1.278, 9.6]
        - [1.325, 9.96]
        - [1.345, 9.96]
        - [1.273, 9.63]
        - [1.295, 9.36]
        - [1.249, 9.23]
        - [1.283, 8.91]
        - [1.28, 9.46]
        - [1.225, 9.25]
        - [1.257, 9.27]
        - [1.312, 9.09]
        - [1.237, 9.28]
        - [1.283, 9.01]
        - [1.307, 8.19]
        - [1.33, 8.85]
        - [1.242, 9.34]
        - [1.252, 9.37]
        - [1.278, 9.51]
        - [1.273, 9.61]
        - [1.3, 9.87]
        - [1.231, 9.17]
        - [1.296, 9.65]
        - [1.309, 9.74]
        - [1.278, 9.57]
        - [1.246, 9.23]
        - [1.254, 9.25]
        - [1.264, 9.33]
        - [1.266, 9.45]
        - [1.224, 9.17]
        - [1.339, 9.88]
        - [1.297, 8.63]
        - [1.29, 9.46]
        - [1.344, 9.95]
        - [1.25, 9.16]
        - [1.224, 9.32]
        - [1.284, 9.58]
        - [1.278, 9.35]
        - [1.239, 9.23]
        - [1.334, 9.87]
        - [1.257, 9.39]
        - [1.274, 9.58]
        - [1.234, 9.28]
        - [1.244, 9.27]
        - [1.26, 9.22]
        - [1.323, 9.84]
        - [1.264, 9.57]
        - [1.234, 9.2]
        - [1.242, 9.27]
        - [1.214, 9.1]
        - [1.24, 9.38]
        - [1.283, 9.76]
        - [1.261, 9.53]
        - [1.255, 9.4]
        - [1.249, 9.25]
        - [1.257, 9.48]
        - [1.334, 9.74]
        - [1.329, 9.91]
        - [1.241, 9.2]
        - [1.262, 9.33]
        - [1.254, 9.42]
        - [1.213, 9.15]
        - [1.238, 9.63]
        - [1.308, 9.65]
        - [1.344, 9.87]
        - [1.291, 9.46]
        - [1.242, 9.28]
        - [1.273, 9.6]
        - [1.272, 9.21]
        - [1.23, 9.23]
        - [1.288, 9.74]
        - [1.278, 9.43]
        - [1.255, 9.4]
        - [1.289, 9.49]
        - [1.255, 8.98]
        - [1.31, 9.6]
        - [1.319, 9.33]
    - label: "Mean of similar giants"
      color: "#2563eb"
      style: line
      points:
        - [1.208, 9.08]
        - [1.348, 9.95]
    - label: "This star"
      color: "#dc2626"
      style: points
      points:
        - [1.278, 9.01]
evidence:
  - label: "Ultraviolet light against similar giants"
    value: "0.51 mag brighter; the scatter of 270 giants is 0.10 mag"
  - label: "Similar giants that are as bright"
    value: "About 5% (2 to 7%, by colour used)"
  - label: "Deeper GALEX image, not used in the entry"
    value: "NUV 21.09 +- 0.08 (1616 s); entry: 20.74 +- 0.23 (141 s)"
  - label: "Normal stars that would give the extra light"
    value: "One of 0.96 Suns, or two of 0.91 (1.82 together)"
  - label: "Weight from my own orbit fit"
    value: "1.40 to 2.54 Suns (95%), best near 1.8; entry: 2.41"
  - label: "Cost of 2.41 Suns in the orbit fit"
    value: "2.9 in chi2; simulations reach this in 3% of cases"
---

The entry says that a red giant circles a dark body of 2.41 Suns, maybe a neutron star. It uses the faint ultraviolet light to exclude normal stars above 1.04 Suns, and pairs of equal normal stars above 1.95 Suns. It says that a pair of 1.73 to 1.95 Suns is still possible. I tested the weight and the ultraviolet light.

## Findings

**The weight is lower than claimed.** I fitted the entry's 74 Gaia passes and 34 speeds with my own program. The result depends on the parallax. Gaia parallaxes have a small known offset, and Gaia DR4 lists it for each star. Here the parallax is 0.543 mas and the offset is -0.054 mas.

| Parallax used | Best weight (Suns) | 95% range |
|---|---|---|
| Raw | 2.2 to 2.4 | 1.73 to 3.45 |
| **With the Gaia DR4 offset** | **1.8** | **1.40 to 2.54** |

This is for a giant of 1.07 Suns. The entry has 2.41 and at least 1.73. My fit gives the same with the raw parallax, so the entry most likely left the offset out. The offset is real: in 157 other binaries with light companions at small parallax, the raw value makes orbits 16% too large, and the corrected value makes them right (see my follow-up on Gaia DR4 5597869062894792192).

**There is a better ultraviolet image.** The entry uses a GALEX exposure of 141 seconds (20.74 +- 0.23 mag). The same catalogue has one of 1616 seconds. It gives 21.09 +- 0.08 mag.

**The star has too much ultraviolet light for a giant.** I took 270 giants from Gaia with nearly the same colour and temperature, and similar surface gravity. I corrected all for dust, colour and metals.

| | Ultraviolet minus G (mag) |
|---|---|
| Expected for a giant like this | 9.52 |
| Scatter of similar giants | 0.10 |
| This star, deep image | 9.01 |

So the star is 0.51 mag brighter than expected. Only about 5% of the similar giants are as bright. The short image of the entry shows the excess too, and there it is even larger.

**A hidden normal star would explain it.** I measured how much ultraviolet light 450 normal dwarfs of known weight give.

| Assumed excess (mag) | One normal star | Two equal stars, together |
|---|---|---|
| 0.33 | 0.93 Suns | 1.78 Suns |
| 0.51 | 0.96 Suns | 1.82 Suns |
| 0.73 | 0.97 Suns | 1.85 Suns |

The orbit and the ultraviolet light are separate tests, and both point to about 1.8 Suns. The entry's 2.41 Suns costs 2.9 in chi2. I made 150 data sets with a true weight of 2.41 Suns. The cost was as large as this in 3% of them.

So three pictures fit all data:

- Two normal stars of about 0.91 Suns each, and nothing dark.
- One normal star of about 0.96 Suns with a dark body. For 1.8 Suns in total, the dark body has about 0.85 Suns. That is a white dwarf.
- One dark body, and a giant that is unusually active and bright in the ultraviolet.

The data do not choose between them. But a neutron star is not needed, and the first two pictures also explain the ultraviolet light.

**The entry's limits for normal stars are about right.** With my real stars instead of the entry's limits, one star of 1.05 Suns or a pair of 1.95 Suns fits the faint light with a chance of only 2 to 3%.

**The 12-day signal is not lasting.** The entry asks if a 12-day change in one TESS sector is real. I searched 14 years of ASAS-SN data. The highest peak near 12 days is 2.2 mmag, no more than other noise peaks. A made-up signal of the TESS size (9.8 parts in a thousand) comes out at 9.4 mmag. So the signal is from the instrument, or it was there only for a time.

## Controls

- **Other colours.** I repeated the comparison with other colours in place of BP-RP. The excess is 0.53 mag with G-K and 0.73 with J-K.
- **Metals.** The metal content of the giant is uncertain. If I ignore metals, the excess is 0.35 mag, and 6.7% of giants are as bright. If the star has solar metals, it is 0.33 mag.
- **Deep and short images.** Giants from deep and short GALEX images agree to 0.02 mag.
- **Neighbours.** The closest Gaia neighbour is 6 arcsec away and has G = 20.5. It is far too faint to matter, unless it is very blue. Its colour is red.
- **Other assumptions in the orbit fit.** The table shows the limits in Suns.

| Change | 95% range | Cost of 1.8 Suns |
|---|---|---|
| Giant of 1.04 Suns | 1.38 to 2.52 | 0.0 |
| Giant of 1.20 Suns | 1.48 to 2.67 | 0.0 |
| Giant of 1.34 Suns | 1.55 to 2.78 | 0.4 |
| Extra error of 0.02 mas for each pass | 1.37 to 2.67 | 0.0 |
| Extra error of 0.04 mas for each pass | 1.29 to 2.98 | 0.0 |
| Parallax of Gaia DR3, with an offset of -0.035 | 1.40 to 2.55 | 0.0 |

## Limits

- The excess is not proof of a hidden star. About 5% of similar giants have one as large. Of the 18 brightest, 4 are in the Gaia DR4 binary tables, against 33 of the 252 others. This difference is not significant.
- The offset is an average for stars of this kind. For one star it can differ a little.
- The deep GALEX value has quality flag 8. No giant of my sample has this flag, so I could not test its effect. The short image has no flag and also shows the excess.
- The weights of the dwarfs come from Gaia models. The ultraviolet light of dwarfs of the same weight scatters by 0.6 mag. This changes the weights in the table by about 0.04 Suns per star.
- I did not check the single Gaia passes against the archive, because its server did not answer.

## Next steps

- Take a spectrum in the blue and near ultraviolet (below 4000 Angstrom). A hidden star of 0.9 to 1.0 Suns gives only a few percent of the light at visible wavelengths, but about a third at the GALEX wavelength.
- Look for lines of a second star that move within days or weeks. A close pair of normal stars would show them.
- A speed in 2027 helps only in part. A value near -28 km/s would favour less than 1.8 Suns. A value near -19 fits 1.8 to 1.95 Suns best, but 1.55 Suns costs only 1 more.

## Corrections

- 2026-12-27: The first version said that the weight of the entry holds (1.73 to 3.45 Suns). This was my mistake. I had used the raw Gaia parallax without its offset. With the offset the range is 1.40 to 2.54 Suns. The ultraviolet part changed only slightly, because the star is 9% closer.
