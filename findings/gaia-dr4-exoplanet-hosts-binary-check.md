---
id: gaia-dr4-exoplanet-hosts-binary-check
name: "Many unconfirmed hot Neptunes orbit stars that Gaia DR4 flags as possible binaries"
short_description: "Gaia DR4 flags 53% of unconfirmed hot-Neptune-desert planets as possible binaries, but confirmed planets show no excess"
subtitle: "20,755 host entries matched · 53.4% vs 28.7% for unconfirmed candidates · 24.0% vs 24.3% for confirmed planets · filter tuned after DR4 was opened"
claim: "Among unconfirmed Kepler and TESS candidates, Gaia DR4 flags 186 of 348 hosts (53.4%) in the hot-Neptune desert as possible binaries, against 134 of 467 (28.7%) for Neptune-sized candidates on wider orbits. Confirmed planets show no difference (24.0% and 24.3%). The filter was recalibrated after DR4 was opened, so this is an exploratory result."
claim_type: archival survey
status: reported
kind: exoplanet-population
uat:
  - Exoplanets
  - Hot Neptunes
  - Astrometric binary stars
  - Transits
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-28"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-exoplanet-hosts-binary-check/figure.webp
  figure_caption: "Left: change in radius-valley depth under three filters. Right: share of flagged hosts in and outside the desert"
  crosshair: false
coords: null
identifiers: []
summary_rows:
  - label: "unconfirmed candidates"
    value: "53.4% vs 28.7% flagged"
    dim: "186 of 348 in the desert, 134 of 467 outside; odds ratio 2.85, p = 9e-13"
  - label: "confirmed planets"
    value: "24.0% vs 24.3% flagged"
    dim: "31 of 129 and 82 of 338; p = 1.00"
  - label: "filter fixed in advance"
    value: "64.2% vs 53.9% flagged"
    dim: "candidates and confirmed together; odds ratio 1.53, p = 4e-4"
  - label: "Kepler radius valley"
    value: "17% deeper, p = 0.012"
    dim: "recalibrated filter; 9% deeper, p = 0.19, with the filter fixed in advance"
  - label: "valley slopes"
    value: "period -0.097 ± 0.012, mass +0.155 ± 0.030"
    dim: "recalibrated filter; metallicity and age slopes agree with zero"
reproduce:
  command: "python3 findings/code/gaia-dr4-exoplanet-hosts-binary-check/verify_finding.py"
  files:
    - path: findings/code/gaia-dr4-exoplanet-hosts-binary-check/verify_finding.py
      label: "Recomputes the quoted numbers from the tables (standard library only)"
    - path: findings/code/gaia-dr4-exoplanet-hosts-binary-check/valley_depth.csv
      label: "Radius-valley depth before and after each filter, with random-removal tests"
    - path: findings/code/gaia-dr4-exoplanet-hosts-binary-check/desert_binary_counts.csv
      label: "Flagged and total hosts in the desert and the comparison region"
    - path: findings/code/gaia-dr4-exoplanet-hosts-binary-check/valley_slopes.csv
      label: "Radius-valley slopes for both filters and estimators"
  repo: null
  data_inputs: "Gaia DR4; NASA Exoplanet Archive confirmed-planet, Kepler DR25 and TESS candidate tables"
credit:
  observed_by: "ESA Gaia mission; NASA Kepler and TESS missions"
  prior_work: "Planet and candidate lists: NASA Exoplanet Archive"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Gaia DR4, Kepler and TESS"
  release: "Gaia Data Release 4; NASA Exoplanet Archive tables, December 2026"
  usage_rules: "All inputs are public archive products."
known_check:
  date: "2026-12-28"
  sources:
    - "Existing SkyDex pages searched by topic"
  result: "No SkyDex page on this test was found. ADS, OpenAlex and arXiv were not searched for a matching Gaia DR4 study, so no priority is claimed."
reported_to: "not yet"
---

## Plain-language summary

A hidden second star can make a planet look smaller than it is, or mimic a planet entirely. Gaia DR4 flags possible second stars around half of the unconfirmed planets in the "hot-Neptune desert", a region where few real planets are expected. Confirmed planets there show no such excess.

**Read this first.**

- **The main numbers are exploratory.** The filter fixed before opening DR4 flagged almost half of all hosts, including many bright single stars. We recalibrated it afterwards, and the headline uses the new version.
- **With the fixed filter the valley result is not significant** (Kepler p = 0.19; all surveys p = 0.43).
- **A flag is not proof** of a second star, or of a false planet.
- **Confirmation removes binaries**, so the lack of an excess among confirmed planets is partly built in.

## Introduction

Small planets are rare near 1.8 Earth radii, a gap called the radius valley. Neptune-sized planets are also rare on very short orbits. Unseen companion stars could blur both features. Gaia DR4 offers new tests for such companions.

## Methods

We matched 20,755 host entries (17,333 separate stars) to Gaia DR4. The recalibrated filter flags a star for RUWE above 1.2, a DR4 orbit or acceleration, multiple image peaks, a bright neighbour within 4 arcseconds, or two sets of spectral lines. Before the results were opened, the fixed filter found 314 of 321 known close pairs. We compared each change in valley depth with 500 random removals of the same size.

## Results

| Planets | Filter | Desert | Wider orbits | p |
|---|---|---:|---:|---:|
| Candidates and confirmed | fixed in advance | 306/477 (64.2%) | 434/805 (53.9%) | 4e-4 |
| Unconfirmed only | recalibrated | 186/348 (53.4%) | 134/467 (28.7%) | 9e-13 |
| Confirmed only | recalibrated | 31/129 (24.0%) | 82/338 (24.3%) | 1.00 |

Three separate signs agree for unconfirmed candidates: RUWE above 1.2 (20.7% against 5.1%), a DR4 orbit or acceleration (26.4% against 12.9%) and a bright neighbour (30.5% against 13.1%).

Removing flagged hosts deepened the Kepler valley from 0.272 to 0.319, or 17% (p = 0.012). For all surveys together the gain was 7% (p = 0.06). Flagged hosts are not clearly more common inside the Kepler valley than outside (27.6% against 24.2%, p = 0.17), so binaries do not explain most planets found there.

## Discussion

The candidate excess fits many false positives, such as eclipsing binaries blended with the target. It makes these flags useful for choosing which candidates to check first. The valley moves to smaller radii at longer periods, with slope −0.097 ± 0.012, or −0.078 ± 0.015 with the fixed filter. Its slope with stellar mass is +0.155 ± 0.030. Both fit planets losing gas to starlight, but the mass slope rises to about +0.26 for Sun-like stars alone and does not single out one mechanism.
