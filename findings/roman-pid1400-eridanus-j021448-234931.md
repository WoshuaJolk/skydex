---
id: roman-pid1400-eridanus-j021448-234931
name: "Roman J021448.17-234931.4: z = 0.99 Eridanus Roman F158 Three-Knot Strong-Lens Candidate"
short_description: "Grade B z_l = 0.987 Eridanus F158 Roman strong-lens vs compact-group candidate on disjoint detectors"
claim: "From a frozen sweep of 700 NASA Roman WFI Program 1400 Wide-Tier skycells (4.08 deg² across Eridanus F158, Sculptor F129, and NGC 1052/Cetus F158; 1,725 LS-DR10 massive red DEV/SER ellipticals attempted, 1,491 scored cleanly: 1,174 Eridanus, 219 Sculptor, 98 NGC 1052/Cetus; outside Euclid DR1 and Subaru HSC), we report one uncatalogued Grade B Eridanus F158 strong gravitational lens vs. compact-group candidate, Roman J021448.17-234931.4 (z_l,phot = 0.987, skycell 035m24x61y55). Three inner knots (curved east arc plus north and south components) replicate cleanly across two independent Roman F158 visits separated by 5.6 min on strictly disjoint per-target WFI detectors (WFI07-09 vs. WFI18; r_vis = 0.982, single-visit primary S/N = 121.1 and 93.5). Physical PSF-convolved SIE+shear (theta_E = 1.011 arcsec, q_l = 0.684, gamma_ext = 0.027, rchi2 = 3.34) outperforms multi-start unlensed elliptical ring (Delta BIC_eff = +6,882) and 2-blob pair (+85), while an unconstrained 18-parameter 3-blob unlensed group scores lower (-816), keeping it Grade B pending multi-band space imaging or spectroscopy. Astrometry passes Gaia DR3 field-star WCS verification (6 stars, median offset 0.0349 arcsec via vizier.cfa.harvard.edu), 0/4 same-skycell F158 extended-galaxy controls pass, and coordinate plus J-name searches find zero prior reports across lenscat (32,843), Lines et al. (2026), Euclid ECLIPSE DR1+Q1 (29,246 rows, nearest 21,812.1 arcsec), Nagam & Kelly (2026; 9 fields, 98 rows), Skydex, NED TAP, OpenAlex, and live arXiv. No spectroscopy exists."
claim_type: new discovery
status: candidate
kind: strong-gravitational-lens-candidate
moving: false
hunt: strong-lenses-roman
discoverer: "Andrew Montague (@montnyc)"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: "findings/assets/roman-pid1400-eridanus-j021448-234931/cutout.webp"
  cutout_label: "Roman J021448.17-234931.4 · Roman WFI F158 (2 visits, disjoint WFI07-09 / WFI18) · 6.655″ × 6.655″ (N up, E left)"
  crosshair: false
  fov_arcsec: 6.655
  scale_label: '1.0" scale bar (~7.98 kpc at z_l = 0.987 in FlatLambdaCDM H0=70 Om0=0.3), north up, east left'
  figure: "findings/assets/roman-pid1400-eridanus-j021448-234931/figure.webp"
  figure_caption: "Roman J021448.17-234931.4 (z_l = 0.987, Eridanus F158, skycell 035m24x61y55). Columns left to right: Roman 2-visit F158 stack (1.0″ bar, vector N/E compass), 2-component Sersic deflector-subtracted residual (A=primary, B=opposite), empirical-PSF-convolved SIE+shear model, Data minus SIE residual (multi-start drizzle-calibrated Delta BIC_eff vs ring / pair), and DECam LS-DR10 z/r/g optical cutout (6.655″ × 6.655″)."
coords:
  ra_deg: 33.700718
  dec_deg: -23.825392
identifiers:
  - "Roman J021448.17-234931.4"
  - "WISEA J021448.22-234930.2"
summary_rows:
  - label: "Grade B lens vs group"
    value: "Roman J021448.17-234931.4 (θ_E = 1.011″, z_l = 0.987)"
    dim: "Multi-start ΔBIC_eff ring/pair/3-blob = +6,882 / +85 / -816; rchi2 = 3.34"
  - label: "disjoint detectors & WCS"
    value: "WFI07–09 vs WFI18 (r_vis = 0.982); Gaia DR3 WCS 0.0349″"
    dim: "Single-visit arc S/N = 121.1, 93.5; empirical F158 PSF = 3.00 px (25 stars)"
  - label: "same-skycell controls"
    value: "0 / 4 false positives on skycell 035m24x61y55"
    dim: "4 bright isolated extended Roman F158 galaxies on 035m24x61y55 (known-positive recovery: 4/23 >=22, 12/23 >=15)"
  - label: "novelty audit"
    value: "0 coord or J-name lens matches (nearest lenscat 1989″)"
    dim: "Matched against lenscat, Lines+2026, Euclid ECLIPSE (29,246 rows, nearest 21,812″), Nagam & Kelly (9 fields/98 rows), Skydex, NED TAP, OpenAlex, arXiv"
reproduce:
  command: "python3 -I findings/code/roman-pid1400-eridanus-j021448-234931/reproduce.py --live"
  files:
    - path: "findings/code/roman-pid1400-eridanus-j021448-234931/reproduce.py"
      label: "Standalone offline + live MAST script (requires numpy, scipy, astropy, asdf, lz4, pyyaml, requests)"
    - path: "findings/code/roman-pid1400-eridanus-j021448-234931/results.json"
      label: "Complete 2-visit s_region audit, multi-start (>=5) SIE vs ring/pair/3-blob fits, Gaia DR3 WCS, controls, and real Gate-0 receipts"
    - path: "findings/code/roman-pid1400-eridanus-j021448-234931/catalog.csv"
      label: "Summary table for Roman J021448.17-234931.4"
    - path: "findings/code/roman-pid1400-eridanus-j021448-234931/controls.csv"
      label: "4 same-skycell Roman F158 extended-galaxy controls on 035m24x61y55 (0/4 FPs)"
    - path: "findings/code/roman-pid1400-eridanus-j021448-234931/novelty_receipts.csv"
      label: "Real coordinate + J-name Gate-0 prior-art audit receipts"
  repo: null
  data_inputs: "Public NASA Roman WFI Program 1400 Level-3 Wide-Tier skycell 035m24x61y55 (Dec 28, 2026, Eridanus F158) via STScI MAST; DESI Legacy Imaging Surveys DR10 Tractor & Zhou photo-z catalogs and DECam cutouts; Gaia DR3 (vizier.cfa.harvard.edu); lenscat; Lines et al. (2026); Euclid ECLIPSE (Zenodo 19654904/15025832); Nagam & Kelly (2026)."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI Program 1400 HLWAS); DESI Legacy Imaging Surveys DR10 (CTIO 4m/DECam)"
  measured_by: "Andrew Montague (@montnyc)"
  found_by: "Andrew Montague (@montnyc)"
data:
  survey: "NASA Roman Space Telescope WFI (PID 1400), DESI Legacy Imaging Surveys DR10"
  release: "Public MAST Roman PID 1400 L3 skycells (Dec 28, 2026), LS-DR10"
  usage_rules: "Public MAST and Legacy Surveys archival data"
known_check:
  date: "2026-12-29"
  sources:
    - "lenscat (32,843 rows)"
    - "Lines et al. (2026, arXiv:2612.29317, 579 early Roman lenses)"
    - "Euclid ECLIPSE DR1+Q1 coordinate catalogs (Zenodo 19654904 DR1: 26,662 rows; Zenodo 15025832 Q1: 2,584 rows; total 29,246 rows)"
    - "Nagam & Kelly (2026, arXiv:2612.33956, 9 commissioning fields + 98 candidate table rows parsed from aa.tex)"
    - "Skydex origin/main full coordinate (53,038 lens coords) + J-name text scan (incl. roman-p1400-south-f158-two-lens-leads)"
    - "Live arXiv API (export.arxiv.org), NED TAP 15″ cone search, and OpenAlex"
  result: "Coordinate and J-name matching returns zero prior strong-lens reports for Roman J021448.17-234931.4 across lenscat (nearest 1988.8″), Lines+2026, Euclid ECLIPSE (29,246 rows: 26,662 DR1 + 2,584 Q1, nearest 21,812.1″), Nagam & Kelly 2026 (nearest field COSMOS at 117.58 deg), Skydex (0 coordinate and 0 J-name matches), and OpenAlex. NED TAP lists host WISEA J021448.22-234930.2 @ 1.37″ with no lens classification. SIMBAD TAP (HTTP 404) was unavailable and is disclosed as not run; Gaia DR3 WCS passed via vizier.cfa.harvard.edu (6 stars, 0.0349″)."
reported_to: "not yet"
---

## Plain-language summary

In a sweep of 700 newly released Roman Space Telescope wide-field tiles across Eridanus, Sculptor, and NGC 1052/Cetus (outside Euclid DR1 and Subaru HSC), we found an uncatalogued `z_l = 0.987` three-knot gravitational lens candidate, `Roman J021448.17-234931.4`, in Eridanus `F158`. Its three inner knots replicate cleanly across two Roman exposures taken on completely different detectors, ruling out detector artifacts. Because an unconstrained three-blob unlensed group model fits the single-band `F158` image better than a simple one-Gaussian lens model, it is graded conservatively as `Grade B` (strong lens vs. compact galaxy group) pending multi-band space imaging or spectroscopy.

## Methods & Prior-Work Credit

From DESI Legacy Surveys DR10 Tractor + photo-z sweeps overlapping the Dec 28, 2026 Roman PID 1400 Wide Tier, we selected massive red early-type galaxies (`DEV` or `SER` with `sersic >= 2.5`, `z_phot = 0.20–1.15`, `W1 < 17.8` or `z < 19.3`, `r−z > 1.05` or `z−W1 > 0.75`) and ran a frozen HTTP-Range screener across `700` skycells (`4.08 deg²`): `1,725` targets attempted (`1,336` Eridanus `F158`, `254` Sculptor `F129`, `135` NGC 1052/Cetus `F158`), of which `1,491` scored cleanly (`1,174` Eridanus, `219` Sculptor, `98` NGC 1052/Cetus). One other initially shortlisted Eridanus target (`DESI J021728.35-165844.6`, `z_spec = 0.7777`) was previously examined and rejected in Skydex PR #5275 (`roman-p1400-south-f158-two-lens-leads`) as a companion/group blend beaten by a 3-blob model; our own multi-start 3-blob fit independently confirmed that rejection, so we credit PR #5275 and exclude `J021728.35` here (swept tile `035m21x63y49` also overlaps PR #5275). Neither skycell `035m24x61y55` nor `Roman J021448.17-234931.4` appears by coordinate or J-name anywhere in Skydex. In the swept footprint, `4/23` known `lenscat` controls scored `>= 22.0` (`12/23` at `>= 15`), while `Roman J021448.17-234931.4` scored `28.66`.

We verified Gaia DR3 field-star WCS alignment on `035m24x61y55` via `vizier.cfa.harvard.edu` (`6` stars, median offset `0.0349"`, `CLEAR`), extracted a diffraction-guarded empirical `F158` PSF (`3.00 px`, `25` stars, `>= 0.85 × λ/D`), measured empirical `3×3` sky drizzle noise correlation (`f_corr_var = 3.57`), subtracted a PSF-convolved two-component elliptical Sérsic deflector (masking the three inner knots and two external field galaxies), and compared physical `SIE+shear` (`k=13`, 16 starts) against multi-start unlensed rivals: elliptical ring (`k=11`, 5 starts), 2-blob pair (`k=12`, `>= 6` starts), and 3-blob group (`k=18`, `>= 6` starts) using drizzle-calibrated `ΔBIC_eff` (masses assume `FlatLambdaCDM(H0=70.0, Om0=0.3)`). Because `targets_wide_tier.csv` contained no other massive `W1 < 17.8` LS-DR10 galaxies on `035m24x61y55`, four bright isolated extended Roman `F158` galaxies drawn directly from `035m24x61y55` (`z_phot = -1.0`) served as same-skycell controls (`0/4` passed `combined_score >= 22.0 AND res_peak_snr >= 12.0 AND delta_bic_eff_ring >= +50.0 AND delta_bic_eff_pair >= +10.0`). Running `reproduce.py --live` requires `numpy`, `scipy`, `astropy`, `asdf`, `lz4`, `pyyaml`, and `requests`.

## Results

| System | Skycell (`Band`) | RA, Dec (deg) | `z_l` | `θ_E` | `rchi2` | `ΔBIC_eff` (ring / pair / 3-blob) | Blind offset | `r_vis` (`arc S/N`) | Grade |
|---|---|---|---|---|---|---|---|---|---|
| **Roman J021448.17-234931.4** | `035m24x61y55` (`F158`) | `33.70072, -23.82539` | `0.987` | `1.011"` | `3.34` | `+6,882` / `+85` / `-816` | `1.59"` (`29.0 px`) | `0.982` (`121.1, 93.5σ`) | **Grade B** |

Around the smooth `z_l = 0.987` elliptical host (NED `WISEA J021448.22-234930.2` @ `1.37"`, inner `m=2` bar flag `False`), Roman resolves three inner knots (a curved eastern arc plus north and south images) that replicate across two exposures separated by `5.6 min` on strictly disjoint per-target WFI detectors (`['WFI07', 'WFI08', 'WFI09']` vs. `['WFI18']`, `r_vis = 0.982`, primary `arc S/N = 121.1, 93.5`, opposite `ctr S/N = 29.8, 17.6`). Single-source `SIE+shear` (`θ_E = 1.011"`, `q_l = 0.684`, `γ_ext = 0.027`, `M_E = 4.26–8.27 × 10¹¹ M☉`, `σ_SIS = 269–374 km/s` for `z_s = 1.5–3.0`, `rchi2 = 3.34`) subtracts all three inner knots and outperforms multi-start unlensed ring (`+6,882`) and 2-blob pair (`+85`), while losing to the 18-parameter 3-blob group (`rchi2 = 2.27`, `ΔBIC_eff = -816`).

## Limitations & Honest Caveats

- **Single-band `F158` & 3-blob compact-group alternative:** Roman Eridanus Wide Tier provides only `F158`, and `Roman J021448.17-234931.4` is optically faint in DECam (`g, r, z` null; `i snr_rot = 2.33`) with two external field galaxies in the `6.655"` stamp (`ext_masks`). Because the 18-parameter 3-blob unlensed group beats 1-Gaussian `SIE+shear` (`-816`) and the half-plane blind counter-image test misses into the wrong quadrant (`1.59"`), a `z ~ 1` compact galaxy group remains a serious physical alternative pending multi-band space colors or spectroscopy.
- **Short visit gap, shared `r_vis` deflector model, and bound hits:** The two exposures are `5.6 min` apart (though strictly disjoint WFI detectors rule out single-detector persistence), `r_vis` subtracts the same stack-fitted deflector from both visits, and `SIE+shear` hits `['y_l=lo(-0.142)', 'src_q=lo(0.25)']`.
- **Control sample & upstream outage:** The 4 same-skycell controls are bright isolated extended Roman `F158` galaxies (`z_phot = -1.0`) rather than LS-DR10 massive red `DEV/SER` ellipticals because `targets_wide_tier.csv` had no other massive galaxies on `035m24x61y55`. SIMBAD TAP (`HTTP 404`) was unreachable on `2026-12-29` and is disclosed as not run.
