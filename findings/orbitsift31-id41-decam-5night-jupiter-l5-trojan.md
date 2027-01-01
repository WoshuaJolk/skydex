---
id: orbitsift31-id41-decam-5night-jupiter-l5-trojan
name: "OrbitSift31-ID41: Unreported Jupiter L5 Trojan candidate (a = 5.14 AU, e = 0.17, i = 17.1°, H ≈ 16.0, 13.07 d arc)"
batch_count: null
short_description: "Unreported Jupiter L5 Trojan candidate (a=5.14 AU, e=0.17, i=17.1°, H≈16.0; 5-night, 13.07 d arc, 1D RMS 0.118″)"
claim: "An unreported, high-inclination Jupiter L5 Trojan candidate (OrbitSift31-ID41, V ≈ 22.7, H ≈ 16.0, D ≈ 3.8 km for p_V = 0.05) was identified in the OrbitSift-D25 DECam catalog (2024-11-05 to 2024-11-11, 14 exposures) and blindly recovered on two earlier archival CTIO DECam (W84) nights (2024-10-29 and 2024-10-30, 4 exposures from proposal 2023B-184194). Across 5 clean nights and 18 EXPNUM-deduplicated exposures spanning a 13.070-day observation arc across three independent DECam proposals (2023B-184194, 2024A-755342, 2024B-388081) and five filters (M490, M517, g, r, i), a topocentric barycentric N-body orbit fit yields a = 5.144 AU, e = 0.172, q = 4.261 AU, Q = 6.027 AU, i = 17.08°, heliocentric distance r = 4.980 AU, orbital period P ≈ 11.7 yr, and heliocentric ecliptic longitude Δλ = -39.4° behind Jupiter (inside the L5 cloud). Astrometric 2D radial RMS is 0.167″ (per-coordinate 1D RMS 0.118″, max 0.470″), with sub-arcsecond leave-one-night-out blind predictions on all five nights (0.126″–0.352″ mean). Every night is verified as a 6.5σ–10.0σ point source over empty Legacy Surveys DR10 sky, with zero matches in MPCORB, Distant.txt, live MPC MPChecker (15′, V ≤ 25), JPL sb_ident, MPC ITF, or SkyDex (36,161 files). Multi-opposition recovery is required to confirm long-term 1:1 resonant libration."
claim_type: candidate
kind: Jupiter Trojan
uat:
  - Jupiter trojans
  - Asteroids
  - Astrometry
  - Orbit determination
moving: true

discoverer: "Tim Lehmann"
discovered_date: "2027-01-01"

viewer: figure

coords:
  ra_deg: 35.922144
  dec_deg: -6.638217
  epoch_mjd: 60622.209242

identifiers:
  - "OrbitSift31-ID41"

images:
  cutout: "findings/assets/orbitsift31-id41-decam-5night-jupiter-l5-trojan/orbitsift31_id41_5night_proof.webp"
  cutout_label: "Five-night (2024-10-29 to 2024-11-11) DECam single-exposure cutouts (6.5σ–10.0σ) of Jupiter L5 Trojan candidate OrbitSift31-ID41 above empty Legacy Surveys DR10 static-sky controls"
  crosshair: false
  figure: "findings/assets/orbitsift31-id41-decam-5night-jupiter-l5-trojan/orbitsift31_id41_5night_proof.webp"
  figure_caption: "Top row: single-exposure CTIO DECam (W84) InstCal cutouts (-2σ to +8σ) of OrbitSift31-ID41 across five nights spanning a 13.07 d observation arc (2024-10-29 M490 6.5σ, 2024-10-30 M517 8.8σ, 2024-11-05 i 10.0σ, 2024-11-08 i 8.0σ, 2024-11-11 r 6.9σ). Bottom row: matching Legacy Surveys DR10 static-sky cutouts confirming blank sky beneath the 1.1″ aperture on every night."

summary_rows:
  - label: "Observation arc"
    value: "13.070 d (5 nights, 18 unique exposures)"
    dim: "2024-10-29 to 2024-11-11 · 3 DECam proposals · 5 filters (M490, M517, g, r, i)"
  - label: "Preliminary N-body orbit"
    value: "a = 5.144 AU · e = 0.172 · i = 17.08° · P ≈ 11.7 yr"
    dim: "q = 4.261 AU · Q = 6.027 AU · r = 4.980 AU · Δλ = -39.4° behind Jupiter (L5)"
  - label: "Brightness & size estimate"
    value: "V ≈ 22.7 · H ≈ 16.0 (D ≈ 3.8 km for p_V = 0.05)"
    dim: "Single-exposure S/N 6.5σ–10.0σ on all 5 nights · Blank LS-DR10 static sky"
  - label: "Astrometry & blind LONO"
    value: "2D RMS 0.167″ (1D 0.118″) · LONO 0.126″–0.352″"
    dim: "All 5 leave-one-night-out blind predictions < 0.62″ max; 2024-11-02 blend excluded"
  - label: "Known-object screen"
    value: "0 matches in MPCORB, MPChecker, JPL, ITF, or SkyDex"
    dim: "Checked 2027-01-01 down to V = 25.0 (15′) and across 1.60M MPCORB + 36,161 SkyDex files"

reproduce:
  command: "python3 -I -B findings/code/orbitsift31-id41-decam-5night-jupiter-l5-trojan/verify.py"
  files:
    - path: findings/code/orbitsift31-id41-decam-5night-jupiter-l5-trojan/verify.py
      label: "Zero-dependency stdlib verifier checking 18 unique W84 rows, MPC80/ADES formats, and SHA256 digests"
    - path: findings/code/orbitsift31-id41-decam-5night-jupiter-l5-trojan/measurements.csv
      label: "18-exposure, 5-night exposure-midpoint W84 astrometry and N-body residuals"
    - path: findings/code/orbitsift31-id41-decam-5night-jupiter-l5-trojan/mpc80_w84.txt
      label: "80-column MPC optical astrometry (OS31041, W84)"
    - path: findings/code/orbitsift31-id41-decam-5night-jupiter-l5-trojan/ades_w84.psv
      label: "MPC ADES 2022 PSV astrometry (W84)"
    - path: findings/code/orbitsift31-id41-decam-5night-jupiter-l5-trojan/manifest.json
      label: "File sizes and SHA256 integrity digests"
  data_inputs: "OrbitSift-D25 v1 catalog (Gioele Cerati, doi:10.5281/zenodo.25800843, CC BY 4.0), public NOIRLab Astro Data Archive CTIO DECam InstCal exposures (2023B-184194, 2024A-755342, 2024B-388081), and Legacy Surveys DR10 cutouts."

credit:
  observed_by: "NOIRLab CTIO Blanco 4 m / DECam Proposals 2023B-184194 (IBIS Deep XMM), 2024A-755342, and 2024B-388081 (MPC W84)"
  measured_by: "Tim Lehmann; initial 3-night catalog detections from Gioele Cerati, OrbitSift-D25 v1 (doi:10.5281/zenodo.25800843)"
  found_by: "Tim Lehmann"

data:
  survey: "NOIRLab Astro Data Archive — CTIO DECam, OrbitSift-D25 v1 (doi:10.5281/zenodo.25800843), and Legacy Surveys DR10"
  release: "Public InstCal single-epoch calibrated images (ooi) and OrbitSift-D25 v1"
  usage_rules: "OrbitSift-D25 v1 is CC BY 4.0 (with Gaia noncommercial exception); NOIRLab DECam and Legacy Surveys DR10 are public archival data."

known_check:
  date: "2027-01-01"
  sources:
    - "MPCORB.DAT.gz (1,602,382 common-epoch K2669 orbits via 12° velocity-prioritized DOP853 N-body integration + 1,805 non-K2669 orbits)"
    - "MPC Distant.txt (10,438 distant minor planets)"
    - "Live MPC MPChecker (cgi.minorplanetcenter.net/cgi-bin/mpcheck.cgi, 15′ radius down to V = 25.0 on 2024-11-08, W84)"
    - "NASA/JPL Small-Body Identification API (ssd-api.jpl.nasa.gov/sb_ident.api, W84 topocentric)"
    - "MPC Isolated Tracklet File (itf.txt.gz, full 30″ position/motion search)"
    - "SkyDex repository full recursive cone & text search across all 36,161 .md/.csv/.psv/.txt/.json files"
  result: "Zero matches in MPCORB (nearest N-body orbit > 3,059″), Distant.txt (> 3,446″), live MPC MPChecker (0 objects within 15′ matching rate; nearest is (132992) 2002 TS230 at 7.5′ moving -35″/hr), JPL Small-Body Identification (> 157″, dv = 8.7″/hr), MPC ITF (0 tracklets within 30″), or SkyDex (0 hits within 300″)."

reported_to: "not yet (SkyDex candidate post; MPC submission pending multi-opposition recovery or further follow-up)"
---

## Summary

**`OrbitSift31-ID41`** is an unreported, high-inclination **Jupiter L5 Trojan candidate** (`a = 5.144 AU`, `e = 0.172`, `i = 17.08°`, `q = 4.261 AU`, `Q = 6.027 AU`, orbital period `P ≈ 11.7 yr`, `V ≈ 22.7`, `H ≈ 16.0`, `D ≈ 3.8 km` for `p_V = 0.05`) tracked over a **`13.070-day` observation arc** (`5` nights, `18` `EXPNUM`-deduplicated CTIO DECam `W84` exposures, `2024-10-29` to `2024-11-11`). At `MJD 60622.2`, its heliocentric ecliptic longitude is `33.98°` versus Jupiter's `73.37°` (`Δλ = -39.38°`), placing it inside the trailing L5 swarm.

## Detection & Archival Extension

- **Initial 3-night link (`2024-11-05`, `11-08`, `11-11`):** Identified in `OrbitSift-D25` (`review59.csv`, `rank_index = 298`, `14` unique `g`/`r`/`i` exposures, `6.09 d` arc, sky rate `(-18.37, -5.12)″/hr`, 3-night N-body 2D RMS `0.086″`). Independent raw-pixel remeasurement of `EXPNUMs 1338324, 1339066, 1339977` agrees with `OrbitSift-D25` to `25–51 mas` (`0.5 s` in exposure midpoint).
- **Blind backward archival recovery (`2024-10-29`, `10-30`):** Propagating the 3-night N-body orbit backward recovered the object on four independent IBIS medium-band (`M490`, `M517`) DECam exposures from proposal `2023B-184194`: `2024-10-30` (`EXPNUMs 1336649, 1336645, 1336637`; `5.4σ–8.8σ`, `0.19″–0.62″` from blind prediction) and `2024-10-29` (`EXPNUM 1336386`; `6.5σ`, `0.55″`).

## Orbital Elements & Per-Night Astrometry

Full 18-exposure astrometry is provided in `measurements.csv`, `mpc80_w84.txt`, and `ades_w84.psv`.

| Parameter | Value | Notes |
|---|---|---|
| Semimajor axis (`a`) | `5.1443 AU` | Topocentric barycentric N-body (`18` obs) |
| Eccentricity (`e`) | `0.1716` | Unconstrained long-term over `13.07 d` arc |
| Inclination (`i`) | `17.080°` | J2000 ecliptic |
| Perihelion / Aphelion (`q` / `Q`) | `4.261 AU` / `6.027 AU` | Instantaneous `r = 4.980 AU`, `Δ ≈ 4.00 AU` |
| Orbital period (`P`) vs. Arc | `P ≈ 11.7 yr` vs. `13.070 d` arc | Single-opposition arc (`2024-10-29` to `11-11`) |
| Heliocentric longitude offset (`Δλ`) | `-39.38°` (L5) | `λ_obj = 33.98°`, `λ_Jup = 73.37°` at `MJD 60622.2` |
| Brightness / Absolute mag | `V ≈ 22.7`, `H ≈ 16.0` | `D ≈ 3.8 km` assuming `p_V = 0.05` |
| Fit residuals (`18` obs) | `0.1666″` 2D (`0.1178″` 1D) | Max `0.470″`; all 5 LONO means `0.126″–0.352″` |

| UTC Night | Proposal | Band (Exptime) | N_exp | Representative EXPNUM | Single-Exp S/N | LS-DR10 Static Sky | Mean LONO Error |
|---|---|---|---|---|---|---|---|
| `2024-10-29` | `2023B-184194` | `M490` (`225 s`) | `1` | `1336386` (`HDU 43`) | `6.5σ` | Blank sky | `0.287″` |
| `2024-10-30` | `2023B-184194` | `M490`/`M517` (`337–500 s`) | `3` | `1336645` (`HDU 55`) | `8.8σ` | Blank sky | `0.352″` |
| `2024-11-05` | `2024A-755342` | `g`/`r`/`i` (`90 s`) | `6` | `1338324` (`HDU 37`) | `10.0σ` | Blank sky | `0.172″` |
| `2024-11-08` | `2024A-755342` | `i` (`90 s`) | `4` | `1339066` (`HDU 42`) | `8.0σ` | Blank sky | `0.126″` |
| `2024-11-11` | `2024B-388081` | `r` (`90 s`) | `4` | `1339977` (`HDU 20`) | `6.9σ` | Blank sky | `0.272″` |

## Caveats & Follow-Up Needed

- **Excluded blended night (`2024-11-02`):** `EXPNUMs 1337471/1337470` (`90 s r`) showed `13.0σ/11.5σ` detections within `0.31″/0.76″`, but Legacy Surveys DR10 shows a faint background galaxy at that position; both exposures were excluded to prevent centroid bias.
- **Single-opposition arc:** A `13.07 d` arc fixes instantaneous distance (`4.98 AU`), inclination (`17.1°`), and L5 geometry (`Δλ = -39.4°`), but leaves eccentricity (`e ~ 0.17`) moderately uncertain. Multi-opposition archival recovery (2023 or 2025–2026) and resonant libration integration are needed to confirm permanent 1:1 Trojan membership.
- **Attribution:** Initial 3-night detections are from Gioele Cerati's `OrbitSift-D25 v1` (`doi:10.5281/zenodo.25800843`, CC BY 4.0); raw images are from NOIRLab DECam proposals `2023B-184194`, `2024A-755342`, and `2024B-388081`.
