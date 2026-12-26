---
parent: gaia-dr4-100pc-dyson-audit-dippers
id: asassn-neowise-tess-gaia-4498941035267186304
title: "ASAS-SN caught the 2.28 mag dip on the same night, and the warm dust itself varies"
kind: follow-up
author: "Miki Habryn (@dichro), with Claude (AI model, Anthropic)"
date: 2026-12-26
summary: "ASAS-SN independently saw Gaia DR4 4498941035267186304 at 6 +- 5% of normal V light within minutes of Gaia's deepest point (2017-08-10). Deep dips cluster in 2017 and 2019, and NEOWISE shows its warm dust changing over years."
evidence:
  - label: "Same-night confirmation"
    value: "MJD 57975.37: Gaia BP at 5% of normal; ASAS-SN V at 6 +- 5% (6 exposures)"
  - label: "Dip history 2014-2026"
    value: "ASAS-SN: 17 of 382 good nights dimmed in V and 32 of 1,011 in g; 14 nights below 30%, 11 of them in 2017 Jul-Sep and 2019 Sep-Oct"
  - label: "Dust variability"
    value: "NEOWISE W2 visit scatter 0.051 mag vs 0.005-0.008 for 7 field stars; 0.22 mag brighter in 2021 Mar than in 2014 Mar, W1 only 0.08"
  - label: "Rotation"
    value: "TESS sectors 26, 40, 80 favour 5.2-5.4 d, not the 2.13 d in the DR4 rotation table"
reproduce:
  command: python3 findings/followups/gaia-dr4-100pc-dyson-audit-dippers/code/asassn-neowise-tess-gaia-4498941035267186304/analyze.py
  files:
    - path: findings/followups/gaia-dr4-100pc-dyson-audit-dippers/code/asassn-neowise-tess-gaia-4498941035267186304/analyze.py
      label: Dip counts, NEOWISE scatter against controls, TESS periods
    - path: findings/followups/gaia-dr4-100pc-dyson-audit-dippers/code/asassn-neowise-tess-gaia-4498941035267186304/asassn_nightly.csv
      label: ASAS-SN nightly fluxes, 2014-2026
    - path: findings/followups/gaia-dr4-100pc-dyson-audit-dippers/code/asassn-neowise-tess-gaia-4498941035267186304/neowise_visits.csv
      label: NEOWISE visits, star and 7 controls
    - path: findings/followups/gaia-dr4-100pc-dyson-audit-dippers/code/asassn-neowise-tess-gaia-4498941035267186304/tess_3h.csv
      label: TESS 3-hour medians
    - path: findings/followups/gaia-dr4-100pc-dyson-audit-dippers/code/asassn-neowise-tess-gaia-4498941035267186304/gaia_dr4_epochs.csv
      label: Gaia DR4 epoch photometry
  data_inputs: "ASAS-SN Sky Patrol V3 star 88255858; IRSA neowiser_p1bs_psd; Gaia DR4 EPOCH_PHOTOMETRY"
plot:
  mode: timeseries
  x_label: "MJD"
  y_label: "Flux relative to normal"
  series:
      - label: "ASAS-SN V, nightly"
        color: "#1d4ed8"
        style: points
        points:
          - [57944.39, 0.925, 0.088]
          - [57948.46, 1.036, 0.062]
          - [57949.31, 0.684, 0.049]
          - [57952.25, 1.054, 0.071]
          - [57955.47, 0.043, 0.068]
          - [57958.46, 0.605, 0.062]
          - [57959.43, 0.045, 0.073]
          - [57960.45, 0.127, 0.040]
          - [57964.16, 0.360, 0.071]
          - [57966.29, 0.278, 0.091]
          - [57973.39, 0.712, 0.097]
          - [57975.36, 0.058, 0.050]
          - [57978.38, 0.988, 0.042]
          - [57979.28, 0.786, 0.056]
          - [57981.37, 0.323, 0.046]
          - [57982.39, 0.978, 0.059]
          - [57983.33, 1.056, 0.051]
          - [57984.39, 1.044, 0.059]
          - [57985.30, 0.052, 0.047]
          - [57989.33, 1.137, 0.052]
          - [57992.29, 0.437, 0.037]
          - [57997.31, 0.349, 0.058]
          - [58003.32, 1.022, 0.099]
          - [58008.31, 0.866, 0.038]
          - [58013.30, 0.888, 0.067]
          - [58016.27, 0.975, 0.052]
          - [58018.27, 0.606, 0.039]
          - [58020.26, 0.960, 0.040]
          - [58023.13, 0.256, 0.054]
          - [58029.25, 0.731, 0.107]
          - [58035.00, 0.925, 0.079]
          - [58036.23, 0.954, 0.071]
          - [58037.23, 0.902, 0.066]
      - label: "Gaia DR4 BP"
        color: "#ff3d5a"
        style: points
        points:
          - [57975.37, 0.053]
          - [57992.69, 0.981]
          - [57992.87, 0.910]
          - [58028.66, 0.700]
          - [58066.89, 0.936]
          - [58067.07, 1.000]
---

## Findings
This concerns Gaia DR4 4498941035267186304. The parent entry reported its dips first (2026-12-14). We found them independently on 2026-12-24, working with Claude, an AI model by Anthropic, and add other surveys here.

- **The deepest dip is real.** On 2017-08-10 (MJD 57975.37) Gaia measured BP at 5% of normal. Six ASAS-SN exposures, averaging within minutes of Gaia, found V at 6 +- 5%. Eight neighbours were normal on the star's 14 deepest nights ([details](https://ac.gnrl.se/entries/c813dd2ae4bb093251d60b4e95a29d43)).
- **It recurs without a clear period.** Of 14 nights below 30% of normal, seven fall in 2017 July to September and four in 2019 September to October. The other three are less secure: controls show an isolated deep night now and then.
- **The dust changes.** NEOWISE W2 brightened by 0.22 mag from 2014 March to 2021 March, then mostly faded. W1 changed less. Visit-to-visit scatter in W2 is 0.051 mag, against 0.005 to 0.008 for seven field stars ([details](https://ac.gnrl.se/entries/0987932689d6bbc5915f5c5727e5ca36)).
- **The rotation period needs a second look.** The parent quotes 2.13 days from the DR4 table. TESS favours 5.2 to 5.4 days in three sectors, with at most a quarter of that power near 2.13 days.
- **Credit for the parent's other star.** Gaia DR4 4936999799344230400 (TIC 311410991) is already listed as an aperiodic dipper from TESS sector 2 by Capistrant et al. (2022, ApJS 263, 14), so its variability was published before Gaia DR4. We did not find 4498941035267186304 in that catalogue.
- **Youth is plausible, not settled.** Sgro & Song (2021) give 38 (+3, -4) Myr, but such ages can fail for M dwarfs ([notes and corrections](https://ac.gnrl.se/entries/76877243a374bb103380bf4f7b9e3bbc)).
