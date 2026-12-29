---
id: roman-wfi-transients-hendrik
name: "Roman WFI transient candidate F (1042)"
batch_count: 5
short_description: "New light on the tip of an edge-on galaxy, plus four more Roman transient candidates"
claim: "Candidates: five uncatalogued transients in public Roman WFI Level-2 data (programmes 1042, 1096, 1020, 1084, 1062), led by candidate F, a point source that appeared between 2026-11-18 and 2026-11-28 at the southern tip of an edge-on galaxy and was still brightening on 2026-12-06 (F062 21.79 AB); no spectra, types unknown."
claim_type: new discovery
status: candidate
kind: transient-candidates
moving: false
discoverer: "Hendrik (@Ginandstocks)"
discovered_date: "2026-12-10"
viewer: data-plot
images:
  cutout: findings/assets/roman-wfi-transients-hendrik/F_f062_2026-12-06.webp
  cutouts:
  - src: findings/assets/roman-wfi-transients-hendrik/F_f062_2026-11-18.webp
    label: "F · F062 · 2026-11-18 · before (median of 4 exposures)"
  - src: findings/assets/roman-wfi-transients-hendrik/F_f062_2026-11-30.webp
    label: "F · F062 · 2026-11-30 · 22.33 AB (median of 3)"
  - src: findings/assets/roman-wfi-transients-hendrik/F_f062_2026-12-06.webp
    label: "F · F062 · 2026-12-06 · 21.79 AB (median of 4)"
  - src: findings/assets/roman-wfi-transients-hendrik/F_f062_diff.webp
    label: "F · F062 · 2026-12-06 minus 2026-11-18"
  - src: findings/assets/roman-wfi-transients-hendrik/F_f146_2026-11-18.webp
    label: "F · F146 · 2026-11-18 · before"
  - src: findings/assets/roman-wfi-transients-hendrik/F_f146_2026-12-06.webp
    label: "F · F146 · 2026-12-06 · 21.52 AB"
  - src: findings/assets/roman-wfi-transients-hendrik/F_f146_diff.webp
    label: "F · F146 · 2026-12-06 minus 2026-11-18"
  cutout_label: "Roman WFI L2, per-day medians resampled North up, East left; orange ticks mark F"
  fov_arcsec: 6.2
  survey: auto
  blink_surveys: []
  scale_label: "1\" bar; host galaxy centre 1.9\" north of F"
coords:
  ra_deg: 268.437769
  dec_deg: 64.894942
  epoch_mjd: 61380.6
identifiers:
  - "Roman-1042-K1"
  - "Roman-1042-K2"
  - "Roman-1020-nuclear-C"
  - "Roman-1084-g297"
  - "Roman-1062-g1295"
summary_rows:
  - label: lead F (1042)
    value: "RA 268.437769 · Dec +64.894942"
    dim: "not there 2026-11-18 (F062 > 25.0, 3σ) · F184 S/N 25 on 11-28 (prog 1096) · F062 21.79 ± 0.02 on 12-06, still rising"
  - label: F environment
    value: "southern tip of an edge-on disc"
    dim: "host WISEA J175344.98+645343.6 (NED) 1.9″ away · no Gaia source within 12″ · 3 detectors, 4 pixel positions"
  - label: other candidates
    value: "C (1020), E (1084), G (1042), B (1062)"
    dim: "C nuclear flare ×1.7–2.7 in 7 filters · E new 24.3 AB source · G blue rise-and-fade · B brightened in 5 filters"
  - label: known objects found blind
    value: "AT 2026amvp, AT 2026ahmo"
    dim: "both recovered before we knew they were reported; not claimed · 1 of 9 known 1084 transients recovered"
  - label: TNS / Skydex
    value: "nothing within 1′ of the 5 candidates"
    dim: "checked 2026-12-10 with canaries (SN 2011fe, AT 2026amvp); 429 errors retried and logged"
  - label: not done
    value: "no fake injection, no null run"
    dim: "no spectra · C and B have only two epochs · colours unverified"
viewer_data:
  export_pill: "Candidate F · Roman WFI difference photometry, 2026-10-24 to 2026-12-06"
  plot:
    mode: timeseries
    x_label: "Days since 2026-10-24 (UTC date of first 1042 epoch)"
    y_label: "Difference flux of F (µJy, r = 0.33″ aperture; non-detections shown as measured)"
    x_min: -2
    x_max: 46
    y_min: -1
    y_max: 10
    legend_pos: top-left
    annotations:
    - x: 25
      y: 0.9
      text: "2026-11-18: nothing (F062 > 25.0 AB)"
      align: center
      color: '#6b7280'
    - x: 43
      y: 7.4
      text: "F062 21.79 AB"
      align: right
      color: '#2563eb'
    series:
    - label: "F062 (prog 1042)"
      color: '#2563eb'
      style: line+points
      points: [[0, 0.38, 0.16], [3, 0.12, 0.13], [8, 0.49, 0.19], [13, 0.14, 0.12], [18, 0.05, 0.13], [22, -0.22, 0.14], [25, 0.13, 0.12], [37, 4.28, 0.13], [38, 4.71, 0.18], [43, 7.0, 0.11]]
    - label: "F146 (prog 1042)"
      color: '#d97706'
      style: line+points
      points: [[0, -0.65, 0.55], [3, 1.01, 0.43], [7, 0.11, 0.42], [13, 0.23, 0.39], [18, 0.21, 0.42], [22, -0.33, 0.46], [25, 0.23, 0.41], [37, 6.5, 0.41], [43, 9.03, 0.37]]
    - label: "F184 (prog 1042)"
      color: '#9333ea'
      style: line+points
      points: [[0, -0.34, 0.26], [3, -0.01, 0.23], [7, -0.39, 0.25], [13, 0.1, 0.22], [18, 0.11, 0.22], [22, -0.11, 0.26], [25, 0.08, 0.23], [37, 0.99, 0.24], [43, 1.43, 0.21]]
    - label: "F184 (prog 1096, 89 and 97 exposures)"
      color: '#dc2626'
      style: points
      points: [[35, 0.82, 0.03], [36, 0.87, 0.04]]
reproduce:
  command: "python3 findings/code/roman-wfi-transients-hendrik/build_tables.py"
  files:
    - path: findings/code/roman-wfi-transients-hendrik/catalog.csv
      label: "All 5 candidates plus the 2 blind known-object recoveries (flagged), positions, epochs, photometry, environment"
    - path: findings/code/roman-wfi-transients-hendrik/lightcurve_F.csv
      label: "Every epoch of F in F062/F146/F184 (1042) and F184 (1096): difference flux, error, S/N, AB or 3σ limit"
    - path: findings/code/roman-wfi-transients-hendrik/lightcurve_G.csv
      label: "Every epoch of G"
    - path: findings/code/roman-wfi-transients-hendrik/build_tables.py
      label: "Rebuilds the light-curve tables and plot points from raw_results/ (stdlib, offline)"
    - path: findings/code/roman-wfi-transients-hendrik/README.md
      label: "Reproduction notes, pipeline order, units"
    - path: findings/code/roman-wfi-transients-hendrik/pipeline_1042/search.py
      label: "1042 catalogue appear/vanish + variability search (also used on 1043)"
    - path: findings/code/roman-wfi-transients-hendrik/pipeline_1084/mtrans.py
      label: "1084 multi-day transient search"
    - path: findings/code/roman-wfi-transients-hendrik/pipeline_1062/transients.py
      label: "1062 two-epoch transient search (variability.py found A and B)"
    - path: findings/code/roman-wfi-transients-hendrik/pipeline_timelapse/build.py
      label: "Per-day North-up medians and difference S/N for every candidate"
    - path: findings/code/roman-wfi-transients-hendrik/cutouts/stack_northup.py
      label: "Cutouts shown on this page"
    - path: findings/code/roman-wfi-transients-hendrik/known_checks/tns_queries.csv
      label: "TNS log incl. failed (HTTP 429) queries and canaries"
    - path: findings/code/roman-wfi-transients-hendrik/known_checks/catalog_lookups_result.json
      label: "SIMBAD / NED / Gaia DR3 / ALeRCE / VSX results with canaries"
  repo: null
  data_inputs: "Public NASA Roman WFI data from s3://stpubdata/roman/public/ (HTTPS https://stpubdata.s3.amazonaws.com/): L4 per-exposure source catalogues (*_wfiNN_<filter>_cat.parquet) and L2 *_cal.asdf images of programmes 1042, 1096, 1020, 1084 and 1062, September to December 2026."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument (public early-mission data, programmes 1042, 1096, 1020, 1084, 1062)"
  measured_by: "Hendrik (@Ginandstocks) with Claude (Anthropic) as AI research assistant"
  found_by: "Hendrik (@Ginandstocks) with Claude (Anthropic)"
data:
  survey: "NASA Roman Space Telescope WFI"
  release: "Public MAST/STScI S3 archive, Level-2 calibrated exposures and Level-4 exposure catalogues, as of 2026-12-10"
  usage_rules: "Public NASA archive data; no proprietary period."
known_check:
  date: "2026-12-10"
  sources:
    - "IAU TNS cone search, 1′ and 5′ around each position (canaries SN 2011fe and AT 2026amvp returned; HTTP 429 replies retried, logged)"
    - "IAU TNS field cones: 60′ around the 1084 field, 30′ around the 1042 field"
    - "Skydex: all findings and follow-ups at commit 21a66f9 (incl. roman-pfac-sn-r1, roman-pfac-sn149014, roman-1084-at2026amwd), 60″ cone and in-text coordinates"
    - "SIMBAD TAP 30″, NED TAP 15″, Gaia DR3 10″ and 30″, ALeRCE/ZTF 15″, AAVSO VSX 20″ (canaries SN 2011fe, SN 2023ixf)"
  result: "No TNS object within 5′ of F, C, E or B, nor within 1′ of G (AT 2024tgw is >4′ away); nearest TNS object to F is 7.3′. No Skydex entry within 1′; the nearest Roman entries (AT 2026amvp/amvq/amvr, AT 2026amwd/amwe, PFAC-SN-F1/R4/VAR-R5, SN 149014) are all >1′ from E. No SIMBAD object, Gaia DR3 source or VSX variable at any position; ALeRCE has only unrelated single-detection ZTF objects 5.5–13.6″ away. Two objects of our original list are known and are NOT claimed: D = AT 2026amvp and A = AT 2026ahmo."
reported_to: "not yet"
---

## Evidence
**Lead object F (programme 1042, 268.437769 +64.894942).**
- **Absent, then present on the same pixels.** In 7 epochs from 2026-10-24 to 2026-11-18 the difference flux at F is consistent with zero in all three filters (2026-11-18: F062 0.13 ± 0.12 µJy, 3σ limit > 25.02 AB; F146 > 23.67; F184 > 24.31). It is detected in F184 on 2026-11-28 and 11-29 in programme 1096 (difference S/N 25.3 and 24.4; 89 and 97 exposures of 60 s), and in all three 1042 filters on 2026-11-30, 12-01 and 12-06 (F062 S/N 32.7, 26.3, 64.8).
- **Not a detector effect.** Seen at the same sky position on three detectors (WFI05, WFI08, WFI09) at four pixel positions, plus WFI05 in programme 1096; DQ = 0 at the position in every exposure; the 2026-11-18 frames of the same pixels show nothing (peak 0.4 vs 5–10 MJy/sr afterwards).
- **Not a mover, not a star.** Same position over 8 days (2026-11-28 to 12-06). It sits on a galaxy; no Gaia DR3 source within 12.6″ (nearest G = 19.83 at 12.6″).
- **Two independent photometry codes agree.** The catalogue-guided pipeline (pipeline_1042) and the separate time-lapse pipeline (pipeline_timelapse, different resampling, reference and noise model) agree for F184 on 2026-11-30 (0.99 ± 0.24 vs 1.02 ± 0.08 µJy) and 2026-12-06 (1.43 ± 0.21 vs 1.37 ± 0.07 µJy). A third re-stack made for the cutouts (cutouts/stack_northup.py) gives F062 21.86, F146 21.59, F184 23.59 on 2026-12-06, within 0.07 mag of the pipeline values. All three share the same input frames, so this checks the code, not the data.

**Other candidates (details in Measured):** C brightened in all 7 filters in all 4 exposures of each visit, on 3 detectors (WFI04/05/08); E is a point source in F158 on four days from 2026-11-06 (difference S/N 8.3 → 20.5) and in 5 filters; G rose and faded in F062 at 8 detector/pixel positions; B brightened in 5 filters at two pixel positions of WFI12, with no motion (< 0.05″).

**Blind known-object recovery.** Two of our candidates turned out to be known objects that we had found without knowing their positions: D = **AT 2026amvp** (Skydex roman-pfac-sn-r1; our 1084 search) and A = **AT 2026ahmo** (Rubin/ALeRCE, 2026-10-30; our 1062 search). This shows the searches find real transients. It also shows their limits: the 1084 search recovered only 1 of the 9 known transients in that field (next section).

**Search statistics (exact counts from our result files).**
- 1042: F062 202 coarse hits → 8 shortlisted → 2 confirmed in images (F, G); F146 528 → 19 → 1 (K3, left out); F184 492 → 17 → 0 new.
- The same 1042 code on programme 1043 (5 filters) gave 15,404 / 29,579 / 34,207 / 24,982 / 17,916 coarse hits and 0 credible candidates after image inspection. This is not a null control (it is a different field), but it shows how often artefacts get through the cuts.
- 1084: 10,178 raw hits → 2,486 groups → 2 candidates (D, E). Almost all of the hits were systematic: undithered hot pixels, different deblending of large galaxies, spikes that move with roll angle, pupil ghosts in visit 0108414, and catalogue drop-outs in visits 0108404/0108405.
- 1062: 11,501,777 catalogue rows; appear/vanish branch 1,661 → 398 groups → 38 inspected → 0 kept; brightening branch 182,432 matched pairs → 15 groups → 6 inspected → 2 (A, B).
- 1020: one candidate (C); 4 hits rejected individually, plus 8 single-filter variables and 38 intra-visit hits (deblending, spikes, single-exposure outliers).

**Completeness check on known 1084 transients.** All 9 known transients in the PFAC field (AT 2026amvp/amvq/amvr, AT 2026amwd/amwe, PFAC-SN-F1/R4/VAR-R5, SN 149014) lie inside our 1084 detector footprints (246–350 covering frames each). Our search recovered only AT 2026amvp. The other 8 produced no raw hit. They are fainter than our cuts (S/N > 12 and Kron < 25.5 mag) or are brightenings of an already-catalogued source by less than 1 mag. In those regimes our 1084 search is blind.

## Measured
Positions are ICRS from the Roman L4 catalogue/L2 WCS (≈0.1″). Unless noted, magnitudes are AB from difference images in an r = 3 px (0.33″) aperture, using 1 MJy/sr × (0.11″)² = 0.2844 µJy. They have **no aperture correction (systematic about ±0.4 mag)**. Catalogue values are Kron magnitudes. S/N values are from the time-lapse pipeline (per-day median, difference to a reference of the leading empty days).

| ID | RA, Dec (deg) | Prog. | Epochs | Change | Key numbers |
|---|---|---|---|---|---|
| **F** (lead) | 268.437769, +64.894942 | 1042 (+1096) | 11 days, 2026-10-24 → 12-06 | appeared, rising | 11-18 none; F184 11-28 24.12 ± 0.04, 11-29 24.05 ± 0.04 (1096, S/N 25.3/24.4); F062 22.33 ± 0.03 (11-30), 22.22 ± 0.04 (12-01), 21.79 ± 0.02 (12-06); F146 21.87 ± 0.07 → 21.52 ± 0.04; F184 23.91 ± 0.27 → 23.52 ± 0.16 |
| **C** | 140.68692, +27.09360 | 1020 | 2026-10-24, 11-01 (7.6 d) | nucleus brightened | ×2.7 (F062) … ×1.7 (F213); r=3 px aperture F062 17.8→48.2, F106 14.0→31.8, F158 11.3→21.4, F213 5.6→9.3 MJy/sr·px; difference centroid ≤ 0.1″ from nucleus; F158 difference S/N 67.1; transient ≈ 21.3 AB in F062 (rough) |
| **E** | 263.74868, +72.99875 | 1084 | 9 F158 days, 10-05 → 12-07 | appeared | absent 10-05 (F158) / 10-07 (F129); F158 difference S/N 2.2 (10-14), 2.1 (10-29), 8.3 (11-06), 11.4 (11-07), 20.5 (12-01), 16.3 (12-07); catalogue 12-01 F106 23.4, F129 23.6, F158 24.3, F184 24.1; F087 23.4 (12-06) |
| **G** | 267.901231, +64.853449 | 1042 | 11 days, 10-24 → 12-06 | rose and faded | F062 > 25.37 (10-27, 3σ) → 24.25 ± 0.26 (10-31) → peak 23.67 ± 0.08 (11-06) → 24.76 ± 0.20 (12-06); F146 peak 23.13 ± 0.12 (11-15), 23.43 ± 0.09 (12-06); F062 difference S/N 14.7 at peak, below 5 from 12-01 |
| **B** | 58.92129, −49.44007 | 1062 | 2026-09-29, 10-11 (12 d) | brightened | difference flux (nJy) F062 −25 ± 21, F087 258 ± 18, F106 324 ± 11, F129 204 ± 14, F158 154 ± 13, F184 150 ± 32; F158 26.40 → 25.40; F158 difference S/N 13.0; faint source already present 09-29 (direct S/N 8.4, ≈26.4 AB) |

Environment: F lies 1.9″ south of the centre of the edge-on disc galaxy WISEA J175344.98+645343.6 (Kron F062 20.9, F146 19.0, F184 18.5). C is in the nucleus of a compact galaxy (Kron F062 ≈ 22.8), with no NED or SIMBAD entry within 11″. E is 3.4″ from a 23.6 mag (F158) galaxy. G sits on a compact, red, point-like source (F146 ≈ 23.4, F062 ≈ 25.7); the nearest galaxy, WISEA J175136.92+645106.5, is 7.1″ away. B has no catalogued host.

Recovered known objects, measured blind (not claimed): **D / AT 2026amvp**: F158 difference S/N −0.6 to 1.2 from 10-01 to 10-14, then 7.0 (10-29), 10.8 (11-06), 62.9 (12-01), 36.9 (12-07); catalogue 12-01 F106 24.46, F129 24.78, F158 25.22, F184 25.39. Our F106 is about 0.4–0.5 mag fainter than the TNS discovery value (23.98). **A / AT 2026ahmo**: F062 23.35 ± 0.02 (09-29) → 22.10 ± 0.01 (10-11), F087 23.15 → 22.27; time-lapse F062: direct S/N 25.6 on 09-29, difference S/N 153.7 on 10-11. Faint positive galaxy residuals remain in the difference image because the two epochs fall on different detectors (WFI12 and WFI15).

The full per-epoch tables are in `catalog.csv`, `lightcurve_F.csv`, `lightcurve_G.csv` and `raw_results/`.

## Inferred
- **F:** probably a supernova in the edge-on galaxy. It is a new point source on the galaxy's disc, absent 10 days earlier, seen in three filters and still rising after 8 days. No redshift is known. *Illustration only:* if F at its last epoch had a peak absolute magnitude between −17 and −19.5 (typical supernovae), F062 ≈ 21.8 would mean a distance modulus of 38.8–41.3, i.e. 0.6–1.8 Gpc (z ≈ 0.12–0.33). That range ignores K-correction, extinction and the unknown peak. Its colours are odd: in difference photometry F146 − F184 = −2.0 mag, much bluer than a blackbody. We have not checked the F184 zero point on stars, so we do not interpret this colour.
- **C:** a nuclear transient: a supernova close to the nucleus, a tidal disruption event, or an AGN flare. The change is larger in bluer filters, so the added light is hot. With two epochs the three options cannot be separated.
- **E:** probably a supernova near a faint galaxy (new point source, five filters, weeks-long).
- **G:** a blue transient on a faint red point-like source. A supernova in a compact host is possible. So are a dwarf-nova or AGN outburst.
- **B:** a transient on a faint host. Fits of the 6-band difference SED to templates give χ² = 14.7 (91bg-like, z ≈ 0.55), 22.9 (Ib/c, z ≈ 0.45) and 28.3 (Ia, z ≈ 1.35, 3 d before peak); a blackbody gives 148. The type is not determined.

## Confidence
These are judgment calls, not computed probabilities. **F**: high that it is a real new source on the sky, and supernova likely. **C**: high that the nucleus brightened, nature open. **E**: medium-high that it is real. Its pre-explosion coverage is damaged by bright-star spikes. **G**: medium; a variable star or AGN cannot be ruled out. **B**: high that it brightened, but there are only two epochs. We have not estimated a false-positive rate for the batch. We ran no fake-source injection and no null (time-reversed or scrambled) control.

## Left out
- **A (58.33089 −49.66409):** removed from the claim on 2026-12-10. It is AT 2026ahmo (ALeRCE/Rubin, discovered 2026-10-30). A RAPID/Roman report of the same 2026-10-11 Roman detection was received by TNS on 2026-12-08. An earlier check of ours had not shown it.
- **D (263.03982 +73.05540):** AT 2026amvp, already on Skydex (roman-pfac-sn-r1). Used only as a recovery test.
- **1042 K3 (268.133724 +64.803636):** a faint new point source with no host (peak F146 S/N about 14). Left out as too close to the detection limit.
- The 1084 variability branch (about 33,000 entries) was not inspected one by one. Single-day, single-filter transients and sources fainter than about 25.5 mag were not searched. The 1043 hits that were rejected are listed in `raw_results/prog1042_T2_result.json`.
- G's F184 data are inconclusive. pipeline_1042 lists about 3σ points; the time-lapse stacks, including programme 1096, show nothing (S/N −4.3 to 3.7). We do not use them.

## Open questions
- Later Roman visits of the 1042/1096 field, or a spectrum, would settle F's peak and type. F was still rising on 2026-12-06.
- E: did it really start between 10-29 and 11-06? A spike-masked difference image would tell. Why does its 12-07 flux go down while its catalogue magnitude goes up?
- C: does the nucleus fade over weeks (supernova or TDE) or flicker (AGN)? Any new 1020 epoch would show this.
- An independent difference-imaging code with fake-source injection would quantify completeness and false positives. So would a recalibrated F184 zero point, needed for F's colour.

## Reproduce
`findings/code/roman-wfi-transients-hendrik/README.md` lists the pipeline order. `build_tables.py` rebuilds the light-curve tables and plot points offline from `raw_results/`, our original result files, which have German notes. The search scripts need the public catalogues and cal files, which they download by HTTPS range request from `stpubdata.s3.amazonaws.com`. Large intermediate files (catalogue caches, cutout arrays) are not included.

## Corrections
- 2026-12-10: candidate A was withdrawn before posting (it is AT 2026ahmo). F's first detection was moved to 2026-11-28 (programme 1096 F184). F is at the *southern* tip of its host, as the coordinates show; an earlier internal note had said "northern".
- 2026-12-29: the example calculation for F had a wrong lower limit. The distance modulus is 38.8 to 41.3, i.e. 0.6 to 1.8 Gpc (z about 0.12 to 0.33).
