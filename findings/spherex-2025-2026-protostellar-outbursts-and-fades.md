---
id: spherex-2025-2026-protostellar-outbursts-and-fades
name: "28 candidate 2025–2026 protostellar outbursts and deep mid-infrared fades in SPHEREx"
batch_count: 28
short_description: "28 young stars brightening or fading by 0.5–1.4 mag in SPHEREx, with embedded protostars varying 6–8x more often"
subtitle: "71,821 same-PA YSOs · 11 new outbursts + 17 new deep mid-IR fades · 6 known/prior-Skydex systems recovered · p = 0.0020 & 0.00011"
claim: "An all-sky 2025–2026 SPHEREx Level-2 spectrophotometric search across 71,821 isolated young stellar objects paired with 11-year NEOWISE baselines identifies 28 candidate previously unreported mid-infrared outbursts (11) and deep fades (17) of at least 0.50 mag (6 sigma), plus 6 independently recovered published or prior-Skydex systems (V1647 Ori, VVVv20, Gaia24ajk, SPICY 115884, HOPS 233, and SPICY 21017). Across the combined sample, embedded Class 0/I/Flat protostars erupt 6.0 times more often (one-sided Fisher p = 0.0020) and undergo deep fades 7.9 times more often (p = 0.00011) than Class II disks."
claim_type: new discovery
status: candidate
kind: variable-star
uat:
  - Young stellar objects
  - Protostars
  - Eruptive variable stars
  - Circumstellar disks
moving: false
known_host: true
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-29"
viewer: figure
images:
  figure: findings/assets/spherex-2025-2026-protostellar-outbursts-and-fades/figure.webp
  figure_caption: "SPHEREx 0.75–5.0 um spectra (left) and 12-year NEOWISE + SPHEREx light curves (right) for four newly detected 2025–2026 events."
  crosshair: false
coords: null
identifiers:
  - "IRAS 03439+3233"
  - "SPICY 14613"
  - "2MASS J05465357+0000057"
  - "IRAS 05594-0925"
  - "ASASSN-V J215539.18+610524.4"
  - "2MASS J05414560-0755550"
summary_rows:
  - label: "newly detected 2025–2026 events"
    value: "28 candidate YSOs"
    dim: "11 mid-IR outbursts (+0.50 to +1.39 mag) and 17 deep fades (-0.50 to -1.32 mag) across 71,821 same-PA YSOs"
  - label: "lead newly detected outbursts"
    value: "IRAS 03439+3233 (+1.39 mag) & SPICY 14613 (+0.84 mag)"
    dim: "Perseus Class I surge to 12-yr peak (BrA +3.0s) and Crux-Carina Class I eruption (+0.56 mag above 11-yr W2 peak)"
  - label: "lead seesaw & eclipse fades"
    value: "2MASS J05465357+0000057 (-1.32 mag) & IRAS 05594-0925 (-0.69 mag)"
    dim: "1.6 um-pivot disk seesaw in Orion and recurrent P ~ 4.8 yr orbital eclipser entering its second eclipse in 2026"
  - label: "stage dependence (all-sky)"
    value: "6.0x bursts (p = 0.0020)"
    dim: "Class 0/I/Flat vs Class II across 71,821 YSOs; deep fades show a 7.9x excess (p = 0.00011)"
  - label: "prior-Skydex & published recoveries"
    value: "6 systems credited separately"
    dim: "V1647 Ori, VVVv20 re-eruption (+0.91 mag), Gaia24ajk, SPICY 115884, plus HOPS 233 and SPICY 21017 (@Ginandstocks)"
reproduce:
  command: "python3 findings/code/spherex-2025-2026-protostellar-outbursts-and-fades/verify.py"
  files:
    - path: findings/code/spherex-2025-2026-protostellar-outbursts-and-fades/verify.py
      label: "Recomputes all counts, completeness-corrected rates, 95% Poisson CIs, and Fisher tests (stdlib only)"
    - path: findings/code/spherex-2025-2026-protostellar-outbursts-and-fades/vetted_28_events.csv
      label: "Catalog of all 28 newly detected 2025–2026 protostellar outbursts and deep mid-IR fades"
    - path: findings/code/spherex-2025-2026-protostellar-outbursts-and-fades/known_eruptives_recovered.csv
      label: "Six independently recovered published or prior-Skydex systems (excluded from novelty counts)"
    - path: findings/code/spherex-2025-2026-protostellar-outbursts-and-fades/survey_funnel_and_rates.csv
      label: "Sweep denominators, completeness factors, and calibrated 2025–2026 event rates"
    - path: findings/code/spherex-2025-2026-protostellar-outbursts-and-fades/flagship_spectra_and_lcs.csv
      label: "Measured SPHEREx Scan 1/3 spectra and NEOWISE + SPHEREx light curves for the four plotted stars"
  repo: null
  data_inputs: "NASA/IPAC IRSA SPHEREx QR3 Level-2 single-exposure spectroscopy (0.75–5.00 um, 2025–2026); NEOWISE-R (2014–2024); AllWISE; 2MASS; Spitzer GLIMPSE/SPICY; ESA Gaia DR3; ZTF/ALeRCE"
credit:
  observed_by: "NASA/JPL-Caltech SPHEREx; NASA WISE and NEOWISE; Spitzer Space Telescope; ESA Gaia; Zwicky Transient Facility"
  prior_work: "Contreras Pena et al. (2017, 2023), Kuhn et al. (2021), Park et al. (2021), and Skydex entry nine-young-stars-outburst-hendrik (@Ginandstocks, 2026-12-26)"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "SPHEREx QR3 Level-2, NEOWISE-R, AllWISE, SPICY, Gaia DR3, ZTF"
  release: "SPHEREx 2025–2026 Level-2; NEOWISE-R Final (2014–2024); Gaia DR3"
  usage_rules: "All archival survey inputs are public NASA/IPAC IRSA, ESA Gaia, and ZTF products."
known_check:
  date: "2026-12-29"
  sources:
    - "SIMBAD (Cape Town IDIA TAP mirror, 15 arcsec cone + aliases)"
    - "AAVSO VSX (VizieR Harvard mirror B/vsx/vsx, 15 arcsec)"
    - "TNS snapshot (2026-12-26, 219,234 transients) and live TNS search"
    - "Gaia Photometric Science Alerts (27,076 alerts, 15 arcsec)"
    - "VizieR ASAS-SN (II/366), Gaia LPV (I/358/vlpv), Park+2021 (J/ApJ/920/132), Contreras Pena+2017 (J/MNRAS/465/3011), Lucas+2020/2024, Chen+2020 ZTF"
    - "ALeRCE ZTF alert broker (10 arcsec)"
    - "arXiv full-text checks including Contreras Pena+2023 (2311.18187), 2501.03929, 2504.21237, 2509.04560, and 2602.07129"
    - "Skydex main repository dedup (all 6,364 live files on 2026-12-29)"
  result: "Zero matches in Gaia Alerts, TNS, Gaia LPV, and Skydex across all 28 newly listed events. Four initially flagged stars matched prior reports—VVVv20 (Contreras Pena+2017), SPICY 115884 (Contreras Pena+2023), and HOPS 233 and SPICY 21017 (Skydex nine-young-stars-outburst-hendrik, 2026-12-26)—and were moved to known_eruptives_recovered.csv. Three ambiguous AGB or long-period sinusoidal candidates were removed. OpenAlex returned HTTP 429; arXiv API and direct preprint checks were completed instead."
reported_to: "not yet"
---

## Plain-language summary

Young stars still buried in natal dust clouds occasionally undergo sudden bursts of mass accretion or deep eclipses by warped inner disks, events that optical surveys miss. Using NASA's SPHEREx infrared space telescope alongside 11 years of NEOWISE data, I found 28 previously unreported candidate 2025–2026 outbursts and deep fades among 71,821 young stars, and measured that younger embedded protostars experience these events six to eight times more often than older disk stars.

**Read this first.**

- **Candidates pending high-resolution spectroscopy:** Low-resolution SPHEREx spectra (`R ~ 40–130`) confirm mid-infrared continuum shifts, solid ices, and bright hydrogen emission (`Br-alpha`), but medium-resolution near-infrared spectroscopy is needed to confirm FUor or EXor classifications.
- **Prior reports credited and separated:** Six independently recovered systems are excluded from the 28-object novelty count and tabulated separately: `V1647 Ori`, `Gaia24ajk`, `VVVv20` (Contreras Pena et al. 2017, now in a fresh `+0.91 mag` re-eruption), `SPICY 115884` (Contreras Pena et al. 2023), and `HOPS 233` and `SPICY 21017`, whose outbursts through early 2026 were reported first on Skydex by `@Ginandstocks` (`nine-young-stars-outburst-hendrik`, 2026-12-26; autumn 2026 SPHEREx Scan 3 data here show `HOPS 233` plateauing near peak and `SPICY 21017` continuing to decline).

## Introduction

Episodic accretion bursts (EXors and FUors) and deep mid-infrared disk occultations shape early stellar assembly and inner-disk chemistry, yet deeply embedded Class 0/I protostars remain largely invisible to optical transient surveys. Following the end of NEOWISE (2024) and Gaia Alerts (2025), SPHEREx provides an all-sky `0.75–5.00 um` spectrophotometric baseline capable of detecting and characterizing mid-infrared variability directly.

## Methods

I combined two disjoint, isolated (`>= 10 arcsec`) young stellar object samples with matched-roll (`|dPA| <= 25 deg`, `dt >= 280 d`) SPHEREx Scan 1 to Scan 3 coverage across detectors `D4–D6` (`2.4–5.0 um`): `32,137` stars in nearby star-forming regions (`d <= 1.5 kpc` boxes) and `39,684` stars in distant Galactic-plane regions (`1.5–4.0 kpc`). Selection rules were frozen before unblinding: `|dm_D456| >= 0.50 mag` at `>= 6 sigma`, consistent shifts across all three mid-IR detectors (`>= 0.30 mag`, `>= 3 sigma` each), centroid stability `<= 0.80 arcsec`, visual difference-stamp vetting, and an 11-year NEOWISE periodicity filter (`100–800 d` Lomb-Scargle + reversal count) that removed periodic Miras and AGB stars (`90.9%` of raw Galactic-plane triggers). Pre-unblinding tests recovered `4/4` active controls, `94.7%` (nearby) and `97.3%` (Galactic-plane) of `300` real-data synthetic injections (bias `< 0.01 mag`), and produced `0/7,410` false positives across constant stars, VSX Miras, and roll-flipped or scrambled nulls.

## Results

Vetting yielded `28` previously unreported candidate 2025–2026 events (`11` outbursts and `17` deep fades) plus `6` independently recovered known or prior-Skydex systems. Lead newly detected outbursts include a monotonic `+1.39 mag` (`+47.2 sigma`) Class I surge to a 12-year brightness peak in `IRAS 03439+3233` (Perseus, `Br-alpha +3.0 sigma`), a `+1.08 mag` Orion eruption in `2MASS J05414560-0755550` (`+0.9 mag` above its 8-year plateau), a `+0.84 mag` Crux-Carina Class I eruption in `SPICY 14613` (`CO 2.3 um +8.1 sigma`), and a `+0.60 mag` (`Br-alpha +4.7 sigma`) brightening of the edge-on Taurus Class I disk `IRAS 04302+2247` (`ZTF26acbnivg`). Lead fades include two `1.6–2.3 um`-pivot disk seesaws (`2MASS J05465357+0000057`, `-1.32 mag`; `ASASSN-V J143326.54-405627.2`, `-0.67 mag`), two recurrent multi-year orbital eclipsers (`IRAS 05594-0925`, `P ~ 4.8 yr`; `ASASSN-V J215539.18+610524.4`, `P ~ 6.8 yr`), and an abrupt `-0.88 mag` drop below its 11-year floor in `Haro 4-287`. Live ZTF alerts independently confirm 2026 activity in `IRAS 04302+2247`, `IRAS 05594-0925` (`ZTF18acszxrt`), `Haro 4-287` (`ZTF17aaaoqll`), and `2MASS J05465357+0000057` (`ZTF19abuszal`).

| Sample (`|dm_D456| >= 0.50 mag`) | Valid YSOs | Verified events | Completeness-corrected rate (`10^-4 yr^-1`) [95% CI] |
|---|---:|---:|---:|
| Nearby outbursts (`d <= 1.5 kpc`) | 32,137 | 11 | 3.62 [1.81, 6.47] |
| Giant-SFR outbursts (`1.5–4.0 kpc`) | 39,684 | 4 | 1.04 [0.28, 2.65] |
| Nearby deep fades (`d <= 1.5 kpc`) | 32,137 | 14 | 4.48 [2.45, 7.51] |
| Giant-SFR deep fades (`1.5–4.0 kpc`) | 39,684 | 5 | 1.29 [0.42, 3.02] |

![Galactic sky distribution and stage-dependent rates](findings/assets/spherex-2025-2026-protostellar-outbursts-and-fades/population_rates.webp)

Across all `71,821` YSOs, embedded Class 0/I/Flat protostars erupt `6.0` times more frequently (`12/28,881` vs `3/42,940`, one-sided Fisher `p = 0.0020`) and suffer deep fades `7.9` times more frequently (`16/28,881` vs `3/42,940`, `p = 0.00011`) than Class II disks.

## Discussion

Three post-selection candidates were removed during final literature and color checks: one SIMBAD AGB candidate (`SPICY 47074`), one heavily reddened source with giant-like GLIMPSE colors (`AllWISE J170052.77-421603.6`), and one smooth `~6.5 yr` sinusoidal variable (`AllWISE J185506.86+060825.2`) outside the `800 d` periodicity window. Several nearby hosts appear as irregular or YSO variables in Park et al. (2021), VSX, or ASAS-SN; one nearby-box fade (`SPICY 7336` in Carina) lies beyond `1.5 kpc` by parallax (`0.25 +/- 0.19 mas`), and one Cyg OB7 outburst (`2MASS J21040102+5015570`) has a larger roll offset (`7.7 deg`) and prior `598 d` optical modulation. Medium-resolution `H/K`-band spectroscopy of `IRAS 03439+3233`, `SPICY 14613`, `2MASS J05414560-0755550`, and the `VVVv20` re-eruption will decisively establish their accretion states and `CO 2.3 um` bandhead profiles.
