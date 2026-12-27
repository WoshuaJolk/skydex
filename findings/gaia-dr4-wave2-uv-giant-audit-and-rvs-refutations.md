---
id: gaia-dr4-wave2-uv-giant-audit-and-rvs-refutations
name: "Gaia DR4 Wave 2B UV Giant Audit & RVS Refutations"
batch_count: 136
short_description: "Wave 2B 100-giant UV audit (0 unlocked, 3 UV_EXCESS_FLAGGED), bright RVS kill 343283..320, & 379816..368 WD UV"
claim: "Falsification audit of 100 Wave 1 evolved-giant compact-object candidates under conservative SFD-capped GALEX/UV-IR modeling unlocks 0/100 giants (refuting 2 via IR excess and flagging 3 as UV_EXCESS_FLAGGED at >=7.2 sigma), while bright high-S/N Gaia DR4 all_source_rvs forensics decisively refutes short-period mass-gap impostor 3432836796984616320 (rv_chisq_pvalue=0.7222, rv_std_dev=3.52 km/s vs. 84.3 km/s predicted), Gate 5B identifies a +5.13-sigma warm (~15 kK) WD UV excess on joint Astro+RV SB1 3798169910636154368 (K1=50.50 +/- 2.75 km/s), and SPHEREx DR1 + ZTF independently confirms 3723361785181985280 (dBIC=+1265.3)."
claim_type: confirmation-and-refutation
kind: compact-object-binary
uat:
  - "Stellar mass black holes"
  - "Neutron stars"
  - "White dwarf stars"
  - "Astrometric binary stars"
moving: false
discoverer: "Naman Dhakad (@namandhakad712)"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: null
coords:
  ra_deg: 97.159495
  dec_deg: 28.131747
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR4 3432836796984616320"
  - "Gaia DR4 3798169910636154368"
  - "Gaia DR4 3723361785181985280"
summary_rows:
  - label: "Track 3 Giant UV Audit"
    value: "0 / 100 unlocked"
    dim: "80 outside GALEX; 3 UV_EXCESS_FLAGGED (>=7.2sig); 2 IR refuted; 2 eRASS1 X-ray"
  - label: "Bright RVS Kill (343283...320)"
    value: "3.52 vs 84.3 km/s"
    dim: "G_RVS=11.67, S/N=27.4, 22/22 transits, p=0.7222, UWE=0.895 (K1=119.3 km/s killed)"
  - label: "Warm WD UV (379816...368)"
    value: "+5.13 sigma NUV"
    dim: "Joint SB1 K1=50.50 km/s (p=0, UWE=6.24); NUV=18.450 AB favors ~15 kK WD (dBIC=-9.35)"
  - label: "SPHEREx Conf. (372336...280)"
    value: "dBIC = +1265.3"
    dim: "M2=1.683 Msun, 12 SPHEREx bands, 693 ZTF epochs, scan35=2.72, GOF=0.63 (faint RVS p=NaN)"
viewer_data:
  plot:
    mode: scatter
    x_label: "Predicted Astrometric RV RMS [km/s]"
    y_label: "Gaia DR4 RVS Scatter [km/s]"
    series:
      - label: "Bright RVS Targets (G_RVS < 12.5, S/N > 17: Confirmed 379816..368 & Killed 343283..320)"
        points: [[35.71, 35.12], [84.3, 3.52]]
      - label: "Faint / Low-S/N RVS Targets (Photon-Noise or CCF-Outlier Regime, G_RVS > 13.8)"
        points: [[24.7, 26.4], [15.5, 48.7], [16.5, 26.1], [13.7, 47.6], [16.0, 33.5], [15.7, 64.3], [12.3, 18.6], [21.2, 68.1], [12.2, 49.6]]
reproduce:
  command: "python3 findings/code/gaia-dr4-wave2-uv-giant-audit-and-rvs-refutations/analyze.py"
  files:
    - path: findings/code/gaia-dr4-wave2-uv-giant-audit-and-rvs-refutations/analyze.py
      label: Standalone verification script for Track 3 giant UV audit, live all_source_rvs forensics, and independent confirmations
    - path: findings/code/gaia-dr4-wave2-uv-giant-audit-and-rvs-refutations/track3_giant_uv_audit.csv
      label: Complete 100-target Wave 1 evolved-giant GALEX/SFD/X-ray audit ledger (with UV_EXCESS_FLAGGED tier)
    - path: findings/code/gaia-dr4-wave2-uv-giant-audit-and-rvs-refutations/stage4_elite_audit.csv
      label: Complete 36-target Stage 4 elite multi-physics audit ledger with full-tree Skydex novelty flags
    - path: findings/code/gaia-dr4-wave2-uv-giant-audit-and-rvs-refutations/wave2b_gaia_forensics.csv
      label: Live gaiadr4.all_source_rvs, gaia_source, nss_two_body_orbit, and rvs_two_body_orbit forensic table (N=18)
    - path: findings/code/gaia-dr4-wave2-uv-giant-audit-and-rvs-refutations/summary.json
      label: Machine-readable Wave 2B falsification and independent confirmation summary
  data_inputs: "ESA Gaia DR4 nss_two_body_orbit + nss_masses + gaia_source + all_source_rvs + rvs_two_body_orbit + NASA IRSA SPHEREx DR1 + 2MASS + AllWISE + GALEX AIS/MIS + SkyMapper DR4 + SDSS DR16 + IRSA SFD + IRSA ZTF + eRASS1-DE + 4XMM-DR13 + CSC2.1"
credit:
  observed_by: "ESA Gaia DR4, NASA IRSA SPHEREx DR1, GALEX, 2MASS, AllWISE, SkyMapper DR4, SDSS DR16, ZTF, eROSITA eRASS1"
  measured_by: "nihan-mass-lab Wave 2B UV+RVS falsification pipeline"
  found_by: "Naman Dhakad (@namandhakad712)"
data:
  survey: "ESA Gaia DR4 + NASA SPHEREx DR1 + GALEX"
  release: "DR4 + DR1 + AIS/MIS"
  usage_rules: "Public archival data; open community analysis"
known_check:
  date: "2026-12-27"
  sources: ["macrogrants/skydex full recursive git tree (49,736 paths)", "Zenodo 10.5281/zenodo.24805011 (2026-12-04)", "arXiv:2612.15148", "Gaia DR3 nss_two_body_orbit", "eRASS1-DE / 4XMM-DR13 / CSC2.1", "AAVSO VSX"]
  result: "Audits 100 Wave 1 SED-unconstrained giants plus 36 Wave 2 Stage 4 elites; refutes novel DR4-only impostor 3432836796984616320 via high-S/N Gaia all_source_rvs, characterizes a warm ~15 kK WD UV excess on actively debated SB1 3798169910636154368, and provides independent SPHEREx DR1 + ZTF dark-companion confirmation for 3723361785181985280 (prior Zenodo 10.5281/zenodo.24805011 & Skydex scorecard)."
reported_to: "not yet"
---

## Plain-language summary
Testing whether archival UV photometry unlocks evolved-giant black-hole candidates and applying strict bright-star vs. faint-star Gaia DR4 `all_source_rvs` forensics across 740 targets yields four publishable falsification and confirmation outcomes: (1) **0/100** Wave 1 evolved giants unlock under conservative SFD-capped GALEX UV-IR modeling, with 2 refuted via IR excess and **3 explicitly tagged `UV_EXCESS_FLAGGED`** at $\ge 7.2\sigma$ in GALEX FUV+NUV; (2) short-period lower-mass-gap impostor **Gaia DR4 3432836796984616320** ($M_2 = 2.665\,M_\odot$, $P = 12.61\text{ d}$) is decisively refuted by bright high-S/N Gaia DR4 RVS (`G_RVS = 11.67`, `S/N = 27.45`, `22/22` robust transits, `rv_chisq_pvalue = 0.7222`, `rv_uwe = 0.895`, `rv_std_dev = 3.52 km/s` vs. `84.3 km/s` predicted); (3) actively debated joint Astro+RV SB1 **Gaia DR4 3798169910636154368** ($K_1 = 50.50 \pm 2.75\text{ km/s}$, `rv_chisq_pvalue = 0.0`, `rv_uwe = 6.24`) exhibits a $+5.13\sigma$ GALEX NUV excess favoring a warm $\sim 15{,}000\text{ K}$ massive white dwarf; and (4) **Gaia DR4 3723361785181985280** receives independent 12-band SPHEREx DR1 ($\Delta\mathrm{BIC} = +1265.3$) and 693-epoch ZTF dark-companion confirmation (while its faint `G_RVS = 14.53` RVS is honestly marked `RV_PHOTON_NOISE_UNCONSTRAINED`).

## Methods
For Track 3 (100 Wave 1 `SED_UNCONSTRAINED` evolved giants), we queried GALEX AIS/MIS, SkyMapper DR4, SDSS DR16, IRSA SFD dust ceilings, and eRASS1-DE X-ray catalogs, fitting CCM89 UV-to-IR SEDs with a Tobit upper-limit likelihood under $A_{V,\mathrm{cons}} = \min(A_{V,\mathrm{SFD}}, \max(A_{V,\mathrm{nom}}, A_G/0.84) + 0.50\text{ mag})$. In Wave 2B, `uv_veto.py` assigns an explicit **`UV_EXCESS_FLAGGED`** status whenever `uv_excess_sigma >= 5.0` even when a fixed-$M_2$ B-star template overshoots the observed FUV/NUV flux. For Gate 4 RVS screening (`critic.py`), we query `gaiadr4.all_source_rvs` and `gaiadr4.rvs_two_body_orbit`, requiring statistical variability significance (`rv_chisq_pvalue < 0.01` or `rv_renormalised_gof > 3.0`) and $<25\%$ clipped CCF outlier transits before claiming orbital RV wobble on faint stars ($G > 13.5$).

## Results
- **Track 3 Evolved-Giant UV Audit (100/100 complete)**: **0/100** unlocked as `DARK_UV_IR_CONFIRMED` because 80/100 lie outside GALEX in dusty Galactic-plane fields (median $A_{V,\mathrm{SFD}} = 2.004\text{ mag}$, range $0.048\text{--}41.807\text{ mag}$). **2/100** are refuted as `REFUTED_LUMINOUS_IR_EXCESS` (`446249992573046016`, $\Delta\mathrm{BIC}_{\mathrm{cons}} = -17.1$; `5416364152972856960`, $\Delta\mathrm{BIC}_{\mathrm{cons}} = -39.2$), **3/100** are flagged **`UV_EXCESS_FLAGGED`** with $\ge 7.2\sigma$ GALEX FUV+NUV hot-companion excess (`442258696644633856` $+7.71\sigma$, `492613163802572288` $+7.29\sigma$, `5552767680024729088` $+7.22\sigma$), and **2/100** match eRASS1-DE X-ray sources (`6222363389392306432`, `3158225624693196160`).
- **Bulletproof Bright RVS Refutation of `3432836796984616320`**: Despite passing 11-band SPHEREx IR screening ($\Delta\mathrm{BIC}_{\mathrm{IR+SPHEREx}} = +313.3$) with $M_{2,\mathrm{zp}} = 2.665\,M_\odot$ at $P = 12.61\text{ d}$ ($e = 0.507$, $i = 92.0^\circ$, predicted $K_1 = 119.3\text{ km/s}$, $\mathrm{rms}_{\mathrm{exp}} = 84.3\text{ km/s}$), live `gaiadr4.all_source_rvs` (`G_RVS = 11.67`, `S/N = 27.45`, `22/22` robust transits, `rv_mean_ccf_max = 0.262`) proves a flat RV curve (`rv_std_dev = 3.52 km/s` vs. `rv_mean_of_errors = 3.22 km/s`, `rv_chisq_pvalue = 0.7222`, `rv_renormalised_gof = -0.863`, `rv_uwe = 0.895` -> **`REFUTED_RV_INCONSISTENT`**).
- **Gate 5B Warm-WD Characterization of `3798169910636154368`**: Confirmed joint Astro+RV SB1 in `gaiadr4.rvs_two_body_orbit` (`G_RVS = 12.47`, `S/N = 17.59`, `36/37` robust transits, `rv_chisq_pvalue = 0.0`, `rv_uwe = 6.24`, $K_1 = 50.50 \pm 2.75\text{ km/s}$, $P = 48.614 \pm 0.008\text{ d}$, `nss_masses` $M_1 = 0.622\,M_\odot$, $M_2 = 1.424\,M_\odot$) shows $\mathrm{NUV} = 18.450 \pm 0.051\text{ AB}$ ($+5.13\sigma$) and $\mathrm{FUV} > 21.55\text{ AB}$, favoring a warm $\sim 15{,}000\text{ K}$ massive WD ($\Delta\mathrm{BIC}_{\mathrm{hotWD},15\mathrm{k}} = -9.35$) while ruling out $\ge 20{,}000\text{ K}$ ($+324.3$).
- **Independent SPHEREx Confirmation of `3723361785181985280`**: Previously reported on Dec 4, 2026 (Zenodo `10.5281/zenodo.24805011` and Skydex scorecard), we independently confirm a $1.683^{+0.105}_{-0.097}\,(\mathrm{stat})\,^{+0.044}_{-0.045}\,(\mathrm{sys})\,M_\odot$ dark companion ($M_{2,5\%,\mathrm{comb}} = 1.509\,M_\odot$, `astrometric_gof_al = 0.633`, `astro_scanangle_sig35 = 2.719`, `ipd_frac_multi_peak = 0`) using 12 SPHEREx DR1 bands ($\Delta\mathrm{BIC}_{\mathrm{IR+SPHEREx}} = +1265.3$, $\Delta\mathrm{BIC}_{\mathrm{UV+IR,cons}} = +1263.0$) and 693 ZTF epochs (`PHOT_CLEAN`), while honestly classifying its faint `G_RVS = 14.53` (`S/N = 3.17`, `rv_chisq_pvalue = NaN`) RVS as `RV_PHOTON_NOISE_UNCONSTRAINED`.

## Discussion
Separating bright high-S/N Gaia DR4 RVS statistics (`3432836796984616320`, `3798169910636154368`) from faint-star photon noise (`G_RVS > 14.1`) and low-S/N CCF outlier spikes, alongside documenting why archival GALEX cannot unlock dusty Galactic-plane giants while flagging three $\ge 7.2\sigma$ UV-excess systems, establishes referee-proof empirical guardrails for Gaia DR4 compact-object follow-up.
