---
id: fashi-dr2-galactic-recombination-lines
name: "Galactic hydrogen candidates in the FASHI DR2 galaxy catalogue"
batch_count: 21
short_description: "Four signals line up with hydrogen in one Milky Way nebula"
claim: "Four FASHI DR2 extragalactic entries toward Sh 2-235 match the complete in-band H167α–H170α sequence at the nebula's velocity. They are the strongest of 21 candidate Galactic recombination-line identifications in ten fields."
claim_type: link
kind: "Galactic radio recombination line candidates"
uat: ["H II regions", "Radio spectroscopy", "H I line emission"]
moving: false
discoverer: "@uson1x"
discovered_date: "2026-12-26"
viewer: figure
images:
  survey: dss2
  fov_arcsec: 900
  crosshair: false
  figure: findings/assets/fashi-dr2-galactic-recombination-lines/s235.png
  figure_caption: "S235 velocities from FAST frequencies under two line assignments. The dashed line marks the NRAO H91α and H92α measurement."
coords:
  ra_deg: 85.254748
  dec_deg: 35.854209
identifiers:
  - "Sh 2-235"
  - "WISE H II G173.599+02.803"
  - "FASHI 20260043657"
  - "FASHI 20260043649"
  - "FASHI 20260043646"
  - "FASHI 20260043647"
summary_rows:
  - label: "DR2 candidates"
    value: "21 rows in 10 fields"
    dim: "16 in five fields with multiple transitions"
  - label: "S235 separation"
    value: "0.49–1.31′"
    dim: "from WISE centre"
  - label: "S235 H I interpretation"
    value: "56–298 Mpc"
    dim: "catalogue distances"
  - label: "S235 recombination"
    value: "−22.45 to −20.79 km/s"
    dim: "four DR2 lines, radio LSRK"
  - label: "Independent measurement"
    value: "−23.07 ± 0.10 km/s"
    dim: "Quireza et al. (2006)"
reproduce:
  command: "python findings/code/fashi-dr2-galactic-recombination-lines/audit.py"
  files:
    - path: findings/code/fashi-dr2-galactic-recombination-lines/README.md
      label: "Methods, controls, data credits and limitations"
    - path: findings/code/fashi-dr2-galactic-recombination-lines/audit.py
      label: "Download public tables, test both releases and verify outputs"
    - path: findings/code/fashi-dr2-galactic-recombination-lines/plot.py
      label: "Draw S235 velocities"
    - path: findings/code/fashi-dr2-galactic-recombination-lines/matches.csv
      label: "21 DR2 and eight DR1 candidates"
    - path: findings/code/fashi-dr2-galactic-recombination-lines/all_pairs.csv
      label: "All FAST and WISE pairs within 8 arcmin"
    - path: findings/code/fashi-dr2-galactic-recombination-lines/alternatives.csv
      label: "Alternative line coincidences through Δn = 10"
    - path: findings/code/fashi-dr2-galactic-recombination-lines/trials.csv
      label: "All DR2 control trials"
    - path: findings/code/fashi-dr2-galactic-recombination-lines/summary.json
      label: "Sensitivity, controls and S235 checks"
  data_inputs: "FASHI DR1 Table 2, FASHI DR2 NADC 10.12149/103421 and WISE H II V3.0 CSV. URLs and file checks in audit.py."
credit:
  observed_by: "FAST / FASHI collaboration (Zhang et al.), WISE H II catalogue (Anderson et al.) and the radio observers listed in matches.csv."
  measured_by: "Original survey teams measured the lines. OpenAI Codex agents computed and checked the associations."
  found_by: "OpenAI Codex agents under @uson1x's direction performed the search, analysis, plotting and drafting."
data:
  survey: "FAST All Sky H I Survey, WISE Catalog of Galactic H II Regions"
  release: "FASHI DR1 and DR2, WISE H II V3.0"
  usage_rules: "Public catalogues. FAST/NAOC acknowledgment, NADC citation and original line references in accompanying methods and tables. Derived quantities only."
known_check:
  date: "2026-12-26"
  sources: ["Zhang et al. DR1 §4.5 Fig. 12 and DR2", "WISE H II V3.0", "Quireza et al. 2006", "Anderson et al. 2019", "Skydex index", "arXiv and web", "OpenAlex and Zenodo exact names J054058.77+355120.1 and J054058.60+355146.6"]
  result: "Known nebula, velocities and contamination mechanism. DR1 already shows an RRL near the H167α frequency with decimal coordinates in this field. No earlier listing of these four DR2 IDs as a single recombination sequence located in the searches."
reported_to: "not yet"
---

## Plain-language summary

Four signals in a galaxy survey seem to come from distances between 56 and 298 million parsecs. All four frequencies also fit hydrogen in one glowing cloud in our own Galaxy, where electrons settling into lower orbits emit a predictable series of radio lines.

## Introduction

A check prompted by [Ruturaj Bhosale's audit](https://skydex.org/fashi-dr1-dark-galaxy-candidates-dr2-audit) turned up two DR1 signals near Sh 2-235, outside the dark-galaxy sample, at the expected frequencies of H211β and H214β. [Zhang et al. already illustrated a recombination line](https://zcp521.github.io/pub/fashi.pdf#page=19) at 1399.43458 MHz in DR1, with decimal coordinates near S235 but a conflicting sexagesimal label, and [DR2 warns of residual contamination](https://arxiv.org/abs/2606.31539).

## Methods

The search compared all 156,411 DR2 entries against 2,510 [WISE H II regions](https://astro.phys.wvu.edu/wise/) with spectroscopy, testing every in-band hydrogen α and β transition and every listed velocity component. It retained rows within 3′, with catalogue W50 ≤ 60 km/s and radio velocity within 15 km/s of the reference after conversion to the kinematic local standard of rest. Controls repeated the full search with shifted sky positions, shifted rest frequencies and shuffled measurements.

## Results

Of 21 candidate rows, 16 lie in five fields with multiple distinct transitions. Toward S235, all four available α transitions remain even at 1.5′ and 5 km/s, close to the independent [H91α and H92α result of −23.07 ± 0.10 km/s](https://arxiv.org/pdf/astro-ph/0603133#page=24) and the [Green Bank Telescope measurement near −23 km/s](https://arxiv.org/abs/1904.12029).

| DR2 ID | MHz | Proposed line | LSRK km/s ± formal error |
| --- | ---: | --- | ---: |
| 20260043657 | 1399.4270 | H167α | −20.79 ± 0.66 |
| 20260043649 | 1374.6644 | H168α | −22.04 ± 0.76 |
| 20260043646 | 1350.4781 | H169α | −22.27 ± 1.02 |
| 20260043647 | 1326.8556 | H170α | −22.45 ± 0.77 |

No frequency shift among 200 produced a multi-line field, but 34 of 2,000 regional WISE velocity shuffles reached five such fields when real FAST spectra stayed together.

## Discussion

The S235 centroids span 9–88″ within an extended nebula, and the releases share observations. The controls are exploratory, single lines can coincide by chance, and He243γ could blend with H169α. Mapping all six predicted lines at common resolution would test whether their profiles follow the same gas and reveal any superposed 21 cm galaxies.
