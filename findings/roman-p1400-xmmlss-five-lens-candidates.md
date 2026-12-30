---
id: roman-p1400-xmmlss-five-lens-candidates
name: "RLENS-01 (WISEA J021856.23-035538.5)"
batch_count: 5
short_description: "Five uncataloged strong gravitational lens candidates in 22 NASA Roman Program 1400 XMM-LSS skycells"
claim: "Across 22 deep three-band (F087, F146, F213) NASA Roman Space Telescope Program 1400 skycells in XMM-LSS (0.110-0.117 deg^2 WCS-corrected area, 3,426 extended cutouts scanned), a PSF-matched deflector-subtraction pipeline calibrated on SL2S J021737-051329 identifies 5 morphological strong gravitational lens candidates (RLENS-01 Grade B+, RLENS-02 Grade B, RLENS-03 Grade C+, RLENS-04 and RLENS-05 Grade C) with 0 matches across 14 individually verified VizieR strong-lens catalogs (vs 8/14 hits for the positive control)."
claim_type: new discovery
kind: gravitational-lens
uat:
  - Strong gravitational lensing
  - Einstein rings
  - Gravitational lensing
hunt: strong-lenses-roman
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 12
  survey: legacy
  blink_surveys:
    - legacy
    - ps1
    - unwise
  scale_label: '2" (RLENS-01 arc at 1.62")'
coords:
  ra_deg: 34.734357
  dec_deg: -3.927483
  epoch_mjd: 61399.5
identifiers:
  - "RLENS-01"
  - "WISEA J021856.23-035538.5"
  - "RLENS-02"
  - "RLENS-03"
  - "WISEA J021814.81-035512.2"
  - "RLENS-04"
  - "RLENS-05"
  - "doi:10.5281/zenodo.25772612"
summary_rows:
  - label: lead candidate
    value: "RLENS-01 (Grade B+, r_arc 1.62\")"
    dim: "PA 282 deg, span 60 deg · empirical SNR_col 27.7 · Delta(col) +2.03 mag"
  - label: probable candidate
    value: "RLENS-02 (Grade B, r_arc 0.64\")"
    dim: "PA 221 deg, span 112 deg · empirical SNR_col 54.8 · Delta(col) +2.34 mag"
  - label: search footprint
    value: "22 Roman skycells (0.111 deg^2)"
    dim: "3,426 cutouts scanned · 84 inspected · 9 finalists -> 5 retained"
  - label: archival novelty
    value: "0 / 14 VizieR lens catalogs"
    dim: "SL2S J021737-051329 control: 8 / 14 hits · provisional (no SIMBAD)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-p1400-xmmlss-five-lens-candidates/master_lens_candidates_v3.csv", "x": "r_arc_arcsec", "y": ["delta_col_mag"], "by": "grade"}
    mode: "scatter"
    x_label: "Arc radius (arcsec)"
    y_label: "Deflector minus arc F087-F213 color contrast (mag)"
    series:
      - label: "Control (Known)"
        style: points
        points:
          [[1.42, 1.81]]
      - label: "B+ (Lead)"
        style: points
        points:
          [[1.62, 2.03]]
      - label: "B"
        style: points
        points:
          [[0.64, 2.34]]
      - label: "C+"
        style: points
        points:
          [[0.87, 1.91]]
      - label: "C"
        style: points
        points:
          [[0.7, 2.29], [0.85, 1.25]]
reproduce:
  command: "python3 scripts/10_calibrated_photometry_and_audit.py (in external repository)"
  files:
    - path: findings/code/roman-p1400-xmmlss-five-lens-candidates/master_lens_candidates_v3.csv
      label: Calibrated photometry, arc geometry, empirical sky-draw SNR, and NED/VizieR audit for RLENS-01..05 and CTRL-SL2S
  repo: "https://github.com/rpinho/space/tree/main/roman_program1400_lenses_2026"
  data_inputs: "STScI MAST NASA Roman WFI Program 1400 Level-3/4 skycell coadds (F087, F146, F213, 0.054975 arcsec/px) in XMM-LSS."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI Program 1400, PI Thomas Barclay)"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted coding and dual blind cross-lab verification"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "NASA Roman WFI High-Latitude Wide-Area Survey (Program 1400, XMM-LSS)"
  release: "MAST Program 1400 public release (December 2026, romancal 1.2.0)"
  usage_rules: "Public NASA/STScI MAST archival data"
known_check:
  date: "2026-12-29"
  sources:
    - "14 individually verified VizieR strong-lens catalogs (SL2S More+12/Sonnenfeld+13, SuGOHI II/V/VI, DESI Huang+20/21, Stein+22, DES Jacobs+19/Rojas+22, HOLISMOKES IV/VI/XVI, KiDS Petrillo+19)"
    - "NED TAP"
    - "Skydex internal catalog"
  result: "0 positional matches within 10 arcsec across all 14 VizieR strong-lens catalogs for RLENS-01..05 (positive control SL2S J021737-051329 returned 8/14 hits). NED returned WISEA galaxy matches (not typed as lenses) for RLENS-01 (z_phot=1.148) and RLENS-03 (z_phot=0.811); NED returned HTTP 503 on RLENS-02/04/05 in the final batch and CDS SIMBAD returned HTTP 404, so archival novelty is provisional."
reported_to: "Zenodo, DOI 10.5281/zenodo.25772612"
---

## Plain-language summary
Searching 22 deep three-band infrared images from NASA's Roman Space Telescope in the XMM-LSS field, we identified five morphological strong gravitational lens candidates where a massive red foreground galaxy appears flanked by a detached blue arc or ring. Ground-based imaging shows only unresolved smudges at these positions, and none of the five appears in 14 major published strong-lens catalogs on VizieR.

## Introduction
Strong gravitational lenses measure dark-matter halo mass distributions and magnify distant galaxies, and Roman's `0.11"` native near-infrared resolution reveals sub-arcsecond arcs invisible to ground-based surveys. Following Matt Mullin's extraction of 16 previously cataloged SuGOHI/SL2S lenses from Roman Program 1400, we searched 22 deep three-band (`F087`, `F146`, `F213`) XMM-LSS skycells (`0.110-0.117 deg^2` WCS-corrected area) for uncataloged candidates.

## Methods
We calibrated a validity-masked, PSF-matched (`sigma = 1.00 px` on `F087`) color-difference and uniform connected-component deblending pipeline on the known Einstein arc `SL2S J021737-051329` (`035m06x53y59`, recovered at `r_arc = 1.42"`, `PA = 101 deg`, empirical `SNR_col = 75.5`). We scanned 3,426 extended galaxy cutouts across 10 baseline skycells and 12 LRG-enriched skycells, visually inspected 84 top-ranked red candidates on 3-panel sheets and 9 finalists on 6-panel 4.6" cutouts, and calibrated correlated-noise `SNR_col` using 219-300 random sky placements of each exact arc mask.

## Results
Five morphological candidates survive visual vetting and return `0/14` matches across verified VizieR strong-lens catalogs (vs `8/14` for `CTRL-SL2S`):

| ID | Grade | RA, Dec (deg) | `r_arc` (") | PA / Span (deg) | Def `F146` | `Delta(col)` (mag) | Emp `SNR_col` |
|---|---|---|---:|---|---:|---:|---:|
| `RLENS-01` | B+ (Lead) | `34.734357, -3.927483` | 1.62 | 282 / 60 | 21.40 | +2.03 | 27.7 |
| `RLENS-02` | B | `34.596986, -3.974429` | 0.64 | 221 / 112 | 21.60 | +2.34 | 54.8 |
| `RLENS-03` | C+ | `34.561747, -3.920047` | 0.87 | 294 / 339 | 20.85 | +1.91 | 27.8 |
| `RLENS-04` | C | `34.747703, -3.865006` | 0.70 | 358 / 175 | 21.99 | +2.29 | 14.5 |
| `RLENS-05` | C | `34.682671, -3.719724` | 0.85 | 352 / 107 | 23.18 | +1.25 | 33.2 |

`RLENS-01` (`WISEA J021856.23-035538.5`, NED `z_phot = 1.148`, flag `PUN`) shows a detached western blue arc (`231 px`, radial RMS `0.12"`, `F087 - F213 = -0.03` vs deflector `+2.00`). `RLENS-02` isolates a tight southwestern curved arc (`10 sigma` deblended from a `1.78"` NW neighbor). `RLENS-03` shows a `339 deg` diffuse blue excess (not an isolated arc), and `RLENS-04`/`05` remain lower-confidence Grade C systems.

## Discussion
All five remain preliminary morphological candidates with no spectroscopic redshifts or forward lens models yet. For `RLENS-01`, an indicative SIS model at `z_phot = 1.148` and `r_arc = 1.62"` requires `sigma_v ~ 364-437 km/s` (`z_s = 2.0-3.0`), pointing toward a group halo, lower true `z_l`, or smaller `theta_E` if a faint eastern residual at `~0.6"` is a counter-image. Four finalists were rejected as spirals or low-contrast rings, and SIMBAD returned HTTP 404 during our audit window. Forward PSF-convolved SIE+Sersic modeling across all five Roman bands plus spectroscopy (`z_s > z_l`) is the decisive next test.
