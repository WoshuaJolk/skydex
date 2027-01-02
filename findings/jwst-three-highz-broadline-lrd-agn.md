---
id: jwst-three-highz-broadline-lrd-agn
name: "COSMOS-7076-BLAGN-z6.76"
batch_count: 3
short_description: "Three broad-line Hα Little Red Dot AGNs at z = 5.24–6.76 from fresh Dec 2026 JWST G395M+PRISM releases"
claim: "Scanning 1,983 post-Oct-2026 public JWST/NIRSpec F290LP;G395M and 3,864 post-DJA-v4.6 PRISM spectra reveals three unreported, 2D-verified broad-line Hα Little Red Dot active galactic nuclei at z_spec = 6.75584 (COSMOS-7076-BLAGN-z6.76, rescuing NED z_phot=3 photometric outlier [PFF2025] 097998), z_spec = 5.86369 (COSMOS-7076-BLAGN-z5.86, rescuing [PFF2025] 702840 / COSMOS 2014726), and z_spec = 5.23723 (gravitationally lensed VENUS-RXCJ0032-LRD-z5.24 behind RXC J0032.1+1808). All three exhibit compact V-shaped point-source NIRCam SEDs (FWHM_F444W = 0.160-0.169 arcsec, F444W = 24.91-25.99 AB) and symmetric broad Hα wings (FWHM_int = 1,575-2,346 km/s) that beat narrow Hα + [N II] 6549,6585 doublet models by delta-BIC = +137.9 to +598.7, implying virial black hole masses log(M_BH/M_sun) = 7.12-7.79 (before lensing correction for VENUS-RXCJ0032-LRD-z5.24)."
claim_type: new discovery
kind: agn
uat:
  - Active galactic nuclei
  - High-redshift galaxies
  - Supermassive black holes
  - Infrared galaxies
moving: false
discoverer: "Kevin Gil (@kevingil)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: "findings/assets/jwst-three-highz-broadline-lrd-agn/cosmos_7076_z676_f444w.webp"
  cutout_label: "COSMOS-7076-BLAGN-z6.76 · JWST NIRCam F444W (25.99 AB · z=6.756 · N up, E left)"
  cutouts:
    - src: "findings/assets/jwst-three-highz-broadline-lrd-agn/cosmos_7076_z676_f444w.webp"
      label: "COSMOS-7076-BLAGN-z6.76 · F444W (25.99 AB)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/jwst-three-highz-broadline-lrd-agn/cosmos_7076_z586_f444w.webp"
      label: "COSMOS-7076-BLAGN-z5.86 · F444W (24.91 AB)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/jwst-three-highz-broadline-lrd-agn/venus_rxcj0032_z524_f444w.webp"
      label: "VENUS-RXCJ0032-LRD-z5.24 · F444W (25.64 AB)"
      crosshair: [0.5, 0.5]
  crosshair: true
  fov_arcsec: 4
  blink_surveys: []
  scale_label: "4″ field"
coords:
  ra_deg: 150.154793
  dec_deg: 2.071992
  epoch_mjd: 61404.0
identifiers:
  - "COSMOS-7076-BLAGN-z6.76"
  - "COSMOS-7076-BLAGN-z5.86"
  - "VENUS-RXCJ0032-LRD-z5.24"
  - "[PFF2025] 097998"
  - "[PFF2025] 702840"
  - "COSMOS 2014726"
summary_rows:
  - {label: "Lead redshift", value: "z = 6.75584 ± 0.00061", dim: "COSMOS-7076-BLAGN-z6.76 · G395M Hα + [O III] 4959,5007 + Hβ"}
  - {label: "Batch range", value: "z = 5.237 – 6.756 (3 LRDs)", dim: "GO-7076 (Dec 27–30, 2026) & VENUS GO-12581 (Dec 22, 2026)"}
  - {label: "Broad Hα FWHM", value: "1,575 – 2,346 km/s", dim: "Deconvolved G395M R~1000 · symmetric wings to ±1,200–2,000 km/s"}
  - {label: "vs Narrow+[N II]", value: "ΔBIC = +137.9 to +598.7", dim: "Adversarial [N II] 6549,6585 (1:3) fits drive [N II]/Hα -> 0.000"}
  - {label: "Virial BH mass", value: "log(M_BH/M☉) = 7.12 – 7.79", dim: "Reines+2013 Hα scaling (uncorrected for μ in RXC J0032.1+1808)"}
viewer_data:
  plot:
    made_from: {"file": "findings/code/jwst-three-highz-broadline-lrd-agn/ha_velocity_profiles.csv", "x": "velocity_kms", "y": ["norm_flux"], "err": "norm_err", "by": "object"}
    mode: "scatter"
    x_label: "Rest-frame Hα velocity (km/s)"
    y_label: "Normalized continuum-subtracted Hα flux"
    series:
      - label: "COSMOS-7076-BLAGN-z6.76 (z=6.756)"
        style: points
        points:
          [[-2309, -0.0426, 0.0377], [-2203, -0.0046, 0.0318], [-2097, 0.0045, 0.036], [-1992, 0.056, 0.0349], [-1886, 0.0288, 0.0323], [-1780, 0.0987, 0.0341], [-1674, 0.0899, 0.037], [-1568, 0.1405, 0.0396],
           [-1463, 0.2223, 0.0441], [-1357, 0.1276, 0.0454], [-1251, 0.183, 0.0436], [-1145, 0.2808, 0.0421], [-1040, 0.2557, 0.0393], [-934, 0.2436, 0.0387], [-828, 0.307, 0.0416], [-722, 0.3964, 0.0449],
           [-617, 0.4402, 0.045], [-511, 0.496, 0.0466], [-405, 0.5692, 0.0451], [-299, 0.7101, 0.0496], [-194, 0.8053, 0.0503], [-88, 0.9191, 0.0525], [18, 1, 0.053], [124, 0.8256, 0.0505],
           [230, 0.7326, 0.0481], [335, 0.8143, 0.0522], [441, 0.6632, 0.0478], [547, 0.5697, 0.0465], [653, 0.5022, 0.0455], [758, 0.4611, 0.0519], [864, 0.348, 0.0473], [970, 0.3109, 0.0474],
           [1076, 0.3699, 0.0462], [1181, 0.2235, 0.0476], [1287, 0.2496, 0.0517], [1393, 0.2028, 0.0497], [1499, 0.197, 0.0503], [1604, 0.1119, 0.0474], [1710, 0.0792, 0.042], [1816, 0.1131, 0.0456],
           [1922, 0.0132, 0.0417], [2027, 0.0557, 0.043], [2133, 0.0302, 0.0432], [2239, 0.0719, 0.0461], [2345, 0.0713, 0.0466]]
      - label: "COSMOS-7076-BLAGN-z5.86 (z=5.864)"
        style: points
        points:
          [[-2383, -0.0253, 0.0438], [-2264, 0.0036, 0.0472], [-2145, 0.0738, 0.0659], [-2026, 0.0655, 0.0441], [-1907, 0.0246, 0.0446], [-1788, 0.0781, 0.0447], [-1668, 0.0377, 0.0403], [-1550, 0.0864, 0.0369],
           [-1430, 0.0661, 0.0381], [-1312, 0.0874, 0.0452], [-1192, 0.1666, 0.0533], [-1073, 0.1892, 0.0508], [-954, 0.2435, 0.0542], [-835, 0.2429, 0.0642], [-716, 0.1609, 0.0502], [-597, 0.3392, 0.0506],
           [-478, 0.3284, 0.0512], [-359, 0.425, 0.056], [-240, 0.4296, 0.0544], [-121, 0.8254, 0.0616], [-2, 1, 0.0685], [117, 0.8319, 0.0662], [236, 0.4989, 0.0595], [355, 0.3308, 0.0547],
           [474, 0.3933, 0.0561], [593, 0.3177, 0.0551], [712, 0.28, 0.0553], [831, 0.3017, 0.054], [950, 0.2155, 0.0446], [1069, 0.0873, 0.0465], [1188, 0.2575, 0.0474], [1307, 0.1582, 0.0519],
           [1426, 0.1015, 0.0523], [1545, 0.1294, 0.0553], [1664, 0.163, 0.0575], [1783, 0.1374, 0.0499], [1902, 0.0852, 0.048], [2021, 0.0215, 0.0356], [2140, 0.0025, 0.0423], [2259, -0.0084, 0.0478],
           [2378, 0.126, 0.0657]]
      - label: "VENUS-RXCJ0032-LRD-z5.24 (z=5.237)"
        style: points
        points:
          [[-2362, 0.0128, 0.0361], [-2231, 0.0426, 0.033], [-2100, 0.0455, 0.0347], [-1969, 0.0691, 0.0356], [-1837, 0.0054, 0.0334], [-1706, 0.0064, 0.032], [-1575, 0.0369, 0.0326], [-1444, 0.0703, 0.0346],
           [-1313, 0.0056, 0.0345], [-1182, 0.0441, 0.0355], [-1051, 0.1134, 0.0348], [-920, 0.1678, 0.0363], [-788, 0.1612, 0.037], [-657, 0.1626, 0.0379], [-526, 0.262, 0.0391], [-395, 0.4835, 0.0404],
           [-264, 0.7327, 0.0453], [-133, 0.8753, 0.0474], [-2, 0.9491, 0.0489], [129, 1, 0.0505], [260, 0.7061, 0.0453], [392, 0.4095, 0.0413], [523, 0.3086, 0.0429], [654, 0.2322, 0.041],
           [785, 0.1455, 0.0422], [916, 0.1277, 0.0372], [1047, 0.1483, 0.0465], [1178, 0.0859, 0.0412], [1309, 0.0259, 0.0432], [1440, 0.0195, 0.0391], [1572, 0.0268, 0.0384], [1703, 0.0671, 0.0393],
           [1834, 0.0196, 0.0395], [1965, -0.0179, 0.0392], [2096, -0.0308, 0.0421], [2227, -0.0093, 0.0352], [2358, -0.035, 0.0479]]
reproduce:
  command: "python3 -I findings/code/jwst-three-highz-broadline-lrd-agn/reproduce.py"
  data_inputs: "Public JWST/NIRSpec Level-3 F290LP;G395M and CLEAR;PRISM x1d/s2d spectra from MAST Cycle 4 programs GO-7076 (PI: H. Akins; obs jw07076-o013_s000175281 & jw07076-o003_s000844839) and GO-12581 VENUS (PI: S. Fujimoto; obs jw12581-o007_s000008809); public JWST/NIRCam imaging mosaics via DAWN JWST Archive (COSMOS-Web GO-1727, COSMOS-3D GO-5893, VENUS GO-6882)."
  files:
    - {path: findings/code/jwst-three-highz-broadline-lrd-agn/reproduce.py, label: "Offline pure-stdlib verifier for broad-line wing S/N and virial M_BH"}
    - {path: findings/code/jwst-three-highz-broadline-lrd-agn/catalog.csv, label: "Complete 3-object spectroscopic, broad-Hα, and NIRCam photometry catalog"}
    - {path: findings/code/jwst-three-highz-broadline-lrd-agn/ha_velocity_profiles.csv, label: "Continuum-subtracted G395M Hα velocity profiles for all 3 broad-line LRDs"}
    - {path: findings/code/jwst-three-highz-broadline-lrd-agn/results.json, label: "Machine-readable line fit and photometry summary"}
credit:
  observed_by: "NASA/ESA/CSA JWST/NIRSpec Cycle 4 Programs GO-7076 (EMBER, PI: H. Akins) and GO-12581 (VENUS, PI: S. Fujimoto); JWST/NIRCam COSMOS-Web (GO-1727), COSMOS-3D (GO-5893), and VENUS (GO-6882)"
  measured_by: "Kevin Gil (@kevingil)"
  found_by: "Kevin Gil (@kevingil)"
data:
  survey: "JWST/NIRSpec F290LP;G395M & CLEAR;PRISM (GO-7076, GO-12581) + JWST/NIRCam"
  release: "STScI MAST public Level-3 releases (2026-12-22, 2026-12-27, 2026-12-30)"
  usage_rules: "All JWST/MAST and DAWN JWST Archive (DJA) imaging/spectroscopic products are public open-access archives."
known_check:
  date: "2027-01-02"
  sources: ["SkyDex (all 4,557 findings, HEAD 7cc182996, PR #6604)", "DAWN JWST Archive NIRSpec v4.6 (99,478 spectra)", "NED (3 arcsec cone, 3C 273 control OK)", "arXiv / ADS literature search", "MAST historical NIRSpec L3 archive"]
  result: "0/3 objects appear in SkyDex (nearest 86.2–135.3 arcsec; VENUS-RXCJ0032-LRD-z5.24 is 90.9 arcsec from lensed-star-rxcj0032-hendrik and 1.6 arcmin from RXCJ0032-z9.19), DJA v4.6 (nearest >250 arcsec), arXiv, or prior Cycle 1–3 NIRSpec archives. NED returns 0 matches for VENUS-RXCJ0032-LRD-z5.24 and photometric-only misclassified catalog entries for COSMOS-7076-BLAGN-z6.76 ([PFF2025] 097998, sep=0.00 arcsec, z_phot=3) and COSMOS-7076-BLAGN-z5.86 ([PFF2025] 702840, sep=0.00 arcsec, z_phot=3; COSMOS 2014726, sep=0.04 arcsec, z_phot=5), establishing these as their first spectroscopic confirmations."
reported_to: "not yet"
---

## Plain-language summary

Using brand-new late-December 2026 James Webb Space Telescope medium-resolution spectra (`G395M`, $R \sim 1000$) paired with PRISM spectroscopy and NIRCam imaging, we confirm three previously unreported "Little Red Dot" supermassive black holes shining 790 million to 1.1 billion years after the Big Bang ($z = 5.24\text{--}6.76$). Each compact red point source exhibits fast-moving hydrogen gas (`Hα` widths of `1,575–2,346 km/s`) orbiting a $10^7\text{--}10^{7.8}\,M_\odot$ black hole—including one magnified behind the galaxy cluster `RXC J0032.1+1808` and two in COSMOS that rescue earlier $z_{\rm phot} = 3$ photometric misclassifications.

## Introduction

Compact, V-shaped "Little Red Dots" (LRDs) hosting broad Balmer-line active galactic nuclei (AGN) have transformed our picture of early supermassive black hole growth, yet high-resolution ($R \sim 1000$) spectroscopic confirmations near the `Hα` redshift ceiling ($z \approx 6.5\text{--}7.0$) and behind strong-lensing clusters remain sparse. Systematic screening of strictly post-DJA-v4.6 MAST Cycle 4 NIRSpec releases (`GO-7076` EMBER and `GO-12581` VENUS, released December 22–30, 2026) directly probes newly public broad-line AGN across blank and magnified fields.

## Methods

We streamed and scanned `1,983` non-background post-Oct-2026 `F290LP;G395M` (`2.87–5.27 μm`) and `3,864` post-DJA-v4.6 `CLEAR;PRISM` (`0.6–5.3 μm`) Level-3 `x1d.fits` spectra from MAST (`100%` fetch completion), applying empirical adjacent-pixel MAD noise scaling (`f_mad = 1.00–1.27`). Every broad-line candidate was subjected to an adversarial `[N II] λ6549,6585` (`1:2.94` doublet) comparison (Narrow `Hα` + `[N II]` vs Narrow + `[N II]` + Broad `Hα`), direct 2D `s2d.fits` trace and negative-nod verification, PRISM blueward Lyα-break verification, and multi-band DJA JWST/NIRCam aperture photometry (`D = 0.30″`) and PSF FWHM measurement. Self-vetting eliminated lower-redshift Paschen interlopers (`s000629668`) and confirmed that adjacent slitlet `s000844818` (`0.85″` from `COSMOS-7076-BLAGN-z5.86`) is an overlapping nod of the same bright LRD rather than a separate dual AGN.

## Results

All three LRDs show unambiguous symmetric broad `Hα` wings detected at `5–23σ` out to `±1,200–2,000 km/s`, decisively ruling out narrow `[N II]` blending (`[N II]/Hα -> 0.000`, `ΔBIC = +137.9` to `+598.7`), alongside multi-line confirmation (`[O III] 4959,5007` + `Hβ`) and unresolved V-shaped point-source NIRCam morphologies (`FWHM_F444W = 0.160″–0.169″`).

| Designation (PID, Rel.) | RA, Dec (deg) | $z_{\rm spec}$ (`G395M`) | Broad `Hα` FWHM$_{\rm int}$ | $\Delta\chi^2$ / $\Delta\mathrm{BIC}$ vs `[N II]` | Companion Lines | `F444W` (AB, FWHM) | $\log(M_{\rm BH}/M_\odot)$ |
|---|---|---:|---:|---:|---|---|---:|
| **`COSMOS-7076-BLAGN-z6.76`** (`7076`, Dec 30) | `150.154793, +2.071992` | `6.75584 ± 0.00061` | `2,184 ± 96 km/s` | `+612.8` / **`+598.7`** | `[O III] 5008` (`24.6σ`), `4960` (`10.4σ`, `2.93:1`), `Hβ` (`9.4σ`) | `25.99` (`0.160″`) | `7.79` |
| **`COSMOS-7076-BLAGN-z5.86`** (`7076`, Dec 27) | `149.917650, +2.400386` | `5.86369 ± 0.00029` | `2,346 ± 132 km/s` | `+185.0` / **`+168.5`** | `[O III] 5008` (`14.8σ`), `4960` (`3.7σ`) | `24.91` (`0.169″`) | `7.77` |
| **`VENUS-RXCJ0032-LRD-z5.24`** (`12581`, Dec 22) | `8.055424, +18.156210` | `5.23723 ± 0.00015` | `1,575 ± 147 km/s` | `+154.1` / **`+137.9`** | PRISM Broad `Hβ` (`6.2σ`), weak `[O III]` (`2.6σ`), `F410M +1.0 mag` `Hα` excess | `25.64` (`0.160″`) | `7.12 − 0.47\log_{10}\mu$ |

## Discussion

Single-epoch Reines & Volonteri (2013) virial black hole masses carry ~`0.4–0.5 dex` systematic uncertainty from BLR geometry, potential dust extinction of `Hα`, and (for `VENUS-RXCJ0032-LRD-z5.24`) the cluster magnification factor $\mu$ behind `RXC J0032.1+1808`, which will shift its intrinsic mass down by $0.47\log_{10}\mu$ once the VENUS DR1 parametric lens model is applied. Deep `G235H`/`G395H` ($R \sim 2700$) spectroscopy to test for narrow Balmer absorption troughs and MIRI `F770W–F2100W` rest-frame near-IR photometry to separate hot-dust torus emission from dense gas envelopes are the decisive next measurements.
