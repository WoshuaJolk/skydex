---
id: roman-p1400-xmm-lss-nuclear-flares-clagn
name: "WISEA J022038.61-045534.4 and 9 more decade-scale nuclear flares and changing-look AGN in Roman XMM-LSS"
batch_count: 10
short_description: "Ten nuclear flares and changing-look AGN with 0.33-1.00 mag 12-year NIR transitions resolved by Roman F213 and F146"
claim: "Across 42,682 VISTA VIDEO DR5 galaxies matched within 0.30 arcsec to NASA Roman Program 1400 F213 and 3-pass F146 imaging over 1.80 deg^2 of XMM-LSS, we identify 10 unblended, stationary, L2-verified nuclear variables with coherent 0.33-1.00 mag 12-year transitions (5.5-22.5 sigma empirical) and strong 0.058 arcsec nuclear PSF excesses (Delta-BIC = 144 to 4862 in F213 or F146; 80 verified L2 exposures). Three are optically reddened or host-dominated galaxy flares uncataloged in Milliquas (led by X-ray-dark radio galaxy WISEA J022038.61-045534.4 at +0.58 mag pix Ks, F213 Delta-BIC = +1146), two are compact high-z X-ray AGN cataloged in Huang et al. (2025, ApJ 979, 107) with no prior variability reports (including M2-05 at z_spec = 1.81), and five are known spectroscopic X-ray QSOs (z = 1.491-2.376, including XMM04729 / M2-12) showing newly measured NIR state transitions (including NEOWISE-R corroborated turn-on XMM03085 and turn-off XMM00977)."
claim_type: candidate
kind: nuclear-transient-and-clagn-candidates
uat:
  - Active galactic nuclei
  - Time domain astronomy
  - Infrared galaxies
  - Surveys
hunt: roman-transients
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-29"
reported_to: "not yet"
viewer: figure
images:
  figure: "findings/assets/roman-p1400-xmm-lss-nuclear-flares-clagn/figure.webp"
  figure_caption: "VIDEO Ks vs Roman F213 decade-scale nuclear flare/CL-AGN distribution, NEOWISE-R trends, and 3 flagship Roman cutouts."
coords:
  ra_deg: 35.160959
  dec_deg: -4.926287
  epoch_mjd: 61400.5
identifiers:
  - "WISEA J022038.61-045534.4"
  - "SDSS J022327.58-053309.9"
  - "SDSS J022735.22-051943.7"
  - "WISEA J021852.77-043242.4"
  - "XMM04729"
  - "XMM04487"
summary_rows:
  - label: Verified nuclear variables
    value: "10 (7 brightening, 3 fading; 0.33-1.00 mag)"
  - label: Optical stratification
    value: "3 reddened/host flares, 2 Huang+25 high-z X-ray AGN, 5 known z=1.49-2.38 X-ray QSOs"
  - label: Joint completeness (N=75)
    value: "82.7% (95% CI 72.2%-90.4%; 100% at Delta-Ks=0.80 mag)"
  - label: Joint false-positive bound
    value: "< 6.2e-5 (0/10,000 photometric null x 4/58 static 2D controls)"
reproduce:
  command: "python3 -I findings/code/roman-p1400-xmm-lss-nuclear-flares-clagn/reproduce.py"
  files:
    - path: findings/code/roman-p1400-xmm-lss-nuclear-flares-clagn/reproduce.py
      label: "Pure-stdlib offline verifier checking file digests, 10 survivors, 80 L2 exposures, N=75 completeness, and joint FPR bound"
    - path: findings/code/roman-p1400-xmm-lss-nuclear-flares-clagn/candidates.csv
      label: "Frozen VIDEO-to-Roman photometry, XMM-SERVS/MIGHTEE matches, 2D PSF+Sersic Delta-BIC fits, and L2 summaries for all 10 survivors"
    - path: findings/code/roman-p1400-xmm-lss-nuclear-flares-clagn/l2_verification.csv
      label: "80 constituent Level-2 F213 and F146 dither measurements across the 10 verified survivors (DQ flags, SNR, astrometry)"
    - path: findings/code/roman-p1400-xmm-lss-nuclear-flares-clagn/measurements.json
      label: "Sealed survey summary, N=75 injection-recovery completeness, static-control null bounds, and file checksums"
  data_inputs: "STScI/MAST Public NASA Roman WFI Program 1400 Level-2/Level-3/Level-4 F213 and 3-pass F146 imaging (romancal 1.2.0, roman_0105.pmap); ESO VISTA VIDEO DR5; XMM-SERVS; MeerKAT MIGHTEE; NEOWISE-R."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope WFI (Program 1400, HLWAS); ESO VISTA (VIDEO DR5); XMM-Newton (XMM-SERVS); MeerKAT (MIGHTEE); NEOWISE-R"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
data:
  survey: "NASA Roman WFI Program 1400 (HLWAS, XMM-LSS); ESO VISTA VIDEO DR5; XMM-SERVS; MIGHTEE; NEOWISE-R"
  release: "Roman Program 1400 STScI/MAST Public Release (Dec 2026); VIDEO DR5; XMM-SERVS DR1; NEOWISE-R Final Release"
  usage_rules: "Public NASA/STScI and ESO archival data releases"
known_check:
  date: "2026-12-29"
  sources:
    - "ALeRCE ZTF, AAVSO VSX, Gaia DR3 Variability (I/358/varisum)"
    - "NED TAP, VizieR CfA/IDIA (XMM-SERVS, Milliquas, Huang et al. 2025 ApJ 979, 107)"
    - "All six prior Roman Program 1400 Skydex findings (min separation 39.9 arcsec), arXiv, and Zenodo"
    - "SIMBAD TAP (offline across CDS/CfA mirrors during execution; pending re-query)"
  result: "Zero variability, flare, TDE, or changing-look AGN hits within 10 arcsec across AAVSO VSX, Gaia DR3 Variability, ZTF/ALeRCE, arXiv, Zenodo, and all six prior Roman Program 1400 Skydex posts (minimum separation 39.9 arcsec). Static catalog cross-matches disclosed: M2-05 (XMM04487, z_spec=1.81 SLS), M2-07 (XMM04615, z_phot=2.05), and M2-08 (XMM03702, z_phot=1.73) appear in Huang, Luo, Brandt et al. (2025, ApJ 979, 107); M2-12 (WISEA J022707.33-040017.4, z=2.376) is XMM-SERVS X-ray QSO XMM04729 (0.064 arcsec, Pi=0.993, Milliquas QX); M2-02, M2-11, M2-16, and M2-17 appear in static QSO/X-ray catalogs. SIMBAD was unreachable across CDS/CfA mirrors and remains to be re-queried."
---

## What is claimed

Across 300 multi-dither five-band sky cells (`1.80 deg^2`) of NASA Roman Program 1400 (`romancal 1.2.0`, `roman_0105.pmap`, December 2026) matched within `0.30 arcsec` to ESO VISTA VIDEO DR5 (`2010-2015`, `42,682` galaxies), we detect 10 unblended, stationary nuclear variables exhibiting coherent `0.33-1.00 mag` 12-year transitions across both `Ks/F213` (`2.13 um`) and `H/F146` (`1.46 um`), backed by `0.058 arcsec/pix` 2D PSF+Sersic nuclear decompositions and `80` constituent Level-2 (`_cal.asdf`) dither checks (`8` per survivor).

## Observations and calibration

To eliminate ground-to-space aperture mismatch, we match `3.0 arcsec` VIDEO `Ks` and `H` apertures to `3.2 arcsec` Roman `F213` and `F146` apertures (cross-checked directly on L3 pixels at `0.0575 arcsec/pix` in `3.0` and `2.0 arcsec` apertures; below we quote direct `3"` pixel `dks_pix3`, noting color-corrected catalog `dks_color_corr` where distinct) and calibrate offsets and scatter in adaptive `(Ks, r50)` bins of `>= 500` static galaxies (`sigma_Ks = 0.035-0.064 mag`, `sigma_H = 0.040-0.045 mag` after removing `(J-H, H-Ks)` color dependence). Across `10,000` static galaxies, the residual `Delta-Ks` vs `(H-Ks)` slope is `-0.0586 +- 0.0051 mag/mag`, showing red AGN SEDs slightly suppress rather than inflate brightening. Real-pixel nuclear PSF injections onto `N = 75` real `F213` galaxies recover `67/75` (`89.3%`) photometrically, `67/75` (`89.3%`) morphologically (`Delta-BIC > 20`), and `62/75` (`82.7%`, 95% CI `72.2%-90.4%`) jointly (`100%` at `Delta-Ks = 0.80 mag`). Zero of `10,000` static galaxies pass the photometric negative-tail control (`< 0.037%` at 95% CL) and `4/58` (`6.9%`) pass `Delta-BIC > 20` with `f_nuc >= 0.20`, yielding a joint false-positive upper bound of `6.2e-5`.

## Findings by optical class

- **Group A — Three optically reddened or host-dominated galaxy flares (uncataloged in Milliquas):**
  - `M2-03` (`WISEA J022038.61-045534.4`, `z_phot = 0.81` [NED `1.27`], X-ray dark, `MIGHTEE 30.5 uJy`): brightened `dks_pix3 = +0.58 mag` (`+0.51` color-corr, `14.5 sigma`) in `Ks/F213` and `+0.37 mag` (`9.4 sigma`) in `H/F146`, with `i - F213 = +2.02`, resolved host (`r_e = 0.35"`), dominant nuclear PSF (`f_nuc = 0.59`, `F213/F146 Delta-BIC = +1146/+1093`, `8/8` clean L2 dithers), and statistically flat NEOWISE-R W1 (`16` visits, `+0.34 sigma`).
  - `M2-08` (`XMM03702`, `z_phot = 1.33` [Huang+25 `1.73`], cataloged in Huang et al. 2025, ApJ 979, 107): optically obscured (`DES i = 23.81`, `i - Ks = +2.09`), brightened `dks_pix3 = +0.33 mag` (`+0.43` color-corr) and `+0.53 mag` in `H/F146` (nuclear excess driven by `F146 Delta-BIC = +434`; `F213 Delta-BIC = +1.2`; `8/8` clean L2).
  - `M2-06` (`XMM05136`, `z_phot = 0.90` [NED `3.33`, high photo-z scatter]): extended host (`r_e = 0.52"`), brightened `dks_pix3 = +0.38 mag` (`+0.35` corr) and `+0.47 mag` in `H/F146` (`F213/F146 Delta-BIC = +192/+2222`, `8/8` clean L2).
- **Group B — Two high-z compact X-ray AGN (static Type-1 QSO candidates in Huang et al. 2025, ApJ 979, 107; first variability detections):** `M2-05` (`XMM04487`, `WISEA J022634.53-041446.4`, spectroscopic **`z_spec = 1.81`**, `dks_pix3 = +0.59` / `dh_cal = +0.85 mag`, `F213 Delta-BIC = +380` PSF+Host [`+403` PSF-only]) and hard X-ray `M2-07` (`XMM04615`, `z_phot = 1.84` [Huang+25 `2.05`], `HR = +0.365`, `dks_pix3 = +0.44` / `dh_cal = +0.67 mag`, nuclear excess in `F146 Delta-BIC = +1352` [`F213 = -4.0`]; marginal 2022.57 NEOWISE frame rejected).
- **Group C — Five known spectroscopic X-ray QSOs (`z = 1.491-2.376`) undergoing large NIR state transitions:** `M2-17` (`XMM03085`, `z = 1.491`, `dks_pix3 = +0.72 mag` unsaturated `F213`, `F213 Delta-BIC = +4862`, 20 strict NEOWISE visits rising `+0.36 mag` / `+2.76 sigma` with `+0.75 mag` 2021-2024 surge), `M2-16` (`XMM04949`, `z = 1.931`, extreme `dks_pix3 = -0.90` / `dh_cal = -1.00 mag` turn-off; `5/6` clean L2 `F146` dithers with `WFI03` bad-DQ frame flagged), `M2-11` (`XMM00977`, `z = 1.737`, `MIGHTEE 58 uJy`, `dks_pix3 = -0.42 mag` [`-0.52` color-corr] / `dh_cal = -0.60 mag`, 22 strict NEOWISE visits fading `-3.08 sigma` W1 / `-3.35 sigma` W2 to `-0.76 mag` trough in 2022.99 with 2024 rebound), `M2-02` (`XMM03506`, `z = 2.276`, `dks_pix3 = +0.55` / `dh_cal = +0.63 mag`), and `M2-12` (`WISEA J022707.33-040017.4`, `XMM-SERVS` X-ray QSO **`XMM04729`** / Milliquas `QX`, `z = 2.376`, `dks_pix3 = -0.33` / `dh_cal = -0.47 mag`, host `r_e = 0.61"`).

## Confidence and caveats

All 10 objects have `0` VIDEO flags, `< 0.020 mag` maximum neighbor-blend bias within `3 arcsec`, `< 1.5 sigma` proper motion, `2/2` clean unsaturated L2 `F213` dithers (`9-19 mas` scatter), and intra-week `F146` stability (`<= 0.053 mag`) for all nine unsaturated targets. **Key caveats:** (1) `M2-17` saturates the core in `5/6` L2 `F146` dithers (`0/6` `center_dq == 0`), so its `F146` photometry and `F146 Delta-BIC` are excluded from the claim, which rests on unsaturated `F213` and 20-visit NEOWISE-R; (2) photometric redshifts on Group A/B hosts carry substantial scatter (`M2-03`, `M2-06`) and distinguishing obscured TDEs from changing-look AGN requires spectroscopy.

## Reproduce

Run `python3 -I findings/code/roman-p1400-xmm-lss-nuclear-flares-clagn/reproduce.py` (Python 3 stdlib, offline) to verify sealed file checksums, all 10 survivors, 80 constituent Level-2 exposures, `N = 75` injection completeness, and static-control false-positive bounds.

## Corrections

- 2026-12-29: Initial submission (revised after live NED/VizieR and L2 table integrity audit).
