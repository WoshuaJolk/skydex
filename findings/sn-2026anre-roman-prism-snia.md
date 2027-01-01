---
id: sn-2026anre-roman-prism-snia
name: "SN 2026anre (Roman WFI PRISM + 6-Band SN Ia, z = 0.660)"
short_description: "Roman WFI PRISM spectroscopy and 6-band light curve classify SN 2026anre as a Type Ia supernova at z = 0.660 +/- 0.015"
claim: "Host-subtracted NASA Roman WFI PRISM spectroscopy (4 x 699.2 s = 2,796.9 s, MJD 61380.96, TOT S/N = 88.3) and 6-band F062-F184 light-curve fitting classify SN 2026anre (P1084_F11) as a near-maximum Type Ia supernova at z = 0.660 +/- 0.015 (WIS-TNS Classification Bulk #305420; Zenodo DOI 10.5281/zenodo.25855949), beating all pure-galaxy models by Delta chi^2 = +84.8 (9.2 sigma) and all core-collapse SN+host models by Delta chi^2 >= +36.5 (6.0 sigma)."
claim_type: spectroscopic classification
kind: supernova
uat:
  - Type Ia supernovae
  - Supernovae
  - Near infrared astronomy
  - Spectroscopy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao, Ayan Mitra"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  survey: ps1
  cutout_label: "SN 2026anre field · PS1 reference"
  fov_arcsec: 36
  figure: findings/assets/sn-2026anre-roman-prism-snia/figure.webp
  figure_caption: "Unified Roman WFI PRISM spectrum (0.78-1.60 um), 2-component SN+host separation, and 6-band SALT3-NIR light curve of SN 2026anre."
coords:
  ra_deg: 264.452468
  dec_deg: 72.805035
identifiers:
  - SN 2026anre
  - AT 2026anre
  - P1084_F11
summary_rows:
  - label: Classification
    value: "SN Ia (phase -2 to +3 d)"
    dim: "WIS-TNS Bulk #305420"
  - label: Redshift
    value: "z = 0.660 +/- 0.015"
    dim: "identical for deg=2 and flex=0 fits"
  - label: PRISM integration
    value: "2,796.9 s (4 exposures)"
    dim: "Roman PID 1084, TOT S/N = 88.3"
  - label: Model separation
    value: "Delta chi^2 = +84.8 vs galaxy"
    dim: ">= +36.5 (6.0 sigma) vs CC-SN+host"
reproduce:
  files:
    - path: findings/code/sn-2026anre-roman-prism-snia/prism_spectrum.csv
      label: Host-subtracted Roman WFI PRISM spectrum (0.78-1.60 um)
    - path: findings/code/sn-2026anre-roman-prism-snia/roman_6band_lc.csv
      label: 6-band host-subtracted Roman WFI light curve (F062-F184)
  data_inputs: "Public NASA Roman WFI Program 1084 Level-2 PRISM and imaging exposures from MAST; archival package at Zenodo DOI 10.5281/zenodo.25855949."
credit:
  observed_by: "NASA Roman Space Telescope (WFI Commissioning Program 1084)"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao, Ayan Mitra"
  found_by: "AT 2026anre reported to TNS by Daniel Yoo (#337364); prior variability P1084_F11 archived by A. Mitra & P. M. Cao (Zenodo 10.5281/zenodo.25146637); spectroscopically classified by Phuong M. Cao (@pmcao), Anna Cao, Alex Cao, Ayan Mitra (#305420)"
data:
  survey: "NASA Roman Space Telescope WFI"
  release: "Program 1084 public Level-2 MAST archive"
  usage_rules: "Public NASA/STScI MAST data"
viewer_data:
  plot:
    made_from: {"file": "findings/code/sn-2026anre-roman-prism-snia/prism_spectrum.csv", "x": "wavelength_um", "y": ["flam_1e18_cgs"], "err": "flam_err_1e18_cgs"}
    mode: "scatter"
    x_label: "Observed wavelength (um)"
    y_label: "Host-sub flux (1e-18 erg/s/cm^2/A)"
    series:
      - label: "Host-sub flux (1e-18 erg/s/cm^2/A)"
        style: points
        points:
          [[0.7823, 1.0127, 0.211], [0.7861, 1.5618, 0.2144], [0.7899, 0.3024, 0.2029], [0.7937, 0.9754, 0.2053], [0.7975, 0.5011, 0.2034], [0.8014, 1.1255, 0.2014], [0.8052, 0.6446, 0.1992], [0.8091, 0.5233, 0.1998],
           [0.813, 0.6616, 0.2003], [0.8169, 0.7507, 0.196], [0.8209, 1.0768, 0.1976], [0.8248, 0.2141, 0.1944], [0.8288, -0.0532, 0.1867], [0.8328, 0.7409, 0.1876], [0.8369, 0.956, 0.1832], [0.8409, 0.9173, 0.1816],
           [0.845, 0.8377, 0.1822], [0.849, 0.7452, 0.1603], [0.8531, 0.8362, 0.1549], [0.8573, 0.7705, 0.1439], [0.8614, 0.5302, 0.1374], [0.8656, 0.7212, 0.1392], [0.8697, 0.4755, 0.1138], [0.8739, 0.1613, 0.1133],
           [0.8782, 0.5001, 0.1104], [0.8824, 0.0598, 0.1068], [0.8867, 0.4518, 0.0702], [0.8909, 0.6883, 0.0727], [0.8952, 0.4231, 0.0696], [0.8996, 0.4084, 0.0696], [0.9039, 0.445, 0.0702], [0.9083, 0.2938, 0.0622],
           [0.9127, 0.4235, 0.0708], [0.9171, 0.4887, 0.0717], [0.9215, 0.5681, 0.0731], [0.9259, 0.5159, 0.0843], [0.9304, 0.4623, 0.073], [0.9349, 0.5662, 0.0856], [0.9394, 0.7241, 0.0874], [0.9439, 0.3691, 0.0756],
           [0.9485, 0.4636, 0.0766], [0.9531, 0.4383, 0.0719], [0.9577, 0.5243, 0.078], [0.9623, 0.3319, 0.072], [0.967, 0.3703, 0.0727], [0.9716, 0.4222, 0.0734], [0.9763, 0.3944, 0.0689], [0.981, 0.4675, 0.0696],
           [0.9858, 0.265, 0.0608], [0.9905, 0.5237, 0.0592], [0.9953, 0.4086, 0.0502], [1.0001, 0.261, 0.0478], [1.005, 0.2582, 0.048], [1.0098, 0.2439, 0.0435], [1.0147, 0.1339, 0.0374], [1.0196, 0.2005, 0.0381],
           [1.0245, 0.1488, 0.0379], [1.0294, 0.3366, 0.0387], [1.0344, 0.3219, 0.0387], [1.0394, 0.4123, 0.04], [1.0444, 0.5788, 0.0435], [1.0495, 0.3885, 0.0397], [1.0546, 0.3661, 0.0412], [1.0596, 0.4282, 0.0394],
           [1.0648, 0.3616, 0.044], [1.0699, 0.3699, 0.0391], [1.0751, 0.4151, 0.0435], [1.0802, 0.3983, 0.0452], [1.0855, 0.2699, 0.0442], [1.0907, 0.4073, 0.0442], [1.096, 0.3245, 0.0452], [1.1013, 0.2672, 0.0434],
           [1.1066, 0.0716, 0.0424], [1.1119, 0.1948, 0.0434], [1.1173, 0.2342, 0.0439], [1.1227, 0.191, 0.0439], [1.1281, 0.1788, 0.036], [1.1336, 0.1868, 0.0354], [1.139, 0.1418, 0.0343], [1.1445, 0.1889, 0.0342],
           [1.1501, 0.1933, 0.0334], [1.1556, 0.0644, 0.0338], [1.1612, 0.0621, 0.0329], [1.1668, 0.1226, 0.0334], [1.1724, 0.1136, 0.0335], [1.1781, 0.2324, 0.0348], [1.1838, 0.0742, 0.0337], [1.1895, 0.0821, 0.0307],
           [1.1952, 0.105, 0.0278], [1.201, 0.1423, 0.0277], [1.2068, 0.1456, 0.0279], [1.2126, 0.1128, 0.0284], [1.2185, 0.141, 0.0282], [1.2244, 0.1032, 0.028], [1.2303, 0.1317, 0.0282], [1.2362, 0.0849, 0.0245],
           [1.2422, 0.119, 0.0284], [1.2482, 0.1482, 0.0288], [1.2542, -0.0213, 0.0368], [1.2603, 0.0143, 0.0371], [1.2664, 0.0503, 0.0258], [1.2725, 0.0784, 0.0345], [1.2786, 0.1006, 0.0349], [1.2848, -0.0005, 0.0347],
           [1.291, 0.1476, 0.0357], [1.2972, 0.0856, 0.0283], [1.3035, 0.0841, 0.0271], [1.3098, 0.1393, 0.0255], [1.3161, 0.1221, 0.0255], [1.3225, 0.0832, 0.0245], [1.3289, 0.0709, 0.0245], [1.3353, 0.0879, 0.0248],
           [1.3417, 0.1155, 0.0252], [1.3482, 0.0578, 0.0259], [1.3547, 0.0387, 0.0271], [1.3613, 0.0565, 0.0274], [1.3678, 0.0533, 0.0276], [1.3744, 0.0531, 0.0244], [1.3811, 0.1005, 0.0249], [1.3877, 0.0959, 0.0214],
           [1.3944, 0.076, 0.0214], [1.4012, 0.0931, 0.0217], [1.4079, 0.1134, 0.022], [1.4147, 0.1326, 0.0223], [1.4216, 0.1239, 0.0239], [1.4284, 0.0898, 0.0246], [1.4353, 0.1119, 0.0249], [1.4423, 0.1269, 0.0252],
           [1.4492, 0.1193, 0.0253], [1.4562, 0.1332, 0.0256], [1.4632, 0.078, 0.0308], [1.4703, 0.0931, 0.0311], [1.4774, 0.0795, 0.0237], [1.4846, 0.076, 0.0239], [1.4917, 0.0672, 0.0237], [1.4989, 0.0704, 0.0238],
           [1.5062, 0.1303, 0.0245], [1.5134, 0.0996, 0.0248], [1.5207, 0.0668, 0.0261], [1.5281, 0.0552, 0.0263], [1.5355, 0.0966, 0.0268], [1.5429, 0.1169, 0.0271], [1.5503, 0.1241, 0.0255], [1.5578, 0.0964, 0.0255],
           [1.5653, 0.0512, 0.0274], [1.5729, 0.0463, 0.0273], [1.5805, 0.1015, 0.0276], [1.5881, 0.1158, 0.0262], [1.5958, 0.081, 0.0261]]
---

## Summary

From a systematic Roman WFI PRISM spectroscopic survey of 25 untested public WIS-TNS transients, **SN 2026anre** (`RA = 264.452468 deg, Dec = +72.805035 deg`, originally registered on TNS as `AT 2026anre` by Daniel Yoo via report `#337364`, and cross-identified within `0.123"` to our December 12-13 PFAC variability row `P1084_F11` via `ON - PRE` stacked difference imaging) is classified as a normal near-maximum Type Ia supernova at **`z = 0.660 +/- 0.015`** (`https://www.wis-tns.org/object/2026anre`, WIS-TNS Classification Bulk Report `#305420`, 2027-01-01; data package archived at Zenodo `10.5281/zenodo.25855949`).

## Spectroscopic & Six-Band Photometric Evidence

- **PRISM spectrum (`4 x 699.2 s = 2,796.9 s`, MJD `61380.96`, `TOT S/N = 88.3`):** Across `0.78-1.60 um`, `Hsiao (-2 d)` locks identically onto **`z = 0.660`** under both quadratic-warped (`deg = 2`) and zero-warp 1-parameter (`flex = 0`) fits (`Delta chi^2 = +70.9` to `+83.5` over a smooth cubic continuum; global redshift gap `Delta chi^2 = +50.6`).
- **Host-galaxy decontamination:** A 2-component `[SN + Host Galaxy]` model beats every pure-galaxy template (`D4000`, `Ca H&K`, `G`-band, `Mg b`, `Na D` across `z = 0.05-1.60`) by **`Delta chi^2 = +84.8` (`9.2 sigma`)** and beats all core-collapse `SN + Host` combinations (`IIP`, `Ic-BL`, `Ib/c`, `IIn`) by **`Delta chi^2 = +36.5` (`6.0 sigma`) to `+85.3` (`9.2 sigma`)**.
- **WCS-registered `ON - PRE` stacked imaging (`0.08"/px`):** Confirms a clean point source at `F129 = 24.37 AB` (`49.0 sigma`), `F158 = 24.69 AB` (`40.0 sigma`), and `F184 = 25.19 AB` (`16.1 sigma`), paired with `F062`, `F087`, and `F106` host-SED-subtracted measurements in `roman_6band_lc.csv`.
