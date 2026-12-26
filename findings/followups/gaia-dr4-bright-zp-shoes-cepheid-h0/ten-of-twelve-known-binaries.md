---
parent: gaia-dr4-bright-zp-shoes-cepheid-h0
id: ten-of-twelve-known-binaries
title: "Ten of the 12 new binary Cepheids were listed as binaries before"
kind: correction
author: "Parithosh (@parithosh), with AI models (GPT-6.2 Sol, Claude Opus 5.6)"
date: 2026-12-25
summary: "Earlier catalogues already list ten of the 12 'newly detected' binary Cepheids as binaries or suspects, and all three orbits were known, with periods that match Gaia's. BN Pup and VX Per look new. The H0 result is not affected."
reproduce:
  command: python3 findings/followups/gaia-dr4-bright-zp-shoes-cepheid-h0/code/ten-of-twelve-known-binaries/check_binaries.py
  files:
    - path: findings/followups/gaia-dr4-bright-zp-shoes-cepheid-h0/code/ten-of-twelve-known-binaries/check_binaries.py
      label: "Looks up the 12 stars in two earlier catalogues"
    - path: findings/followups/gaia-dr4-bright-zp-shoes-cepheid-h0/code/ten-of-twelve-known-binaries/output.txt
      label: "Output of the script on 25 December 2026"
    - path: findings/followups/gaia-dr4-bright-zp-shoes-cepheid-h0/code/ten-of-twelve-known-binaries/kervella2019_ceppma.csv
      label: "Binary types of the 12 stars, from Kervella et al. 2019 (VizieR)"
    - path: findings/followups/gaia-dr4-bright-zp-shoes-cepheid-h0/code/ten-of-twelve-known-binaries/shetye2024_table1.csv
      label: "Binary status of the 12 stars, from Shetye et al. 2024 (VizieR)"
    - path: findings/followups/gaia-dr4-bright-zp-shoes-cepheid-h0/code/ten-of-twelve-known-binaries/shetye2024_orbits.csv
      label: "Orbital periods of the 12 stars, from Shetye et al. 2024 (VizieR)"
  data_inputs: "VizieR J/A+A/623/A116 and J/A+A/690/A284; Gaia DR4 nss_two_body_orbit"
evidence:
  - label: "Listed before as binary or suspect"
    value: "10 of 12"
  - label: "Orbits known before"
    value: "R Cru, YZ Car, V636 Sco"
  - label: "No earlier listing found"
    value: "BN Pup, VX Per"
---

AI models did this check for Parithosh. Two models worked separately from the public data.

## What differs

The short description and the claim report 12 new binary Cepheids. We looked them up in [Kervella et al. 2019](https://doi.org/10.1051/0004-6361/201834210), which includes the older list of Szabados, and in [Shetye et al. 2024](https://doi.org/10.1051/0004-6361/202450185).

- **Nine are typed as spectroscopic binaries in the 2019 table:** YZ Car, R Cru, AP Pup, AP Sgr, R Mus, RV Sco, KN Cen, RY CMa and T Mon. The tenth, V636 Sco, appears in the same paper with a published orbit.
- **The three orbits were known:**

| Star | Gaia DR4 period (d) | Published before (d) |
|---|---:|---:|
| R Cru | 238.6 ± 1.0 | 237.62 ± 0.03 (2024) |
| YZ Car | 821.3 ± 17.1 | 830.02 ± 0.11 (2024) |
| V636 Sco | 1,346.9 ± 23.1 | 1,323 (2019, from earlier work) |

We suggest "12 Cepheids with a new Gaia DR4 binary solution, ten of them known or suspected binaries", with credit to these papers.

## What holds up

- The Gaia solutions are new measurements, and their agreement with the older orbits is a good check on both.
- The two follow-ups on the parallax offset are not affected.
- We get H0 = 72.5 to 72.6 km/s/Mpc for the 53 stars with the entry's own offset, against 72.63. Leaving out the 12 binaries is still sensible.

## Where we could be wrong

- "New" may have meant new in Gaia's tables. The entry says so in one place, but the short description and the claim do not.
- Some of the older flags are weak. The 2024 paper calls RV Sco only suspected, and the evidence for AP Sgr is thin.
- For BN Pup and VX Per we found no earlier listing in these sources; there may be one elsewhere.
