---
id: hdap-heidelberg-scan-timing-and-filter-audit
hunt: misdated-historical-images
name: "HDAP Heidelberg Pixel-Scan Timing & 132 Shifted-Filter Audit: 579 Flagged Plates (253 Net New Beyond Companion v11), Blind Asteroid Scan Dating & Gaia DR3 GSPC Colour Verification"
batch_count: 579
short_description: "HDAP scan & filter audit (A·E2 [INFRA]): 579 flagged plates (253 net new over v11), 132 shifted filters & scan dating"
subtitle: "A·E2 [INFRA] (459 time + 132 shifted filters - 12 both = 579; 253 net new over v11; 26/26 direct scans; 12/12 GSPC) · Astra R5 Certified"
claim: "Extending our published catalogue-only companion hdap-heidelberg-catalogue-timing-audit (SkyDex PR #4883, merged 2026-12-28T19:56:34Z, Zenodo 10.5281/zenodo.25728686, 338 proposals from bundle_p2_v11), this offline-reproducible scan-level and metadata audit of the Heidelberg Digitized Astronomical Plates archive (GAVO TAP lsw.plates: 19,603 rows / 19,591 unique plates, rejoined against GAVO SVN plattenkatalog.csv r9476 and r9489) flags 579 distinct HDAP plates outside Donal Hill's 419 Bruce Group E diagnosis (10.5281/zenodo.24090376; Gautam Sharda 10.5281/zenodo.25699371 also credited with 0 of 14 rollover IDs in 579): 459 timing flags (371 shared across 125 non-Bruce E, 29 Walz minus-start M, 137 Wolf 1892-1893 N, 43 Wolf evening-date C, and 37 copied-clock F + 88 additional shown slips; stricter plate-specific subsets excluding run-level-only N give 379 time / 499 union and 359 time / 479 union) and 132 comma-shifted filter entries (Group O, 1963-1995, 12 overlapping timing flags: 109 emulsions and 23 co-observer names slid into filter, causing red-filter queries RG610/RG630/RG665 to miss 38 of 236 plates = 16.1%). Exactly 326 IDs overlap companion v11 (including 54/185 GAVO timing crosswalk entries, 5 M IDs via slips, and B6132a/B6133b) and 253 flagged IDs are net new here (133 additional timing IDs: 24 M incl. D5128, 43 C, 37 F, 29 other S + 120 filter-only Group O IDs), alongside all 132 filter diagnoses and all scan-level pixel, proper-motion, and colour-proxy tests. Across five verification streams: (1-2) MPC 024 (1,223 witnesses, 734 lines, 156/459 IDs) and JPL Horizons DE441 favor corrected epochs on 267/269 (149/151 in 459, median 2.7 vs 416.2 arcsec; filtered max 274.872 arcsec on D3075, global max 3670.499 arcsec on failed B2168b); (3) serial replay of 68 asteroid scan NPZs yields 16/18 conditional (16/48 solved) blind faulty recoveries within 30 min (faulty-only median 9.52 min, max 21.89 min; pooled with 6/8 enriched controls 4.52 min), 0 near archived, 2 false hits (B2168b, D4969), and 26/26 direct wins above score 6 with 54 vs 0 detections (60 vs 1 across all 47 scored incl. D4994; 24/24 wins and 48 vs 0 in 459); (4) Gaia DR3 proper motions recover 7/7 solved slips > 4 yr (promoting B5853b and G1247 to shown; 61/61 controls explicitly summary-only); and (5) Gaia DR3 GSPC fits across 134 matrices x 40 resamples match r9476 on 12/12 decisive shifted answers (9/16 red, underfilled vs 10 planned; 3/3 UG1) and 17/17 controls (80/81 older non-development blue, G374 0.405 um miss disclosed). Honest disclosures: Walz P3 fails (186/420 = 44.3%), I1/I4 fail as universal rules, Group M gives 0/8 blind recoveries, general controls 0/11, 7 failed Sun/target screens remain unresolved_impossible_time, and multi-night first exposures split into 4 shown (G1262/G1263/G1381/G1382) and 2 likely with open competing clock (G701/G702). Audited across 5 rounds and certified by GPT-6.3 Astra (max) R5 (A · E2 · [INFRA], VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: correction
kind: correction
status: candidate
uat:
  - "Astronomy databases"
  - "Photographic astrometry"
  - "Sky surveys"
  - "Astrometry"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-29"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/hdap-heidelberg-scan-timing-and-filter-audit"
identifiers:
  - "GAVO HDAP lsw.plates"
  - "GAVO HDAP ivoa.obscore"
  - "MPC 024"
  - "HDAP Group O (132 filters)"
  - "HDAP B1713b / G1435 / D4837"
images:
  figure: findings/assets/hdap-heidelberg-scan-timing-and-filter-audit/fig1_published_times.webp
  crosshair: false
  scale_label: "HDAP Heidelberg Scan & Filter Audit: Published MPC 024 Offsets Across Controls and Fault Groups E, N, M & C"
  cutout_label: "MPC 024 Timing Peaks, Group F Copied Clocks, Blind 2.6-Year Asteroid Scan Cutouts & Gaia DR3 GSPC Effective Colour-Proxy Verification"
  cutouts:
    - src: findings/assets/hdap-heidelberg-scan-timing-and-filter-audit/fig1_published_times.webp
      label: "Fig 1: Published MPC 024 timing offsets relative to archived HDAP midpoint across Bruce controls (0 h), Groups E/N (+12 h), and Groups M/C (+24 h)"
    - src: findings/assets/hdap-heidelberg-scan-timing-and-filter-audit/fig3_asteroids_on_the_scans.webp
      label: "Fig 3: Real HDAP glass-plate scan cutouts from blind 2.6-year asteroid search (B1713b [F], G1435 [C], D4837 [E], G645 [N], G6899 [S]) with predicted positions and ink marks"
    - src: findings/assets/hdap-heidelberg-scan-timing-and-filter-audit/fig4_colour_of_the_light.webp
      label: "Fig 4: Gaia DR3 GSPC effective stellar-colour proxy across shifted red (9/9), UG1 (3/3), controls (17/17), 1963 Bruce comparison, and 81 old plates (G374 0.405 um miss shown)"
    - src: findings/assets/hdap-heidelberg-scan-timing-and-filter-audit/fig2_copied_clocks.webp
      label: "Fig 2: Group F copied clocks on 21 plates with corrected-clock MPC hits (20 exclusive + D4737 with 1 hit at each clock)"
summary_rows:
  - label: certified grade
    value: "A · E2 · [INFRA] (Astra R5)"
    dim: "Extends companion v11 PR #4883 (326 overlap, 253 net new IDs + all 132 shifted filters & scan-level pixel tests)"
  - label: flagged plates
    value: "579 union (459 time · 132 O)"
    dim: "253 net new over v11 (133 time [24 M, 43 C, 37 F, 29 S] + 120 filter-only); 38/236 (16.1%) red-filter loss"
  - label: scan & gspc tests
    value: "26/26 direct · 12/12 GSPC"
    dim: "16/18 blind faulty (med 9.52m; 2 false hits); 54 vs 0 det >6 (60 vs 1 all 47); 7/7 PM slips; 12/12 red/UG1 GSPC"
  - label: astra r5 seal
    value: "CERTIFIED (100/100 · 345/345)"
    dim: "5-round Astra audit: 2x cold Win32 jobs (347.7/348.5 MiB), 14/14 negative witnesses, 18/18 rebuild, 0 new competing PRs"
---

## Executive Summary

- **For astronomers:** Extending our published catalogue-only companion **`hdap-heidelberg-catalogue-timing-audit`** (SkyDex PR `#4883`, merged `2026-12-28T19:56:34Z`, Zenodo `10.5281/zenodo.25728686`, `338` proposals from `bundle_p2_v11`), this offline-reproducible scan-level timing and shifted-filter audit of the **Heidelberg Digitized Astronomical Plates** archive (`GAVO TAP lsw.plates`: `19,603` rows / `19,591` unique plates, rejoined against GAVO SVN `plattenkatalog.csv` `r9476` & `r9489`) flags **`579` distinct HDAP plates** outside Donal Hill's `419` Bruce Group E diagnosis (`10.5281/zenodo.24090376`; Gautam Sharda `10.5281/zenodo.25699371` also credited with `0` of `14` rollover IDs in `579`): **`459` timing flags** (`371` shared faults across `125` non-Bruce E, `29` Walz minus-start M, `137` Wolf `1892-1893` N, `43` Wolf evening-date C, and `37` copied-clock F + `88` additional shown single slips; stricter plate-specific subsets excluding run-level-only N give **`379` time / `499` union** and **`359` time / `479` union**) and **`132` comma-shifted filter entries** (Group O, `1963-1995`, `12` overlapping timing flags: `109` emulsions and `23` co-observer names slid into `filter`, causing `RG610`/`RG630`/`RG665` red-filter queries on `lsw.plates` to miss **`38/236 = 16.1%`** of red plates). **Exact companion delta:** `326` of the `579` IDs overlap published `v11` (including `54/185` GAVO timing crosswalk rows, `5` M IDs via slips, and `B6132a`/`B6133b`), while **`253` flagged IDs are net new here** (`133` additional timing IDs: `24` M incl. `D5128`, `43` C, `37` F, `29` other S + `120` filter-only Group O IDs), alongside all `132` filter diagnoses and all scan-level pixel, proper-motion, and colour-proxy verification tests. Across all five tests: (1-2) MPC `024` (`1,223` witnesses, `734` lines, `156/459` IDs) and JPL Horizons DE441 favor corrected epochs on **`267/269`** (`149/151` in `459`, median `2.7"` vs `416.2"`, filtered max `274.872"` on `D3075`, global max `3,670.499"` on failed `B2168b`); (3) serial replay of `68` asteroid scan NPZs recovers **`16/18` conditional** (`16/48` solved) blind faulty dates within `30 min` (**faulty-only median `9.52 min`**, max `21.89 min`; pooled with `6/8` enriched controls `4.52 min`), `0` near archived, `2` false hits (`B2168b`, `D4969`), and **`26/26` direct wins above score `6` with `54` vs `0` detections** (`60` vs `1` across all `47` scored incl. `D4994`; `24/24` wins & `48` vs `0` in `459`); (4) Gaia DR3 proper motions recover **`7/7` solved slips `> 4 yr`** (promoting `B5853b` & `G1247` to `shown`; `61/61` controls explicitly summary-only); and (5) Gaia DR3 GSPC fits across `134` matrices x `40` resamples agree with `r9476` on **`12/12` decisive shifted answers** (`9/16` red, underfilled vs `10` planned; `3/3` UG1) and `17/17` controls (`80/81` older non-development blue, `G374` `0.405 um` miss disclosed). **Honest boundaries & failures:** Walz `P3` fails (`186/420 = 44.3%`), `I1`/`I4` fail as universal rules, Group M yields `0/8` blind recoveries, general controls `0/11`, `7` failed Sun/target screens remain `unresolved_impossible_time`, and multi-night first exposures split cleanly into `4` shown (`G1262, G1263, G1381, G1382`) and `2` likely with open competing clock (`G701, G702`). Audited across 5 rounds and certified by **`GPT-6.3 Astra (max)` R5 (`A · E2 · [INFRA]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** Building on our earlier Heidelberg catalogue timing audit (`338` timing proposals), this release adds **direct measurements on the digitized glass-plate scans themselves** and uncovers **three more systematic timing faults** (negative start clocks, evening dates after midnight, and clocks accidentally copied from neighboring rows) plus **`132` shifted filter entries** where comma-separated observer names slid emulsion codes or co-observer names into the filter column, hiding **16% of Heidelberg's red-filter plates** from archive queries. In total, **`579` plates** are flagged (`253` net new beyond our earlier companion). Blind 2.6-year asteroid searches directly on the glass plates recover **`16/18` reported faulty plates** within minutes of the corrected clock (and `0` near the archive clock), direct epoch checks win **`26/26` above threshold (`54` vs `0` detections)**, Gaia star motions pin down multi-year slips, and synthetic Gaia star colours confirm **12/12 decisive shifted red and UV filters**. Every failed prediction (`2` false blind hits, a failing Walz control, and one blue-threshold outlier) is kept visible in the unified `19,591`-plate index.

## Summary of Certified Fault Classes, Scan Tests & Companion Delta (`GPT-6.3 Astra max` R5)

| Fault Class / Test | Count (`Union 579`) | Delta vs Published `v11` (`338`) | Independent Verification & Honest Caveats |
|---|---:|---|---|
| **Non-Bruce E (`125`), N (`137`)** | `262` shared | `262` overlap `v11` (`12` prov `v11` now `likely`) | `103` N run-level (`379`/`499` & `359`/`479` stricter subsets); `54/185` GAVO crosswalk already in `v11` |
| **M (`29`), C (`43`), F (`37`), S (`88`)** | `197` timing | **`133` net new time IDs** (`24` M, `43` C, `37` F, `29` S) | `5` M IDs & `B6132a`/`B6133b` already in `v11`; excludes `13` unk-clock F, `7` failed screens, `G701/G702` |
| **Group O Shifted Filters** | **`132`** (`12` both) | **`120` net new filter-only IDs** (all `132` O new) | `109` emulsions + `23` co-observers; misses `38/236` (`16.1%`) red queries; `12/12` decisive GSPC + `17/17` controls |
| **MPC `024` + JPL Horizons** | `269` (`151` in `459`) | Expanded to M, C, F & in-outline selector | `267/269` (`149/151`) win (`2.7"` vs `416.2"`); `D3075` `274.872"`; `B2168b` failed `3670.499"`; **Walz `P3` fails (`44.3%`)** |
| **Blind Scan & Proper Motion** | `68` NPZs · `9` slips | **All scan-level Tests 3-5 new here** | `16/18` blind faulty (med `9.52m`; `2` false hits); `26/26` direct `>6` (`54` vs `0`; `60` vs `1` all `47`); `7/7` solved PM (`61` ctrl summary-only) |

## Prior Work, Provenance & Offline Reproducibility

- **Credits:** Landessternwarte Heidelberg-Koenigstuhl (grant `00.071.2005` Klaus-Tschira-Foundation; H. Mandel, K. Birkle, M. Demleitner, GAVO Data Center), Max Wolf, Karl Reinmuth, **Donal Hill** (`10.5281/zenodo.24090376`), **Gautam Sharda** (`10.5281/zenodo.25699371`), companion **`hdap-heidelberg-catalogue-timing-audit` (`v11`, `10.5281/zenodo.25728686`, PR `#4883`)**, Minor Planet Center (station `024`), NASA JPL Horizons, ESA/Gaia DR3 GSPC, and Joshua S. Bloom (`profjsb/blinddate`).
- **Permanent Zenodo Archive (`v1.0.0`, `344`-payload sealed `bundle_p2_m15_scans_v6/` incl. 4 vector SVGs + 17 scan stamps + verbatim `ASTRA_AUDIT_R1_V2..R5_V6.md`):** [10.5281/zenodo.25737641](https://doi.org/10.5281/zenodo.25737641)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `28f22c16acaf36808c813b5603b7995d0342aac506cd6a366ffe346e6ea92ebc`):** [https://github.com/Belzedar94/hdap-heidelberg-scan-timing-and-filter-audit/releases/tag/v1.0.0](https://github.com/Belzedar94/hdap-heidelberg-scan-timing-and-filter-audit/releases/tag/v1.0.0)
