---
id: gaia-dr4-multisurvey-audit
name: "Five Operational Artifact Traps in Gaia DR4 and Multi-Survey Photometry"
discoverer: "Nicolas Boutin (@NicolasBoutin59)"
discovered_date: "2026-12-28"
short_description: "A second brightness check in Gaia DR4 kept all 18 deep eclipse dips a blanket flag cut drops, with an open vet kit."
claim: "Across 15,000 public Gaia DR4 stars matched on exact transit_id, 10,851/10,974 (98.88%) hardware-clean Bit 7-kept BP/RP spikes leave broadband G within |Delta G| < 0.20 mag. On 18 cataloged I/358 variable-star hosts, color-dependent same-transit screening retains 267/285 (93.7%) matched epochs and all 18/18 deep dimming minima, versus 126/285 (44.2%; 0/21 ECL_DEEP) under blanket Bit 7 rejection."
claim_type: archival audit
kind: archival-audit
moving: false
uat:
  - Time domain astronomy
  - Stellar photometry
  - Astrometry
  - Variable stars

viewer: figure
images:
  figure: findings/assets/gaia-dr4-multisurvey-audit/figure1.webp
  figure_caption: "Gaia DR4 BP/RP vs. same-transit G across 15k stars (left); Eq. (1) keeps 267/285 matched variable-host epochs vs. 126/285 Bit-7 cut."

summary_rows:
  - label: Gaia DR4 sample
    value: "15,000 stars"
  - label: Flat G among matched spikes
    value: "98.88%"
    dim: "10,851/10,974"
  - label: Matched variable epochs kept
    value: "93.7% vs 44.2%"
    dim: "267/285 vs 126/285"
  - label: Deep eclipse minima kept
    value: "18/18"
    dim: "0/21 under Bit 7 cut"

reproduce:
  command: "python3 findings/code/gaia-dr4-multisurvey-audit/gaia_dr4_multisurvey_vet_kit.py --self-test"
  files:
    - path: findings/code/gaia-dr4-multisurvey-audit/gaia_dr4_multisurvey_vet_kit.py
      label: "Zero-dependency Python 3.10+ verification toolkit v1.2.0 (MIT, 26/26 self-tests)"
    - path: findings/code/gaia-dr4-multisurvey-audit/VALENCY_PAPER1_VERIFIED_EVIDENCE_TABLES_20261228.json
      label: "Public v3 verified evidence tables, cohort manifests, and worked examples (CC-BY-4.0)"
  repo: "https://github.com/NicolasBoutin59/gaia-dr4-multisurvey-vet-kit/tree/ecaca981143ade56cb3e7698b87f905772a7cece"
  data_inputs: "Six public ESA Gaia DR4 CDN EpochPhotometry Parquet shards, VizieR I/358, TESS MAST FFIs/SPOC, ZTF DR24, and unWISE W3 maps listed in VALENCY_PAPER1_VERIFIED_EVIDENCE_TABLES_20261228.json."

credit:
  observed_by: "ESA Gaia/DPAC, NASA/MIT TESS, ZTF, WISE/NEOWISE, unWISE, and LAMOST survey teams"
  measured_by: "Nicolas Boutin"
  found_by: "Nicolas Boutin (@NicolasBoutin59)"

data:
  survey: "Gaia, TESS, ZTF, WISE/NEOWISE, unWISE"
  release: "Gaia DR4, TESS Sectors 110 & 64, ZTF DR24, AllWISE/NEOWISE/unWISE"
  usage_rules: "Public archival data; companion toolkit under MIT and evidence tables under CC-BY-4.0."

known_check:
  date: "2026-12-28"
  sources:
    - "SkyDex repository search"
    - "Valency W_kumw329s v3 evidence tables"
  result: "Archival methodology audit of public multi-survey catalogs; no new individual astronomical object discovery claimed."

reported_to: "Published on Valency (W_kumw329s, doi:10.83295/un4w-rhm8)"
---

## Plain-language summary

During a deep eclipse, a star can fade so sharply that quality filters flag the visit as an outlier. Comparing Gaia's blue and red light against broadband light from the same pass kept all 18 deep eclipse dips in cataloged variables while catching single-camera crowding spikes.

## Introduction

Gaia DR4 and paired TESS, ZTF, and WISE workflows routinely rely on summary flags. How often does a large `BP` or `RP` excursion leave `G` flat during the same pass, and what checks catch pointing, astrometric, velocity, and infrared traps? Full audit: [Valency (`W_kumw329s`)](https://doi.org/10.83295/un4w-rhm8).

## Methods

We sampled 15,000 public Gaia DR4 stars from six ESA CDN Parquet shards and matched isolated `BP`/`RP` excursions (`>=1.25 mag`) to clean `G` by exact `transit_id` (`~25-35 s` offset). Flux conservation, `Delta G_pred = -2.5 log10[1 + f_band (10^(-0.4 Delta m_band) - 1)]` (Equation 1, ESA DR4 v3.5 passbands), was tested against blanket DPAC `Bit 7` cuts on 18 VizieR `I/358` variable-star hosts (292 triggers; 285 matched). Companion checks audited TESS S110/S64 pixels, `all_source_astrometry` joins (689 orbits), RVS `Bit 20`/`Bit 54` masks (678 targets), and ZTF DR24 / unWISE `W3`.

## Results

With hardware cuts applied and `Bit 7` kept, 10,851/10,974 matched spikes (98.88%) left `G` within `|Delta G|<0.20 mag`, as did 49/50 (98.00%) clearing Bits 6, 7, and hardware flags (`&8682==0`, acq Bit 12=0; those 52 hosts show elevated crowding vs. 14,766 controls: `C*` MWU `p=2.22e-12`, 6.7x `odd_win` Fisher `p=2.16e-6`, 5.6x 3.5" neighbor Fisher `p=4.04e-7`). On 285 matched `I/358` epochs, `Bit 7` cuts kept 126 (44.2%; censoring 163/292 triggers and 21/21 `ECL_DEEP`), while Equation (1) kept 267 (93.7%) and all 18/18 deep dimming minima.

| Audit | Cohort result |
| --- | --- |
| TESS S110/S64 | `Q==0` dips track `>2 px` WCS jumps (`0.930/0.919x` 7x7 recovery); S64 bleed leaves `+0.009%` target flux; 60-90" wings add 1.9-24.8% |
| Gaia astrometry | `all_source_astrometry` restores nonzero `ipd_frac_multi_peak` in 35/689 orbits (5.08%) and 160/689 (23.22%) combined IPD |
| Gaia RVS | Same-row `(Bit 20 & valid & inv==0)` hits 3,400/16,320 transits (20.83%) in 435/678 targets (43/43 outliers, perm `p<=1e-5`); `Bit 54` scales `0.146 a_0/K_1` |
| ZTF & unWISE W3 | SPOC `PDCSAP` rules out QLP offsets; ZTF 2D plane (`R^2_LOO=0.928`) reduces 10.2 to +0.071 sigma; unWISE `W3` 675-grid spans -4.0% to +37.3% (`<=+1.48 sigma` stat) |

## Discussion

Flat `G` alone does not prove an artifact on red stars or `<30 s` flares, and `I/358` proves host variability rather than per-epoch truth. Rates describe audited cohorts as user checks, not survey errors; testing against independently timed eclipses in fresh DR4 fields is next. MIT code (`26/26` tests) and three worked examples live at [GitHub](https://github.com/NicolasBoutin59/gaia-dr4-multisurvey-vet-kit) (updates on X: [@MonkeyDAstro59](https://x.com/MonkeyDAstro59)), supported by Emergent Ventures.
