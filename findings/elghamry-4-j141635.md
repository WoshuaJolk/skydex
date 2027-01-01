---
superseded_by: elg-4-j141635
id: elghamry-4-j141635
name: ELG-4 (Gaia DR4 1227155036451758208)
short_description: Isolated 106 pc orange dwarf with a 183 K mid-IR excess (45σ W3) and a correlated 35% optical/IR
  wave
claim: Candidate isolated, NUV-quiet K/M dwarf at 105.9 pc (P_chance = 1 in 10.4 million within 0.5") hosting an
  unpublished 183 K mid-IR excess (f_IR = 1.76%, W3 = 44.9 sigma, W4 = 17.8 sigma) paired with a 35% multi-year
  semi-gray ZTF optical wave correlated with 10.4-year NEOWISE-R photometry (r = +0.81) and clean 115-channel NASA
  SPHEREx photosphere.
claim_type: new discovery
kind: debris-disk
moving: false
known_host: true
discoverer: '@pharaouk'
discovered_date: '2026-12-10'
viewer: data-plot
coords:
  ra_deg: 214.14846
  dec_deg: 13.99301
  epoch_mjd: 61045.0
identifiers:
- ELG-4
- Gaia DR4 1227155036451758208
- Gaia DR3 1227155036451758208
- WISEA J141635.61+135935.0
- ZTF18abdinfj
images:
  cutouts:
  - src: findings/assets/elghamry-4-j141635/cutout.webp
    label: Pan-STARRS1 Color (54" · N up, E left · isolated 105.9 pc K/M dwarf)
  - src: findings/assets/elghamry-4-j141635/allwise_w3.webp
    label: AllWISE W3 12 μm (54" · 44.9σ excess · W4 17.8σ)
  fov_arcsec: 54.0
  scale_label: 10" (~1,059 AU)
summary_rows:
- label: ir excess
  value: 183 K · f_IR = 1.76%
  dim: W3 44.9σ · W4 17.8σ · P_chance 1 in 10.4M
- label: optical/ir wave
  value: 35% ZTF wave (r = +0.81)
  dim: 1,470 ZTF pts Δm=0.332m tracking NEOWISE
- label: spherex dr1
  value: 115 ch · pure <5 μm star
  dim: Zero hot dust; excess strictly cool ~183 K
- label: host star
  value: d = 105.86 pc · RUWE 0.981
  dim: Teff 3,481 K · TESS 0.30% flat · 0 flares
- label: co-motion
  value: κ = 0.921 (NEOWISE W1/W2)
  dim: CatWISE (+30.4,-42.0) mas/yr · 0 DECam galaxies
viewer_data:
  export_pill: Clean 115-ch SPHEREx <5 μm · 44.9σ W3 / 17.8σ W4 cool 183 K excess
  plot:
    mode: spectrum
    x_label: Wavelength (μm)
    y_label: Flux Density F_ν (mJy)
    x_log: true
    x_min: 0.7
    x_max: 25.0
    y_min: 5.0
    y_max: 90.0
    legend_pos: top-right
    series:
    - label: 2MASS + AllWISE (W3=44.9σ, W4=17.8σ)
      color: '#f59e0b'
      style: line+points
      points:
      - - 1.235
        - 59.771
      - - 1.662
        - 71.236
      - - 2.159
        - 55.301
      - - 3.353
        - 29.889
      - - 4.603
        - 17.179
      - - 11.561
        - 9.219
      - - 22.088
        - 19.551
    - label: NASA SPHEREx DR1 (0.75–5.01 μm)
      color: '#34d399'
      style: points
      points:
      - - 0.7448
        - 30.412
      - - 0.7751
        - 33.568
      - - 0.7942
        - 32.876
      - - 0.8393
        - 35.964
      - - 0.8727
        - 38.194
      - - 0.9368
        - 44.139
      - - 0.9473
        - 46.731
      - - 1.0139
        - 52.384
      - - 1.0488
        - 48.818
      - - 1.0915
        - 55.531
      - - 1.0992
        - 54.681
      - - 1.1336
        - 54.258
      - - 1.1508
        - 54.647
      - - 1.1678
        - 55.606
      - - 1.2396
        - 61.634
      - - 1.2838
        - 61.512
      - - 1.3723
        - 66.113
      - - 1.4116
        - 68.347
      - - 1.5349
        - 78.972
      - - 1.5914
        - 76.95
      - - 1.6253
        - 79.336
      - - 1.736
        - 79.628
      - - 1.8092
        - 74.776
      - - 1.9399
        - 67.394
      - - 1.9628
        - 64.486
      - - 2.0965
        - 58.158
      - - 2.127
        - 68.49
      - - 2.2794
        - 60.931
      - - 2.3641
        - 51.632
      - - 2.5297
        - 48.654
      - - 2.5969
        - 46.675
      - - 2.7674
        - 43.137
      - - 2.895
        - 35.398
      - - 3.1433
        - 35.118
      - - 3.4068
        - 30.2
      - - 3.4502
        - 32.052
      - - 3.6901
        - 28.56
      - - 3.767
        - 27.942
      - - 3.8105
        - 28.788
      - - 3.8866
        - 26.943
      - - 3.8979
        - 27.521
      - - 3.991
        - 25.279
      - - 4.0439
        - 26.862
      - - 4.1439
        - 24.852
      - - 4.1518
        - 24.966
      - - 4.2601
        - 23.428
      - - 4.3149
        - 22.001
      - - 4.3764
        - 21.511
      - - 4.4721
        - 20.485
      - - 4.5114
        - 19.29
      - - 4.5607
        - 19.491
      - - 4.615
        - 18.988
      - - 4.6781
        - 18.539
      - - 4.7003
        - 18.425
      - - 4.7869
        - 17.933
      - - 4.8916
        - 19.332
      - - 4.9229
        - 17.685
      - - 5.0004
        - 16.744
reproduce:
  command: python3 findings/code/elghamry-4-j141635/verify_elg4.py
  files:
  - path: findings/code/elghamry-4-j141635/verify_elg4.py
    label: 100% offline verification & figure script
  - path: findings/code/elghamry-4-j141635/spherex_dr1_spectrum.csv
    label: 115-channel 2025-2026 NASA SPHEREx DR1 spectrum
  - path: findings/code/elghamry-4-j141635/neowise_visits.csv
    label: 22 NEOWISE-R semi-annual visit medians (2014-2024)
  - path: findings/code/elghamry-4-j141635/ztf_alerce_detections.csv
    label: 139 ALeRCE ZTF18abdinfj optical alerts (2018-2025)
  - path: findings/code/elghamry-4-j141635/summary.json
    label: Frozen archive metadata & literature audit
  repo: https://github.com/pharaouk/elg-discoveries
  data_inputs: Public ESA Gaia DR4, NASA AllWISE, NEOWISE-R, CatWISE2020, ZTF/ALeRCE (ZTF18abdinfj), TESS, Pan-STARRS1,
    DECam DR10, and NASA SPHEREx DR1.
credit:
  observed_by: ESA Gaia, NASA WISE/NEOWISE-R, ZTF, NASA TESS, Pan-STARRS1, DECam Legacy Surveys DR10, NASA SPHEREx
  measured_by: Farouk Elghamry
  found_by: Farouk Elghamry (@pharaouk)
data:
  survey: Gaia DR4 + AllWISE + NEOWISE-R + CatWISE2020 + ZTF/ALeRCE + TESS + PS1 + DECam DR10 + NASA SPHEREx DR1
  release: Gaia DR4 / AllWISE / NEOWISE-R / CatWISE2020 / SPHEREx DR1
  usage_rules: Public archive data; verification code MIT licensed.
known_check:
  date: '2026-12-10'
  sources:
  - SIMBAD
  - NED
  - AAVSO VSX
  - ALeRCE/ZTF
  - Gaia DR4 BH
  - Gaia DR3/DR4 NSS
  - Gaia DR4 Exoplanets
  - NASA Exoplanet Archive
  - OpenAlex
  - arXiv
  - Zenodo
  - Skydex
  - Cotten & Song 2016
  - McDonald et al. 2012
  - Patel et al. 2014
  - Suazo et al. 2024
  result: 0 matches in SIMBAD (30"), AAVSO VSX (20"), Gaia DR4 BH/NSS/Exoplanets, NASA Exoplanet Archive, OpenAlex,
    arXiv, Zenodo, Skydex, and VizieR IR-excess catalogs (verified with Beta Pic and VSX positive controls on 2026-12-10).
    Uncharacterized ZTF alert ZTF18abdinfj (139 alerts) and bare NED WISEA entry (*) exist with no prior IR-excess
    analysis.
reported_to: not yet
---

## Evidence
High-latitude (`b = +66.2°`) archival vetting across Gaia DR4, AllWISE, 10.44-year NEOWISE-R, ZTF/ALeRCE, TESS, DECam/Pan-STARRS1, and 115-channel 2025–2026 NASA SPHEREx DR1 identifies a rare cool (`183 K`) mid-IR excess paired with correlated multi-year optical/IR modulation on `Gaia DR4 1227155036451758208` (`WISEA J141635.61+135935.0`):
- **1-in-10.4-Million Empirical Chance Alignment:** An empirical 1-degree AllWISE cone contains only `5` sources with `W3 ≤ 8.89` and `W1 - W3 ≥ 1.2`, giving `P_chance = 9.65 × 10⁻⁸` (`1 in 10.37 million`) within `0.5"`, and both Pan-STARRS1 and DECam Legacy DR10 show `0` optical background galaxies anywhere inside `7.5"`.
- **Clean 115-Channel NASA SPHEREx DR1 Spectrum (`0.75–5.01 μm`):** Matches the stellar photosphere cleanly through `5.0 μm` (`F(W1) = 32.14 mJy`, `F(W2) = 19.41 mJy`), proving **zero hot dust** and locking the massive `W3` (`44.9σ`) and `W4` (`17.8σ`) excess strictly to a cool `~183 K` (`f_IR = 1.76%`, `R_eq ≈ 0.59 AU`) thermal component.
- **Correlated Multi-Year Optical & IR Wave (`r = +0.81`) vs. Quiet Short-Term TESS:** Across `1,470` ZTF DR24 epochs (`ZTF18abdinfj`), optical light modulates slowly by `Δm = 0.332 mag` (`35%`, color slope `Δg/Δr = 1.25`) tightly correlated with `22` semi-annual NEOWISE-R visits (`ΔW1 = 0.069m`, `ΔW2 = 0.072m`, Pearson `r = +0.81`), while TESS shows `0.30%` short-term flatness with `0` flares (ruling out a violently flaring pre-main-sequence T Tauri star).

## Measured
- **Gaia DR4 (`1227155036451758208`):** `ra = 214.14846°`, `dec = +13.99301°`, `d = 105.86 pc`, `G = 13.41`, `BP - RP = 1.85`, `RUWE = 0.981`, `RV = +0.49 km/s`, `(U, V, W) = (+21.1, +1.1, -8.8) km/s`, `Teff = 3,481 K`.
- **2MASS & AllWISE (`WISEA J141635.61+135935.0`):** `J = 11.065`, `H = 10.394`, `Ks = 10.203`, `W1 = 10.038 ± 0.023`, `W2 = 10.000 ± 0.020`, `W3 = 8.840 ± 0.024` (`44.9σ`), `W4 = 6.578 ± 0.061` (`17.8σ`), `cc_flags = 0000`, `ext_flg = 0`, `nb = 1`.
- **CatWISE2020 & NEOWISE-R:** `CatWISE pm = (+30.4 ± 3.5, -42.0 ± 3.9) mas/yr`; `306` NEOWISE-R epochs (`22` visits, `10.44 yr`, `κ = 0.921`, `ΔW1 = 0.069m`, `ΔW2 = 0.072m`).
- **NASA SPHEREx DR1 (MJD `60843–61247`):** `115` channels; `F(W1) = 32.14 mJy`, `F(W2) = 19.41 mJy`.

## Inferred
- **Two-Blackbody SED Fit:** `T_dust = 182.9 K`, `f_IR = L_IR / L_* = 1.76%` (`R_eq ≈ 0.59 AU` for `L_* ≈ 0.066 L_☉`).
- **Physical Interpretation:** Leading natural hypotheses are (a) an extreme cool debris ring / warped outer dust screen whose slow precession/density modulation drives the correlated `35%` semi-gray optical/IR wave, or (b) a rare optically invisible `< 1"` sub-mm dusty galaxy aligned by chance (`P_chance ~ 10⁻⁷`) behind a long-cycle variable K/M dwarf.

## Confidence
High (computed) for the `44.9σ W3 / 17.8σ W4` excess, zero optical background galaxies, clean `< 5 μm` SPHEREx photosphere, and correlated optical/IR wave. Because `W1/W2` is photospheric, sub-arcsecond `12 μm` or sub-mm imaging is required to definitively confirm that the `12–22 μm` flux is centered on the star rather than an optically dark sub-mm background galaxy.

## Left out
NEOWISE-R frames with `qual_frame = 0` or `saa_sep ≤ 5` and flagged SPHEREx pixels were excluded.

## Open questions
1. **JWST MIRI `F1280W` (`0.4"`) or ALMA Band 7 (`< 0.5"`):** Directly resolves whether the `183 K` emitter is centered on the `105.9 pc` star or offset on an optically invisible sub-mm galaxy.
2. **Optical Echelle Spectroscopy (`Li I 6708 Å`, `Hα`):** Pins down precise stellar age and chromospheric/magnetic cycle origin of the `35%` optical wave.

## Reproduce
Run `python3 findings/code/elghamry-4-j141635/verify_elg4.py` offline against the attached frozen archive CSVs. Full repository: `https://github.com/pharaouk/elg-discoveries`.

## Corrections
- 2026-12-10: Initial entry prepared by Farouk Elghamry.
- 2026-12-10: Updated display designation to `ELG-4`, discoverer handle formatting (`@pharaouk`), and companion repository URL (`https://github.com/pharaouk/elg-discoveries`).
