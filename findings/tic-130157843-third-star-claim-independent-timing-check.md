---
id: tic-130157843-third-star-claim-independent-timing-check
name: "TIC 130157843: an independent eclipse-timing check of a claimed third star, with ZTF filling the TESS gaps"
short_description: "Own TESS timings and ZTF 2019-2025 timings confirm the ~25-min eclipse-time swing claimed for TIC 130157843"
claim: "Williams (doi:10.5281/zenodo.25774252) reported that the eclipses of the 0.946-day pair TIC 130157843 (TYC 1924-413-1) run early and late by about 25 minutes and attributed this to a third star on a ~7.1-year, e ~0.6 orbit, using TESS and Gaia DR4. Checking the timing part independently: our own TESS full-frame timings agree with the author's to 0.22 min rms after a straight line. ZTF season timings from 2019 to 2025, which fill the up-to-two-year TESS gaps, follow the same swing: a steady clock gives chi2 = 72 for 19 ZTF timings against 13 for the orbit shape. An orbit with the author's period and eccentricity fitted to TESS alone predicts ZTF with chi2 = 19.9 for 19. A timing-only fit to TESS + ZTF gives P = 6.7 yr (95%: 5.6-13.7), e = 0.50 (0.37-0.90), half-amplitude 13.8 min. The Gaia DR4 part of the claim was not re-checked."
claim_type: link
uat:
  - Eclipsing binary stars
  - Trinary stars
kind: "independent check of a reported hierarchical triple star (eclipse timing)"
moving: false
discoverer: "Dimitrios Kapsoulis (@jimkaps), with Claude (Anthropic); third-star claim by Thomas Williams"
discovered_date: "2026-12-30"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Year"
    y_label: "Eclipses late against a 0.945834-day clock (min)"
    series:
      - label: "TESS, our timings (one per TESS orbit)"
        points: [[2026.04, 11.51], [2026.054, 11.1], [2019.996, 9.36], [2020.037, 8.93], [2021.867, -12.8], [2021.905, -12.7], [2021.94, -13.07], [2021.98, -13.64], [2022.994, -5.62], [2023.036, -5.17], [2023.809, 2.27], [2023.848, 1.9], [2023.881, 0.82], [2023.916, 0.73]]
      - label: "ZTF, one timing per season and field (g and r)"
        points: [[2019.011, 12.5], [2019.074, 10.0], [2020.081, 8.7], [2020.091, 7.7], [2019.969, 3.6], [2020.098, 18.6], [2021.015, -9.5], [2021.029, 0.4], [2021.018, -11.7], [2021.022, -4.0], [2021.014, -9.5], [2021.748, -19.5], [2021.81, -14.7], [2022.672, -20.1], [2023.066, -11.8], [2023.797, 1.3], [2023.759, 4.9], [2024.987, 11.1], [2024.868, 10.4]]
      - label: "Light-travel-time orbit fitted to TESS + ZTF"
        points: [[2018.905, 11.35], [2019.017, 11.53], [2019.129, 11.65], [2019.242, 11.68], [2019.354, 11.63], [2019.466, 11.49], [2019.579, 11.25], [2019.691, 10.9], [2019.803, 10.43], [2019.915, 9.82], [2020.028, 9.08], [2020.14, 8.17], [2020.252, 7.08], [2020.365, 5.79], [2020.477, 4.29], [2020.589, 2.55], [2020.701, 0.58], [2020.814, -1.61], [2020.926, -3.96], [2021.038, -6.32], [2021.151, -8.53], [2021.263, -10.38], [2021.375, -11.78], [2021.487, -12.72], [2021.6, -13.24], [2021.712, -13.42], [2021.824, -13.33], [2021.936, -13.03], [2022.049, -12.57], [2022.161, -11.98], [2022.273, -11.3], [2022.386, -10.54], [2022.498, -9.72], [2022.61, -8.85], [2022.722, -7.96], [2022.835, -7.04], [2022.947, -6.11], [2023.059, -5.16], [2023.172, -4.21], [2023.284, -3.27], [2023.396, -2.33], [2023.508, -1.4], [2023.621, -0.48], [2023.733, 0.43], [2023.845, 1.31], [2023.958, 2.18], [2024.07, 3.02], [2024.182, 3.84], [2024.294, 4.63], [2024.407, 5.39], [2024.519, 6.11], [2024.631, 6.8], [2024.744, 7.46], [2024.856, 8.07], [2024.968, 8.64], [2025.08, 9.17], [2025.193, 9.65], [2025.305, 10.07], [2025.417, 10.44], [2025.53, 10.75], [2025.642, 11.0], [2025.754, 11.18], [2025.866, 11.29], [2025.979, 11.32], [2026.091, 11.26], [2026.203, 11.11], [2026.316, 10.87], [2026.428, 10.51], [2026.54, 10.03], [2026.652, 9.42], [2026.765, 8.66], [2026.877, 7.74], [2026.989, 6.65], [2027.101, 5.35], [2027.214, 3.83], [2027.326, 2.08], [2027.438, 0.09], [2027.551, -2.11], [2027.663, -4.47], [2027.775, -6.83], [2027.887, -9.01], [2028.0, -10.84], [2028.112, -12.21], [2028.224, -13.12], [2028.337, -13.62], [2028.449, -13.78], [2028.561, -13.68], [2028.673, -13.37], [2028.786, -12.9], [2028.898, -12.3]]
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 117.148084
  dec_deg: 29.685744
  epoch_mjd: null
identifiers: ["TIC 130157843", "TYC 1924-413-1", "Gaia DR3 878929327296144896", "2MASS J07483554+2941086", "doi:10.5281/zenodo.25774252", "doi:10.5281/zenodo.25793385"]
summary_rows:
  - label: "Eclipsing pair"
    value: "0.945834 d, depths about 11% and 3% (author); V = 12.4"
  - label: "TESS timings, author minus ours"
    value: "0.22 min rms after a straight line (13 timings); Sector 47 is off the detector"
  - label: "ZTF timings, 2019-2025"
    value: "19 season-field timings; steady clock chi2 72, orbit chi2 13"
  - label: "Out-of-sample test"
    value: "orbit with the author's P = 7.1 yr, e = 0.6 fitted to TESS only predicts ZTF with chi2 19.9 / 19"
  - label: "Timing-only orbit (TESS + ZTF)"
    value: "P 6.7 yr (5.6-13.7), e 0.50 (0.37-0.90), half-amplitude 13.8 min; author 7.1 yr (6.7-7.7), e ~0.6"
  - label: "Forecast, Jan 2027 to Oct 2028"
    value: "eclipses 19.5 min earlier (95%: 25 earlier to 9 later); author about 24 min earlier (10-28)"
reproduce:
  command: "cd findings/code/tic-130157843-third-star-claim-independent-timing-check && python3 tim130.py <cutouts> <out> 2.0 && python3 ztf130.py <ztf.csv> <out>/tim130_r2.0.json <out> && python3 fit130.py <out> && python3 ztfonly130.py <out>"
  files:
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/README.txt
      label: "Which data are needed, and how to run"
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/timings130.csv
      label: "All our TESS and ZTF eclipse timings"
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/tim130.py
      label: "TESS timings from TESScut cutouts"
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/score4.py
      label: "Cutout photometry function used by tim130.py"
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/ztf130.py
      label: "ZTF timings from the IRSA light curve"
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/fit130.py
      label: "Light-travel-time orbit fit"
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/ztfonly130.py
      label: "ZTF-only and out-of-sample tests"
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/fig130.py
      label: "Figure and timing table"
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/fit130.json
      label: "Orbit-fit results"
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/ztfonly130.json
      label: "Test results"
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/tim130_r2.0.json
      label: "TESS timing results and template"
    - path: findings/code/tic-130157843-third-star-claim-independent-timing-check/ztf130.json
      label: "ZTF timing results"
  repo: "https://doi.org/10.5281/zenodo.25793385"
  data_inputs: "TESScut full-frame-image cutouts (Sectors 20, 45, 46, 47, 60, 71, 72, 1751); ZTF light curves from NASA/IPAC IRSA (catflags = 0); the author's eclipse_times.csv from doi:10.5281/zenodo.25774252 for the comparison"
credit:
  observed_by: "NASA TESS; Zwicky Transient Facility"
  measured_by: "Claude (Anthropic) for Dimitrios Kapsoulis"
  found_by: "Thomas Williams reported the eclipse-timing swing and the third star (doi:10.5281/zenodo.25774252); this entry is the independent check"
---

## Evidence
- TESS: 11x11 TESScut cutouts, 2-pixel aperture, median background, 1-day running-median detrend with eclipses masked, and an empirical folded template iterated four times. Primary and secondary eclipses are timed separately and agree to about 1 min (2 min at most), so the shift is not from starspots.
- ZTF: times converted to BJD_TDB for Palomar; the TESS template is slid per season and field with a free depth, so band differences do not matter. One set (ZTF r, 2019) was dropped: its depth came out negative and its timing sat at the edge of the search range.
- The ZTF seasons cover the whole cycle that TESS samples only in a few places: late in 2019, early in 2021-22, late again by 2024-25.

## Caveats
- Only the timing claim is checked. That the third star is the bright star, and its mass, rest on the author's Gaia DR4 analysis, which was not repeated.
- ZTF timings are coarse (2-4 min formal errors plus 4.7 min extra scatter) because the star is near ZTF's bright limit; a few seasons sit 6-12 min off the curve.
- Without Gaia, the timings alone allow periods up to about 14 yr, so this forecast range is wider than the author's and does not exclude a steady clock in 2027-28. The model ignores the third star's direct pull on the pair.
