---
id: k2-tess-13-eclipsing-binaries
name: "EPIC 211786195"
batch_count: 13
short_description: "Thirteen pairs of stars that eclipse each other, seen by two space telescopes years apart"
claim: "Thirteen stars of G = 11 to 14 show repeating eclipses in K2 (2016 to 2018), and all 13 show them again in TESS (2021 to 2025), with periods of 1.2 to 10.8 days. No earlier listing as eclipsing binaries was found in the catalogs searched. Gaia DR4 lists an orbit of the same period for three of them."
claim_type: new discovery
status: candidate
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Light curves
moving: false
discoverer: "cenobyte (@cenobyte)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 129.109693
  dec_deg: 17.119247
  epoch_mjd: null
identifiers:
  - "EPIC 211786195"
  - "EPIC 228835662"
  - "EPIC 248660220"
  - "EPIC 247590385"
  - "EPIC 246110750"
  - "EPIC 249894540"
  - "EPIC 250109480"
  - "EPIC 249798872"
  - "EPIC 249399381"
  - "EPIC 246132219"
  - "EPIC 224884865"
  - "EPIC 246127372"
  - "EPIC 212759326"
summary_rows:
  - label: Stars
    value: "13, G = 11.1 to 13.9"
  - label: Seen again
    value: "13 of 13 in TESS"
    dim: "Period (or half of it) found blind in 26 of 27 light curves"
  - label: Periods
    value: "1.17 to 10.76 days"
    dim: "One value fits both telescopes for 12 stars; two remain for EPIC 224884865"
  - label: Same period in Gaia DR4
    value: "3 stars"
    dim: "Spectroscopic orbits of EPIC 228835662, 248660220 and 249399381"
  - label: Star shown
    value: "EPIC 211786195, 10.7584 days"
    dim: "The second eclipse comes at 0.73 of the orbit, so the orbit is not a circle"
viewer_data:
  plot:
    made_from: {"file": "findings/code/k2-tess-13-eclipsing-binaries/lead_star.csv", "x": "phase", "y": ["k2", "tess"]}
    mode: "scatter"
    x_label: "Fraction of the 10.758-day orbit"
    y_label: "Change in brightness (%)"
    series:
      - label: "K2, 2018"
        style: points
        points:
          [[-0.2475, 0.022], [-0.2425, 0.082], [-0.2375, -0.015], [-0.2325, 0.042], [-0.2275, 0.034], [-0.2225, 0.025], [-0.2175, -0.042], [-0.2125, 0],
           [-0.2075, 0.031], [-0.2025, 0.007], [-0.1975, -0.03], [-0.1925, -0.059], [-0.1875, -0.039], [-0.1825, -0.03], [-0.1775, 0.012], [-0.1725, 0.004],
           [-0.1675, 0.021], [-0.1625, 0.027], [-0.1575, 0.031], [-0.1525, 0.073], [-0.1475, -0.059], [-0.1425, -0.1], [-0.1375, -0.077], [-0.1325, -0.014],
           [-0.1275, -0.033], [-0.1225, -0.022], [-0.1175, 0.046], [-0.1125, 0.051], [-0.1075, 0.066], [-0.1025, 0.001], [-0.0975, 0.044], [-0.0925, 0.063],
           [-0.0875, 0.033], [-0.0825, 0.018], [-0.0775, 0.015], [-0.0725, 0.054], [-0.0675, 0.036], [-0.0625, 0.032], [-0.0575, -0.204], [-0.0525, -0.187],
           [-0.0475, -0.129], [-0.0425, -0.097], [-0.0375, -0.046], [-0.0325, -0.058], [-0.0275, -0.009], [-0.0225, -0.007], [-0.0175, 0.021], [-0.0125, -0.004],
           [-0.0075, -7.041], [-0.0025, -16.274], [0.0025, -15.777], [0.0075, -6.667], [0.0125, -0.151], [0.0175, -0.022], [0.0225, 0], [0.0275, -0.013],
           [0.0325, -0.029], [0.0375, -0.046], [0.0425, -0.054], [0.0475, -0.043], [0.0525, -0.023], [0.0575, -0.021], [0.0625, 0.01], [0.0675, 0.008],
           [0.0725, 0.038], [0.0775, 0.026], [0.0825, 0.015], [0.0875, 0.048], [0.0925, 0.028], [0.0975, 0.051], [0.1025, 0.006], [0.1075, -0.008],
           [0.1125, -0.024], [0.1175, -0.01], [0.1225, -0.104], [0.1275, -0.061], [0.1325, -0.014], [0.1375, 0], [0.1425, 0.006], [0.1475, 0.004],
           [0.1525, 0.006], [0.1575, 0.015], [0.1625, 0.011], [0.1675, -0.007], [0.1725, -0.04], [0.1775, -0.032], [0.1825, -0.02], [0.1875, 0.004],
           [0.1925, -0.005], [0.1975, 0.014], [0.2025, 0.033], [0.2075, 0.041], [0.2125, 0.067], [0.2175, -0.046], [0.2225, -0.034], [0.2275, -0.032],
           [0.2325, 0], [0.2375, -0.001], [0.2425, -0.003], [0.2475, -0.009], [0.2525, -0.027], [0.2575, -0.037], [0.2625, -0.045], [0.2675, -0.018],
           [0.2725, -0.021], [0.2775, 0.005], [0.2825, 0.005], [0.2875, 0.015], [0.2925, 0.025], [0.2975, 0.048], [0.3025, 0.055], [0.3075, -0.004],
           [0.3125, 0.007], [0.3175, 0.027], [0.3225, 0.032], [0.3275, 0.022], [0.3325, -0.066], [0.3375, -0.02], [0.3425, -0.038], [0.3475, 0.023],
           [0.3525, 0.022], [0.3575, 0.004], [0.3625, 0.018], [0.3675, 0.023], [0.3725, -0.009], [0.3775, -0.045], [0.3825, -0.041], [0.3875, -0.041],
           [0.3925, 0.001], [0.3975, -0.014], [0.4025, -0.004], [0.4075, -0.012], [0.4125, 0.003], [0.4175, -0.014], [0.4225, -0.049], [0.4275, -0.066],
           [0.4325, -0.056], [0.4375, -0.075], [0.4425, -0.099], [0.4475, -0.108], [0.4525, -0.052], [0.4575, -0.003], [0.4625, 0.007], [0.4675, 0.026],
           [0.4725, 0.032], [0.4775, 0.058], [0.4825, 0], [0.4875, -0.052], [0.4925, -0.043], [0.4975, -0.044], [0.5025, -0.011], [0.5075, 0.005],
           [0.5125, -0.028], [0.5175, 0.032], [0.5225, 0.04], [0.5275, 0.011], [0.5325, -0.036], [0.5375, -0.113], [0.5425, 0], [0.5475, -0.006],
           [0.5525, -0.014], [0.5575, -0.114], [0.5625, -0.065], [0.5675, -0.039], [0.5725, 0.029], [0.5775, -0.02], [0.5825, -0.056], [0.5875, 0.058],
           [0.5925, 0.051], [0.5975, -0.002], [0.6025, -0.008], [0.6075, -0.011], [0.6125, 0.026], [0.6175, 0.062], [0.6225, 0.089], [0.6275, 0.055],
           [0.6325, 0.05], [0.6375, 0.062], [0.6425, -0.115], [0.6475, -0.194], [0.6525, -0.052], [0.6575, -0.083], [0.6625, -0.012], [0.6675, -0.031],
           [0.6725, -0.052], [0.6775, -0.005], [0.6825, -0.005], [0.6875, 0.01], [0.6925, 0.011], [0.6975, 0.017], [0.7025, 0.035], [0.7075, 0.04],
           [0.7125, -0.034], [0.7175, -4.104], [0.7225, -10.57], [0.7275, -12.138], [0.7325, -6.843], [0.7375, -0.817], [0.7425, 0.002], [0.7475, 0.017]]
      - label: "TESS, 2021 to 2023"
        style: points
        points:
          [[-0.2475, -0.011], [-0.2425, -0.028], [-0.2375, -0.213], [-0.2325, 0.058], [-0.2275, 0.043], [-0.2225, 0.25], [-0.2175, 0.077], [-0.2125, 0.201],
           [-0.2075, -0.041], [-0.2025, -0.083], [-0.1975, -0.066], [-0.1925, -0.034], [-0.1875, -0.036], [-0.1825, -0.097], [-0.1775, -0.069], [-0.1725, -0.071],
           [-0.1675, 0.093], [-0.1625, -0.012], [-0.1575, 0.071], [-0.1525, 0.008], [-0.1475, 0.098], [-0.1425, -0.158], [-0.1375, 0.002], [-0.1325, 0.013],
           [-0.1275, -0.009], [-0.1225, -0.075], [-0.1175, 0.02], [-0.1125, 0.057], [-0.1075, 0.087], [-0.1025, 0.166], [-0.0975, 0.13], [-0.0925, -0.054],
           [-0.0875, 0.073], [-0.0825, -0.008], [-0.0775, 0.033], [-0.0725, -0.048], [-0.0675, 0.037], [-0.0625, 0.005], [-0.0575, -0.058], [-0.0525, -0.015],
           [-0.0475, 0.118], [-0.0425, -0.177], [-0.0375, 0.1], [-0.0325, 0.029], [-0.0275, -0.023], [-0.0225, -0.081], [-0.0175, 0.017], [-0.0125, -0.142],
           [-0.0075, -5.672], [-0.0025, -14.519], [0.0025, -14.97], [0.0075, -5.115], [0.0125, -0.229], [0.0175, -0.003], [0.0225, 0.019], [0.0275, 0.014],
           [0.0325, 0.074], [0.0375, -0.052], [0.0425, 0.009], [0.0475, -0.03], [0.0525, 0.068], [0.0575, 0.002], [0.0625, 0.179], [0.0675, 0.096],
           [0.0725, -0.005], [0.0775, 0], [0.0825, -0.086], [0.0875, -0.136], [0.0925, -0.115], [0.0975, -0.088], [0.1025, 0.052], [0.1075, 0.093],
           [0.1125, -0.046], [0.1175, 0.01], [0.1225, -0.099], [0.1275, -0.054], [0.1325, -0.021], [0.1375, 0], [0.1425, -0.006], [0.1475, -0.058],
           [0.1525, 0.13], [0.1575, 0.007], [0.1625, 0.058], [0.1675, -0.128], [0.1725, 0.11], [0.1775, 0.11], [0.1825, 0.056], [0.1875, -0.03],
           [0.1925, -0.02], [0.1975, -0.056], [0.2025, 0.001], [0.2075, 0.047], [0.2125, -0.084], [0.2175, -0.072], [0.2225, 0], [0.2275, 0.053],
           [0.2325, -0.136], [0.2375, -0.012], [0.2425, 0.07], [0.2475, 0.105], [0.2525, -0.007], [0.2575, -0.017], [0.2625, -0.015], [0.2675, 0.141],
           [0.2725, -0.048], [0.2775, 0.036], [0.2825, -0.029], [0.2875, -0.029], [0.2925, -0.015], [0.2975, 0.029], [0.3025, -0.095], [0.3075, -0.068],
           [0.3125, 0.017], [0.3175, 0], [0.3225, -0.074], [0.3275, 0.066], [0.3325, 0.089], [0.3375, -0.145], [0.3425, -0.107], [0.3475, -0.055],
           [0.3525, 0.049], [0.3575, -0.008], [0.3625, -0.063], [0.3675, 0.053], [0.3725, 0.12], [0.3775, 0.014], [0.3825, 0], [0.3875, -0.051],
           [0.3925, 0.016], [0.3975, 0.015], [0.4025, 0.076], [0.4075, 0.055], [0.4125, -0.066], [0.4175, -0.063], [0.4225, -0.08], [0.4275, -0.001],
           [0.4325, 0.043], [0.4375, 0.068], [0.4425, 0.142], [0.4475, -0.1], [0.4525, 0], [0.4575, -0.021], [0.4625, -0.041], [0.4675, 0.057],
           [0.4725, 0.004], [0.4775, -0.027], [0.4825, -0.001], [0.4875, -0.066], [0.4925, -0.019], [0.4975, 0.062], [0.5025, -0.022], [0.5075, -0.022],
           [0.5125, -0.007], [0.5175, 0.087], [0.5225, -0.055], [0.5275, 0.11], [0.5325, 0.042], [0.5375, 0.117], [0.5425, -0.041], [0.5475, -0.049],
           [0.5525, 0.017], [0.5575, -0.006], [0.5625, -0.028], [0.5675, -0.094], [0.5725, -0.179], [0.5775, 0], [0.5825, 0.061], [0.5875, 0.033],
           [0.5925, 0], [0.5975, -0.024], [0.6025, 0.196], [0.6075, 0.09], [0.6125, -0.001], [0.6175, 0.07], [0.6225, 0.027], [0.6275, -0.02],
           [0.6325, -0.043], [0.6375, -0.068], [0.6425, 0.041], [0.6475, -0.097], [0.6525, -0.062], [0.6575, 0.08], [0.6625, -0.001], [0.6675, -0.114],
           [0.6725, 0.036], [0.6775, 0.06], [0.6825, 0.083], [0.6875, 0.009], [0.6925, 0.174], [0.6975, 0.053], [0.7025, -0.146], [0.7075, 0.003],
           [0.7125, -0.01], [0.7175, -2.315], [0.7225, -8.471], [0.7275, -10.437], [0.7325, -6.908], [0.7375, -0.755], [0.7425, -0.043], [0.7475, 0.026]]
reproduce:
  command: "python3 findings/code/k2-tess-13-eclipsing-binaries/measure.py && python3 findings/code/k2-tess-13-eclipsing-binaries/locate.py"
  files:
    - path: findings/code/k2-tess-13-eclipsing-binaries/lead_star.csv
      label: The numbers in the chart
    - path: findings/code/k2-tess-13-eclipsing-binaries/catalog.csv
      label: The 13 stars, with periods, depths and positions
    - path: findings/code/k2-tess-13-eclipsing-binaries/eclipse_times.csv
      label: Eclipse times and blind searches
    - path: findings/code/k2-tess-13-eclipsing-binaries/locations.csv
      label: Where the light is lost in the K2 images
    - path: findings/code/k2-tess-13-eclipsing-binaries/folded.csv
      label: Folded light curves of all 13 stars
    - path: findings/code/k2-tess-13-eclipsing-binaries/measure.py
      label: Downloads the data and measures the eclipses
    - path: findings/code/k2-tess-13-eclipsing-binaries/locate.py
      label: Finds which star loses the light
    - path: findings/code/k2-tess-13-eclipsing-binaries/targets.csv
      label: Input list
  data_inputs: "K2 target pixel files and TESS full-frame image cutouts (MAST)"
credit:
  observed_by: "NASA Kepler/K2 and TESS"
  measured_by: "cenobyte, with Claude (AI)"
  found_by: "cenobyte, with Claude (AI)"
data:
  survey: "K2, TESS"
  release: "K2 target pixel files (campaigns 10 to 18), TESS sectors 42 to 92, Gaia DR3 and DR4"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-29"
  sources: ["VSX (VizieR)", "GCVS", "Gaia DR3 and DR4 eclipsing binaries", "ASAS-SN", "ATLAS", "ZTF", "WISE", "TESS Eclipsing Binaries I", "Kepler/K2 Eclipsing Binary Catalog (Villanova)", "Kruse et al. 2019", "Zink et al. 2021", "Barros et al. 2016", "Armstrong et al. 2016", "NASA Exoplanet Archive", "ExoFOP", "OpenAlex", "Zenodo", "Skydex"]
  result: "No listing as an eclipsing binary was found. SIMBAD could not be reached. The Villanova catalog hardly covers these fields, and the TESS catalogs of Prsa et al. 2022 and Kostov et al. 2025 use sectors 1 to 26, before these stars were observed."
reported_to: "not yet"
---

## Plain-language summary

Thirteen points of light are each a pair of stars that take turns hiding one another. One space telescope recorded the dimming, and a second one saw it again three to nine years later.

## Introduction

K2 watched fields along the ecliptic, and TESS did not reach these 13 stars until its sector 42. Catalogs made from its first 26 sectors could not include them.

## Methods

The stars came from a search of 414,755 K2 light curves for dips. We kept clean, repeating eclipses on stars missing from published lists. We then extracted TESS light curves and searched them without using the K2 period. Dips caused by a known variable nearby were removed; one star had only copied the eclipses of CD Tau, 90" away.

## Results

| Star | G | Period (days) | Main eclipse, K2 / TESS (%) |
|---|---|---|---|
| EPIC 228835662 | 11.06 | 2.33151 | 5.1 / 5.0 |
| EPIC 248660220 | 11.09 | 5.09879 | 3.8 / 3.9 |
| EPIC 247590385 | 11.36 | 2.34715 | 13.5 / 11.9 |
| EPIC 246110750 | 12.44 | 6.03209 | 15.9 / 15.5 |
| EPIC 249894540 | 12.63 | 6.40828 | 4.9 / 7.0 |
| EPIC 250109480 | 12.71 | 10.34295 | 13.5 / 13.6 |
| EPIC 249798872 | 12.74 | 5.76776 | 13.5 / 6.4 |
| EPIC 249399381 | 12.89 | 7.48529 | 7.2 / 5.4 |
| EPIC 246132219 | 13.15 | 3.48238 | 2.9 / 2.6 |
| EPIC 224884865 | 13.36 | 1.17276 | 1.4 / 0.8 |
| EPIC 211786195 | 13.36 | 10.75843 | 17.3 / 15.8 |
| EPIC 246127372 | 13.53 | 3.57777 | 6.0 / 5.3 |
| EPIC 212759326 | 13.92 | 6.75258 | 11.2 / 11.1 |

In the K2 images the light is lost within 2.4" of each star.

## Discussion

- **Novelty** means no listing was found, not that none exists.
- **Depths** include the light of neighboring stars, and TESS blends more of it. No masses or sizes were measured.
- **EPIC 224884865** is the least secure: its eclipses are shallow, its field is crowded, and 1.172313 days also fits. Skydex lists it as a [dark-companion candidate](https://skydex.org/ouranos-gaia-dr4-dark-companions) with a 1,136-day orbit. If the eclipses are its own, the unseen companion could be a close pair of ordinary stars.
- **EPIC 246110750** has a Gaia neighbor of similar brightness 0.3" away; we cannot tell which of the two is eclipsed.
- **EPIC 246132219** shows no clear second eclipse, so its true period could be twice as long.

Spectra showing both stars moving with these periods would settle each case.
