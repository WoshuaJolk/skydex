---
superseded_by: roman-wfi-commissioning-archival-null-and-crossmatch-limits
id: roman-cosmos-smoothed-lsb-dwarf-search-limits
name: "Roman COSMOS: smoothed low-surface-brightness dwarf search and its limits"
short_description: "COSMOS smoothed LSB dwarf search: no candidate passes frozen checks"
claim: "A blind smoothed low-surface-brightness (LSB) dwarf search of Roman COSMOS (program 1049) with the frozen statistic of the PFAC/EDFS/LMC smoothed-dwarf searches (wave-6 muse_smoothdwarfs, muse_smoothpfsc, muse_lmcsmooth; here the unsearched 1049 remainder), using F158 L3 coadds. Footprint: one F158 coadd per distinct sky cell for all 398 distinct F158 cells with a cached catalogue (lexicographically earliest visit per cell), of which 398 cells were searched (1.175 deg2 per-cell usable area sum; unique covered area about 0.568 deg2 by tangent-plane raster where visit tessellations overlap). Deduped detections at S/N>=6: real 8849 against rotated 8849 and sign-inverted 1585 controls run through the identical pipeline; at S/N>=7: real 6876 against 6876 and 1188. Every S/N>=6 survivor (8849 per-cell; 4361 sky-unique within 10 arcsec) was pixel-classified natively with the frozen operational classes (A artefact / H halo-wing / G galaxy / D diffuse dwarf-like / U unclear): {'A': 4603, 'H': 4245, 'G': 1}. Provisional diffuse (class D + C1) survivors numbered 1; they were tested in F062 second-filter coadds (C5, 0 pass), adjudicated by the core-dominance test, and checked against the Skydex index, satclumps/voidgal positions, and native stamps (no post-adjudication finalist remained, so no SIMBAD/NED cone was run; both services' Abell 3128 controls passed). Sensitivity is this search's own injection grid (exponentials Re 2-16 arcsec, mu_e 24-28 mag/arcsec2, 10 per configuration, superpixel-level disk-max recovery at S/N>=5): Re8 mu24 1.0, mu26 0.3, mu28 0.0; Re16 mu26 0.5 (full grid in tables). No survivor passes all frozen candidate rules jointly. The result is therefore a scoped search-and-limits entry for COSMOS at the stated injected sensitivity. No distance or membership is claimed for any survivor (apparent morphology only)."
claim_type: null-result
status: candidate
kind: smoothed-lsb-dwarf-search-limits
moving: false
discoverer: "@pmcao"
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-cosmos-smoothed-lsb-dwarf-search-limits/counts_real_vs_control.webp
    label: "COSMOS real vs rotated/inverted control counts"
  - src: findings/assets/roman-cosmos-smoothed-lsb-dwarf-search-limits/recovery_grid.webp
    label: "Injection recovery grid at S/N>=5 (own grid)"
  - src: findings/assets/roman-cosmos-smoothed-lsb-dwarf-search-limits/149p03x35y71__x413_y341_stamp.webp
    label: "Native stamp of the strongest-C1 survivor (stamp_149p03x35y71__x413_y341; a rejected halo-wing core example, not a candidate)"
  crosshair: false
  fov_arcsec: 480
  survey: auto
  blink_surveys: []
  scale_label: 480 arcsec across
  figure: null
  figure_caption: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1049
- same frozen statistic as roman-edfs-pfac-smoothed-lsb-dwarf-search-limits and roman-pfac-full-footprint-smoothed-lsb-dwarf-search-limits
summary_rows:
- label: Searched
  value: "398 F158 sky cells; per-cell usable area 1.175 deg2 (unique sky about 0.568 deg2)"
  dim: "One F158 coadd per distinct cell (398 cells; earliest visit); finite+usable+edge-trimmed superpixels (0.55 arcsec)"
- label: Real vs control detections (deduped)
  value: "S/N>=6: real 8849, rot180 8849, inverted 1585; S/N>=7: real 6876, rot180 6876, inverted 1188"
  dim: "Counts at S/N>=4,5,6,7,8,10 in tables.txt; controls identical pipeline"
- label: Survivors pixel-inspected (S/N>=6)
  value: "8849 survivors; final classes {'A': 4603, 'H': 4245, 'G': 1}; provisional D+C1 1"
  dim: "Frozen operational classes then core-dominance adjudication with F062; only D+C1+C5+novelty could be candidates"
- label: Injection recovery (own grid, S/N>=5)
  value: "Re2 mu24 1.0, mu26 0.0, mu28 0.0; Re8 mu24 1.0, mu26 0.3, mu28 0.0; Re16 mu26 0.5"
  dim: "Superpixel-level exponentials (10/config pooled over 8 cells); native-pixel injection NOT DONE"
- label: Depth
  value: "per-cell robust residual sigma and per-kernel S/N sigma in tables.txt (cells.csv)"
  dim: "Empirical MAD noise per cell/coadd"
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1049 (COSMOS); data processed and served by the Roman Science Operations Center at STScI (MAST). Known-object checks: SIMBAD and NED TAP cones for finalists only; Skydex index via match.py.'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1049
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "No smoothed LSB dwarf candidate in COSMOS passes all frozen checks; sensitivity per injection grid in tables"
  plot:
    mode: line
    x_label: mu_e (mag/arcsec2, F158)
    y_label: Injection recovery fraction at S/N>=5 (of 10)
    y_ref: 0.5
    series:
    - label: "Re 2 arcsec"
      color: "#257de0"
      points:
      - [24.0, 1.0, 0.0]
      - [25.0, 0.4, 0.0]
      - [26.0, 0.0, 0.0]
      - [27.0, 0.1, 0.0]
      - [28.0, 0.0, 0.0]
    - label: "Re 4 arcsec"
      color: "#f47230"
      points:
      - [24.0, 1.0, 0.0]
      - [25.0, 0.6, 0.0]
      - [26.0, 0.0, 0.0]
      - [27.0, 0.0, 0.0]
      - [28.0, 0.1, 0.0]
    - label: "Re 8 arcsec"
      color: "#3aa655"
      points:
      - [24.0, 1.0, 0.0]
      - [25.0, 1.0, 0.0]
      - [26.0, 0.3, 0.0]
      - [27.0, 0.0, 0.0]
      - [28.0, 0.0, 0.0]
    - label: "Re 16 arcsec"
      color: "#7d3ac1"
      points:
      - [24.0, 1.0, 0.0]
      - [25.0, 0.9, 0.0]
      - [26.0, 0.5, 0.0]
      - [27.0, 0.2, 0.0]
      - [28.0, 0.1, 0.0]
reproduce:
  command: "sh findings/code/roman-cosmos-smoothed-lsb-dwarf-search-limits/run_all.sh (see bundle; gated single-worker steps rebuild all tables from the public bucket)"
  data_inputs: 'Public Roman L3 coadd sky cells by HTTP range requests (data blocks only, nothing retained beyond binned superpixel maps); read-only merged/sample2 1049 catalogues on the project machine; satclumps/voidgal position tables read-only for dedupe; SIMBAD/NED TAP (finalists only); Skydex index match.py on the existing index'
---

# Smoothed low-surface-brightness dwarf search in COSMOS (program 1049)

## What was searched
This is the COSMOS (1049) remainder of the smoothed-dwarf programme: wave-6 searched 4x4 blocks in EDFS/PFAC (roman-edfs-pfac-smoothed-lsb-dwarf-search-limits), muse_smoothpfsc extended PFAC to its full footprint (roman-pfac-full-footprint-smoothed-lsb-dwarf-search-limits), and muse_lmcsmooth searched the LMC field. None covered 1049, and the Skydex index check (match.py --program 1049) finds no smoothed-LSB-dwarf entry for COSMOS. Boundaries: this blind field search masks compact catalogue sources and looks for diffuse smoothed light — distinct from muse_satclumps (catalogue point-source overdensity clumps in COSMOS/EDFS, whose real-mode positions are used here only as an exclusion dedupe), from muse_voidgal (population-property tests inside frozen 4-arcmin void apertures; void flags are recorded here for context only, not as object duplicates), from host-targeted dwarfgal work (no host assumed) and from known-cluster work. Footprint: one F158 coadd per distinct sky cell for all 398 distinct F158 cells with a cached catalogue (earliest visit per cell; 0 cells failed download/parse and are excluded with no substitution). Rules were frozen 2026-12-13 before any detection (RULES.md in the code bundle). No distance, physical size, luminosity or membership is claimed anywhere below — apparent morphology and position only.

## Method (identical frozen statistic, F062 second filter)
Sample2-plus-bright (m158<17) catalogue mask with icl A4 radii (m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2, else 0.8 arcsec), binning to 0.55 arcsec superpixels over unmasked finite pixels, per-cell block-median background (8x8-superpixel blocks, 15x15 median filter), normalised Gaussian smoothing at sigma 1.5/3/6 arcsec, per-cell/kernel MAD noise, peaks deduped within 10 arcsec, survivor set S/N>=6 with D5 validity. Controls: identical pipeline on 180-degree-rotated and sign-inverted maps. Every survivor was pixel-classified natively in the same per-cell pass (wave-6 Amendment-4 operational classes, precedence A>H>G>D>U; diagnostics computed on the <=12-arcsec subset of the identical crop, stamps saved for C1-or-D survivors). Provisional diffuse survivors were tested in F062 coadds (C5: S/N>=3.5 within 3 arcsec in any kernel; 1049 L3 exists only in F062+F158), adjudicated by the wave-6 Amendment-6 core-dominance test, and finalists received SIMBAD/NED cones (Abell 3128 controls first), Skydex 60-arcsec matching, satclump/voidgal dedupe, catalogue-coverage and native-stamp adjudication under the frozen rules (per-object verdicts in tables). The latent-image test is not applicable: all evidence is L3 multi-exposure coadds and no single-date/single-visit source is claimed.

## Results
Deduped counts (real / rot180 / inverted): S/N>=4: 16970/16970/3915; >=5: 11829/11829/2295; >=6: 8849/8849/1585; >=7: 6876/6876/1188; >=8: 5474/5474/967; >=10: 3668/3668/666. Per-cell usable area sums to 1.1747 deg2; unique covered area is about 0.5679 deg2 (tangent-plane raster) and survivors sky-dedupe from 8849 to 4361 within 10 arcsec, because chosen coadds from different visit tessellations overlap on the sky. Every survivor was pixel-classified: final classes {'A': 4603, 'H': 4245, 'G': 1}. Provisional D+C1: 1; F062 C5 passes among them: 0; final candidates passing all frozen rules: 0.

## Injections and sensitivity
Own grid: exponentials Re=2/4/8/16 arcsec, mu_e=24-28 mag/arcsec2, b/a=0.7, 10 per configuration pooled over 8 cells (200 injections), superpixel-level disk-max recovery. Recovery at S/N>=5: Re2 mu24 1.0, mu26 0.0, mu28 0.0; Re8 mu24 1.0, mu26 0.3, mu28 0.0; Re16 mu24 1.0, mu26 0.5, mu28 0.1 (full grid and >=6/>=7 in tables). Native-pixel injection with masking re-run remains NOT DONE (stated limitation, as in the PFAC/LMC searches).

## Not checked / failed
Skydex match.py (existing index, radius 60as) on survivors>=6: see skydex_match_log.txt / skydex_matches60.csv SIMBAD/NED cones were run only for finalists (class D after core-dominance adjudication + C1 + C5), after Abell 3128 controls on both services; a failed control would be recorded in tables as NOT CHECKED and no candidate claimed on that basis. Skydex novelty for survivors was checked with match.py (existing index, 60 arcsec; summary in tables, full dump rebuilt by scripts). F062 cells were fetched only for provisional diffuse survivors. Diffraction spikes: native spike-ratio diagnostic plus stamp inspection only. Distances/memberships: not measured. Cells failed: 0 (listed in cells.csv with status).

## Reproduce
```
sh code/muse_cosmodwarf/gated.sh code/muse_cosmodwarf/02_tile.py 0 398
.venv/bin/python code/muse_cosmodwarf/03_aggregate.py
sh code/muse_cosmodwarf/gated.sh code/muse_cosmodwarf/05_secondfilter.py
.venv/bin/python code/muse_cosmodwarf/05b_adjudicate.py
.venv/bin/python code/muse_cosmodwarf/06_checks.py
.venv/bin/python code/muse_cosmodwarf/10_unique.py
.venv/bin/python code/muse_cosmodwarf/11_adjudicate_final.py
.venv/bin/python code/muse_cosmodwarf/07_figs.py
sh code/muse_cosmodwarf/gated.sh code/muse_cosmodwarf/08_inject.py
.venv/bin/python code/muse_cosmodwarf/09_make_entry.py
```
Plus 01_inventory.py first (footprint from keys.tsv + cached catalogue cells). The gated launcher starts the single worker only below 1-minute load 35 (nothing at >=40), nice/ionice, single-threaded libraries. Tile slices partition footprint.csv in order; rerunning skips cells with completed parts. Read-only inputs: public bucket L3 coadds (range-fetched data blocks), project-machine sample2/merged 1049 catalogues, satclumps/voidgal position tables, existing Skydex index (no rebuild), SIMBAD/NED TAP for finalists with controls.
