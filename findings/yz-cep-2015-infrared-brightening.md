---
id: yz-cep-2015-infrared-brightening
name: "YZ Cep: an infrared brightening in the months when its 2015 dimming began"
short_description: "A Sun-like star known for a 17-year dimming a century ago lit up in infrared in the months it began to dim in 2015"
claim: "Follow-up to Liu (2026, arXiv:2612.10405). In the NEOWISE catalogue the G0 dwarf YZ Cep, blended there with a star 9.3 arcsec away, is 56 % brighter at 4.6 micron and 16 % brighter at 3.4 micron on 28 December 2015 than on 5 July 2015; a two-star fit to the images gives +59 % and +21 %. ASAS-SN and Gaia DR4 show a visible dimming that began between 10 September and 2 October 2015. ASAS-SN then shows a median deficit of 0.06-0.11 mag in 2016-2018 and a return to within about 0.03 mag by 2023-2025, with dips continuing. The added light has a colour temperature near 700 K, about 2 % of the stellar luminosity as one blackbody. It has faded by half or more, and SPHEREx shows it still falling in 2025-2026. The infrared photocentre moved 0.11 arcsec at the jump, mostly away from the 9.3 arcsec star; a simulation gives 0.02-0.11 arcsec for that if YZ Cep itself brightened."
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
    dim: "catalogue, by 28 December 2015; +16 % at 3.4 micron; two-star fit +59 % and +21 %"
  - label: last quiet infrared visit
    value: "5 July 2015"
    dim: "four flat visits from 2014.0"
  - label: visible dimming begins
    value: "10 Sep to 2 Oct 2015"
    dim: "ASAS-SN: at the median 10 Sep, 0.02 mag low 23 Sep, 0.11 mag low 2 Oct"
  - label: deepest dip
    value: "1.71 mag, 4 Nov 2015"
    dim: "ASAS-SN V3; Liu (2026) reports 1.35-1.42; 9 % extra light in one reduction would reconcile them"
  - label: visible recovery
    value: "within 0.03 mag by 2023-2025"
    dim: "yearly medians; dips continue; OMC V 0.07 mag low in 2021, 0.01 in 2024"
  - label: colour temperature
    value: "about 700 K"
    dim: "590 to 830 K over 17 visits"
  - label: decline
    value: "by half or more"
    dim: "added 4.6 micron flux: 46 % left in December 2023; SPHEREx 30-45 % in 2025-2026, less if its scale is high"
  - label: photocentre shift
    value: "0.11 arcsec north-west"
    dim: "16 deg from straight away from the 9.3 arcsec star; simulation 0.02-0.11; about 130 comparison stars: median none"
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
      - label: "Visible light (Gaia DR4 G, per transit)"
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
      label: Infrared photocentre per visit, for YZ Cep and for the median of 125-132 comparison stars
    - path: findings/code/yz-cep-2015-infrared-brightening/gaia_dr4_epochs.csv
      label: Gaia DR4 epoch photometry (G, BP, RP)
    - path: findings/code/yz-cep-2015-infrared-brightening/spherex.csv
      label: SPHEREx fluxes 0.75 to 5 micron, 2025-2026, our own fits to Level 2 cutouts
    - path: findings/code/yz-cep-2015-infrared-brightening/recompute_update.py
      label: Recomputes the numbers added on 2026-12-28, both updates (standard Python only)
    - path: findings/code/yz-cep-2015-infrared-brightening/notes.md
      label: Longer statements of each result, with caveats
    - path: findings/code/yz-cep-2015-infrared-brightening/centroid_simulation.py
      label: Simulated pull of the 9.3 arcsec star on a one-star fit (needs numpy and scipy)
    - path: findings/code/yz-cep-2015-infrared-brightening/epsf_w1.csv
      label: Empirical NEOWISE PSF at 3.4 micron, 4x oversampled, from field stars
    - path: findings/code/yz-cep-2015-infrared-brightening/epsf_w2.csv
      label: Empirical NEOWISE PSF at 4.6 micron, 4x oversampled, from field stars
    - path: findings/code/yz-cep-2015-infrared-brightening/asassn_nov2015_all_rows.csv
      label: Every ASAS-SN V row from 5 September to 1 December 2015, with quality flags
    - path: findings/code/yz-cep-2015-infrared-brightening/asassn_apass_check.csv
      label: ASAS-SN V3 against APASS V for field stars and for YZ Cep before the onset
    - path: findings/code/yz-cep-2015-infrared-brightening/asassn_nights.csv
      label: ASAS-SN Sky Patrol V3, YZ Cep minus six comparison stars, per night and camera
    - path: findings/code/yz-cep-2015-infrared-brightening/omc_nights.csv
      label: INTEGRAL/OMC V-band nightly medians, 2003-2024 (IOMC 3990000041)
    - path: findings/code/yz-cep-2015-infrared-brightening/spitzer.csv
      label: Spitzer SMOG and SEIP catalogue photometry of YZ Cep and the 9.3 arcsec star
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
  found_by: "Matthew Adkisson (infrared jump, photocentre shift, Gaia DR4 and SPHEREx measurements, onset date and recovery from ASAS-SN and OMC). The 1924-1941 dimming, the November 2015 dip in ASAS-SN and OMC, the later TESS dips, the stellar parameters, the field star 9.3 arcsec away, the second Gaia DR4 source and the proposed imaging and mid-infrared spectroscopy: B. Liu 2026, arXiv:2612.10405. The earlier infrared excess in WISE data: Cruz-Saenz de Miera et al. 2014, MNRAS 437, 391. B. Liu (private communication, December 2026) independently identified this brightening in August 2026."
data:
  survey: "NEOWISE-R, AllWISE, Gaia, SPHEREx, ASAS-SN, INTEGRAL/OMC, Spitzer"
  release: "NEOWISE-R 2024 final, Gaia DR4, SPHEREx DR1 and QR3, ASAS-SN Sky Patrol V3, Spitzer SMOG"
  usage_rules: "Public data"
known_check:
  date: "2026-12-28"
  sources: ["Liu 2026 (arXiv:2612.10405 v1, full text)", "VarWISE", "Skydex", "GitHub (gaia-dr4-anomalies, gaia-dr4-fading-stars)", "arXiv listing of 2612.10405", "SIMBAD (CfA mirror)", "ADS/SciX", "OpenAlex full text", "Moor et al. 2021 and 2024, Su et al. 2026 (extreme debris disk samples)", "B. Liu (private communication)", "Neha & Sharma 2025 (as pointed out by B. Liu, table not checked)"]
  result: "No earlier published report of the 2015 infrared brightening found. B. Liu (private communication, December 2026) independently identified this brightening in August 2026. The closest published item we know of, pointed out by B. Liu, is a table in Neha & Sharma (2025, ApJS 278, 10) that lists a W2 range of 0.49 mag over 18 epochs for the star without dating the change; we have not checked that table ourselves. Liu (2026) cites the WISE excess, reports the November 2015 dip and later dips, and notes the star 9.3 arcsec away, but its text does not mention NEOWISE or a change in the infrared, and it is still at version 1 (checked 2026-12-28); it says a separate paper on the present-day dust, the possible companion and the causes of the dimming will follow. The star is not in VarWISE. SIMBAD (CfA mirror, 2026-12-25) lists 15 references, none later than 2021. An ADS/SciX search for YZ Cep in 2016-2027 returned only Liu (2026) and the 2018 GCVS list for Cepheus. Reports in preparation or in data tables may exist."
reported_to: "not yet"
---

## Plain-language summary
YZ Cep is a Sun-like star that dimmed for 17 years a century ago, as a recent paper found in old photographic plates. In the second half of 2015 it became half again as bright at 4.6 micron, in the same months in which its visible light began a shallow dimming with brief deep dips. Hot dust close to the star is the simplest explanation. The visible light has mostly recovered; the infrared glow is still fading.

## Introduction
Liu (2026) could not establish what caused the 1924-1941 dimming, and noted a sharp dip in November 2015, later dips, and the warm infrared excess found in WISE data by Cruz-Saenz de Miera et al. (2014); it says an analysis of the present-day dust, the possible companion and the causes of the dimming will follow. Whether the infrared changed in 2015 tests whether circumstellar dust changed when the dimming began.

## Methods
We reduced the NEOWISE single exposures to per-visit medians (found in a search of 228 million stars), took the Gaia DR4 epoch photometry, and fitted SPHEREx Level 2 cutouts ourselves. The photocentre in each visit was compared with about 130 similar stars within 12 arcmin. Added 2026-12-28: ASAS-SN Sky Patrol V3 against six comparison stars, INTEGRAL/OMC, Spitzer, a two-star fit to the NEOWISE images, and Gaia DR4 astrometry and radial velocities. `notes.md` with the code gives each result in full.

## Results
| Date | 3.4 micron | 4.6 micron | Gaia G |
|---|---|---|---|
| 2014.0 to 2015.5 (4 visits) | 9.54 mag | 9.56 mag | 11.40 |
| 2015.77 to 2015.88 | no visit | no visit | 0.12 mag fainter |
| 2015.99 | +16 % | +56 % | 0.25 to 0.32 mag fainter |
| 2016.12 | no visit | no visit | 0.45 to 0.49 mag fainter, redder by 0.20 |
| 2016.5 to 2018.0 | +11 to +18 % | +51 to +57 % | irregular dips |
| 2024.5 (6 exposures) | 0 % | +17 % | no data |

The added light has a colour temperature near 700 K (590 to 830 K over 17 visits, no change detectable); as one blackbody that is about 2 % of the stellar luminosity at roughly 0.2 au, on top of the cooler excess already known. The added 4.6 micron flux fell to 46 % of its first value by December 2023. SPHEREx gives 45 %, 34 % and 30 % in its three seasons of 2025-2026, or 16-36 % if its scale is 4-7 % high, as a comparison at Ks suggests. The photocentre moved 0.07 arcsec west and 0.09 arcsec north (± 0.02) at the jump; the median of the comparison stars did not move.

- **Onset:** ASAS-SN has the star at its earlier median on 10 September 2015, 0.02 mag low on 23 September (one night) and 0.11 mag low on 2 October. The infrared rose between 5 July and 28 December, so the data do not say which came first.
- **November 2015 dip:** 1.71 mag on 4 November in ASAS-SN Sky Patrol V3; Liu (2026) reports 1.35-1.42 mag. A constant 9 % of extra light in one of the two reductions would bring these together, and the 7 November values to within 0.04 mag; we cannot say which is right.
- **Before and after:** four OMC nights in 2011-2012 are 0.08-0.14 mag low, so small dips predate 2015. Yearly medians are 0.06-0.11 mag low in 2016-2018 (ASAS-SN) and 0.07 and 0.01 mag low in 2021 and 2024 (OMC). Liu (2026) notes that yearly medians stay within 0.10 mag of normal, apart from the OMC year with the 2015 dip, and reports no second long dimming; we read those years as a shallow deficit while the infrared excess was high. Dips continue (Liu: 19 in TESS, 2019-2024).
- **Blend:** Liu (2026) lists a star 9.3 arcsec away whose parallax puts it in the background; the catalogue fits do not model it. A two-star fit to the images gives +59 % and +21 % for YZ Cep. We cannot explain the 3.4 micron difference from the catalogue's +16 %; it moves the first-visit colour temperature between about 720 and 840 K.
- **Earlier excess:** Spitzer shows a 13 ± 6 % excess at 4.5 micron before the event, so the rise is nominally five times that (3.5 to 8.6).
- **Second Gaia source:** 0.767 arcsec due east. Its parallax and proper motion fit a pair about 200 au apart, but its radial velocity differs by 8.5 ± 3.7 km/s and may be contaminated by YZ Cep, so whether it is bound is unsettled. YZ Cep's 13 epoch velocities show no change across the onset.

## Discussion
- **Independent identification:** B. Liu (private communication, December 2026) independently identified this brightening in August 2026. The closest published item we know of, which he pointed out, is a table in Neha & Sharma (2025, ApJS 278, 10) listing a W2 range of 0.49 mag over 18 epochs without dating the change.
- **Where the new light is:** the blend's catalogue position is pulled toward the 9.3 arcsec star. At the jump it moved 0.11 arcsec, 16 degrees from straight away from that star, and stayed displaced in all 18 later visits. A simulation gives 0.02-0.11 arcsec, depending on band and fitting radius, if YZ Cep alone brightened, so the observed shift is at the top of that range. The remaining 0.03 ± 0.02 arcsec is away from the second Gaia source. The new light is on YZ Cep to within a few tenths of an arcsec; the 0.2 au comes only from the colour temperature.
- **What it does not show:** this ties hot dust to the 2015 episode, not to the far deeper 1924-1941 dimming, whose onset was 91 years earlier, and does not say whether a collision, a disk warp or a companion's disk made it.
- **Limits:** two infrared bands, visits six months apart, and catalogue errors that are optimistic for a blend. The weak last NEOWISE visit (31 %) lies below SPHEREx's first season unless SPHEREx reads high, and SPHEREx finds 0.98 of the pre-jump level at 3.4 micron, less than 700 K dust would give. The V-to-g change in ASAS-SN leaves the recovery uncertain by an estimated 0.03 mag.
- **Next tests, as Liu (2026) proposes:** high-resolution imaging of the second source, and a mid-infrared spectrum of the dust.

## Corrections
- 2026-12-27: first posted.
- 2026-12-28: added ASAS-SN, INTEGRAL/OMC, Spitzer, a two-star NEOWISE image fit, and Gaia DR4 astrometry and radial velocities. Two statements corrected: the visible dimming began between 25 September and 2 October 2015 (10 October was Gaia's first faint transit), and the northward photocentre shift, called unexplained before, comes from a blended background star 9.2 arcsec to the south-south-east that the first version did not mention.
- 2026-12-28, second update after an independent audit: onset window widened to 10 September-2 October (the earlier lower bound was not supported); "steady" and "recovered" qualified; the fade restated; Liu (2026) credited for the 9.3 arcsec star and the proposed tests; "from an earlier reduction" and "measured in 2010" removed as our inferences; photocentre wording, its simulation and the number of comparison stars (about 130, not 140) corrected.
- 2026-12-28, third update: note added that B. Liu independently identified the brightening in August 2026 (private communication), with his pointer to Neha & Sharma (2025). No measurement changed.
