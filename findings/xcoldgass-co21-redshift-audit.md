---
id: xcoldgass-co21-redshift-audit
name: "When two galaxy redshifts are the same number in xCOLD GASS"
short_description: "For 103 galaxies, the catalog lists exactly the same redshift for molecular gas and optical light"
claim: "In the 2017 xCOLD GASS release, Z_CO21 equals Z_SDSS exactly for all 103 WILMA and none of 88 FTS CO(2–1) detection flags. The WILMA field supplies no independent gas velocity for an optical comparison."
claim_type: audit
kind: molecular-line-catalog-audit
moving: false
hunt: multiwavelength-galaxy-connections
uat:
  - Galaxy spectroscopy
  - Molecular gas
  - Millimeter-wave spectroscopy
  - Catalogs
discoverer: "@uson1x"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/xcoldgass-co21-redshift-audit/audit.png
  figure_caption: "Top, CO(2–1) offsets from the optical redshift for 73 high-quality pairs. The diagonal denotes agreement between the measured midpoint and the catalog. Below, the strongest WILMA detection, with each line scaled to its own peak."
coords: null
identifiers:
  - "xCOLD GASS, Saintonge et al. 2017, DOI 10.3847/1538-4365/aa97e0"
  - "xCOLDGASS_PubCat.fits, Z_CO21 and Z_SDSS"
  - "GASS 25327 (Mrk 789)"
  - "GASS 11956"
summary_rows:
  - label: exact optical matches
    value: "103/103 WILMA, 0/88 FTS"
    dim: "CO(2–1) rows with detection flag 1"
  - label: other CO transition
    value: "0/332 exact matches"
    dim: "CO(1–0) detections with a positive redshift"
  - label: median absolute midpoint difference
    value: "19.0 vs 3.1 km/s"
    dim: "WILMA (48) and FTS (25), measured relative to catalog CO(2–1)"
  - label: GASS 25327
    value: "+85.5 km/s midpoint"
    dim: "Flux centroid +59.8 km/s, catalog offset 0"
reproduce:
  command: "python3 findings/code/xcoldgass-co21-redshift-audit/audit.py --fetch && python3 findings/code/xcoldgass-co21-redshift-audit/figure.py"
  files:
    - path: findings/code/xcoldgass-co21-redshift-audit/audit.py
      label: Catalog validation, spectral fits, controls and bootstraps
    - path: findings/code/xcoldgass-co21-redshift-audit/figure.py
      label: Rebuild the figure from the released spectra
    - path: findings/code/xcoldgass-co21-redshift-audit/velocity_check.csv
      label: Measured offsets and equality flags by GASS ID for 336 observed galaxies
    - path: findings/code/xcoldgass-co21-redshift-audit/README.md
      label: Data dictionary, validation details and limitations
  data_inputs: "IRAM LP008 public FITS and ASCII spectra and xCOLDGASS_PubCat.fits, plus the machine-readable table from IOP, ApJS 233, 22."
credit:
  observed_by: "Saintonge et al. and the xCOLD GASS team, IRAM 30 m telescope, and SDSS"
  measured_by: "OpenAI Codex agents working for @uson1x"
  found_by: "@uson1x using OpenAI Codex"
data:
  survey: "xCOLD GASS and SDSS"
  release: "Saintonge et al. 2017, ApJS 233, 22"
  usage_rules: "This work made use of the xCOLDGASS IRAM-30m legacy survey (Saintonge et al. 2011, 2017). Public data remain with the survey."
known_check:
  date: "2026-12-26"
  sources:
    - "Skydex index and finding text"
    - "Saintonge et al. 2017 and public IRAM, UCL and IOP files"
    - "arXiv, OpenAlex, Zenodo and web searches for xCOLD GASS and Z_CO21"
  result: "Found the published field definition and examples but no earlier report of this exact split in the sources searched. CDS mirrors were unavailable. This analysis makes no claim of a new object."
reported_to: "not yet"
---

## Plain-language summary

Two telescopes can measure how fast a galaxy is receding by looking at different kinds of light. For 103 galaxies, comparing the two catalog entries would give perfect agreement even when the radio spectrum shows a shift.

## Introduction

The [xCOLD GASS release](https://doi.org/10.3847/1538-4365/aa97e0) describes `Z_CO21` as a redshift from the carbon monoxide CO(2–1) line. While comparing gas profiles, we noticed that many of those values exactly match the optical redshift `Z_SDSS`.

## Methods

We read the FITS table with Astropy and independently decoded its binary rows, then matched the spectrometer name in each [IRAM spectrum](https://www.iram.fr/ILPA/LP008/) by GASS ID. The relevant columns agree across the UCL, IRAM and publisher copies. For 73 galaxies with both CO lines detected at signal-to-noise ≥8, width flags 1 or 2 and widths ≥80 km/s, we measured the midpoint of the two half-height edges and a flux-weighted centroid without using either catalog CO redshift.

## Results

The equality spans all 202 WILMA observations, including 99 nondetections, and none of the 134 FTS observations. Among the WILMA detections, swapping the optical galaxy gives only 8 exact matches in 10,506 distinct ordered pairs.

| CO(2–1) check | WILMA | FTS |
|---|---:|---:|
| Exact matches among detection flags | 103/103 | 0/88 |
| Median absolute midpoint difference from catalog, km/s | 19.0 | 3.1 |
| 95% galaxy bootstrap interval, km/s | 14.7–25.6 | 1.0–3.4 |
| Midpoint and centroid both >20 km/s to the same side | 12/48 | 0/25 |

In GASS 25327, the highest signal-to-noise example, the midpoint and centroid exceed the listed value by 85.5 and 59.8 km/s respectively.

## Discussion

Spectrometer, sample selection and redshift range change together, so the pattern cannot identify its cause. An optical reference may have been used deliberately, and an asymmetric line can have several defensible centers. Until the survey team can compare the original line fits with the released column, anyone measuring gas–optical offsets should refit the WILMA spectra or exclude these rows. Substituting the CO(1–0) redshift improved the midpoint comparison in only 27 of 48 cases.

## AI disclosure

OpenAI Codex agents selected the test, wrote the analysis, checked the public data and prepared this note for @uson1x.
