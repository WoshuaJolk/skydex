---
id: sn-2026aphl-roman-prism-snia
name: "SN 2026aphl (Roman WFI PRISM SN Ia, z = 0.795)"
short_description: "Highest-redshift Roman WFI spectroscopic SN Ia on WIS-TNS (z = 0.795 +/- 0.015 from 42 PRISM exposures)"
claim: "A 12,524-second stack of 42 NASA Roman WFI PRISM exposures (Program 1042, 2026 Oct 23 - Nov 11) spectroscopically classifies SN 2026aphl as a normal pre-maximum Type Ia supernova at z = 0.795 +/- 0.015 (WIS-TNS Classification Bulk #305387), beating a smooth cubic continuum by Delta chi^2 = 47.5 (6.9 sigma) and every core-collapse supernova class by Delta chi^2 >= 23.2 (4.8 sigma)."
claim_type: spectroscopic classification
kind: supernova
uat:
  - Type Ia supernovae
  - Supernovae
  - Near infrared astronomy
  - Spectroscopy
moving: false
discoverer: "Ayan Mitra, Anna Cao, Alex Cao, Phuong M. Cao (@pmcao)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  survey: ps1
  cutout_label: "SN 2026aphl field · PS1 reference"
  fov_arcsec: 36
  figure: findings/assets/sn-2026aphl-roman-prism-snia/figure.webp
  figure_caption: "42-exposure Roman WFI PRISM spectrum of SN 2026aphl (0.78-1.58 um) vs. Hsiao SN Ia at z = 0.795 and rival templates."
coords:
  ra_deg: 268.586262
  dec_deg: 64.900272
identifiers:
  - SN 2026aphl
  - AT 2026aphl
  - Roman J175420.70+645401.0
summary_rows:
  - label: Classification
    value: "SN Ia (pre-max, -6 to -8 d)"
    dim: "WIS-TNS Bulk #305387"
  - label: Redshift
    value: "z = 0.795 +/- 0.015"
    dim: "survives +/-1.5 px wavelength shifts"
  - label: PRISM integration
    value: "12,524 s (42 exposures)"
    dim: "Roman PID 1042, TOT S/N = 94.5"
  - label: Type separation
    value: "Delta chi^2 >= +23.2 vs CC-SN"
    dim: "+47.5 vs cubic continuum (6.9 sigma)"
reproduce:
  files:
    - path: findings/code/sn-2026aphl-roman-prism-snia/prism_spectrum.csv
      label: Extracted Roman WFI PRISM spectrum (0.78-1.58 um)
    - path: findings/code/sn-2026aphl-roman-prism-snia/exposures_prism_42.txt
      label: Manifest of all 42 public Roman PID 1042 L2 PRISM exposures
  data_inputs: "Public NASA Roman WFI Program 1042 Level-2 PRISM exposures from MAST; STScI ctx0001 optical model and CRDS roman_wfi_prism_absflux_0001.asdf."
credit:
  observed_by: "NASA Roman Space Telescope (WFI Commissioning Program 1042)"
  measured_by: "Ayan Mitra, Anna Cao, Alex Cao, Phuong M. Cao (@pmcao)"
  found_by: "Ayan Mitra, Anna Cao, Alex Cao, Phuong M. Cao (@pmcao)"
data:
  survey: "NASA Roman Space Telescope WFI"
  release: "Program 1042 public Level-2 MAST archive"
  usage_rules: "Public NASA/STScI MAST data"
viewer_data:
  plot:
    made_from: {"file": "findings/code/sn-2026aphl-roman-prism-snia/prism_spectrum.csv", "x": "wavelength_um", "y": ["flux_1e20_W_m2_nm"], "err": "err_1e20_W_m2_nm"}
    mode: "scatter"
    x_label: "Observed wavelength (um)"
    y_label: "Flux (1e-20 W/m^2/nm)"
    series:
      - label: "Flux (1e-20 W/m^2/nm)"
        style: points
        points:
          [[0.7823, 0.7177, 0.2636], [0.7861, 0.0386, 0.2624], [0.7899, 0.6001, 0.2376], [0.7937, 0.5296, 0.2318], [0.7975, 0.4426, 0.2318], [0.8014, 0.7927, 0.2035], [0.8052, 0.6035, 0.2035], [0.8091, 1.1146, 0.2004],
           [0.813, 1.2805, 0.1957], [0.8169, 0.4961, 0.1753], [0.8209, 0.6219, 0.1717], [0.8248, 0.571, 0.1717], [0.8288, 0.5292, 0.1705], [0.8328, 0.3604, 0.1705], [0.8369, 0.3004, 0.1702], [0.8409, 0.7871, 0.1702],
           [0.845, 0.7676, 0.1645], [0.849, 0.4815, 0.1641], [0.8531, 0.5562, 0.151], [0.8573, 0.3406, 0.1414], [0.8614, 0.6224, 0.135], [0.8656, 0.4662, 0.1414], [0.8697, 0.3952, 0.135], [0.8739, 0.4816, 0.135],
           [0.8782, 0.4531, 0.1134], [0.8824, 0.4366, 0.11], [0.8867, 0.5921, 0.1056], [0.8909, 0.2947, 0.1049], [0.8952, 0.5135, 0.0902], [0.8996, 0.4272, 0.0849], [0.9039, 0.2858, 0.0821], [0.9083, 0.4327, 0.0765],
           [0.9127, 0.4051, 0.0765], [0.9171, 0.354, 0.0744], [0.9215, 0.4171, 0.0739], [0.9259, 0.3414, 0.073], [0.9304, 0.3789, 0.071], [0.9349, 0.328, 0.0704], [0.9394, 0.3396, 0.0704], [0.944, 0.3263, 0.0672],
           [0.9485, 0.353, 0.0672], [0.9531, 0.2292, 0.0658], [0.9577, 0.4051, 0.0616], [0.9623, 0.3322, 0.0611], [0.967, 0.2923, 0.0594], [0.9716, 0.2383, 0.0563], [0.9763, 0.1886, 0.0563], [0.981, 0.1851, 0.046],
           [0.9858, 0.3156, 0.0455], [0.9905, 0.3135, 0.0457], [0.9953, 0.2604, 0.0457], [1.0001, 0.2704, 0.0457], [1.005, 0.2205, 0.0457], [1.0098, 0.3044, 0.0457], [1.0147, 0.141, 0.0495], [1.0196, 0.2329, 0.0572],
           [1.0245, 0.2183, 0.0572], [1.0294, 0.214, 0.0572], [1.0344, 0.1636, 0.0572], [1.0394, 0.2132, 0.0572], [1.0444, 0.1674, 0.0473], [1.0495, 0.1814, 0.0428], [1.0546, 0.2256, 0.0428], [1.0596, 0.2232, 0.0428],
           [1.0648, 0.1241, 0.0364], [1.0699, 0.2252, 0.035], [1.0751, 0.1683, 0.0349], [1.0802, 0.2187, 0.0344], [1.0855, 0.1206, 0.0305], [1.0907, 0.1067, 0.0305], [1.096, 0.0489, 0.0305], [1.1013, 0.1141, 0.0305],
           [1.1066, 0.1883, 0.0301], [1.1119, 0.2052, 0.0298], [1.1173, 0.1676, 0.0256], [1.1227, 0.1336, 0.0256], [1.1281, 0.2198, 0.0253], [1.1336, 0.2322, 0.0243], [1.139, 0.2162, 0.0243], [1.1445, 0.17, 0.0218],
           [1.1501, 0.2043, 0.0226], [1.1556, 0.2018, 0.0213], [1.1612, 0.1454, 0.0212], [1.1668, 0.1468, 0.0201], [1.1724, 0.1694, 0.0196], [1.1781, 0.2144, 0.0199], [1.1838, 0.1449, 0.0201], [1.1895, 0.1197, 0.0199],
           [1.1952, 0.128, 0.0199], [1.201, 0.1262, 0.0182], [1.2068, 0.165, 0.018], [1.2126, 0.1527, 0.0164], [1.2185, 0.1369, 0.0162], [1.2244, 0.1316, 0.0162], [1.2303, 0.1847, 0.0164], [1.2362, 0.1398, 0.0164],
           [1.2422, 0.1391, 0.0162], [1.2482, 0.1504, 0.0162], [1.2542, 0.1575, 0.0161], [1.2603, 0.1579, 0.016], [1.2664, 0.155, 0.0155], [1.2725, 0.1185, 0.0154], [1.2786, 0.1405, 0.0116], [1.2848, 0.1328, 0.0116],
           [1.291, 0.1601, 0.0116], [1.2972, 0.1205, 0.0115], [1.3035, 0.1194, 0.0115], [1.3098, 0.1283, 0.0115], [1.3161, 0.1119, 0.0115], [1.3225, 0.0822, 0.0118], [1.3289, 0.1061, 0.0118], [1.3353, 0.1049, 0.0118],
           [1.3417, 0.1198, 0.0118], [1.3482, 0.1184, 0.0118], [1.3547, 0.1121, 0.0106], [1.3613, 0.1091, 0.0104], [1.3678, 0.0991, 0.0104], [1.3744, 0.0956, 0.0104], [1.3811, 0.1142, 0.0104], [1.3877, 0.1078, 0.0104],
           [1.3944, 0.1117, 0.0101], [1.4012, 0.0899, 0.0101], [1.4079, 0.0842, 0.01], [1.4147, 0.1016, 0.01], [1.4216, 0.0963, 0.01], [1.4284, 0.0848, 0.01], [1.4353, 0.0926, 0.0099], [1.4423, 0.067, 0.01],
           [1.4492, 0.0638, 0.0094], [1.4562, 0.0916, 0.0087], [1.4632, 0.1024, 0.0086], [1.4703, 0.0826, 0.0087], [1.4774, 0.0741, 0.0086], [1.4846, 0.0873, 0.0086], [1.4917, 0.0784, 0.0086], [1.4989, 0.086, 0.0086],
           [1.5062, 0.084, 0.0086], [1.5134, 0.0948, 0.0082], [1.5207, 0.1141, 0.0081], [1.5281, 0.0951, 0.0078], [1.5355, 0.1017, 0.0068], [1.5429, 0.1118, 0.0064], [1.5503, 0.1085, 0.0064], [1.5578, 0.101, 0.0068],
           [1.5653, 0.1005, 0.0068], [1.5729, 0.0956, 0.0068]]
---

## Summary

We spectroscopically classify **SN 2026aphl** (`Roman J175420.70+645401.0`, discovery report `#338939`, peak `F146 = 24.18 AB`) as a normal pre-maximum Type Ia supernova at **`z = 0.795 +/- 0.015`**, officially minted on the IAU Transient Name Server on 2026-12-31 (`https://www.wis-tns.org/object/2026aphl`, Classification Bulk Report `#305387`).

## Method & Template Classification

Stacking 42 peak-epoch Roman WFI Level-2 PRISM exposures (`12,524 s` = `3.48 hr`, 2026 Oct 23 - Nov 11, Program `1042`) with the STScI `ctx0001` optical model, in-flight quadratic trace correction, and CRDS `roman_wfi_prism_absflux_0001.asdf` sensitivity curve yields an isolated `TOT S/N = 94.5` (`median S/N = 6.56 / bin`) spectrum across the uncontaminated `0.78-1.58 um` bandpass (`lambda > 1.58 um` is masked because a neighboring trace enters above `1.65 um`).

Across 57 templates spanning 6 supernova classes (`Hsiao SN Ia` plus LBL Nugent `SN Ib/c`, `SN Ic-BL`, `SN IIP`, `SN IIL`, `SN IIn`) and a 3rd-order smooth continuum null model (rescaled by `redchi = 1.57` over 146 wavelength bins):

| Class | Best Template | Best `z` | Rescaled `Delta chi^2` | Verdict |
|---|---|---:|---:|---|
| **SN Ia** | **Hsiao -6 d** (`-8 d` on 2 d grid) | **0.795** | **0.0** | Best fit (`3 sigma = [0.785, 0.805]`) |
| SN Ib/c | sn1bc -5 d | 0.790 | +23.2 | Rejected (4.8 sigma) |
| SN Ic-BL | hyper -10 d | 0.105 | +33.4 | Rejected (5.8 sigma) |
| SN IIn | sn2n -5 d | 0.865 | +45.0 | Rejected (6.7 sigma) |
| SN IIP | sn2p -10 d | 1.500 | +45.0 | Rejected (6.7 sigma) |
| SN IIL | sn2l -10 d | 1.500 | +45.0 | Rejected (6.7 sigma) |
| Smooth cubic | 3rd-order polynomial | -- | +47.5 | Rejected (6.9 sigma) |

## Robustness & Photometric Consistency

- **Redshift uniqueness:** Every rival redshift with `|z - 0.795| > 0.05` across all 6 SN classes is rejected by `Delta chi^2 >= +15.9` (`4.0 sigma`).
- **Wavelength zero-point shifts:** Applying `+/- 1.5 px` (`+/- 0.007 um`) shifts leaves `SN Ia` ahead of every core-collapse class by `Delta chi^2 = +23.4` to `+24.1` with `z = 0.785-0.805`.
- **Hubble-diagram consistency:** A normal SN Ia at `z = 0.795` (`mu = 43.47`, `M_r ~ -19.2`) peaks near `F146 ~ 24.27 AB`, matching the observed `F146 = 24.18-24.30 AB` and rapid rest-UV cooling in `F062` (`24.74 -> 25.78 AB` over 37 d) versus slower rest-I decline in `F146` (`24.18 -> 24.83 AB`).
