---
id: applause-dr4-timing-transpose-midpoint-color-audit
name: "552 timing/coordinate errors and 15 Gaia-verified passband swaps in APPLAUSE DR4"
batch_count: 567
short_description: "552 timing/coordinate fixes and 15 Gaia DR3 passband swaps across APPLAUSE DR4, solving 22 still-impossible plates"
claim: "A full-archive audit of all 94,090 plates, 139,539 exposures, 117,854 WCS solutions, and 440,935 photometric calibrations across 26 APPLAUSE DR4 archives isolates 552 timing and catalog-coordinate corrections (361 confirmed, 191 provisional; 548 timing plus 4 WCS coordinate errors) and 15 independently Gaia-DR3-verified passband swaps (9 confirmed N>=100, 6 provisional 40<=N<100), plus 2,103 stratified clean controls. All 548 timing rows have zero overlap with prior APPLAUSE timing submissions (applause-plate-archive-wrong-times, tartu-juno-plate-1995-midpoint, applause-date-check, and applause-plate-clocks), solve 22 previously unexplained still_impossible.csv exposures, and are verified by digitized logbooks/envelopes, 16 raw-FITS DE441 asteroid detections (plus 1 UT-beats-ST veto control NZ 1566), and 20/20 Gaia DR3 color controls (0/20 false flags, 100% synthetic-swap recovery)."
claim_type: correction
status: candidate
kind: correction
moving: false
hunt: misdated-historical-images
uat:
  - "Astronomy databases"
  - "Photographic astrometry"
  - "History of astronomy"
  - "Astrometry"
  - "Photometry"
  - "Asteroids"

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-30"

viewer: figure

images:
  figure: "findings/assets/applause-dr4-timing-transpose-midpoint-color-audit/figure.webp"
  figure_caption: "Raw-FITS asteroid proofs, Bamberg -E/2 step, daylight-to-night recovery (391 plates), and Gaia DR3 color-filter audit."

coords:
  ra_deg: 226.351155
  dec_deg: -38.592394

identifiers:
  - "APPLAUSE DR4 archive 203 (Bamberg South 1966-07 2x2 transpose)"
  - "APPLAUSE DR4 archive 202 (Bamberg Metcalf 1971-1972 -E/2 midpoint)"
  - "APPLAUSE DR4 archive 1 (Potsdam Zeiss Triplet 1933-1939 blank-ST)"
  - "APPLAUSE DR4 archives 101, 102, 103, 104, 401 (Gaia DR3 passband swaps)"

summary_rows:
  - label: "Timing & coord fixes"
    value: "552 exposures (0 timing overlap)"
    dim: "361 confirmed + 191 provisional; 548 timing + 4 WCS coord"
  - label: "Solved still_impossible"
    value: "22 of 134 unknown-cause rows"
    dim: "18 Bamberg timing + 4 WCS coord errors; all confirmed"
  - label: "Gaia DR3 passband swaps"
    value: "15 verified (20/20 controls)"
    dim: "9 confirmed N>=100; 6 provisional 40<=N<100; 0/20 false flags"
  - label: "Raw-FITS asteroid proofs"
    value: "16 passing + 1 veto control"
    dim: "7/8 Batch B beat rec directly; NZ 1566 confirms UT over ST"
  - label: "Clean control pass list"
    value: "2,103 stratified exposures"
    dim: "Drawn from 75,111 clean non-anomalous exposures across 22 archives"

reproduce:
  command: "python3 -I findings/code/applause-dr4-timing-transpose-midpoint-color-audit/reproduce.py"
  files:
    - path: "findings/code/applause-dr4-timing-transpose-midpoint-color-audit/reproduce.py"
      label: "Pure Python 3 stdlib offline verifier recomputing solar altitudes, batch counts, control rates, and pixel gates"
    - path: "findings/code/applause-dr4-timing-transpose-midpoint-color-audit/corrections_timing.csv"
      label: "552 verified timing and catalog-coordinate corrections across Batches A, B, C, D1, D2, and D3"
    - path: "findings/code/applause-dr4-timing-transpose-midpoint-color-audit/corrections_color_filters.csv"
      label: "15 independently Gaia-DR3-verified passband swaps (9 confirmed N>=100, 6 provisional 40<=N<100)"
    - path: "findings/code/applause-dr4-timing-transpose-midpoint-color-audit/color_controls_20.csv"
      label: "20 stratified Gaia DR3 color-filter controls (0/20 false flags, 20/20 synthetic-swap recovery)"
    - path: "findings/code/applause-dr4-timing-transpose-midpoint-color-audit/pixel_asteroid_verifications.csv"
      label: "17 raw-FITS HTTP-206 asteroid verification targets (16 passing science/control + 1 veto control NZ 1566)"
    - path: "findings/code/applause-dr4-timing-transpose-midpoint-color-audit/passed.csv"
      label: "2,103 stratified clean non-anomalous control exposures across 22 APPLAUSE DR4 archives"
    - path: "findings/code/applause-dr4-timing-transpose-midpoint-color-audit/verification_summary.json"
      label: "Master verification summary with exact batch parity, blind controls, and deduplication counts"
  repo: null
  data_inputs: "APPLAUSE DR4 (doi:10.17876/plate/dr.4) plate, exposure, solution, phot_calib, and source_calib tables plus raw FITS plate scans and envelope scans; JPL Horizons DE441 ephemerides; CfA VizieR Gaia DR3 (I/355/gaiadr3)."

credit:
  observed_by: "APPLAUSE DR4 participating observatories (AIP Potsdam, Bamberg, Hamburg, Tautenburg, Tartu) and ESA Gaia (DR3)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"

data:
  survey: "APPLAUSE DR4 (doi:10.17876/plate/dr.4) and ESA Gaia DR3"
  release: "APPLAUSE DR4, Gaia DR3 (I/355/gaiadr3)"
  usage_rules: "All APPLAUSE DR4 tables, digitized plate/logbook scans, and Gaia DR3 catalog products are public open-access archival releases."

known_check:
  date: "2026-12-30"
  sources:
    - "All 18 live Skydex misdated-historical-images entries, including applause-plate-archive-wrong-times (967 corrected, 87 withheld, 134 unknown-cause still_impossible.csv) and tartu-juno-plate-1995-midpoint (exposure_id 84889)"
    - "Upstream APPLAUSE DR4 community audits and errata: Anthony Mercer applause-date-check (5,149 sidereal 1-day rows), Damian Faye applause-plate-clocks (archive 401 -1 h & GS05611), and C. Bucher archive 205/208 coordinate-swap erratum"
  result: "0 timing overlaps with applause-plate-archive-wrong-times (0/967 corrected, 0/87 withheld), tartu-juno-plate-1995-midpoint (0/1), applause-date-check (0/5,149 timing rows; on Batch D3 coordinate row ES09296a exposure 96953, Mercer's -1 d sidereal date note is disclosed alongside our uncataloged 141.2 deg RA error), and applause-plate-clocks (0 claimed timing overlaps; 4 unflagged archive 202 raw single-asteroid residuals in Faye's table independently match our -15 min shift). All 22 solved still_impossible.csv rows were previously unexplained; all 15 Gaia-DR3 passband swaps are net new."

reported_to: "not yet"
---

## Summary

A complete audit of all 94,090 plates, 139,539 exposures, 117,854 WCS solutions, and 440,935 photometric calibrations across 26 APPLAUSE DR4 archives delivers **552 timing and catalog-coordinate corrections** (`corrections_timing.csv`, `date_read: 2026-12-29`: **361 confirmed + 191 provisional**; 548 timing + 4 coordinate) and **15 independently Gaia-DR3-verified passband swaps** (`corrections_color_filters.csv`: **9 confirmed `N>=100` + 6 provisional `40<=N<100`**), plus **2,103 stratified clean controls** (`passed.csv`, spanning a 75,111-exposure clean census). All 548 timing rows have **zero overlap** with `applause-plate-archive-wrong-times` (967 corrected, 87 withheld), `tartu-juno-plate-1995-midpoint` (`84889`), Anthony Mercer's `applause-date-check` (5,149 sidereal 1-day rows), and Damian Faye's `applause-plate-clocks` (archive 401 `-1 h`), while applying C. Bucher's archive 205/208 coordinate-swap erratum. Twenty-two previously unexplained `still_impossible.csv` exposures are solved.

## Methods and Controls

1. **Metadata and geometry diagnostics:** Across 139,539 exposures we tested duration integrity, dual-clock `ST_start - LST(UT_start)` residuals, consecutive overlaps, fixed-sample differential atmospheric refraction (DAR) shear, and twilight symmetry.
2. **Raw-FITS asteroid timing (HTTP 206 cutouts + JPL Horizons DE441):** On scanned plates we tested matched-filter trail SNR against `+/-1 d` nights (`dlnL_adj >= 4`), 16 displaced tracks (`+/-30"` to `+/-100"`, `>=15/16` beaten), and epoch-propagated Gaia DR3 bright-star veto (`G < 16`, >=2 mag deeper than the ~14 mag patrol limit, avoiding false vetoes from faint `G=19-21` background stars).
3. **Independent Gaia DR3 passband verification:** Outliers from tight `(OTA, emulsion, filter)` peer groups (`N >= 20`, `MAD <= 0.14`) were re-fit directly by matching `applause_dr4.source_calib` (`natmag`) to CfA VizieR Gaia DR3 (`I/355/gaiadr3`, `natmag - G_RP` vs `BP - RP`), requiring `N >= 40` stars (`40 <= N < 100` provisional), `|C_Gaia - C_peer| >= 0.45`, and a band change.
4. **Blind positive controls and vetoes:** Blind screening recovered all three Colegrove blocks (`102`: fits `209 -> 677`; `110`: `14 -> 228`; `5` via WCS fallback: `17 -> 52`), Faye's `401` (`-1.1 h` twilight, `-0.78 h` DAR), and Tartu `84889` (`(3) Juno` `57.71s`, `dlnL_adj = +1,665.0`, `16/16` disp). Twilight symmetry vetoed optical-flexure DAR artifacts on `202` pre-1970 (`+0.1 h`) and `208` (`0.0 h`). On `NZ 1566` (`(312) Pierretta`), recorded UT beat ST (`52.33s` vs `25.58s`, `dlnL_rec = -1,041.7`), confirming ST is never trusted blindly over UT.

## Verified Findings

| Batch | Archive(s) | Rows | Mechanism & Shift | Independent Verification |
| :--- | :--- | ---: | :--- | :--- |
| **A** | `203` | 180 | 2x2 `(UT,ST)` transpose (`1966-07-12..19`, `dur=21.1-21.6 h`, `-618..-603 min`) | Daylight `132 -> 0`, dark `180/180`; envelope `SUD 10502` + pixel `(201) Penelope` on `SUD 10661` (`23.89s` vs `3.89s`, `16/16`) |
| **B** | `202` | 139 | Midpoint UT stored as start (`1971-11-07..1972-04-16`, `-E/2`: `136x-15m`, `2x-30m`, `1x-7.5m`; confirmed) | 3-point `-E/2` scaling (`ST-LST = -14.97`, IQR `0.74m` on 30m); envelope `MF 54542`; `7/8` FITS plates directly favor `-15m` (`dlnL_rec=+15.7..+650.9`), 8th `54430` confirms night (`dlnL_adj=+174.0`, noisy `77.5"/h` centroid: `18.91s` vs `20.94s`, scan max `22.88s` at `rec-30m`) |
| **C** | `1` | 193 | Blank `"ST "` start defaulted to `00:00:00 UT` (`1933-1939`, median `+10.62 h`; `2` confirmed + `191` provisional) | Daylight `193 -> 0`, dark `190/193` (`3` twilight `-7.8..-2.1 deg`); `2` confirmed on Potsdam logbook `4970`, `191` provisional single-clock batch rule |
| **D1** | `203, 204` | 18 | Solved `still_impossible.csv`: `203/2025-2030` (`-9h`), `204/669-672 & 825-828` (`-12h` NZST), `204/2229-2232` (`-5h`) | Daylight `18 -> 0`, dark `18/18`; 4 envelopes (`JD`+`ST`) + pixel `(174) Phaedra` on `NZ 826` (`60.19s` vs `-0.19s`, `16/16`) |
| **D2** | `203, 204` | 18 | Catalog UT typos (`3291-3296`, `3634-3638`, `5328-5333`, `4495`; `+60..+64 min`) | Envelopes + 4 pixel asteroids (`Zelinda 116.2s`, `Nemausa 19.8s`, `Mandeville 22.1s`, `Anacostia 105.3s`; `16/16`) |
| **D3** | `101, 104, 108` | 4 | Solved `still_impossible.csv` catalog-coord errors (`108.2-141.2 deg` from Gaia WCS) | Dark night (`-25.3..-55.9 deg`), true WCS alt `+48.1..+72.2 deg` (`ES09296a` `96953` also carries Mercer's `-1 d` note) |
| **E** | `101-104, 401` | 15 | Mislabeled emulsion/filter passbands (`B<->V`, `B->U`, `Pan->V/R` incl. `HS01006-1009`) | Gaia DR3 slope (`9` confirmed `N>=100`, `6` provisional `40<=N<100`); `20/20` controls (`0/20` false flags, `100%` recovery) |

## Caveats and Scope Limits

- **Exclusions and vetoes:** Batch A excludes 185 zero-shift plates on Sept 9-10 / Apr 8-17 where `LST` naturally equals `UT + E` (clean control `SUD 11057`, `(532) Herculina` `78.99s`). In Batch E, Gaia DR3 vetoed four PyPlate `phot_calib` outliers (`55750, 55751, 70964, 74448`) that proved normal, one genuine `UG1` UV plate (`10676`), and one negative-slope artifact (`73255`).
- **Additional metadata notes:** Outside these 567 verified rows, we document 240 `archive 110` `Agfa isopan F` plates splitting bimodally into blue (`131`, median `C=1.941`) and V/Pan (`109`, `0.746`), 3,643 exact-`12.000 h` `jd_start` placeholder rows, and two Tartu 23 h rollovers (`82836, 83714`) withheld pending logbooks.

## Reproduce

Run `python3 -I findings/code/applause-dr4-timing-transpose-midpoint-color-audit/reproduce.py` (pure Python 3 stdlib, offline) to verify all seven frozen artifact digests and independently recompute every batch count, solar altitude, control rate, and pixel gate.

## Corrections

- 2026-12-30: Initial submission.
