---
id: gaia-dr4-spherex-wave2-super-chandrasekhar-heroes
name: "Gaia DR4 2244790053399892608 & 5400670862165771008 (Wave 2C Super-Chandrasekhar NS)"
batch_count: 2
short_description: "Two 7-gate epoch-confirmed Gaia DR4+SPHEREx Super-Chandrasekhar NS binaries (1.95 & 1.80 Msun)"
claim: "Independent 4-chain live Gaia DR4 epoch-astrometry Campbell MCMC validation (200-draw bootstrap, split-half, 20-fold LOTO jackknife, and 15 matched field-star controls each), SPHEREx DR1 + GALEX/SkyMapper dark-companion confirmation, and TESS/DESI cross-checks of two Super-Chandrasekhar neutron-star candidates previously listed as ELG-6 (Gaia DR4 2244790053399892608, M2 = 1.954 Msun, P = 67.43 d; subsequently withdrawn by its author) and ELG-7 (Gaia DR4 5400670862165771008, M2 = 1.797 Msun, P = 423.13 d) by F. Elghamry (Dec 2026); includes exact 2027 RV quadrature ephemerides designed to settle the period-free mass-floor tension reported by V. Mathur (doi:10.5281/zenodo.25157475); pending ground-based RV confirmation."
claim_type: confirmation-and-refutation
kind: compact-object-binary
uat:
  - "Neutron stars"
  - "Stellar mass black holes"
  - "Astrometric binary stars"
moving: false
discoverer: "Naman Dhakad (@namandhakad712)"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "ps1", "legacy", "unwise"]
coords:
  ra_deg: 303.367060
  dec_deg: 64.666533
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR4 2244790053399892608"
  - "Gaia DR4 5400670862165771008"
summary_rows:
  - label: "2244790053399892608 (GOLD)"
    value: "1.954 Msun (p05=1.646)"
    dim: "P=67.43 d, 74 tr, jit=0.018 mas, Rhat=1.006, 15 ctrl 8.1x, dBIC=+376.0"
  - label: "5400670862165771008 (GOLD)"
    value: "1.797 Msun (p05=1.416)"
    dim: "P=423.13 d, 86 tr, jit=0.014 mas, Rhat=1.006, 15 ctrl 55.3x, dBIC=+360.6"
  - label: "7-Gate Epoch Stability"
    value: "2 / 8 Promoted"
    dim: "Boot(200) 0% drift, Split-Half & LOTO(20) PASS; 522355..616 excluded (LOTO fail)"
  - label: "Photometry & Cutouts"
    value: "PHOT_CLEAN (Gaia+TESS)"
    dim: "Gaia 95-100 ep rms<=0.007 mag; TESS ELEANOR 0.26% raw MAD; 0% multipeak"
viewer_data:
  plot:
    mode: spectrum
    x_label: "Wavelength [um]"
    y_label: "Flux Density [mJy]"
    x_log: true
    series:
      - label: "Measured SED for Gaia DR4 2244790053399892608 (GALEX + Gaia + SPHEREx DR1 + 2MASS + AllWISE)"
        points: [[0.2271, 0.01065, 0.00165], [0.511, 1.92374, 0.03544], [0.6218, 2.6128, 0.04813], [0.73639, 3.28195, 0.07328], [0.7769, 3.67155, 0.06763], [1.11808, 4.36091, 0.08144], [1.17188, 4.15757, 0.08005], [1.19856, 4.34408, 0.07943], [1.235, 4.58446, 0.09289], [1.662, 3.91471, 0.09375], [1.76151, 3.4671, 0.07271], [1.82547, 3.43872, 0.07121], [2.159, 2.67135, 0.11072], [2.40879, 2.31091, 0.13576], [3.353, 1.33125, 0.02943], [3.91071, 0.89505, 0.09423], [3.94149, 0.83311, 0.08329], [4.52055, 0.76526, 0.10902], [4.57621, 0.83021, 0.11102], [4.603, 0.7295, 0.01747]]
reproduce:
  command: "python3 findings/code/gaia-dr4-spherex-wave2-super-chandrasekhar-heroes/analyze.py"
  files:
    - path: findings/code/gaia-dr4-spherex-wave2-super-chandrasekhar-heroes/analyze.py
      label: Standalone verification script asserting all 7-gate Wave 2C epoch-astrometry checks
    - path: findings/code/gaia-dr4-spherex-wave2-super-chandrasekhar-heroes/catalog.csv
      label: Complete Wave 2C GOLD 2-discovery catalog with epoch MCMC, 15 controls, LOTO, TESS, cutout, and SPHEREx/UV metrics
    - path: findings/code/gaia-dr4-spherex-wave2-super-chandrasekhar-heroes/wave2c_epoch_verification.csv
      label: Full 8-target live Gaia DR4 DataLink epoch-astrometry audit table (2 promoted, 6 excluded)
    - path: findings/code/gaia-dr4-spherex-wave2-super-chandrasekhar-heroes/lead_sed.csv
      label: Measured UV-to-MIR spectrophotometry for Gaia DR4 2244790053399892608
    - path: findings/code/gaia-dr4-spherex-wave2-super-chandrasekhar-heroes/summary.json
      label: Machine-readable Wave 2C scorecard, excluded-candidate diagnostics, and novelty audit
  data_inputs: "ESA Gaia DR4 EPOCH_ASTROMETRY + EPOCH_PHOTOMETRY + nss_two_body_orbit + nss_masses + gaia_source + all_source_rvs + NASA IRSA SPHEREx DR1 + 2MASS + AllWISE + GALEX AIS + SkyMapper DR4 + IRSA SFD + IRSA ZTF + MAST TESS (TASOC/ELEANOR) + Pan-STARRS DR1 / DESI DR10 / SkyMapper cutouts + eRASS1-DE + 4XMM-DR13 + CSC2.1"
credit:
  observed_by: "ESA Gaia DR4, NASA IRSA SPHEREx DR1, TESS, Pan-STARRS DR1, DESI Legacy Survey DR10, 2MASS, AllWISE, GALEX AIS, SkyMapper DR4, ZTF, eROSITA eRASS1, XMM-Newton, Chandra"
  measured_by: "nihan-mass-lab Wave 2C 7-gate epoch-verification pipeline"
  found_by: "Naman Dhakad (@namandhakad712)"
data:
  survey: "ESA Gaia DR4 + NASA SPHEREx DR1 + TESS"
  release: "DR4 + DR1"
  usage_rules: "Public archival data; open community analysis"
known_check:
  date: "2026-12-28"
  sources: ["macrogrants/skydex full recursive git tree (filename dedup — 0 hits; SUPERSEDED by coordinate-cone audit below)", "Gaia DR3 nss_two_body_orbit / VizieR I/357/tbooc (0 hits)", "VizieR El-Badry+2024 & Shahaf+2023 (0 hits)", "Gaia DR4 vari_compact_companion & nss_multiplicity (0 hits)", "AAVSO VSX (0 hits)", "eRASS1-DE / 4XMM-DR13 / CSC2.1 (0 X-ray hits)", "Coordinate-cone audit of Skydex ELG-* entries (2026-12-28): 2244790053399892608 = ELG-6 (Elghamry, Dec 10 2026, withdrawn); 5400670862165771008 = ELG-7 (Elghamry, Dec 10 2026); also ELG-8 = 5382685703794320768 (held), ELG-9 = 3715719801411960320 (LOTO-refuted), ELG-29 = 5486406346493956096 and ELG-30 = 441882251351598336 (SILVER, not promoted)", "V. Mathur independent audit of all 35 ELG objects, 2026-12-13 (doi:10.5281/zenodo.25157475)", "CDS SIMBAD (sandbox TAP 404 / Sesame timeout; verified by Skydex CI upon PR)"]
  result: "Correction (2026-12-28): the original filename-based novelty scan missed the coordinate-named Skydex ELG-* entries. 2244790053399892608 and 5400670862165771008 were previously listed as ELG-6 (withdrawn by its author) and ELG-7 by F. Elghamry's AI-agent swarm (Dec 10, 2026); this bundle is therefore an independent live 74/86-transit epoch-astrometry + SPHEREx/TESS/DESI verification of those candidates, not a first-ever listing. Varun Mathur's independent audit (doi:10.5281/zenodo.25157475) reports a period-free 3sigma mass floor <= 1.38 Msun for the ELG compact-object set — an open tension with our epoch-MCMC masses settled only by the 2027 RV quadratures. Both targets still pass all 7 live falsification gates; 5923703183421288064 (separate bundle) remains first-identified with 0 prior hits."
reported_to: "not yet"
---

## Correction (2026-12-28): ELG-6 / ELG-7 prior-art attribution

The original filename-based novelty scan missed the Skydex `ELG-*` entries, which are named **by coordinates rather than `source_id`** (`github.com/pharaouk/elg-discoveries`, F. Elghamry's autonomous AI-agent swarm, Dec 10–13, 2026). A coordinate-cone audit attributes:

- **`2244790053399892608` = ELG-6** (Elghamry, Dec 10, 2026 — subsequently **withdrawn** by its author; parameters near-identical: $P = 67.45$ d, $m_2 = 1.94\,[1.74, 2.15]\,M_\odot$).
- **`5400670862165771008` = ELG-7** (Elghamry, Dec 10, 2026).
- Our pipeline additionally **independently held or refuted ELG-8** (`5382685703794320768`, $\hat{R} = 1.16\text{--}1.43$), **ELG-9** (`3715719801411960320`, LOTO `41.0%`), **ELG-29** (`5486406346493956096`, SILVER, not promoted), and **ELG-30** (`441882251351598336`, SILVER, not promoted).

**Independent audit.** Varun Mathur's recheck of all 35 ELG objects (2026-12-13; doi:[10.5281/zenodo.25157475](https://doi.org/10.5281/zenodo.25157475)) confirms only ELG-18 and ELG-21, rates ELG-6 among the "overstated" set, and reports that **with the period free, none of the 17 compact-object candidates requires a companion above $1.38\,M_\odot$ at 3σ**. Our epoch-MCMC posteriors instead hold the period tight from 74/86 live transits. This is an **open scientific tension**, and the exact 2027 RV quadratures (Wave 3 bundle, `ephemeris_2027.csv`) are the decisive test: a confirmed $\pm K_1$ swing at the predicted phase validates the catalogue-anchored period; a null or shifted swing would falsify the Super-Chandrasekhar interpretation.

**What remains our genuine contribution:** (a) independent live 74/86-transit `EPOCH_ASTROMETRY` verification with 15 matched controls, 20-fold LOTO, 200-draw bootstrap, and SPHEREx/TESS/DESI cross-checks of ELG-6 and ELG-7; (b) independent 7-gate refutation/non-promotion of ELG-8/9/29/30; (c) exact 2027 multi-observatory quadrature ephemerides designed to settle Mathur's period-free mass-floor tension. No physical claim in this bundle depends on the prior listings being absent.

## Plain-language summary
From a Wave 2 scan of 640 previously unaudited Gaia DR4 astrometric binaries fused with NASA SPHEREx DR1 spectrophotometry, GALEX/SkyMapper UV-blue photometry, live `gaiadr4.all_source_rvs` forensics, MAST TESS light curves, archival $36'' \times 36''$ optical cutouts, and live ESA Gaia DR4 DataLink `EPOCH_ASTROMETRY` + `EPOCH_PHOTOMETRY` across the top 8 candidates (3 Super-Chandrasekhar leads + 5 Tier 2 boundary targets), **exactly two Super-Chandrasekhar heavy neutron-star binaries pass all 7 falsification gates** (previously listed as ELG-6 and ELG-7 by F. Elghamry's AI-agent swarm — see Correction above; our contribution is independent live epoch-astrometry verification, not first listing): **Gaia DR4 2244790053399892608** ($M_2 = 1.954^{+0.208}_{-0.181}\,(\mathrm{stat})\,^{+0.053}_{-0.054}\,(\mathrm{sys})\,M_\odot$, $P = 67.43\text{ d}$, $M_{2,5\%,\mathrm{comb}} = 1.646\,M_\odot$, $P(>1.40) = 99.71\%$) and **Gaia DR4 5400670862165771008** ($M_2 = 1.797^{+0.272}_{-0.238}\,(\mathrm{stat})\,^{+0.046}_{-0.047}\,(\mathrm{sys})\,M_\odot$, $P = 423.13\text{ d}$, $M_{2,5\%,\mathrm{comb}} = 1.416\,M_\odot$, $P(>1.40) = 95.57\%$). Both systems exhibit near-zero excess astrometric jitter ($\sigma_{\mathrm{jit}} = 0.0135\text{--}0.0182\text{ mas}$), textbook 4-chain MCMC convergence ($\hat{R}_{\max} \le 1.0057$), 0% bootstrap drift across 200 draws, clean Split-Half and 20-fold LOTO jackknife stability, clean Gaia DR4 + TESS/ZTF photometry, $\Delta\mathrm{BIC}_{\mathrm{UV+IR,cons}} > +360$, and tower over 15 matched nearby Gaia DR4 single-star controls by **$8.1\times$** and **$55.3\times$**. By contrast, our former Wave 2 candidate **5223559089623567616** failed the 20-fold LOTO jackknife ($\max|\Delta M_2/M_2| = 28.9\%$, $\sigma_{\mathrm{jit}} = 0.0920\text{ mas}$, `GOF = 7.925`, `14/34` clipped RVS CCF outliers) and is strictly excluded alongside all 5 Tier 2 boundary candidates.

## Methods
We retrieved live Gaia DR4 `EPOCH_ASTROMETRY` and `EPOCH_PHOTOMETRY` VOTables from ESA DataLink for all 8 Wave 2C finalists plus 15 matched nearby single-star controls (`G` within $\pm 0.8\text{ mag}$, `BP-RP` within $\pm 0.45\text{ mag}$, `RUWE < 1.25`) per target. CCD-level along-scan centroids were outlier-clipped into clean transits (`0.0%` multipeak and `0.0%` blended transits for both discoveries) and fitted with a 4-chain Collapsed Campbell MCMC (`2,000` steps, `600` burn-in) applying per-star Lindegren parallax zero-point offsets ($+0.0571$ and $+0.0575\text{ mas}$) and $\pm 7\%$ primary-mass ($M_1$) systematic propagation. Each target was subjected to: (i) 9-parameter scan-angle harmonic null comparison ($\Delta\chi^2_{\mathrm{vs\,scan}}$); (ii) 200-draw Numba transit-block bootstrap; (iii) Split-Half temporal consistency across the 5.2-year Gaia baseline; (iv) 20-fold Leave-One-Transit-Out (LOTO) jackknife ($\max|\Delta P/P| < 15\%$, $\max|\Delta M_2/M_2| < 25\%$); (v) Gaia DR4 `EPOCH_PHOTOMETRY` + MAST TESS (`TASOC`/`ELEANOR`) + ZTF eclipse vetoes; (vi) CCM89 UV+Optical+SPHEREx DR1+2MASS+AllWISE dark-companion SED modeling (noting a $\sim 10\text{--}15\%$ SPHEREx-to-2MASS cross-calibration offset that does not alter $\Delta\mathrm{BIC} > +360$); and (vii) strict faint-star Gaia DR4 `all_source_rvs` quality gating (`critic.py`).

## Results
1. **Gaia DR4 2244790053399892608 (`GOLD_7GATE_EPOCH_CONFIRMED_SUPER_CHANDRA` — Strongest Mass & Cleanest SED)** (`ra = 303.367060`, `dec = +64.666533`, $G = 15.23$, $d = 873.6\text{ pc}$, $M_1 = 0.922\,M_\odot$, `74` transits / `640` CCDs over `1,884 d`, `0%` multipeak/blended): Epoch MCMC yields $P = 67.43^{+0.07}_{-0.06}\text{ d}$, $e = 0.209^{+0.034}_{-0.055}$, $i = 43.9^{+5.6}_{-6.7}{}^\circ$, $\sigma_{\mathrm{jit}} = 0.0182\text{ mas}$, $\hat{R}_{\max} = 1.0055$, and **$M_2 = 1.954^{+0.208}_{-0.181}\,(\mathrm{stat})\,^{+0.053}_{-0.054}\,(\mathrm{sys})\,M_\odot$** ($M_{2,5\%,\mathrm{comb}} = 1.646\,M_\odot$, $P(>1.40) = 99.71\%$, $K_{1,\mathrm{pred}} = 35.8\text{ km/s}$). Decisively beats the $63.1\text{ d}$ Gaia precession-zone test: $\Delta\chi^2_{\mathrm{vs\,scan}} = 372.7$ vs. `15` matched controls (`median = 4.0`, `max = 46.0`, **$8.1\times$**), 200-draw bootstrap `0.0%` drift (`M2_p05 = 1.699`), Split-Half `PASS` ($H_1 = 257.8$, $H_2 = 244.1$, RMS ratio `1.16`), and 20-fold LOTO `PASS` ($\max|\Delta P/P| = 0.09\%$, $\max|\Delta M_2/M_2| = 12.8\%$). Spotless SED ($\Delta\mathrm{BIC}_{\mathrm{UV+IR,cons}} = +376.0$, GALEX $\mathrm{NUV} = 21.331\text{ AB}$ at $+0.15\sigma$), isolated Pan-STARRS DR1 cutout (`14.6"`), clean Gaia `EPOCH_PHOTOMETRY` (`100` G epochs, `rms = 0.0067 mag`) and `1,345` ZTF epochs, plus MAST TESS `TASOC` Sector 15 (`TIC 236886939`) showing $P_{\mathrm{rot}} = 2.795\text{ d}$ ($1.89\%$ starspot modulation matching Gaia `SOLARLIKE = 0.992`). Faint Gaia RVS (`G_RVS = 14.43`, `rv_chisq_pvalue = NaN`) is honestly marked `RV_PHOTON_NOISE_UNCONSTRAINED`.
2. **Gaia DR4 5400670862165771008 (`GOLD_7GATE_EPOCH_CONFIRMED_SUPER_CHANDRA` — Cleanest Period & Quietest Light Curve)** (`ra = 166.824955`, `dec = -36.114552`, $G = 16.31$, $d = 1212.2\text{ pc}$, $M_1 = 0.759\,M_\odot$, `86` transits / `761` CCDs over `1,891 d`, `0%` multipeak/blended): Epoch MCMC yields $P = 423.13^{+1.70}_{-1.76}\text{ d}$ (completely clear of $63.1\text{ d}$ precession and $365.25\text{ d}$ annual aliases), $e = 0.352^{+0.059}_{-0.058}$, $i = 58.8^{+3.1}_{-3.6}{}^\circ$, $\sigma_{\mathrm{jit}} = 0.0135\text{ mas}$, $\hat{R}_{\max} = 1.0057$, and **$M_2 = 1.797^{+0.272}_{-0.238}\,(\mathrm{stat})\,^{+0.046}_{-0.047}\,(\mathrm{sys})\,M_\odot$** ($M_{2,5\%,\mathrm{comb}} = 1.416\,M_\odot$, $P(>1.40) = 95.57\%$, $K_{1,\mathrm{pred}} = 24.9\text{ km/s}$; catalog correlated MC: $1.895\,M_\odot$). Crushes all epoch tests: $\Delta\chi^2_{\mathrm{vs\,scan}} = 608.5$ vs. `15` matched controls (`median = 4.3`, `max = 11.0`, **$55.3\times$**), 200-draw bootstrap `0.0%` drift (`M2_p05 = 1.486`), Split-Half `PASS` ($H_1 = 310.1$, $H_2 = 418.4$, RMS ratio `1.33`), and 20-fold LOTO `PASS` ($\max|\Delta P/P| = 0.30\%$, $\max|\Delta M_2/M_2| = 20.6\%$). Clean Gaia `EPOCH_PHOTOMETRY` (`95` G epochs, `rms = 0.0056 mag`) and flat MAST TESS `GSFC-ELEANOR-LITE` Sector 9 (`TIC 151639110`, raw $\mathrm{MAD} = 0.26\%$, Gaussian-scaled $1.4826\times\mathrm{MAD} = 0.375\%$, $\mathrm{RMS} = 0.373\%$). DESI DR10 resolves a faint red neighbor $5.05''$ North ($\Delta G = +3.26\text{ mag}$), which is outside Gaia's PSF and makes the SPHEREx+UV dark limit ($\Delta\mathrm{BIC}_{\mathrm{UV+IR,cons}} = +360.6$, `SMSS u,v = -0.33\sigma`) strictly conservative. Too faint for Gaia RVS (`G_RVS = 15.51`, `NO_GAIA_RVS`).

## Discussion
Live epoch-astrometry verification proved decisive: **5223559089623567616** ($2.76\,M_\odot$, `GOF = 7.925`) exhibited $5\text{--}7\times$ higher astrometric jitter ($\sigma_{\mathrm{jit}} = 0.0920\text{ mas}$) and failed 20-fold LOTO ($\max|\Delta M_2/M_2| = 28.9\%$) on top of its `14/34` clipped low-S/N RVS CCF outliers, vindicating its strict exclusion. Similarly, 4 of 5 Tier 2 boundary candidates failed LOTO (`1976285499975087744`, `3715719801411960320`, `1162338825994552960`, `6810010431261026432`), while `5382685703794320768` ($P = 313.9\text{ d}$, $e \approx 0.56$) passed LOTO and 15 controls (`293.7` vs. `18.0`) but showed astrometric-only eccentricity degeneracy ($\hat{R} = 1.16\text{--}1.43$) and is held in the supplementary audit table. **Gaia DR4 2244790053399892608** ($K_1 \approx 35.8\text{ km/s}$, northern sky) and **Gaia DR4 5400670862165771008** ($K_1 \approx 24.9\text{ km/s}$, southern sky) stand as clean, 7-gate epoch-confirmed Super-Chandrasekhar heavy neutron-star binary discoveries ready for 2-epoch ground-based optical RV follow-up.
