---
id: gaia-dr4-vari-unsupervised-three-pceb-binaries
name: "Two Uncatalogued PCEBs and One Newly Classified sdB+dM Binary from Gaia DR4 VariUnsupervised"
batch_count: 3
short_description: "Two uncatalogued PCEBs (led by an eclipsing 122.3-min WD+dM) plus first sdB+dM ID of Chen+2020 ZTFJ1944+4628"
claim: "A DPAC-label-free 18-dimensional latent cascade over Gaia DR4 VariUnsupervised paired with ZTF DR22–24 and OBMT bit-12-masked Gaia DR4 EpochPhotometry identifies three DPAC-missed short-period post-common-envelope reflection binaries omitted from all Gaia DR4 supervised variability and eclipsing-binary tables: two previously uncatalogued systems—flagship Gaia DR4 3040933293356229632 (deeply/totally eclipsing 122.316-minute low-mass WD/ELM+dM binary with 3 monotonic ingress detections at -2.42/-2.05/-1.36 min to +0.41/+0.84/+1.36 mag, a 3.95-minute mid-eclipse blackout at binomial p = 5.12e-6, Ar/Ag = 2.02, and a 3.4-sigma Pan-STARRS i-z red excess) and Gaia DR4 2097256346236580352 (286.278-minute sdB+dM binary, Ar/Ag = 1.41, 8/8 ZTF seasons)—plus the first physical sdB+dM reflection-binary identification and Gaia DR4 confirmation of unclassified Chen et al. (2020) ZTF suspected variable ZTFJ194427.45+462805.1 (Gaia DR4 2080424060168464256, 632.990 min / 10.550 hr, Ar/Ag = 2.11)."
claim_type: new discovery
status: candidate
kind: binary-star
hunt: ellipsoidal-compact-companions
moving: false
known_host: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-29"
reported_to: "not yet"
uat:
  - "Close binary stars"
  - "Common envelope binary stars"
  - "White dwarf stars"
  - "B subdwarf stars"
  - "Eclipsing binary stars"
credit:
  observed_by: "ESA Gaia Mission (DR4 VariUnsupervised, EpochPhotometry, GaiaSource) and Zwicky Transient Facility (DR22–24)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
data:
  survey: "ESA Gaia DR4 and ZTF DR22–24"
  release: "Gaia DR4 (VariUnsupervised, EpochPhotometry, GaiaSource) and ZTF DR22–24 g/r photometry"
  usage_rules: "Public archival data (ESA Gaia Archive and IPAC IRSA ZTF); all derived proof tables and figures freely redistributable."
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  figure: "findings/assets/gaia-dr4-vari-unsupervised-three-pceb-binaries/figure.webp"
  figure_caption: "Phase-folded Gaia DR4/ZTF light curves and 3-yr eclipse ingress proof for 3 DPAC-missed short-period PCEBs."
coords:
  ra_deg: 116.606934
  dec_deg: -9.358310
  epoch_mjd: null
identifiers:
  - "Gaia DR4 3040933293356229632"
  - "TIC 751094589"
  - "Gaia DR4 2097256346236580352"
  - "SDSS J185307.54+390543.4"
  - "Gaia DR4 2080424060168464256"
  - "ZTFJ194427.45+462805.1"
  - "TIC 1881658714"
summary_rows:
  - label: "Lead uncatalogued PCEB"
    value: "Gaia DR4 3040933293356229632 · P = 122.316 min (2.039 hr)"
    dim: "3 ingress pts (+0.41/+0.84/+1.36 mag) · 3.95-min blackout (p = 5.1e-6) · Ar/Ag = 2.02"
  - label: "Novel & newly ID'd sdB+dM"
    value: "2097256346236580352 (4.771 hr, novel) & 2080424060168464256 (10.550 hr)"
    dim: "2080424060168464256 = first physical sdB+dM ID of Chen+2020 ZTFJ194427.45+462805.1"
  - label: "DPAC blind spot"
    value: "186/1,284 (14.5%) known blue binaries/pulsators missed in VU"
    dim: "All 3 absent from VariEclipsingBinary, VariShortTimescale, VariCompactCompanion & VCR"
  - label: "Null calibration"
    value: "FPR = 4.18% (12/287) @5% · 0.70% (2/287) @1%"
    dim: "OOF ROC-AUC = 0.937 (zero DPAC labels) · 5 DPAC-missed blind rediscoveries validated"
known_check:
  date: "2026-12-29"
  sources:
    - "Live CfA Sesame SIMBAD (WD?, HS?, HS?; zero binary/variability types)"
    - "Chen et al. (2020, ApJS 249, 18, VizieR J/ApJS/249/18/table3) ZTF suspected variables"
    - "AAVSO VSX, Montreal White Dwarf Database, Gentile Fusillo+2021, Geier+2020/Culpan+2022, Pelisoli (2018)"
    - "Live CfA VizieR J/* paper tables, Zenodo, arXiv, and live Skydex"
  result: "Gaia DR4 3040933293356229632 (static WD? WDJ074625.67-092129.78 in Gentile Fusillo+2021 & Culpan+2022) and Gaia DR4 2097256346236580352 (static HS? SDSS J185307.54+390543.4 in Girven+2011, Culpan+2022 & Wu+2025) have zero prior variability, orbital period, or binary detections across live CfA Sesame SIMBAD, VizieR, VSX, Zenodo, arXiv, and Skydex. Gaia DR4 2080424060168464256 (static HS? / WDJ194427.46+462805.22) matches Chen et al. (2020, J/ApJS/249/18/table3, 0.10 arcsec) unclassified ZTF suspected variable ZTFJ194427.45+462805.1 at the exact 0.43959/0.43962 d (10.550 hr, log FAP-r = -16.51) period; we provide its first physical sdB+dM reflection-binary identification and independent Gaia DR4 confirmation. All three are absent from Gaia DR4 VariEclipsingBinary, VariShortTimescale, VariCompactCompanion, and VariClassifierResult best-class outputs."
reproduce:
  command: "python3 -I findings/code/gaia-dr4-vari-unsupervised-three-pceb-binaries/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-vari-unsupervised-three-pceb-binaries/reproduce.py"
      label: "Offline Python 3 stdlib verifier (SHA-256 checks, Gaia DR4 G refits, eclipse blackout p-value, and calibration assertions)"
    - path: "findings/code/gaia-dr4-vari-unsupervised-three-pceb-binaries/confirmed_pceb_binaries.csv"
      label: "Frozen ephemeris, dual-parallax CMD, reflection-gradient, and bidirectional transfer table (N = 3)"
    - path: "findings/code/gaia-dr4-vari-unsupervised-three-pceb-binaries/gaia_dr4_epoch_phot_3pceb.csv"
      label: "OBMT bit-12-masked Gaia DR4 G-band epoch photometry for the three confirmed binaries"
    - path: "findings/code/gaia-dr4-vari-unsupervised-three-pceb-binaries/ztf_3040933293356229632_eclipse_proof.csv"
      label: "Clean catflags=0 ZTF g/r detections and OOT-subtracted eclipse residuals for Gaia DR4 3040933293356229632 (N = 478)"
    - path: "findings/code/gaia-dr4-vari-unsupervised-three-pceb-binaries/manifest.json"
      label: "SHA-256 digests, DPAC blind-spot audit, and negative-control calibration summary"
---

## What was found

Auditing `1,589` known blue sub-luminous ultracompact binaries and hot-subdwarf/white-dwarf pulsators in Gaia DR4 reveals that `186/1,284` (`14.5%`) present in Gaia DR4's 18-dimensional `VariUnsupervised` manifold are omitted from all targeted DPAC variability tables (`VariEclipsingBinary`, `VariShortTimescale`, `VariCompactCompanion`, and targeted `VariClassifierResult` classes). Taking the union lifts recall `1.16×` (`1,184 → 1,370`).

Ranking `23,995` DPAC-missed blue sub-luminous stars (`M_G > 2.5`, `BP − RP < 0.55`, `ϖ/σ_ϖ > 5`) with a DPAC-label-free 18D latent cascade (`VADE_FAINT` 5-fold OOF `ROC-AUC = 0.9371`; held-out negative controls `N = 287`: `FPR = 4.18%` at 5% threshold, `0.70%` at 1%) and cross-matching the top 60 candidates against ZTF DR22–24 and OBMT bit-12-masked (`transit_acq_flags & 4096 = 0`) Gaia DR4 `EpochPhotometry` yields **eight cross-survey-confirmed short-period binaries**: five blind rediscoveries of DPAC-missed known systems (`26.48–514.23 min`), **two newly discovered uncatalogued post-common-envelope reflection binaries**, and the **first physical `sdB+dM` reflection-binary identification** of an unclassified Chen et al. (2020) ZTF suspected variable:

1. **`Gaia DR4 3040933293356229632` (`TIC 751094589`, flagship uncatalogued discovery)** — A deeply/totally eclipsing low-mass white-dwarf (or ELM WD) + M-dwarf/brown-dwarf PCEB right at the lower edge of the cataclysmic-variable period gap: `P = 122.31634 min` (`2.038606 hr`, `G = 19.04`, `BP − RP = −0.154`, `M_G = 9.03 ± 0.40` raw / `9.13 ± 0.38` parallax-bias-corrected at `tentative_parallax_bias = −0.0462 mas`, Gentile Fusillo+2021 `T_eff = 20,249 K`, `log g = 6.74`, `M = 0.243 M_☉`). Out of eclipse it displays a large irradiated reflection wave (`A_g = 0.085`, `A_r = 0.171`, `A_G = 0.120 mag`, `N_Gaia = 66`, `A_r/A_g = 2.02 ± 0.20`, Pan-STARRS1 `i − z = +0.245 ± 0.073`, `3.4σ` red excess). Precisely at inferior conjunction (`φ = 0.00`), the only three `catflags = 0` ZTF detections with `> +0.35 mag` residual—collected across three separate nights spanning four years (`MJD 58559, 59923, 60043`)—fall monotonically along ingress (`−2.42 min`: `+0.41 mag`, `5.0σ`; `−2.05 min`: `+0.84 mag`, `7.7σ`; `−1.36 min`: `+1.36 mag`, `7.3σ`), followed by a `3.95-min` mid-eclipse blackout (`−1.36` to `+2.58 min`; `3/478` detections vs `19.1` expected in `|φ| ≤ 0.02`, exact binomial `p = 5.12×10⁻⁶`). Zero Gaia neighbors sit within `12.5″` (`RUWE = 0.967`).
2. **`Gaia DR4 2097256346236580352` (`SDSS J185307.54+390543.4`, uncatalogued discovery)** — Novel `sdB + dM` reflection binary at `P = 286.2775 min` (`4.771292 hr`, `G = 17.13`, `M_G = 3.86` raw / `4.35` bias-corrected, `N_Gaia = 90`), coherent across `8/8` ZTF seasons (`2018–2025`), with a `5.1σ` redward reflection gradient (`A_r/A_g = 1.41 ± 0.08`, `A_RP/A_BP = 1.22`), zero-free-timing phase offset `Δφ = +0.0017 cyc`, and zero neighbors within `5″` (`RUWE = 0.965`).
3. **`Gaia DR4 2080424060168464256` (`ZTFJ194427.45+462805.1`, first physical `sdB+dM` ID)** — Previously listed as an unclassified ZTF suspected variable in Chen et al. (2020, ApJS 249, 18, Table 3; `P = 0.43959/0.43962 d`, `log FAP_r = −16.51`). We establish its physical nature as a `P = 632.9904 min` (`10.549839 hr`) `sdB + dM` reflection binary (`G = 17.04`, `M_G = 4.89` raw / `5.19` bias-corrected, `N_Gaia = 85`, `8/8` ZTF seasons, `N_ZTF = 2,765`), confirmed independently in Gaia DR4 (`Δφ = −0.0065 cyc`, `RUWE = 0.994`) with `A_r/A_g = 2.11 ± 0.15` (`>7σ`) and `A_RP/A_BP = 3.38`.

## Measured

| Gaia DR4 ID (Status) | `G` / `M_G` (corr) | `P` (min / hr) | `A_r / A_g` | `ZTF→Gaia` `Δχ²` (`p`) | `Gaia→ZTF` `Δχ²` (`p`) | `Δφ` (cyc) | `N_Gaia` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `3040933293356229632` (Novel) | `19.04` / `9.03` (`9.13`) | `122.316` / `2.039` | `2.02 ± 0.20` | `1083.0` (`3.0e-9`) | `813.3` (`5.2e-49`) | `+0.0026` | `66` |
| `2097256346236580352` (Novel) | `17.13` / `3.86` (`4.35`) | `286.278` / `4.771` | `1.41 ± 0.08` | `1267.5` (`1.8e-44`) | `1619.3` (`2.1e-210`) | `+0.0017` | `90` |
| `2080424060168464256` (Chen+20 ID) | `17.04` / `4.89` (`5.19`) | `632.990` / `10.550` | `2.11 ± 0.15` | `839.3` (`6.0e-29`) | `1350.0` (`6.7e-231`) | `−0.0065` | `85` |

## Confidence & Left out

**Confidence:** High. All three binaries pass bidirectional zero-free-timing transfer, `2P` ellipsoidal rejection (`ΔBIC = +22.5` to `+29.5`), redward ZTF `A_r/A_g` reflection gradients, crowding audits, and `OBMT 2228–2243` bit-12 masking (`0` dropped transits). At faint `G = 19.04`, Gaia `RP` on `3040933293356229632` carries large photometric uncertainty (`A_RP/A_g = 0.94 ± 0.67`, shown with 1σ error bars in Figure panel 4), while high-SNR ZTF `g/r` (`2.02 ± 0.20`) and Pan-STARRS1 `i − z` (`+0.245 ± 0.073`) cleanly establish the cool companion. For `2080424060168464256`, a constant `G = 19.22` red star at `4.16″` contaminates WISE, so mid-IR excess is withheld. High-speed eclipse photometry and phase-resolved spectroscopy of `3040933293356229632` are warranted to measure egress and component masses.

**Left out:** Five DPAC-missed blind rediscoveries (`231728432107379712`, `4298310189308049536`, `3452646281368418304`, `3617957721460727808` / PG 1332−091 from Pelisoli 2018, and `2115751643640408960`) are excluded as prior art. One `8/8`-season periodic `iHe-sdOB` star (`969542451362654976`, `P = 12.3461 hr`, `A_r/A_g = 0.65`) was withheld because its blue-stronger amplitude indicates spotted stellar rotation.

## Reproduce

Run `python3 -I findings/code/gaia-dr4-vari-unsupervised-three-pceb-binaries/reproduce.py` (Python 3 stdlib only, offline) to verify the frozen proof tables, refit Gaia DR4 `G` reflection curves (`N = 66, 90, 85`), confirm the exact ingress points and `p = 5.12×10⁻⁶` eclipse blackout on `3040933293356229632`, and check calibration bounds.

## Corrections

None yet (initial submission `2026-12-29`).
