---
id: yz-cep-2015-infrared-brightening
name: "YZ Cep: warm dust appeared within three months of its 2015 dimming"
short_description: "A Sun-like star known for a 17-year dimming a century ago lit up in infrared when it dimmed again in 2015"
claim: "Follow-up to Liu (2026, arXiv:2612.10405). NEOWISE shows that the G0 dwarf YZ Cep brightened by 56 % at 4.6 micron and 16 % at 3.4 micron between July and December 2015. ASAS-SN and Gaia DR4 place the start of its visible dimming between 25 September and 2 October 2015, and ASAS-SN and INTEGRAL/OMC show it back near its earlier brightness by about 2024. The added light fits dust near 700 K carrying about 2 % of the stellar luminosity; it has faded to a third by 2024 and SPHEREx still finds +19 % at 4.6 micron in 2025-2026. The infrared photocentre moved 0.11 arcsec at the jump, directly away from a blended background star 9 arcsec away, as expected if YZ Cep itself brightened."
claim_type: characterization
kind: infrared-brightening-with-optical-dimming
uat:
  - Circumstellar dust
  - Debris disks
  - Infrared excess
  - Stellar occultation
moving: false
discoverer: "Matthew Adkisson (@matthewadkisson)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 334.50508
  dec_deg: 57.28817
  epoch_mjd: 57385.0
identifiers:
  - "YZ Cep"
  - "Gaia DR4 2198490988845341184"
  - "Gaia DR3 2198490988845341184"
  - "WISEA J221801.23+571717.4"
  - "2MASS J22180123+5717172"
summary_rows:
  - label: rise at 4.6 micron
    value: "+56 %"
    dim: "by 28 December 2015; +16 % at 3.4 micron"
  - label: last quiet infrared visit
    value: "5 July 2015"
    dim: "four flat visits from 2014.0"
  - label: visible dimming begins
    value: "25 Sep to 2 Oct 2015"
    dim: "normal in ASAS-SN 23 Sep and Gaia 25 Sep; 0.11 mag fainter 2 Oct"
  - label: deepest dip
    value: "1.71 mag, 4 Nov 2015"
    dim: "ASAS-SN V; Liu (2026) found 1.35-1.42 from an earlier reduction"
  - label: visible recovery
    value: "by about 2024"
    dim: "INTEGRAL/OMC V: 0.07 mag faint in 2021, 0.01 in 2024"
  - label: colour temperature
    value: "about 700 K"
    dim: "590 to 830 K over 17 visits"
  - label: decline
    value: "to +17 % by mid-2024"
    dim: "SPHEREx 2025-2026: +19 %, still falling"
  - label: photocentre shift
    value: "0.11 arcsec north-west"
    dim: "directly away from a blended star 9.2 arcsec south-south-east; 140 comparison stars: none"
viewer_data:
  export_pill: "YZ Cep, infrared and visible"
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Change in brightness (%)"
    y_ref: 0
    series:
      - label: "4.6 micron (NEOWISE W2)"
        color: "#dc2626"
        style: points
        points:
          - [2014.001, 1.0, 1.2]
          - [2014.516, -0.1, 1.2]
          - [2015.005, -0.5, 1.4]
          - [2015.508, 0.1, 1.2]
          - [2015.989, 56.2, 1.3]
          - [2016.512, 56.7, 1.2]
          - [2016.973, 56.2, 1.5]
          - [2017.509, 51.1, 1.2]
          - [2017.960, 51.9, 1.2]
          - [2018.510, 45.1, 1.3]
          - [2018.949, 46.4, 1.2]
          - [2019.511, 42.7, 1.2]
          - [2019.953, 45.3, 1.4]
          - [2020.508, 43.0, 1.2]
          - [2020.950, 45.7, 1.2]
          - [2021.514, 37.0, 1.2]
          - [2021.950, 38.2, 1.2]
          - [2022.510, 34.6, 1.3]
          - [2022.952, 30.0, 1.3]
          - [2023.508, 29.2, 1.3]
          - [2023.952, 25.9, 1.5]
          - [2024.513, 17.3, 1.3]
      - label: "3.4 micron (NEOWISE W1)"
        color: "#d97706"
        style: points
        points:
          - [2014.001, 0.4, 1.3]
          - [2014.516, -0.2, 1.5]
          - [2015.005, -0.1, 1.6]
          - [2015.508, 0.1, 1.3]
          - [2015.989, 16.1, 1.6]
          - [2016.512, 17.9, 1.5]
          - [2016.973, 13.9, 1.2]
          - [2017.509, 13.3, 1.3]
          - [2017.960, 11.4, 1.2]
          - [2018.510, 11.3, 1.3]
          - [2018.949, 13.0, 1.6]
          - [2019.511, 10.8, 1.5]
          - [2019.953, 10.0, 1.5]
          - [2020.508, 14.5, 1.5]
          - [2020.950, 12.5, 1.4]
          - [2021.514, 10.7, 1.3]
          - [2021.950, 10.4, 1.3]
          - [2022.510, 11.1, 1.4]
          - [2022.952, 7.2, 1.3]
          - [2023.508, 7.3, 1.4]
          - [2023.952, 5.0, 1.3]
          - [2024.513, 0.4, 2.0]
      - label: "Visible light (Gaia DR4 G, each transit)"
        color: "#2563eb"
        style: points
        points:
          - [2014.637, -2.6]
          - [2014.637, -4.0]
          - [2014.638, 0.2]
          - [2014.638, -1.0]
          - [2014.638, 0.6]
          - [2014.638, -3.2]
          - [2014.639, 0.6]
          - [2014.639, -1.1]
          - [2014.639, 0.7]
          - [2014.639, -0.6]
          - [2014.640, -4.3]
          - [2014.640, 0.8]
          - [2014.640, -4.4]
          - [2014.855, 0.8]
          - [2014.855, 1.2]
          - [2014.905, 1.1]
          - [2015.003, 0.3]
          - [2015.003, 0.3]
          - [2015.086, -2.1]
          - [2015.086, -2.1]
          - [2015.162, -1.0]
          - [2015.162, 0.8]
          - [2015.163, 0.8]
          - [2015.282, 0.6]
          - [2015.282, 0.1]
          - [2015.553, -0.1]
          - [2015.618, -3.6]
          - [2015.618, 0.9]
          - [2015.731, -1.0]
          - [2015.731, -1.1]
          - [2015.773, -10.6]
          - [2015.884, -10.6]
          - [2015.884, -10.8]
          - [2015.940, -20.3]
          - [2016.034, -24.8]
          - [2016.034, -25.3]
          - [2016.124, -33.9]
          - [2016.124, -36.5]
          - [2016.197, -8.8]
          - [2016.197, -8.9]
          - [2016.319, -3.5]
          - [2016.395, -6.8]
          - [2016.395, -5.4]
          - [2016.490, -5.7]
          - [2016.490, 3.8]
          - [2016.590, -2.6]
          - [2016.763, -4.8]
          - [2016.763, -5.0]
          - [2016.805, -6.0]
          - [2017.065, -8.4]
          - [2017.065, -7.6]
          - [2017.164, -13.6]
          - [2017.164, -14.1]
          - [2017.233, -8.8]
          - [2017.234, -9.1]
          - [2017.234, -9.1]
          - [2017.354, -11.9]
          - [2017.355, -8.0]
          - [2017.523, -18.9]
          - [2017.680, -8.2]
          - [2017.794, -19.4]
          - [2017.794, -19.7]
          - [2017.838, -6.5]
          - [2017.943, -3.8]
          - [2018.012, -4.0]
          - [2018.097, -15.1]
          - [2018.097, -17.1]
          - [2018.204, -4.2]
          - [2018.204, -3.5]
          - [2018.272, -14.7]
          - [2018.273, -14.2]
          - [2018.389, -4.3]
          - [2018.476, -3.1]
          - [2018.476, -2.9]
          - [2018.555, -14.5]
          - [2018.663, -5.0]
          - [2018.710, -18.2]
          - [2018.711, -17.8]
          - [2018.825, -20.0]
          - [2018.871, -9.4]
          - [2018.973, -8.9]
          - [2019.048, -7.8]
          - [2019.129, -3.4]
          - [2019.129, -5.2]
          - [2019.243, -8.9]
          - [2019.244, -8.6]
          - [2019.244, -7.9]
          - [2019.313, -9.3]
          - [2019.313, -9.5]
          - [2019.423, -7.6]
          - [2019.515, -6.4]
          - [2019.515, -6.5]
          - [2019.554, -12.5]
          - [2019.639, -23.1]
          - [2019.639, -20.1]
          - [2019.757, -3.5]
          - [2019.757, -3.3]
          - [2019.826, -22.6]
          - [2019.826, -23.0]
          - [2019.931, -2.3]
          - [2020.017, -6.1]
      - label: "Visible light (ASAS-SN monthly medians; V to 2018, then g tied to V in 2018)"
        color: "#059669"
        style: points
        points:
          - [2014.962, 0.3]
          - [2015.310, -0.5]
          - [2015.379, -0.5]
          - [2015.458, 0.3]
          - [2015.542, 0.0]
          - [2015.608, -0.7]
          - [2015.704, 0.1]
          - [2015.790, -9.0]
          - [2015.867, -50.2]
          - [2015.943, -9.9]
          - [2016.311, -3.7]
          - [2016.372, -5.7]
          - [2016.454, -2.1]
          - [2016.539, -2.6]
          - [2016.614, -4.5]
          - [2016.711, -6.6]
          - [2016.795, -4.9]
          - [2016.866, -6.5]
          - [2016.951, -3.4]
          - [2017.316, -7.0]
          - [2017.381, -9.2]
          - [2017.463, -7.6]
          - [2017.552, -7.6]
          - [2017.624, -8.7]
          - [2017.713, -15.1]
          - [2017.806, -12.2]
          - [2017.866, -13.7]
          - [2017.945, -6.3]
          - [2018.304, -4.3]
          - [2018.378, -8.8]
          - [2018.470, -12.8]
          - [2018.525, -15.6]
          - [2018.612, -7.2]
          - [2018.695, -14.1]
          - [2018.801, -12.9]
          - [2018.869, -8.4]
          - [2019.029, -27.6]
          - [2019.314, -6.9]
          - [2019.370, -22.9]
          - [2019.460, -9.6]
          - [2019.541, -13.8]
          - [2019.626, -9.8]
          - [2019.706, -4.7]
          - [2019.804, -10.8]
          - [2019.843, -0.6]
          - [2019.962, -6.0]
          - [2020.041, -6.2]
          - [2020.316, -5.1]
          - [2020.392, -4.7]
          - [2020.455, -10.2]
          - [2020.542, -6.4]
          - [2020.621, -6.6]
          - [2020.675, -6.8]
          - [2020.761, -1.6]
          - [2020.947, -9.6]
          - [2021.034, -5.9]
          - [2021.573, -4.1]
          - [2021.699, -4.5]
          - [2021.783, -4.3]
          - [2021.869, -3.5]
          - [2021.938, -4.7]
          - [2022.037, -6.1]
          - [2022.085, -5.6]
          - [2022.320, -8.3]
          - [2022.363, -3.1]
          - [2022.452, -2.1]
          - [2022.561, -5.2]
          - [2022.623, 1.4]
          - [2022.723, -3.6]
          - [2022.753, -13.3]
          - [2022.906, -5.2]
          - [2022.961, -9.8]
          - [2023.472, -3.4]
          - [2023.525, -8.3]
          - [2023.634, -2.1]
          - [2023.685, -6.2]
          - [2023.779, -2.3]
          - [2023.890, -0.4]
          - [2023.937, 0.1]
          - [2024.014, 0.6]
          - [2024.387, 3.0]
          - [2024.491, -0.1]
          - [2024.531, 1.7]
          - [2024.624, -0.3]
          - [2024.704, -1.6]
          - [2024.791, 1.6]
          - [2024.878, -4.5]
          - [2024.964, -1.3]
          - [2025.023, 4.1]
          - [2025.324, 2.3]
          - [2025.386, 1.3]
          - [2025.457, 0.1]
          - [2025.539, -2.8]
          - [2025.640, 2.6]
          - [2025.718, 2.6]
          - [2025.785, 3.9]
          - [2025.870, 2.3]
          - [2025.958, 2.3]
          - [2026.040, 4.0]
          - [2026.287, -0.7]
          - [2026.375, 3.0]
          - [2026.459, 2.9]
          - [2026.543, 0.4]
          - [2026.630, 3.7]
          - [2026.698, 2.7]
          - [2026.783, 1.3]
          - [2026.854, -0.2]
          - [2026.951, 4.3]
reproduce:
  command: "python3 findings/code/yz-cep-2015-infrared-brightening/recompute.py"
  files:
    - path: findings/code/yz-cep-2015-infrared-brightening/recompute.py
      label: Recomputes the quoted numbers from the tables (standard Python only)
    - path: findings/code/yz-cep-2015-infrared-brightening/visits.csv
      label: NEOWISE brightness per visit at 3.4 and 4.6 micron
    - path: findings/code/yz-cep-2015-infrared-brightening/exposures.csv
      label: The NEOWISE single exposures behind the visits, with quality flags
    - path: findings/code/yz-cep-2015-infrared-brightening/centroid.csv
      label: Infrared photocentre per visit, for YZ Cep and for 140 comparison stars
    - path: findings/code/yz-cep-2015-infrared-brightening/gaia_dr4_epochs.csv
      label: Gaia DR4 epoch photometry (G, BP, RP)
    - path: findings/code/yz-cep-2015-infrared-brightening/spherex.csv
      label: SPHEREx fluxes 0.75 to 5 micron, 2025-2026, our own fits to Level 2 cutouts
    - path: findings/code/yz-cep-2015-infrared-brightening/recompute_update.py
      label: Recomputes the numbers added on 2026-12-28 (standard Python only)
    - path: findings/code/yz-cep-2015-infrared-brightening/asassn_nights.csv
      label: ASAS-SN Sky Patrol V3, YZ Cep minus six comparison stars, per night and camera
    - path: findings/code/yz-cep-2015-infrared-brightening/omc_nights.csv
      label: INTEGRAL/OMC V-band nightly medians, 2003-2024 (IOMC 3990000041)
    - path: findings/code/yz-cep-2015-infrared-brightening/spitzer.csv
      label: Spitzer SMOG and SEIP catalogue photometry of YZ Cep and the 9.2 arcsec neighbour
    - path: findings/code/yz-cep-2015-infrared-brightening/neowise_two_star.csv
      label: Two-star fit to the NEOWISE single-exposure images, per visit
    - path: findings/code/yz-cep-2015-infrared-brightening/gaia_dr4_pair.csv
      label: Gaia DR4 astrometry of YZ Cep and the second source 0.77 arcsec away
    - path: findings/code/yz-cep-2015-infrared-brightening/gaia_dr4_rv.csv
      label: Gaia DR4 epoch radial velocities of both sources
    - path: findings/code/yz-cep-2015-infrared-brightening/visits.py
      label: Reduction of the single-exposure table to per-visit medians
    - path: findings/code/yz-cep-2015-infrared-brightening/search.py
      label: The search rule that flagged the star
  repo: null
  data_inputs: "NEOWISE-R single-exposure source table and images (IRSA; public Amazon copy), AllWISE, Gaia DR4 epoch photometry, astrometry and radial velocities, SPHEREx DR1 and QR3 Level 2 images (IRSA), ASAS-SN Sky Patrol V3, INTEGRAL/OMC archive (CAB), Spitzer SMOG and SEIP catalogues (IRSA)"
credit:
  observed_by: "WISE/NEOWISE, Gaia, SPHEREx, ASAS-SN, INTEGRAL/OMC, Spitzer"
  measured_by: "Matthew Adkisson"
  found_by: "Matthew Adkisson (infrared jump, photocentre shift, Gaia DR4 and SPHEREx measurements, onset date and recovery from ASAS-SN and OMC). The 1924-1941 dimming, the November 2015 dip in ASAS-SN and OMC, the stellar parameters and the second Gaia DR4 source: B. Liu 2026, arXiv:2612.10405. The 2010 infrared excess: Cruz-Saenz de Miera et al. 2014, MNRAS 437, 391."
data:
  survey: "NEOWISE-R, AllWISE, Gaia, SPHEREx, ASAS-SN, INTEGRAL/OMC, Spitzer"
  release: "NEOWISE-R 2024 final, Gaia DR4, SPHEREx DR1 and QR3, ASAS-SN Sky Patrol V3, Spitzer SMOG"
  usage_rules: "Public data"
known_check:
  date: "2026-12-28"
  sources: ["Liu 2026 (arXiv:2612.10405 v1, full text)", "VarWISE", "Skydex", "GitHub (gaia-dr4-anomalies, gaia-dr4-fading-stars)", "arXiv listing of 2612.10405", "SIMBAD (CfA mirror)", "ADS/SciX", "OpenAlex full text", "Moor et al. 2021 and 2024, Su et al. 2026 (extreme debris disk samples)"]
  result: "No earlier report of the 2015 infrared brightening found. Liu (2026) reports the 2010 excess, the November 2015 dip and later dips, but its text does not mention NEOWISE or a change in the infrared, and it is still at version 1; it says a separate paper on the present-day dust and the possible companion will follow. The star is not in VarWISE. SIMBAD (CfA mirror, 2026-12-25) lists 15 references, none later than 2021. An ADS/SciX search for YZ Cep in 2016-2027 returned only Liu (2026) and the 2018 GCVS list for Cepheus. Reports in preparation or in data tables may exist."
reported_to: "not yet"
---

## Plain-language summary
YZ Cep is a Sun-like star that dimmed for 17 years a century ago, as a recent paper found in old photographic plates. When it dimmed again in autumn 2015, it also became half again as bright in infrared light within about three months, which means a large amount of hot dust appeared close to the star at the same time. Its visible light was back to normal by about 2024; the infrared glow is still fading.

## Introduction
Liu (2026) could not tell what hid YZ Cep in 1924-1941 and noted a sharp dip in November 2015 and a warm infrared excess measured in 2010; it says an analysis of the present-day dust and a possible companion will follow. Whether the infrared changed in 2015 tests whether the dimming material is near the star.

## Methods
We reduced the NEOWISE single exposures to per-visit medians (found in a search of 228 million stars), took the Gaia DR4 epoch photometry, and fitted SPHEREx Level 2 cutouts ourselves. The photocentre of YZ Cep in each visit was compared with 140 stars of similar brightness within 12 arcmin. Added 2026-12-28: ASAS-SN Sky Patrol V3 photometry against six comparison stars, the INTEGRAL/OMC V-band light curve, earlier Spitzer catalogue photometry, a two-star fit to the NEOWISE images, and Gaia DR4 astrometry and radial velocities.

## Results
| Date | 3.4 micron | 4.6 micron | Gaia G |
|---|---|---|---|
| 2014.0 to 2015.5 (4 visits) | 9.54 mag | 9.56 mag | 11.40, flat |
| 2015.77 to 2015.88 | no visit | no visit | 0.12 mag fainter |
| 2015.99 | +16 % | +56 % | 0.25 to 0.32 mag fainter |
| 2016.12 | no visit | no visit | 0.49 mag fainter, redder by 0.20 |
| 2016.5 to 2018.0 | +11 to +18 % | +51 to +57 % | irregular dips |
| 2024.5 | 0 % | +17 % | no data |

The added light keeps a colour temperature near 700 K for eight years; with one blackbody that is about 2 % of the stellar luminosity from dust at roughly 0.2 au, on top of the cooler excess known from 2010. Gaia finds the star fainter than normal by more than 0.05 mag in 47 of 61 transits from 2016.25 to 2020.0. SPHEREx gives 1.19 times the pre-jump level at 4.6 micron in 2025-2026, falling from 32.4 to 30.2 mJy over three seasons, and 0.98 at 3.4 micron. The infrared photocentre moved by 0.07 arcsec west and 0.09 arcsec north (± 0.015) at the jump and stayed displaced; the comparison stars did not move.

- **Onset and recovery:** ASAS-SN finds the star normal on 23 September 2015 (Gaia: 25 September) and 0.11 mag fainter on 2 October. On 4 November it was 1.71 mag below normal (Liu 2026: 1.35-1.42 from an earlier reduction; unexplained), and OMC recorded 1.17 mag on 6 November. OMC, steady to 0.03 mag from 2003 to 2014, gives 0.07 mag in 2021 and 0.01 mag in 2024.
- **Before the event:** Spitzer's [4.5] = 9.573 ± 0.040 implies a 13 ± 6 % excess, so the event added about five times the earlier 4.6 micron excess.
- **Blend:** the catalogue fits do not separate a background star 9.2 arcsec away with 0.27-0.32 of YZ Cep's flux. A two-star fit to the images gives +59 % and +21 % for YZ Cep; the background star changed by -5 % and -2 %.
- **Second Gaia source:** 0.767 arcsec away, due east, with parallax 3.79 ± 0.03 mas (RUWE 3.4) against 3.850 ± 0.008 and a proper motion differing by 0.85 mas/yr (1.0 km/s). Its two epoch radial velocities average -14.6 ± 3.6 km/s; YZ Cep's 13 are constant at -6.1 ± 0.4 km/s across the onset.

## Discussion
- **Where the dust is:** the blend's catalogue position is pulled toward the background star. At the jump it moved 0.11 arcsec directly away from that star, as expected when only YZ Cep brightens, and 0.03 ± 0.02 arcsec west, away from the second Gaia source. Both are consistent with the new light being on YZ Cep itself.
- **Is the second source bound?** Parallax and proper motion fit a pair about 200 au apart in projection, but the radial velocities differ by 8.5 ± 3.7 km/s. Unsettled.
- **What it does not show:** this ties hot dust to the 2015 dimming, not to the 1924-1941 one, and does not say whether a collision, a disk warp or a companion's disk made it.
- **Limits:** two infrared bands, visits six months apart. ASAS-SN changed from V to g in 2018, so the recovery rests on OMC and on a 0.14 mag rise within one g-band camera from 2018 to 2026. The Spitzer date was not checked beyond its programme (50398).
- **Decisive test:** high-resolution imaging to place the second source, and a mid-infrared spectrum of the dust.

## Corrections
- 2026-12-27: first posted.
- 2026-12-28: added ASAS-SN, INTEGRAL/OMC, Spitzer, a two-star NEOWISE image fit, and Gaia DR4 astrometry and radial velocities. Two statements corrected: the visible dimming began between 25 September and 2 October 2015 (10 October was Gaia's first faint transit), and the northward photocentre shift, called unexplained before, comes from a blended background star 9.2 arcsec to the south-south-east that the first version did not mention.
