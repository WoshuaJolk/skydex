---
superseded_by: elg-5-j120432
id: elghamry-5-j120432
name: ELG-5 (Gaia DR4 1692783985883621376)
short_description: 5-Gyr-old M1V dwarf (51 d spin) with a rock-steady 180 K mid-IR excess and zero hot dust in SPHEREx
claim: Candidate ~5-Gyr-old isolated M1V dwarf at 133.6 pc (P_rot = 51.34 d, V = -36.7 km/s, 0.44% W1 stability
  over 9.4 yr) hosting an unpublished 180 K mid-IR excess (f_IR = 1.18%, W3 = 24.3 sigma, W4 = 7.1 sigma) with 111-channel
  NASA SPHEREx DR1 ruling out hot dust and 3.3 um PAH (-7.0 sigma).
claim_type: new discovery
kind: debris-disk
moving: false
known_host: true
discoverer: '@pharaouk'
discovered_date: '2026-12-10'
viewer: data-plot
coords:
  ra_deg: 181.13412
  dec_deg: 76.55131
  epoch_mjd: 61147.0
identifiers:
- ELG-5
- Gaia DR4 1692783985883621376
- Gaia DR3 1692783985883621376
- WISEA J120432.28+763304.8
images:
  cutouts:
  - src: findings/assets/elghamry-5-j120432/cutout.webp
    label: Pan-STARRS1 Color (54" · N up, E left · isolated 133.6 pc M1V dwarf)
  - src: findings/assets/elghamry-5-j120432/allwise_w3.webp
    label: AllWISE W3 12 μm (54" · 24.3σ excess · W4 7.1σ)
  fov_arcsec: 54.0
  scale_label: 10" (~1,336 AU)
summary_rows:
- label: ir excess
  value: 180 K · f_IR = 1.18%
  dim: W3 24.3σ · W4 7.1σ · P_chance 1 in 670k
- label: age / spin
  value: P_rot = 51.34 d (~5 Gyr)
  dim: V = −36.7 km/s · RV −27.9 km/s · RUWE 1.066
- label: stability
  value: σ_W1 = 0.0048m (0.44%!)
  dim: 514 NEOWISE epochs (9.42 yr) · ZTF MAD 0.015m
- label: spherex dr1
  value: 111 ch · PAH −7.0σ
  dim: Pure 3,233 K photosphere <5 μm; 0 hot dust
- label: host star
  value: M1V · d = 133.61 pc
  dim: b = +40.3° · radio/X-ray-quiet · 0 DECam gals
viewer_data:
  export_pill: ~5-Gyr M1V (0.44% steady) · 111-ch SPHEREx cold & PAH-free · 180 K excess
  plot:
    mode: spectrum
    x_label: Wavelength (μm)
    y_label: Flux Density F_ν (mJy)
    x_log: true
    x_min: 0.7
    x_max: 25.0
    y_min: 2.0
    y_max: 45.0
    legend_pos: top-right
    series:
    - label: 2MASS + AllWISE (W3=24.3σ, W4=7.1σ)
      color: '#f59e0b'
      style: line+points
      points:
      - - 1.235
        - 23.49
      - - 1.662
        - 27.409
      - - 2.159
        - 21.814
      - - 3.353
        - 11.385
      - - 4.603
        - 6.902
      - - 11.561
        - 2.891
      - - 22.088
        - 4.733
    - label: NASA SPHEREx DR1 (0.75–5.01 μm)
      color: '#34d399'
      style: points
      points:
      - - 0.7454
        - 11.015
      - - 0.7945
        - 12.145
      - - 0.8071
        - 13.777
      - - 0.9002
        - 17.031
      - - 0.9299
        - 18.525
      - - 0.9667
        - 19.314
      - - 1.0132
        - 20.623
      - - 1.0591
        - 19.849
      - - 1.0712
        - 22.923
      - - 1.1103
        - 23.257
      - - 1.209
        - 24.092
      - - 1.2314
        - 25.462
      - - 1.2377
        - 25.069
      - - 1.356
        - 26.309
      - - 1.4186
        - 26.872
      - - 1.4873
        - 27.679
      - - 1.5236
        - 28.989
      - - 1.6324
        - 30.235
      - - 1.6975
        - 29.671
      - - 1.7765
        - 27.414
      - - 1.844
        - 25.635
      - - 1.8865
        - 25.694
      - - 2.0104
        - 24.356
      - - 2.0415
        - 23.811
      - - 2.2044
        - 24.023
      - - 2.3735
        - 20.278
      - - 2.3955
        - 19.892
      - - 2.5056
        - 17.118
      - - 2.618
        - 16.542
      - - 2.7675
        - 15.213
      - - 3.0819
        - 13.124
      - - 3.1158
        - 12.923
      - - 3.2576
        - 12.244
      - - 3.3792
        - 12.498
      - - 3.5507
        - 13.165
      - - 3.6608
        - 12.075
      - - 3.812
        - 11.579
      - - 3.9298
        - 11.112
      - - 3.9654
        - 10.925
      - - 3.9849
        - 11.021
      - - 4.0548
        - 10.459
      - - 4.1222
        - 10.216
      - - 4.137
        - 10.139
      - - 4.1951
        - 10.026
      - - 4.2745
        - 9.664
      - - 4.3036
        - 9.181
      - - 4.3577
        - 8.778
      - - 4.4882
        - 7.399
      - - 4.5376
        - 7.66
      - - 4.6159
        - 7.796
      - - 4.6242
        - 7.347
      - - 4.7271
        - 7.688
      - - 4.7764
        - 7.724
      - - 4.8576
        - 6.905
      - - 4.9372
        - 6.891
      - - 4.9889
        - 6.835
reproduce:
  command: python3 findings/code/elghamry-5-j120432/verify_elg5.py
  files:
  - path: findings/code/elghamry-5-j120432/verify_elg5.py
    label: 100% offline verification & figure script
  - path: findings/code/elghamry-5-j120432/spherex_dr1_spectrum.csv
    label: 111-channel 2025-2026 NASA SPHEREx DR1 spectrum
  - path: findings/code/elghamry-5-j120432/neowise_visits.csv
    label: 20 NEOWISE-R visits (514 epochs, 0.44% RMS steady)
  - path: findings/code/elghamry-5-j120432/ztf_seasonal.csv
    label: ZTF DR24 optical photometry
  - path: findings/code/elghamry-5-j120432/summary.json
    label: Frozen archive metadata & literature audit
  repo: https://github.com/pharaouk/elg-discoveries
  data_inputs: Public ESA Gaia DR4, NASA AllWISE, NEOWISE-R, CatWISE2020, ZTF DR24, Pan-STARRS1, DECam DR10, and
    NASA SPHEREx DR1.
credit:
  observed_by: ESA Gaia, NASA WISE/NEOWISE-R, ZTF, Pan-STARRS1, DECam Legacy Surveys DR10, NASA SPHEREx
  measured_by: Farouk Elghamry
  found_by: Farouk Elghamry (@pharaouk)
data:
  survey: Gaia DR4 + AllWISE + NEOWISE-R + CatWISE2020 + ZTF DR24 + PS1 + DECam DR10 + NASA SPHEREx DR1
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
  result: 0 matches in SIMBAD (30"), AAVSO VSX (20"), ALeRCE/ZTF (15"), Gaia DR4 BH/NSS/Exoplanets, NASA Exoplanet
    Archive, OpenAlex, arXiv, Zenodo, Skydex, and VizieR IR-excess catalogs (verified with Beta Pic and VSX positive
    controls on 2026-12-10). NED auto-ingests the bare WISEA source as Extragalactic without parallax.
reported_to: not yet
---

## Evidence
High-latitude (`b = +40.25°`) multi-archive vetting identifies **`ELG-5` (`Gaia DR4 1692783985883621376` / `WISEA J120432.28+763304.8`)** as a rare, genuinely mature (`~5 Gyr`) M1V dwarf exhibiting a strong, cool (`180 K`) mid-IR excess with no optical background galaxy in Pan-STARRS1 or DECam DR10:
- **Unmistakably Mature Host (`~5 Gyr`):** Gaia DR4 rotation modulation measures a slow `P_rot = 51.34 d` spin period paired with mature disk 3D kinematics `(U, V, W) = (-6.6, -36.7, -13.0) km/s` (`RV = -27.91 km/s`) and single-star astrometry (`RUWE = 1.066`), ruling out young `< 100 Myr` primordial or Peter Pan disks.
- **Extraordinary 9.42-Year Stability:** Across `514` clean NEOWISE-R exposures (`20` visits, `2014–2024`), `W1` holds steady to `σ_W1 = 0.0048 mag` (`0.44%` RMS!) and `W2` to `σ_W2 = 0.0111 mag`, while `ZTF zr` shows `MAD = 0.0145 mag`—ruling out eruptive variables or variable AGN flares.
- **111-Channel 2025–2026 NASA SPHEREx DR1 Confirmation:** Matches a clean `3,233 K` M1V photosphere across `0.75–5.01 μm` with **zero `3.29 μm` PAH (`-7.01σ`)** and zero hot dust, cleanly isolating the `24.3σ W3` and `7.1σ W4` excess to a `~180 K` (`f_IR = 1.18%`, `R_eq ≈ 0.45 AU`) cool component.

## Measured
- **Gaia DR4 (`1692783985883621376`):** `ra = 181.13412°`, `dec = +76.55131°`, `d = 133.61 pc`, `G = 14.75`, `BP - RP = 2.40`, `RUWE = 1.066`, `RV = -27.91 km/s`, `P_rot = 51.34 d`, `Teff = 3,233 K`.
- **2MASS & AllWISE (`WISEA J120432.28+763304.8`):** `J = 12.079`, `H = 11.431`, `Ks = 11.213`, `W1 = 11.086 ± 0.023`, `W2 = 10.990 ± 0.021`, `W3 = 10.099 ± 0.045` (`24.3σ`), `W4 = 8.118 ± 0.153` (`7.1σ`), `cc_flags = 0000`, `ext_flg = 0`, `nb = 1`.
- **CatWISE2020 & NEOWISE-R:** `CatWISE pm = (-56.1 ± 3.3, -23.4 ± 3.7) mas/yr`; `514` NEOWISE-R epochs (`20` visits, `9.42 yr`, `σ_W1 = 0.0048m`, `σ_W2 = 0.0111m`, `κ = 0.908`).
- **NASA SPHEREx DR1 (MJD `60953–61342`):** `111` channels; `F(W1) = 12.647 mJy`, `F(W2) = 7.724 mJy`, `3.29 μm` PAH = `-7.01σ`.

## Inferred
- **Two-Blackbody SED Fit:** `T_dust = 179.8 K`, `f_IR = L_IR / L_* = 1.18%` (`R_eq ≈ 0.45 AU` for `L_* ≈ 0.036 L_☉`).
- **Chance Alignment Probability:** `77` comparably bright red AllWISE sources within `1°` give `P_chance = 1.49 × 10⁻⁶` (`1 in 670,000`) within `0.5"`.
- **Physical Interpretation:** Leading natural hypotheses are (a) an optically invisible `< 1"` sub-mm dusty galaxy (DOG) aligned directly behind the star (which would not perturb the photospheric `W1/W2` co-motion), or (b) an extraordinarily long-lived or recently replenished cold `~180 K` debris belt / candidate cool thermal megastructure around a `~5 Gyr` M1V star.

## Confidence
High (computed) for the host star's `~5 Gyr` age, `0.44%` stability, `24.3σ W3 / 7.1σ W4` detection, and clean `< 5 μm` SPHEREx photosphere. Because the excess appears only at `12–22 μm`, sub-arcsecond MIR/sub-mm imaging is essential to rule out an optically dark background sub-mm galaxy.

## Left out
NEOWISE-R frames with `qual_frame = 0` or `saa_sep ≤ 5` and flagged SPHEREx pixels were excluded.

## Open questions
1. **JWST MIRI `F1280W` (`0.4"`) or NOEMA `1.3 mm` (`< 0.5"`, northern circumpolar target at `Dec = +76.6°`):** Decisive test distinguishing a bound `180 K` circumstellar source from an optically dark background sub-mm galaxy.

## Reproduce
Run `python3 findings/code/elghamry-5-j120432/verify_elg5.py` offline against the attached frozen archive CSVs. Full repository: `https://github.com/pharaouk/elg-discoveries`.

## Corrections
- 2026-12-10: Initial entry prepared by Farouk Elghamry.
- 2026-12-10: Updated display designation to `ELG-5`, discoverer handle formatting (`@pharaouk`), and companion repository URL (`https://github.com/pharaouk/elg-discoveries`).
