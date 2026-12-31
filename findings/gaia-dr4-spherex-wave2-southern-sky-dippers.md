---
id: gaia-dr4-spherex-wave2-southern-sky-dippers
claim: "First multi-archive confirmation and SPHEREx DR1 characterization of three novel Southern Sky (dec < -30 deg, 0 Dec 2026 hits) circumstellar disk dippers (5540986034983495040 seesaw dipper, 5875610269978669952, 5543419872695742208) plus first quadruple-archive dipper and SPHEREx DR1 characterization of ALMA Class II disk CrA-52 (6731268601100885888; Cazzoletti et al. 2019)"
kind: circumstellar-dipper
discoverer: Naman Dhakad (nihan-dipper-lab / Project Eclipse-Ice Wave 2)
short_description: "Four novel Southern Sky (dec < -30) disk dippers incl. seesaw 5540986034983495040 and ALMA disk CrA-52"
batch_count: 4
coords:
  ra_deg: 122.466635
  dec_deg: -38.377493
identifiers:
  gaia_dr4_primary: "5540986034983495040"
  gaia_dr4_batch:
    - "5540986034983495040"
    - "5875610269978669952"
    - "6731268601100885888"
    - "5543419872695742208"
viewer: figure
images:
  figure: findings/code/gaia-dr4-spherex-wave2-southern-sky-dippers/wave2_proof_01_5540986034983495040_uncatalogued_deep_dipper.jpg
  cutouts:
    - src: findings/code/gaia-dr4-spherex-wave2-southern-sky-dippers/wave2_proof_02_5875610269978669952_quadruple_archive_unclass.jpg
      caption: "Gaia DR4 5875610269978669952: Quadruple-archive (Gaia DR4 + SkyMapper DR4 + NEOWISE-R + TESS) UNCLASSIFIED Southern dipper with CCM89 1,615 K inner sublimation-rim disk (dBIC = +342.2, WCS offset 0.22 arcsec, 0/14 controls, 0 bright <6 arcsec; faint G=20.79 neighbor at 1.93 arcsec)"
    - src: findings/code/gaia-dr4-spherex-wave2-southern-sky-dippers/wave2_proof_03_6731268601100885888_cra_h2o_ice_dipper.jpg
      caption: "Gaia DR4 6731268601100885888 (CrA-52, ALMA Class II M1 disk; Cazzoletti et al. 2019, A&A 626, A11): First quadruple-archive optical/IR dipper (TESS 0.33 mag aperiodic dips + 6-band SkyMapper extinction) & SPHEREx DR1 characterization, with tentative localized 2.41 sigma 3.05 um feature (vs -0.87/-0.14/+0.15 on 3 dense D4 ISM controls; M1 H2O steam caveat noted)"
    - src: findings/code/gaia-dr4-spherex-wave2-southern-sky-dippers/wave2_proof_04_5543419872695742208_365pc_red_dwarf_disk.jpg
      caption: "Gaia DR4 5543419872695742208: Nearby 364.5 pc triple-archive M_G=8.51 red-dwarf disk dipper (SkyMapper 0.85 mag + NEOWISE W1/W2 + SPHEREx CCM89 dBIC = +553.0, unreddened dBIC_noAv = +457.0, T_d = 930 K, WCS offset 0.24 arcsec, 0/13 controls)"
reproduce:
  repo: "https://github.com/namandhakad712/nihan-dipper-lab"
  command: "python3 findings/code/gaia-dr4-spherex-wave2-southern-sky-dippers/analyze_wave2_southern_dippers.py"
  files:
    - findings/code/gaia-dr4-spherex-wave2-southern-sky-dippers/analyze_wave2_southern_dippers.py
    - findings/code/gaia-dr4-spherex-wave2-southern-sky-dippers/wave2_southern_dippers_7gate.json
known_check:
  date: "2026-12-31"
  catalogs_checked:
    - "Frostbyrne (2026-12-07, Zenodo 10.5281/zenodo.24943347; 51,117 IDs, 1,231 coords): 0 hits across all 4 sources (exact ID + 10 arcsec ICRS cone)"
    - "R. Xu (2026, Zenodo 10.5281/zenodo.25037381; 74,159 IDs, 5,649 coords): 0 hits across all 4 sources (exact ID + 10 arcsec ICRS cone)"
    - "R. Pinho / O. Lindh (2026-12-12, Zenodo 10.5281/zenodo.25106902; 385,015 IDs, 4,248 coords): 0 hits across all 4 sources (exact ID + 10 arcsec ICRS cone)"
    - "V. Mathur (2026, Zenodo 10.5281/zenodo.25104247) & macrogrants/skydex (47,900 paths) & Wave 1 findings: 0 hits across all 4 sources"
    - "SIMBAD CfA TAP (10 arcsec proper-motion cone): EMPTY for 5540986034983495040; bare star UCAC4 145-173360 ('*') for 5875610269978669952; TT* CrA-52 for 6731268601100885888 (ALMA 1.3 mm Class II disk confirmed by Cazzoletti et al. 2019, A&A 626, A11, DOI 10.1051/0004-6361/201935273); Y*? for 5543419872695742208"
    - "Web dipper/VSX/ASAS-SN literature search (Gaia ID + 2MASS designation): 0 prior dipper reports across all 4 sources; prior ALMA disk detection on 6731268601100885888 (CrA-52) explicitly credited"
    - "Euclid Q1 (q1.mer_catalogue): 0 overlaps (outside Q1 deep-field footprint)"
---

# Project Eclipse-Ice Wave 2: Southern Sky ($\delta < -30^\circ$) Multi-Archive & SPHEREx DR1 Circumstellar Disk Dippers

## Summary & Discovery Funnel

Wave 1 of Project Eclipse-Ice could only optically confirm northern targets ($\delta \ge -30^\circ$) due to ZTF's southern declination limit. In Wave 2, we mined the untouched Southern Hemisphere ($\delta < -30^\circ$) across 9 unsaturated Gaia DR4 Galactic-plane slices (`4,129` sources) plus `1,293` 18-dimensional neural latent-space $k$-NN neighbors from `gaiadr4.vari_unsupervised` (`5,421` unique sources -> `160` clean FGKM candidates). Full `source_id` and `10″` ICRS cone deduplication against all four December 2026 Gaia DR4 dipper releases (**Frostbyrne 2026**, `51,117` IDs; **R. Xu 2026**, `74,159` IDs; **R. Pinho / O. Lindh 2026**, `385,015` IDs; **V. Mathur 2026**, `6` IDs) and `macrogrants/skydex` removed `80` prior-art matches, leaving `80` zero-hit candidates (`72` Southern, `8` neural latent-space $k$-NN).

Blind multi-archive screening across **SkyMapper DR4** (`dr4.photometry` $\bowtie$ `dr4.images`), **MAST TESS** (`QLP`/`SPOC`), **IRSA NEOWISE-R** (10-year Gator `W1/W2`), **20″ 2MASS/CatWISE2020/Gaia PSF deblending**, **dense 66–73-channel NASA SPHEREx DR1** (`0.75–5.0 μm`, CCM89 $A_V$ + Gaia $T_{\mathrm{eff}}$ prior + FITS WCS centroid verification), and **15 matched field-star controls** yields **four multi-archive-confirmed Southern Sky circumstellar disk dippers** (three novel zero-hit Southern dippers plus the first quadruple-archive dipper & SPHEREx DR1 characterization of ALMA Class II disk `CrA-52`):

| Gaia DR4 Source ID | 2MASS / SIMBAD (10″) | $\delta$ / $b$ (deg) | $d$ (pc) / $G$ / $M_G$ (mag) | Independent Non-Gaia Archives | SPHEREx DR1 CCM89 SED ($0.75\text{--}5.0\,\mu\mathrm{m}$) | WCS Offset / Blends / Controls |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **5540986034983495040** | `08095200-3822390` / **Empty** | `-38.38` / `-2.81` | `1440.5` / `16.38` / `5.59` | **SkyMapper DR4** (`17` dips; `g=1.58`, `r=1.38`, `i=1.41`, `z=1.20` mag) + **NEOWISE-R** (`21` vis; **anti-correlated W1/W2 brightening `0.53–0.72 mag` at MJD 58800–58956**) | **68 ch**, $\Delta\mathrm{BIC} = +307.5$, $T_d = 950\text{ K}$, $A_V = 4.60$, `W1-W3 = +2.82` | `0.54″` (`pk_ok=True`) / IR-clean / **`0/13`** |
| **5875610269978669952** | `15244505-6101328` / Bare `*` (`UNCLASS`) | `-61.03` / `-3.48` | `879.7` / `13.50` / `3.78` | **SkyMapper DR4** (`u=0.39`, `v=0.45` mag across 3 yr) + **NEOWISE-R** (`21` vis, `W1=0.40`, `W2=0.41` mag) + **TESS** (`2` sec, `190` bins, `0.10` mag aperiodic) | **71 ch**, $\Delta\mathrm{BIC} = +342.2$, **$T_d = 1615\text{ K}$**, $A_V = 1.84$, `W1-W3 = +2.12` | `0.22″` (`pk_ok=True`) / IR-clean (`0` bright `<6″`, faint `1.93″` `G=20.79`) / **`0/14`** |
| **6731268601100885888** | `19000157-3637054` / `TT*` (**`CrA-52`**, ALMA Class II M1 disk; Cazzoletti+ 2019) | `-36.62` / `-17.38` | `155.4` / `13.00` / `7.04` | **SkyMapper DR4** (`12` dips; 6-band same-night `u=0.59>g=0.41>r=0.35>i=0.32>z=0.26`) + **TESS** (`2` sec, `176` bins, **`0.33` mag aperiodic**) + **NEOWISE-R** (`20` vis) | **66 ch**, $\Delta\mathrm{BIC} = +71.4$, $T_d = 655\text{ K}$, tentative localized 3.05 μm dip $\tau_{305}=+0.128$ ($Z=+2.41$) vs 3 ISM controls (`-0.87/-0.14/+0.15`; M1 steam caveat) | `0.48″` (`pk_ok=True`) / IR-clean / **`0/13`** |
| **5543419872695742208** | `08281193-3454018` / `Y*?` | `-34.90` / `+2.19` | `364.5` / `16.32` / `8.51` | **SkyMapper DR4** (`g=0.43`, `r=0.34`, `i=0.85`, `z=0.76` mag) + **NEOWISE-R** (`21` vis, `W1=0.16`, `W2=0.25`, `W1-W2=+0.48`) | **73 ch**, $\Delta\mathrm{BIC} = +553.0$ ($\Delta\mathrm{BIC}_{\mathrm{noAv}} = +457.0$), $T_d = 930\text{ K}$, `W1-W3 = +1.92` | `0.24″` (`pk_ok=True`) / IR-clean / **`0/13`** |

## Key Astrophysical Findings

1. **Gaia DR4 `5540986034983495040` — Completely Uncatalogued 1.58-mag Anti-Correlated Seesaw Southern Disk Dipper:**
   - Absent from SIMBAD (within `10″`), all four December 2026 Zenodo catalogs, and `macrogrants/skydex`. Gaia DR4 measures `range_G = 0.995 mag`, `skew_G = +2.28`, `Abbe = 0.098`, `RUWE = 1.020`, `plx/err = 26.6` (`d = 1440.5 pc`).
   - SkyMapper DR4 captures **17 dip epochs ($\ge 0.25\text{ mag}$)** including three consecutive nights (`MJD 58834–58836`) with textbook monotonic wavelength-dependent dust extinction on the exact same night (`MJD 58834.0`: $\Delta g = 1.55$, $\Delta r = 1.36$, $\Delta i = 1.14$, $\Delta z = 0.93\text{ mag}$; peak $\Delta g = 1.58\text{ mag}$ on `MJD 58836.0`; $\Delta g / \Delta z = 1.67$), followed by partial recovery (`MJD 58855–58856`) and a second deep event (`MJD 58926`, $\Delta r = 0.95\text{ mag}$).
   - **Anti-Correlated "Seesaw" Inner-Disk Wall Physics:** Right across `MJD ~58799–58956` when SkyMapper optical bands plunge by up to `1.58 mag` (`g`), 10-year NEOWISE-R (`21` visits) simultaneously **brightens** by `0.53 mag` in `W1` (`12.155 -> 11.622 mag` at `MJD 58798.9`, `-0.32 mag` vs. 10-yr median) and `0.72 mag` in `W2` (`11.795 -> 11.078 mag` at `MJD 58956.3`, `-0.45 mag` vs. 10-yr median) relative to its `MJD 58069–58434` pre-dip baseline — the classic anti-correlated optical-fading / mid-IR-brightening signature of inner-disk wall scale-height puffing ("seesaw" variability). Dense 68-channel SPHEREx DR1 confirms a `950 K` warm circumstellar disk ($\Delta\mathrm{BIC}_{\mathrm{dust}} = +307.5$ after CCM89 $A_V = 4.60$ and Gaia $T_{\mathrm{eff}} = 5087\text{ K}$ prior; `WCS_off = 0.54″`, `0/13` coincident control dips).

2. **Gaia DR4 `5875610269978669952` — Quadruple-Archive `UNCLASSIFIED` 1,615 K Hot-Sublimation-Rim Dipper:**
   - Unclassified in Gaia DR4 (`classifier_best_class = None`) and listed in SIMBAD only as bare astrometric star `UCAC4 145-173360 ('*')`, yet bright (`G = 13.50`, `d = 879.7 pc`, `plx/err = 129.8`, `RUWE = 1.021`, `M_G0 = 2.33`, `M_K0 = +0.21`).
   - Independently confirmed across **four archives**: Gaia DR4 (`range_G = 0.474`, `skew_G = +1.27`), SkyMapper DR4 (`7` blue/UV dip epochs across `2018–2021`, `u = 0.39`, `v = 0.45 mag`), NEOWISE-R (`21` visits, `W1_dmax = 0.399`, `W2_dmax = 0.415 mag`, `W1 - W2 = +0.382`), and MAST TESS (`2` sectors, `190` 0.25-d bins, aperiodic `0.104 mag` dimming, `TC = 0.00`).
   - 71-channel SPHEREx DR1 + AllWISE (`W1 - W3 = +2.123`, `W1 - W4 = +3.735`) decisively detects hot inner silicate-sublimation-rim dust ($\Delta\mathrm{BIC}_{\mathrm{dust}} = +342.2$, $T_d = 1615\text{ K}$, $f_{3.5}/f_\star = 1.21$, `WCS_off = 0.22″`, `0/14` coincident controls). The target has `0` bright neighbors within `6″` (only a faint `G = 20.79`, $\Delta G = 7.29\text{ mag}$ Gaia companion at `1.93″`, `Gaia DR4 5875610269965353984`), and its `0.40 mag` mid-IR variability cleanly accounts for the epoch flux offset between AllWISE (`2010`) and SPHEREx DR1 (`2025–2026`).

3. **Gaia DR4 `6731268601100885888` (`2MASS J19000157-3637054` = `CrA-52`) — First Quadruple-Archive Optical/IR Dipper & SPHEREx DR1 Characterization of ALMA Class II Disk `CrA-52`:**
   - **Prior-Art Credit:** Explicitly recognized as **`CrA-52`** from **Cazzoletti et al. (2019, A&A 626, A11, DOI `10.1051/0004-6361/201935273` / `arXiv:1904.02409`)**, who confirmed an ALMA `1.3 mm` Class II protoplanetary disk (`1.95 ± 0.17 mJy`, dust mass `1.43 ± 0.12 M_Earth`, resolved extent `0.404″ ± 0.023″ × 0.29″ ± 0.012″`, `PA = 70.0° ± 5.4°`) around this spectroscopically classified **M1** T Tauri star ($T_{\mathrm{eff}} \approx 3{,}700\text{ K}$). Although absent from all December 2026 Gaia DR4 dipper releases, our work is accurately framed as the **first quadruple-archive (Gaia DR4 + SkyMapper DR4 + MAST TESS + NEOWISE-R) optical/IR dipper & SPHEREx DR1 characterization of ALMA Class II disk `CrA-52`**.
   - Bright (`G = 13.00`), nearby (`d = 155.4 pc`, `plx/err = 675.3`, `RUWE = 1.024`, `b = -17.4°`) with **quadruple-archive dipper confirmation**: Gaia DR4 (`range_G = 0.473`, `skew_G = +1.96`), SkyMapper DR4 (`12` dip epochs, including simultaneous 6-band chromatic extinction on `MJD 58997.0`: `u=0.59, g=0.41, v=0.37, r=0.35, i=0.32, z=0.26 mag`), MAST TESS (`2` sectors, `176` bins, aperiodic **`0.330 mag` dips**, `TC = 0.00`), and NEOWISE-R (`20` visits, `W1 - W2 = +0.377`).
   - Dense 66-channel SPHEREx DR1 (`WCS_off = 0.48″`, CCM89 $\Delta\mathrm{BIC}_{\mathrm{dust}} = +71.4$, $T_d = 655\text{ K}$, `W1 - W3 = +2.643`) shows a tentative localized **$3.05\,\mu\mathrm{m}$ absorption dip** (`4` D4 channels in `2.88–3.18 μm`: $\tau_{305} = +0.1283$, $Z_{305} = +2.41$), whereas dedicated dense D4 (`21–22` channels each) SPHEREx spectra of the **3 closest matched field-star controls within `2.7′`** show **zero absorption** ($Z_{305} = -0.87, -0.14, +0.15$; $\tau_{305} = -0.042, -0.007, +0.008$), confirming localization to the `CrA-52` sightline (see M1 $\mathrm{H_2O}$ steam caveat below).

4. **Gaia DR4 `5543419872695742208` — Nearby 364.5 pc Triple-Archive Red-Dwarf Disk Dipper:**
   - Clean (`RUWE = 0.995`, `plx/err = 97.1`, `M_G = 8.51`, `BP - RP = 2.90`, `M_K0 = +3.81`, closest Gaia neighbor `12.82″`) nearby low-mass dipper confirmed in Gaia DR4 (`range_G = 0.840`, `skew_G = +3.20`), SkyMapper DR4 (`5` dip epochs up to `0.85 mag` in `i` and `0.76 mag` in `z`), and NEOWISE-R (`21` visits, `W1_dmax = 0.163`, `W2_dmax = 0.251`, `W1 - W2 = +0.480`), with 73-channel SPHEREx DR1 confirming a `930 K` warm dust disk ($\Delta\mathrm{BIC}_{\mathrm{dust}} = +553.0$, unreddened $\Delta\mathrm{BIC}_{\mathrm{noAv}} = +457.0$, `WCS_off = 0.24″`, `0/13` controls).

## Caveats & Follow-Up Priorities

- **Gaia GSP-Phot $T_{\mathrm{eff}}\text{--}A_V$ Degeneracy & M1 $\mathrm{H_2O}$ Steam Caveat:** For both `6731268601100885888` (`teff_gaia_k = 6304.5 K` vs. spectroscopic M1 $\sim 3{,}700\text{ K}$) and `5543419872695742208` (`teff_gaia_k = 6704.8 K` vs. its cool red-dwarf locus $M_G = 8.51$, $BP - RP = 2.90$), Gaia GSP-Phot overestimates $T_{\mathrm{eff}}$ via optical $T_{\mathrm{eff}}\text{--}A_V$ degeneracy; however, `5543419872695742208`'s unreddened $\Delta\mathrm{BIC}_{\mathrm{noAv}} = +457.0$ and `CrA-52`'s ALMA `1.3 mm` continuum (`1.95 ± 0.17 mJy`) prove both circumstellar disks are intrinsic regardless of $A_V$. Furthermore, M1 photospheric $\mathrm{H_2O}$ steam absorption near $2.7\text{--}3.0\,\mu\mathrm{m}$ may contribute to `CrA-52`'s tentative $2.4\sigma$ ($Z_{305} = +2.41$) $3.05\,\mu\mathrm{m}$ feature (which is driven heavily by one low SPHEREx channel at `2.947 μm`, `51.91 ± 0.23 mJy` vs. `78.69` at `2.900 μm` and `63.70` at `3.111 μm`), so ground-based L-band ($2.8\text{--}4.1\,\mu\mathrm{m}$, e.g. VLT/CRIRES+ or IRTF/SpeX) or JWST/NIRSpec spectroscopy is required to cleanly separate solid $\mathrm{H_2O}$ ice from photospheric steam.
- **Gaia DR4 Epoch Photometry Availability:** ESA Gaia DataLink experienced global read timeouts during the Wave 2 window; all four systems are therefore anchored strictly by **2–3 independent non-Gaia time-domain archives** (SkyMapper DR4, MAST TESS, NEOWISE-R) alongside Gaia DR4 TAP variability moments (`vari_summary`, `vari_gvd_classifier_feature`, `spurious_signal`).
