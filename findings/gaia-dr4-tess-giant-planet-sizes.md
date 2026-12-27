---
id: gaia-dr4-tess-giant-planet-sizes
name: 'Gaia transits of 86 TESS planets are on average 1.01 ± 0.02 times as deep as published'
short_description: 'The 6% larger sizes proposed in 2025 fit worse; TGLC transits run 14% deeper than in raw TESS pixels on 21 stars'
claim: 'Han et al. (2025) proposed that published radii of TESS planets are about 6% too small. For the 86 of their 228 planets that Gaia DR4 can test (80 are larger than 8 Earth radii), Gaia transit depths are 1.01 ± 0.02 times the published ones and 0.91 ± 0.02 times those from their TGLC radii (146 control planets: 0.99 ± 0.01). On 21 stars with almost no neighbour light, transits in the TGLC aperture light curves are 14 ± 1% deeper than in the raw TESS pixels of the same sectors.'
claim_type: independent test of a published claim
kind: planet radius audit
uat:
- Exoplanets
- Transit photometry
- Light curves
- Astronomy data analysis
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/gaia-dr4-tess-giant-planet-sizes/figure.webp
  figure_caption: 'Top: Gaia transits of 86 TESS planets added up (black), with the dip expected from the published sizes (blue) and from the TGLC sizes (orange). Bottom: transit depths in raw TESS pixels (blue) and in TGLC aperture light curves (orange), each divided by the published depth, for 21 planets on stars with under 1% neighbour light. TOI-4641 b is deeper than published in both, unexplained.'
coords: null
identifiers:
- TGLC
- TESS-Gaia Light Curve
summary_rows:
- label: Gaia over published depth
  value: 1.01 ± 0.02
  dim: 86 planets, 345 Gaia visits
- label: Gaia over TGLC depth
  value: 0.91 ± 0.02
  dim: same visits; about 3 sigma
- label: Control planets
  value: 0.99 ± 0.01
  dim: 146 planets measured before TESS
- label: TGLC over raw TESS pixels
  value: 1.14 ± 0.01
  dim: 21 planets, under 1% neighbour light
reproduce:
  command: 'cd findings/code/gaia-dr4-tess-giant-planet-sizes/ && uv run --with numpy,pandas python check.py'
  files:
  - path: findings/code/gaia-dr4-tess-giant-planet-sizes/README.md
    label: What each file is, and what is weak
  - path: findings/code/gaia-dr4-tess-giant-planet-sizes/check.py
    label: The measured numbers on this page, from the tables
  - path: findings/code/gaia-dr4-tess-giant-planet-sizes/planets.csv
    label: 466 planets with the values used and their sources
  - path: findings/code/gaia-dr4-tess-giant-planet-sizes/visits.csv
    label: Every Gaia visit during a transit
  - path: findings/code/gaia-dr4-tess-giant-planet-sizes/sectors.csv
    label: 214 TESS star-sectors, raw pixels against TGLC
  - path: findings/code/gaia-dr4-tess-giant-planet-sizes/zero_test.csv
    label: The same Gaia test at random times
  - path: findings/code/gaia-dr4-tess-giant-planet-sizes/transit.py
    label: Light lost in a transit
  - path: findings/code/gaia-dr4-tess-giant-planet-sizes/collect_gaia.py
    label: Gaia light curves to visits.csv
  - path: findings/code/gaia-dr4-tess-giant-planet-sizes/collect_tess.py
    label: TESS files to sectors.csv
  - path: findings/code/gaia-dr4-tess-giant-planet-sizes/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Gaia DR4 epoch photometry from ESA; SPOC 2-minute and TGLC light curves from MAST; planet values from the NASA Exoplanet Archive and from the Zenodo record of Han et al. The light curves are not attached.
credit:
  observed_by: ESA Gaia (DPAC); NASA TESS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents, for the test. The claim tested, and the open table that made the test possible, are from Han et al. 2025. Binnenfeld et al. 2026 showed before us that transit depths from Gaia DR4 agree with published ones. The TGLC developers reported in September 2026 that setting the brightness level from the catalogue makes the transit of WASP-18 b 1.18% deep instead of 1.07 to 1.08%.'
data:
  survey: Gaia DR4; TESS
  release: Gaia DR4 epoch photometry; TGLC version 1 and SPOC 2-minute light curves, sectors 1 to 55; Han et al. 2025 tables (doi:10.5281/zenodo.15693253)
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). TESS is funded by NASA''s Science Mission Directorate; data via MAST at STScI. TGLC: Han & Brandt 2023, doi:10.17909/610m-9474. SPOC: Jenkins et al. 2016. Han et al. tables: CC BY 4.0. This work used the NASA Exoplanet Archive, operated by Caltech under contract with NASA. Limb darkening: Claret 2017 and 2019, via VizieR.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries, follow-ups, code files and pull requests
  - ADS (the 26 records citing Han et al. 2025, and full-text searches), arXiv
  - GitHub (code and issues of both versions of TGLC, code search), our index of December 2026 Zenodo records that mention Gaia DR4, VizieR
  result: 'No earlier test of the TGLC radii with Gaia found. Sizes of a TGLC depth excess were already published by its developers for three planets: the notes to TGLC 0.8.0 give WASP-18 b a dip of 1.18% after the catalogue step, 1.07 to 1.08% before it and 1.06% in the literature; pull request 19 there puts TGLC aperture depths 3% above the literature for WASP-4 b and 1% for TOI-519 b. Known before: Binnenfeld et al. 2026 (arXiv:2612.03385) find that Gaia DR4 depths of known planets agree closely with published ones; the notes to TGLC 0.8.0 (18 September 2026) warn that catalogue fluxes and modelled aperture fractions can change transit depths; issue 26 of the MIT version (mit-kavli-institute/tess-gaia-light-curve) finds depth scales 10.6% apart between the two versions, and notes that its star images add up to about 1.13 times the catalogue level; pull request 29 there finds stars 9% above that level; Lee et al. 2026 (arXiv:2606.18355) find TGLC, SPOC and JWST in agreement for GJ 367 b.'
reported_to: not yet
---

## Plain-language summary
When a planet crosses its star, the dip in light tells us the planet's size. A 2025 study proposed that planets found by NASA's TESS are typically 6% larger than published, because light from neighbouring stars fills in the dips. Gaia, a telescope with a sharper view, happened to look during many of these crossings. For the 86 planets it could test, nearly all of them giants, its dips fit the published sizes better than the larger ones.

## Introduction
Han et al. (2025) refitted 228 planets with TGLC, a set of TESS light curves with neighbour light removed (Han & Brandt 2023). They concluded that published radii are 6.1 ± 0.3% too small. Binnenfeld et al. (2026) already showed that Gaia DR4 transit depths of known planets agree with published ones; they did not test the TGLC radii. We add that test, and compare TGLC with raw TESS pixels on 21 stars with almost no neighbour light.

## Methods
For each Gaia visit during a transit we predicted the lost light from both radii and fitted one common factor for all planets. Errors come from redrawing the planets. Control planets were found from the ground and measured before TESS. For TESS we fitted the same transits in the raw pixel sum (SPOC SAP_FLUX, sky subtracted) and in the TGLC aperture light curve. TGLC's second light curve, fitted to the star image, shows no such excess on average but scatters widely (README).

## Results

| Gaia depth divided by | published | TGLC |
| :--- | :--- | :--- |
| 86 planets, G band | 1.01 ± 0.02 | 0.91 ± 0.02 |
| 84 planets, red band (other detectors) | 0.99 ± 0.02 | 0.90 ± 0.02 |
| Control, G band | 0.99 ± 0.01 | |

On 21 planets with under 1% neighbour light, the raw TESS pixels give 1.00 ± 0.01 of the published depth (no independent proof: most published depths come from TESS). TGLC gives transits 14 ± 1% deeper than those pixels. In ten other sectors (8 planets, under 3% neighbour light), where TGLC flags the star as near an edge, they are 40 ± 4% deeper.

| Ruled out | Test |
| :--- | :--- |
| Neighbour light as the cause | It could cause 0.5% where it is under 1%; there Han et al.'s table still has 6.0 ± 0.9% (60 planets) |
| A false signal in Gaia | Random times give 0.00 ± 0.01 |
| Different TGLC data | Our TGLC depths match their fits to 1% (80 sectors) |

## Discussion
The TGLC sizes miss by about 3 sigma, with 68% of the weight in ten planets; if the planets count more evenly, by 2.3 sigma. Two Gaia visits of TOI-1181 b lose 36% of the light, which no planet does; at full weight they would leave the question open. Two planets with Gaia dips deeper than either set predicts (TOI-4329 b, TOI-2109 b) blur the choice: the published sizes fit better in 90% of redraws, and in 99.9% without those two. The 30 planets with under 3% neighbour light do not decide alone. For faint stars our ratios stray by 5% either way (12 Kepler planets 0.95, 21 controls 1.06), unexplained.

The excess is not universal: Han et al. found none for Kepler planets or, as a weighted median, for 29 planets measured from the ground. TGLC takes each star's level from its catalogue magnitude; in September 2026 its developers reported that this step turns a 1.07% dip of WASP-18 b into 1.18%. SPOC count rates are 8% above the catalogue level on our stars, which would explain about half of the 14%. The developers of TGLC's MIT version found a similar offset before us: 9%, from 5.45 million stars in newer TESS images (pull request 29). The rest is open. The light curves used here predate TGLC 0.8.0, which also fixed the star-image model.

Small planets are not tested, and single radii in their list may still be right.
