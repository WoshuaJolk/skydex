---
id: gaia-dr4-spherex-vsx-sr-refutation-warm-disk-dippers
claim: "Refutation of three AAVSO VSX 'SR' semiregular red-giant classifications: Gaia DR4 parallaxes, CCM89-corrected SPHEREx DR1, and deblended CatWISE2020 confirm warm-disk FGK circumstellar dippers"
kind: reclassification
discoverer: Naman Dhakad (nihan-dipper-lab / Project Eclipse-Ice v1.1)
short_description: "Refutes 3 VSX 'SR' red-giant labels; CCM89 SPHEREx + CatWISE2020 confirm 1483-1786 K warm-disk FGK dippers"
batch_count: 3
coords:
  ra_deg: 49.491838
  dec_deg: 52.236910
identifiers:
  gaia_dr4_primary: "446000815749652608"
  gaia_dr4_batch:
    - "446000815749652608"
    - "2058938331676835328"
    - "1836886632662855680"
  vsx_refuted:
    - "ZTF J031758.03+521412.9"
    - "ZTF J201006.33+353612.4"
    - "ZTF J201023.39+282213.3"
viewer: figure
images:
  figure: findings/code/gaia-dr4-spherex-vsx-sr-refutation-warm-disk-dippers/proof_04_vsx_sr_refutation_trio.jpg
reproduce:
  repo: "https://github.com/namandhakad712/nihan-dipper-lab"
  command: "python3 findings/code/gaia-dr4-spherex-vsx-sr-refutation-warm-disk-dippers/analyze_vsx_sr_refutation.py"
  files:
    - findings/code/gaia-dr4-spherex-vsx-sr-refutation-warm-disk-dippers/analyze_vsx_sr_refutation.py
    - findings/code/gaia-dr4-spherex-vsx-sr-refutation-warm-disk-dippers/vsx_sr_refutation_7gate_summary.json
known_check:
  date: "2026-12-30"
  catalogs_checked:
    - "AAVSO VSX (VizieR B/vsx/vsx): all 3 catalogued as ZTF automated 'SR' (semiregular red giants) — refuted here"
    - "Frostbyrne (2026-12-07, Zenodo 10.5281/zenodo.24943347): 0 curated hits in gold_new_dimming_events.csv & all_candidates.csv (present only as unlabeled IDs in 12,269-star candidates_pathwayA.txt pre-filter dump, dropped due to VSX SR label)"
    - "R. Xu (2026, Zenodo 10.5281/zenodo.25037381), R. Pinho (2026, Zenodo 10.5281/zenodo.25106902), V. Mathur (2026, Zenodo 10.5281/zenodo.25104247): 0 hits across all 3 sources"
    - "macrogrants/skydex (3,173 findings, 1,530 coords): 0 hits across all 3 sources"
    - "Gaia DR4 vari_classifier_result: UNCLASSIFIED for all 3 sources"
    - "GALEX AIS UV archive: 0 detections across all 3 sources"
    - "CDS SIMBAD TAP/HTTP: unavailable (HTTP 404/timeout during audit; marked not retrieved)"
---

# Refutation & Reclassification of Three Automated VSX `SR` Semiregular Giants as Warm-Disk FGK Circumstellar Dippers (`v1.1`)

## Summary

Automated optical period-finding pipelines frequently misclassify multi-month, dust-reddened circumstellar disk occultations as semiregular (`SR`) pulsating red giants — causing standard novelty filters that reject VSX-labeled variables to discard genuine dusty-disk systems. Using **ESA Gaia DR4 parallaxes and epoch photometry**, **SNAD ZTF DR23**, **NEOWISE-R**, **Cardelli-Clayton-Mathis (1989) interstellar-extinction-corrected 71–74 channel NASA SPHEREx DR1 spectrophotometry**, and **PSF-deblended CatWISE2020 + AllWISE photometry**, we refute the automated AAVSO VSX `SR` classifications of three Gaia `UNCLASSIFIED` stars (**0 curated hits** across all December 2026 Gaia DR4 dipper releases and `macrogrants/skydex`) and reclassify all three as **IR-clean warm-disk FGK circumstellar dippers**:

| Gaia DR4 Source ID | Refuted VSX Label (`SR` Period) | $d$ (pc) / $M_G$ (mag) | Gaia $T_{\mathrm{eff}}$ (K) / $A_{V,\mathrm{SFD}}$ | Multi-Archive Dipping (Gaia + ZTF) | CCM89 SPHEREx (71–74 ch) | Deblended CatWISE2020 / IR Blend Check |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **446000815749652608** | ZTF J031758.03+521412.9 (`271.03 d`) | `1719.5` / `4.73` (`RUWE 0.988`) | `7238` / `2.92` | Gaia `0.59` + ZTF `0.72` mag (`abbe=0.066`, `R_dip=+0.232`) + NEOWISE `21` visits | $\Delta\mathrm{BIC} = +527.9$, $T_{\mathrm{dust}} = 1659\text{ K}$, $A_V = 2.66$, $f_{3.5}/f_\star = 3.83$ | $\Delta\mathrm{BIC} = +62.7$, $W1-W2 = +0.480 \pm 0.022$, AllWISE `AAAA` (`0.43x` nb at `9.46″`) |
| **2058938331676835328** | ZTF J201006.33+353612.4 (`132.39 d`) | `1886.9` / `4.62` (`RUWE 1.025`) | `5121` / `9.90` | MJD-locked Gaia `0.98` + ZTF `2.36` mag (`192` deep nights, `R_dip=+0.271`) | $\Delta\mathrm{BIC} = +292.4$, $T_{\mathrm{dust}} = 1786\text{ K}$, $f_{3.5}/f_\star = 24.69$ | $\Delta\mathrm{BIC} = +59.1$ ($T_{\mathrm{dust}} = 1634\text{ K}$, $A_V = 1.82$), $W1-W2 = +0.356 \pm 0.016$ (`0.15x` nb at `11.45″`) |
| **1836886632662855680** | ZTF J201023.39+282213.3 (`88.42 d`) | `1305.8` / `4.53` (`RUWE 0.977`) | `6911` / `6.97` | MJD-locked Gaia `0.48` + ZTF `1.67` mag (`52` deep nights, `R_dip=+0.231`) | $\Delta\mathrm{BIC} = +696.7$, $T_{\mathrm{dust}} = 1483\text{ K}$, $A_V = 3.40$, $f_{3.5}/f_\star = 5.20$ | $\Delta\mathrm{BIC} = +91.3$ ($T_{\mathrm{dust}} = 1557\text{ K}$, $A_V = 3.54$), $W1-W2 = +0.557 \pm 0.014$, AllWISE `AAAA` (`0.01x` nb at `14.05″`) |

## Four Independent Lines of Refutation (`v1.1` Referee-Verified)

1. **Gaia DR4 Luminosity Rules Out Evolved `SR` Giants by $>5\text{ mag}$:** High-precision Gaia DR4 parallaxes ($\varpi/\sigma_\varpi = 21.2\text{--}46.1$, $\mathrm{RUWE} = 0.977\text{--}1.025$) place all three stars squarely on the main-sequence / pre-main-sequence FGK locus ($M_G = 4.53\text{--}4.73\text{ mag}$), over $5\text{ mag}$ fainter than the asymptotic giant branch / red-giant `SR` locus ($M_G < 0$).
2. **Aperiodic Dust-Reddened Occultations Rather Than Sinusoidal Pulsations:** All three light curves exhibit flat quiescent baselines punctuated by deep, stochastic, dust-reddened dimming episodes ($R_{\mathrm{dip}} = +0.231\text{ to }+0.271$, `max_brighten` $\le 0.12\text{ mag}$). Alias-free Nyquist BLS and Lomb-Scargle periodograms show low per-cycle consistency (`0.135–0.519`) and weak sinusoidal power (`0.049–0.367`), ruling out coherent `88–271 d` `SR` pulsation. `446000815749652608` additionally shows mid-IR variability across `21` NEOWISE-R visits (`+0.48 mag` brightening / `+0.25 mag` dimming).
3. **Warm Inner Dust Disks Survive Full CCM89 Interstellar Extinction ($A_V$) + Gaia $T_{\mathrm{eff}}$ Prior Fitting:** Even after allowing full Galactic line-of-sight reddening (`A_V` up to `1.15x` IRSA SFD, recovering `A_V = 0.0–3.5 mag`) anchored to exact ESA Gaia DR4 temperatures (`5121–7238 K`), all three stars exhibit overwhelming near-to-mid-IR circumstellar dust excess in 71–74 channel SPHEREx DR1 (**$\Delta\mathrm{BIC}_{\mathrm{dust}} = +292.4\text{ to }+696.7$**, $T_{\mathrm{dust}} = 1483\text{--}1786\text{ K}$, near silicate sublimation temperatures).
4. **Independent PSF-Deblended `CatWISE2020` & WCS Cutout Verification Rules Out IR Blends:** Unlike `2061363785601201280` (caught and downgraded in Bundle 1), exact FITS WCS inspection of `SPHEREx D4` (`val_at_wcs == val_at_global_peak` for all three stars) and `20″` cone queries in `2MASS`, `CatWISE2020`, and `AllWISE` (`ph_qual = AAAA`, `W3 = 6.80–9.60`, `W4 = 4.44–7.39`) confirm all three disks are 100% intrinsic (**deblended `Gaia+2MASS+CatWISE2020` $\Delta\mathrm{BIC}_{\mathrm{dust}} = +59.1\text{ to }+91.3$**, $W1-W2 = +0.356\text{ to }+0.557$, brightest neighbors `9.5–14.1″` away and fainter than target at `0.01–0.43x` W1 flux), with `0/15` coincident dips in matched ZTF field controls.

## Honest Caveats & Null Upper Limits

- **Narrow Ice & PAH Upper Limits:** In CCM89-corrected 71–74 channel SPHEREx DR1 spectra (6% continuum floor), narrow $3.05\,\mu\mathrm{m}$ $\mathrm{H_2O}$ ice, $3.29\,\mu\mathrm{m}$ PAH, and $4.27\,\mu\mathrm{m}$ $\mathrm{CO_2}$ ice features remain below $2.5\sigma$ ($Z_{3.05} \in [-1.69, +2.40]$, $Z_{\mathrm{PAH}} \in [-1.13, +2.32]$) and are reported strictly as upper limits.
- **Prior-Art Transparency:** All three stars have **0 curated hits** in Frostbyrne (2026) `gold_new_dimming_events.csv` / `all_candidates.csv`, R. Xu (2026), R. Pinho (2026), V. Mathur (2026), and `macrogrants/skydex`. Their bare Gaia IDs appeared inside Frostbyrne's `12,269`-star `candidates_pathwayA.txt` raw pre-filter dump before being discarded as "known" due to their automated VSX `SR` labels — directly illustrating the scientific value of refuting misclassified VSX entries.
- **SIMBAD Outage:** CDS/CfA SIMBAD endpoints returned `HTTP 404`/timeout during the audit (`simbad_status = unavailable`); classification status is directly verified against AAVSO VSX (`VizieR B/vsx/vsx`), Gaia DR4, all December 2026 Zenodo dipper archives, and `macrogrants/skydex`.

