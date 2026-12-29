---
id: roman-pid1400-xmmlss-four-deep-lenses
name: "Roman J021814.51-051924.5 + 3 Five-Band XMM-LSS Strong-Lens Candidates"
batch_count: 4
short_description: "Four Grade B 5-band Roman WFI strong-lens candidates in XMM-LSS around DeepDrill Dev ellipticals"
claim: "Five-band NASA Roman Space Telescope WFI imaging in XMM-LSS (Program 1400; F087, F106, F129, F146, F213 across 450 skycells, 3,526 IRSA DeepDrill photometric de Vaucouleurs ellipticals) uncovers four uncatalogued Grade B strong gravitational lens follow-up candidates whose blue arc and ring morphology is unresolved in ground-based Subaru HSC-DR3 imaging: four-knot system Roman J021814.51-051924.5 (VIPERS 114070946, z = 0.7843), cluster BCG ring Roman J021646.59-042340.8 (SWIRE CL J021644.1-042422 BCG / VIPERS 123064467, z = 0.8920; western/NW ring detected at F146 S/N_tot = 24.9 at r = 1.27 arcsec, though 4.3-4.5 sigma redder than SE_arc so a tidal ring from the SE companion remains a serious alternative), three-knot blue system Roman J021731.39-050308.9 (VIPERS 114137464, z = 0.6218), and curved blue arc Roman J022020.60-040504.9 (z_phot = 0.746; counter-image undetected). All four replicate across 4-5 F146 visits over 4.1-4.4 days on disjoint per-target WFI detectors across >=2 visits, pass Gaia DR3 field-star WCS checks (0.010-0.082 arcsec via vizier.cfa.harvard.edu), pass 0/15 matched same-skycell controls on a ring-only bar, and have zero strong-lens matches across lenscat, Lines et al. (2026), Euclid ECLIPSE (29,246 rows), Nagam & Kelly (2026; 9 fields, 98 rows), Skydex (reconciled with roman-p1400-xmmlss-5band-strong-lens-null), SIMBAD TAP (simbad.idia.ac.za), NED TAP, OpenAlex, and live arXiv. Because multi-start 18-parameter 3-blob models beat a single-Gaussian SIE+shear source on all four high-S/N systems (and 2-blob pairs beat it on three of four, including DD997963 with SE_arc_B masked) and no source spectroscopy exists, all four are conservatively graded Grade B."
claim_type: new discovery
status: candidate
kind: strong-gravitational-lens-candidate
moving: false
hunt: strong-lenses-roman
discoverer: "Andrew Montague (@montnyc)"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: "findings/assets/roman-pid1400-xmmlss-four-deep-lenses/cutout.webp"
  cutout_label: "Roman J021814.51-051924.5 · Roman F213/F146/F087 RGB · 6.655″ × 6.655″ (N up, E left)"
  crosshair: false
  fov_arcsec: 6.655
  scale_label: '1.0" scale bar (~7.45 kpc at z_l = 0.781 in FlatLambdaCDM H0=70 Om0=0.3), north up, east left'
  figure: "findings/assets/roman-pid1400-xmmlss-four-deep-lenses/figure.webp"
  figure_caption: "All four Grade B 5-band XMM-LSS strong-lens candidates (top to bottom: Roman J021814.51-051924.5, Roman J021646.59-042340.8, Roman J021731.39-050308.9, Roman J022020.60-040504.9). Columns left to right: Roman NIR RGB (F213/F146/F087, 1.0″ bar, vector N/E compass), 2-component Sersic deflector-subtracted residual (F087-F146 stack with labeled photometric apertures), empirical-PSF-convolved SIE+shear model, Data minus SIE residual (multi-start drizzle-calibrated Delta BIC_eff vs ring / pair), and Subaru HSC-DR3 i/r/g optical cutout (6.655″ × 6.655″)."
coords:
  ra_deg: 34.560474
  dec_deg: -5.323459
identifiers:
  - "Roman J021814.51-051924.5"
  - "WISEA J021814.54-051924.5"
  - "Roman J021646.59-042340.8"
  - "SWIRE CL J021644.1-042422 BCG"
  - "Roman J021731.39-050308.9"
  - "WISEA J021731.41-050308.7"
  - "Roman J022020.60-040504.9"
  - "WISEA J022020.58-040504.8"
summary_rows:
  - label: "four Grade B candidates"
    value: "Roman J021814.51-051924.5, Roman J021646.59-042340.8, Roman J021731.39-050308.9, Roman J022020.60-040504.9"
    dim: "Blue arcs/rings unresolved in HSC-DR3 around z = 0.62–0.89 ellipticals; graded B pending spectroscopy (clumpy arcs exceed 1-Gaussian SIE vs 3-blob)"
  - label: "visits, WCS & PSF"
    value: "4–5 F146 visits (4.1–4.4 d); Gaia DR3 WCS 0.010″–0.082″"
    dim: "Disjoint per-target WFI detectors across >=2 visits; F213 PSF = 3.31–3.67 px; live script verifies ring, pair, 3-blob & masked runs"
  - label: "matched controls"
    value: "0 / 15 FPs across 4/4 skycells (ring-only bar)"
    dim: "Single-band F146 controls without a pair cut (3/4 unmasked candidates fail pair); known-positive recovery: 16/32 >=22, 17/32 >=20, 21/32 >=15"
  - label: "novelty audit"
    value: "0 prior lens matches (nearest 170.7″–346.4″)"
    dim: "Verified across lenscat, Lines+2026, Euclid ECLIPSE (29,246 rows), Nagam & Kelly (9 fields/98 rows), Skydex, SIMBAD (simbad.idia.ac.za), NED, OpenAlex, arXiv"
reproduce:
  command: "python3 -I findings/code/roman-pid1400-xmmlss-four-deep-lenses/reproduce.py --live"
  files:
    - path: "findings/code/roman-pid1400-xmmlss-four-deep-lenses/reproduce.py"
      label: "Standalone offline + live 5-band MAST script (requires numpy, scipy, astropy, asdf, lz4, pyyaml, requests)"
    - path: "findings/code/roman-pid1400-xmmlss-four-deep-lenses/results.json"
      label: "Complete 5-band photometry, multi-start (>=5) SIE vs ring/pair/3-blob fits, Gaia DR3 WCS checks, controls, and real Gate-0 receipts"
    - path: "findings/code/roman-pid1400-xmmlss-four-deep-lenses/catalog.csv"
      label: "Summary table of all four Grade B XMM-LSS strong-lens candidates"
    - path: "findings/code/roman-pid1400-xmmlss-four-deep-lenses/photometry.csv"
      label: "PSF-homogenized 5-band Roman WFI photometry (total and statistical S/N) and color uncertainties"
    - path: "findings/code/roman-pid1400-xmmlss-four-deep-lenses/controls.csv"
      label: "15 matched same-skycell red-elliptical controls across all 4 lens skycells (0/15 FPs)"
    - path: "findings/code/roman-pid1400-xmmlss-four-deep-lenses/novelty_receipts.csv"
      label: "Real coordinate-table Gate-0 prior-art audit receipts (incl. SIMBAD TAP via simbad.idia.ac.za)"
  repo: null
  data_inputs: "Public NASA Roman WFI Program 1400 Level-3 skycells (035m06x51y58, 035m03x56y30, 035m06x53y61, 035m03x44y34 across F087/F106/F129/F146/F213) via STScI MAST; IRSA Spitzer DeepDrill/VIDEO/HSC catalog; Subaru HSC-SSP DR3 cutouts; Gaia DR3 (vizier.cfa.harvard.edu); lenscat; Lines et al. (2026); Euclid ECLIPSE (Zenodo 19654904/15025832); Nagam & Kelly (2026)."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI Program 1400 HLWAS); Subaru HSC-SSP DR3; Spitzer DeepDrill / VISTA VIDEO"
  measured_by: "Andrew Montague (@montnyc)"
  found_by: "Andrew Montague (@montnyc)"
data:
  survey: "NASA Roman Space Telescope WFI (PID 1400), Subaru HSC-SSP DR3, Spitzer DeepDrill / VISTA VIDEO"
  release: "Public MAST Roman PID 1400 L3 skycells (Dec 23–28, 2026), HSC-DR3, IRSA deepdrillphot"
  usage_rules: "Public MAST, IRSA, and HSC-SSP archival data"
known_check:
  date: "2026-12-29"
  sources:
    - "lenscat (32,843 rows)"
    - "Lines et al. (2026, arXiv:2612.29317, 579 early Roman lenses)"
    - "Euclid ECLIPSE DR1+Q1 coordinate catalogs (Zenodo 19654904 DR1: 26,662 rows; Zenodo 15025832 Q1: 2,584 rows; total 29,246 rows)"
    - "Nagam & Kelly (2026, arXiv:2612.33956, 9 commissioning fields + 98 candidate table rows parsed from aa.tex)"
    - "Skydex origin/main full index (53,038 lens-finding coordinates checked, incl. roman-p1400-xmmlss-5band-strong-lens-null)"
    - "Live arXiv API (export.arxiv.org), SIMBAD TAP 15″ cone searches + reference audit (simbad.idia.ac.za), NED TAP 15″ cone searches, and OpenAlex"
  result: "Coordinate-table matching returns zero prior strong-lens matches across lenscat (nearest 170.7″–346.4″), Lines+2026, Euclid ECLIPSE (29,246 rows: 26,662 DR1 + 2,584 Q1, nearest >= 81,062″), Nagam & Kelly 2026 (nearest field >= 108 deg), Skydex, SIMBAD, and OpenAlex. SIMBAD TAP via simbad.idia.ac.za (15″ cone + full reference-title check on all 10 bibcodes) and NED TAP return only ordinary host galaxies with zero lens tags or lens papers: VIPERS 114070946 / WISEA J021814.54-051924.5 (G, z=0.7843), VIPERS 123064467 / SWIRE CL J021644.1-042422 BCG (G, z=0.8920), VIPERS 114137464 / WISEA J021731.41-050308.7 (G, z=0.6218), and WISEA J022020.58-040504.8 (G, z=0.7416; 0 SIMBAD matches within 15″). Gaia DR3 field-star WCS checks passed via vizier.cfa.harvard.edu (4/4 CLEAR)."
reported_to: "not yet"
---

## Plain-language summary

In deep five-band near-infrared images of the XMM-LSS field from NASA's Roman Space Telescope, we found four uncatalogued Grade B gravitational lens follow-up candidates around distant red galaxies (`z_l = 0.565–0.890`). Ground-based Subaru optical cutouts do not resolve the arc or ring geometry (showing orange host blobs, plus a faint offset SE smudge on `DD1371110`), while Roman resolves blue multi-image knots and a cluster-BCG ring. Because multi-start unlensed 3-blob models beat our simple 1-Gaussian lens model on all four systems (and 2-blob pairs beat it on three of four) and no source spectroscopy exists, all four are graded conservatively as `Grade B`.

## Methods & Reconciliation with Prior XMM-LSS Audit

We selected massive red de Vaucouleurs (`model = Dev`) ellipticals (`photo_z = 0.25–1.50`, `Ks = 15.8–19.2`) from IRSA `deepdrillphot` overlapping the five-band (`F087, F106, F129, F146, F213`) Roman Program 1400 XMM-LSS footprint and swept `450` skycells (`2.62 deg²`, `3526` scored galaxies). This parent sample differs from the existing Skydex null audit `roman-p1400-xmmlss-5band-strong-lens-null` (`283` brighter DESI DR1 spectroscopic deflectors, reporting `0` new Grade-A/B+ lenses): our photometric `Dev` sample is `~15×` larger and fainter/higher-redshift, none of our four candidates overlaps that DESI list, and our `Grade B` assignments are consistent with that null bound. Blind validation recovered `16/32` known `lenscat` controls at `combined_score >= 22` (`17/32` at `>= 20`, `21/32` at `>= 15`), while the four candidates scored `31.3–46.3`.

For each finalist, we downloaded all `4–5` `F146` visits (`4.1–4.4 days` span; per-target `s_region` footprints verify disjoint per-target WFI detector sets across `>= 2` visits, ruling out persistence) plus `2–3` visits in every other band, verified astrometry against Gaia DR3 field stars via `vizier.cfa.harvard.edu` (`4/4 CLEAR`, median offsets `0.010"–0.082"`, `<= 1.11 px`), locked sub-pixel centering to `F213`, and extracted diffraction-guarded empirical PSFs (`F087–F146` `2.63–3.19 px`, `F213` `3.31–3.67 px`, all `>= 0.85 × λ/D`). We fit joint 3-band (`F129+F146+F213`) two-component Sérsic deflectors, homogenized all five bands to `F213` (`0.02 mag` calibration floor), measured empirical `3×3` sky drizzle correlation (`f_corr_var = 3.68–4.19`), and compared physical `SIE+shear` (`k=13`, 16 starts) symmetrically against multi-start unlensed rivals on the 4-band (`F087+F106+F129+F146`) stack: elliptical ring (`k=11`, 5 starts), 2-blob pair (`k=12`, `>= 6` starts), and 3-blob group (`k=18`, `>= 6` starts) via drizzle-calibrated `ΔBIC_eff` (masses assume `FlatLambdaCDM(H0=70.0, Om0=0.3)`). Fifteen matched same-skycell DeepDrill `Dev` ellipticals (`4/4` lens skycells) were modeled on single-band `F146` under `combined_score >= 22.0 AND res_peak_snr >= 12.0 AND delta_bic_eff_ring >= +50.0` (`0/15` passed; `5/15` beat ring alone up to `+8,018`). **Control-bar caveat:** this ring-only bar omits a `delta_bic_eff_pair >= +10.0` cut because three of our four unmasked candidates lose to an unconstrained 2-component pair model, and controls were fit on single-band `F146` rather than the 4-band stack. Running `reproduce.py --live` requires `numpy`, `scipy`, `astropy`, `asdf`, `lz4`, `pyyaml`, and `requests`.

## Results

| System | Skycell | RA, Dec (deg) | `z_l` | `θ_E` | `rchi2` | `ΔBIC_eff` (ring / pair / 3-blob) | Blind offset | Visits (`F146`, span) | Grade |
|---|---|---|---|---|---|---|---|---|---|
| **Roman J021814.51-051924.5** | `035m06x51y58` | `34.56047, -5.32346` | `0.781` | `1.613"` | `31.22` | `+18,813` / `-3,105` / `-14,300` | `3.08"` (`56.1 px`) | `4` (`4.3 d`, `45–66σ`) | **Grade B** |
| **Roman J021646.59-042340.8** | `035m03x56y30` | `34.19412, -4.39468` | `0.890` | `0.983"` | `9.12` | `+8,329` / `-2,331` / `-5,145` | `1.40"` (`25.5 px`) | `5` (`4.4 d`, `84–113σ`) | **Grade B** |
| **Roman J021731.39-050308.9** | `035m06x53y61` | `34.38081, -5.05248` | `0.565` | `0.764"` | `11.74` | `+16,637` / `-134` / `-2,372` | `1.05"` (`19.1 px`) | `4` (`4.3 d`, `69–117σ`) | **Grade B** |
| **Roman J022020.60-040504.9** | `035m03x44y34` | `35.08583, -4.08469` | `0.746` | `1.550"` | `2.46` | `+236` / `+123` / `-65` | `1.18"` (`21.4 px`) | `4` (`4.1 d`, `18–28σ`) | **Grade B** |

- **`Roman J021814.51-051924.5` (`DD997963`, `Grade B` — 3 blue knots + red SE knot):** Around a `z_l = 0.781` elliptical (NED `z = 0.7843`; `F087−F213 = +1.61 ± 0.03`), Roman resolves `SE_arc_A` (`+0.49 ± 0.09`), `NW_img_D` (`+0.58 ± 0.05`, matching `A` to `0.09 ± 0.10 mag` in `F087−F213` but differing by `3.66σ` in `F087−F146`), `SW_img_C` (`+0.96 ± 0.05`, `4.65σ` / `5.06σ` redder than `A` / `D` in `F087−F213` and `5.36σ` vs. `D` in `F087−F146`), and brighter red knot `SE_arc_B` (`+1.47 ± 0.04`). Under multi-start rival optimization, 1-Gaussian `SIE+shear` loses to **both** 2-blob pair and 3-blob group whether `SE_arc_B` is unmasked (`θ_E = 1.613"`, `M_E = 8.61–13.15 × 10¹¹ M☉`, `σ_SIS = 313–387 km/s`, `ΔBIC_eff` ring/pair/3-blob = `+18,813` / `-3,105` / `-14,300`) or masked (`θ_E = 0.903"`, `σ_SIS = 234–290 km/s`, `ΔBIC_eff` = `+13,611` / `-1,146` / `-12,341`, `rchi2 = 20.08`, `ml_off = 0.170"`, 4 bound hits).
- **`Roman J021646.59-042340.8` (`DD1371110`, `Grade B` — cluster BCG ring vs. tidal ring from SE companion):** Around `SWIRE CL J021644.1-042422 BCG` (`z_l = 0.890`, NED `z = 0.892`; `F087−F146 = +1.18 ± 0.03`), Roman resolves a bright blue `SE_arc` (`+0.42 ± 0.03`, `F146 S/N_tot = 49.8`), `NE_ring` (`+0.58 ± 0.10`, `S/N_tot = 20.0`, agreeing within `1.64σ` in `F087−F146` and `2.64σ` in `F087−F213`), and a clearly detected western/NW ring arc (`NW_ring` at `x = +1.265"`, `y = -0.110"`, `r = 1.27"`, `F146 S/N_tot = 24.9`, replicated in 5/5 visits at `14.1–19.7σ`). Because `NW_ring` (`F087−F146 = +0.88 ± 0.10`, `F087−F213 = +1.43 ± 0.14`) is `4.3σ` / `4.5σ` redder than `SE_arc` and `SIE` loses to both 2-blob (`-2,331`) and 3-blob (`-5,145`), a **tidal/collisional star-forming ring triggered by the bright SE companion** is a serious physical alternative to lensing, keeping this `Grade B`.
- **`Roman J021731.39-050308.9` (`DD1361009`, `Grade B` — 3-knot blue system):** Around a `z_l = 0.565` elliptical (NED `z = 0.6218`), `East_arc`, `North_arc`, and `South_ctr` agree within `1.22σ` in `F087−F213`, but `East_arc` vs. `North_arc` differs by `3.17σ` in `F087−F146`, `South_ctr` blends into core residuals (`r = 0.64"`), and both 2-blob (`-134`) and 3-blob (`-2,372`) beat 1-Gaussian `SIE` (`θ_E = 0.764"`, `σ_SIS = 199–226 km/s`).
- **`Roman J022020.60-040504.9` (`DD1281849`, `Grade B` — single curved blue arc):** A curved blue west arc (`1.17 ± 0.31 mag` / `3.8σ` bluer than the `z_l = 0.746` deflector, NED `z = 0.7416`) outperforms ring (`+236`) and multi-start 2-blob (`+123`) but loses slightly to 3-blob (`-65`), hits 5 bounds (including `theta_E = 1.55"`), predicts an unobserved eastern counter-image at `~1.3"` E, and has undetected inner `East_ctr` (`F146 S/N_tot = 0.7`).

## Limitations & Honest Caveats

- **Multi-start rival wins & no spectroscopy:** Under multi-start (`>= 5` starts) optimization, unconstrained 18-parameter 3-blob models beat our simple 1-Gaussian-source `SIE+shear` fit on all four systems (`ΔBIC_eff_3blob = -65` to `-14,300`), and 2-blob pairs beat it on three of four (including `DD997963 no-SE_B` at `-1,146`). While this does not rule out lensing (real lensed sources are clumpy), pixel `ΔBIC_eff` cannot support grades above `Grade B`; spectroscopy is required.
- **Band-stack sensitivity, bound hits, `ml_off > 0.15"`, and blind misses:** Single-band `F146` vs. 4-band `F087–F146` fits show substantial parameter sensitivity (e.g., `DD1281849` shifts from `θ_E ~ 0.76"` in single-band `F146` to `1.55"` on the 4-band stack; `reproduce.py --live` reproduces the exact 4-band stack and asserts `< 0.05"` / `< 5%` agreement on ring, pair, 3-blob, and masked runs). Fits exceed `0.15"` mass–light offset on `DD997963` (`0.168"` unmasked, `0.170"` `no_SE_B`) and `DD1371110` (`0.162"`), exceed `γ_ext = 0.15` on `DD997963 no_SE_B`, `DD1371110`, and `DD1361009`, hit box bounds (recorded in `results.json`), and miss blind half-plane predictions by `1.05"–3.08"`.
