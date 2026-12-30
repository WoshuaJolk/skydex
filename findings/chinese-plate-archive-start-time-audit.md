---
id: chinese-plate-archive-start-time-audit
hunt: misdated-historical-images
name: "Chinese Historical Plate Archive Start-Time Audit: 10,733 Mislabelled START_O Epochs Mixing Four Regimes Across 5 Observatories (1901-1998)"
batch_count: 10733
short_description: "Chinese plate archive audit (S·E2 [INFRA]): 10,733 mislabelled START_O epochs, 48 vs 0 asteroids & 26/29 RR Lyrae"
subtitle: "S·E2 [INFRA] (5,888 UT midpoints + 4,845 unlabelled non-UT clocks; 48 vs 0 asteroids; 10,718/10,719 photometry & 26/29 RR Lyrae) · Astra R4 Certified"
claim: "A reproducible timing and metadata audit of the entire public Digitized Data of China Astronomical Plates archive (China-VO / NADC DOI 10.12149/100742: 15,696 scanned plates from 1901 to 1998 across Shanghai, Purple Mountain, Beijing, Yunnan, and Qingdao) and its downstream single-exposure photometric catalogue (DOI 10.12149/103032: 15,680 tables) shows that START_O (described in primary FITS headers as beginning time of the first observation, with TIMESYS = -999) mixes four incompatible timing conventions. Across 13,975 timed-and-positioned plates, 10,733 carry a START_O differing by > 0.5 min from the true UT exposure opening under a decided clock and non-open event: 5,888 hold the UT exposure midpoint rather than the opening (Purple Mountain telescopes 09, 10 from plate N604 on 31 Oct 1956, 11 from 2 Apr 1957, and Qingdao H/comet series; median -12 min, up to -67.5 min; 41 additional unknown-duration UT midpoints retain middle_ut with blank start_ut), and 4,845 hold unlabelled Beijing time (-480 min), 12-hour Beijing dial (+240 min), or sidereal time across Beijing (3,721), Shanghai (842), Yunnan (381), and Qingdao (60). Five independent tests establish the observable consequences: (1) moving-object recovery on ordinary Beijing scans excluding the entire fitted 2/3 June 1986 night yields 48 exact object-scan matches of 41 distinct asteroids on 14/19 scans versus 0/0/0 at recorded UT (65 matches / 44 bodies / 18 scans across all 23 ordinary BJ scans vs 0/0/0); (2) Purple Mountain double-tube unequal-exposure geometry favors midpoint storage (agreeing on common physical shutter openings after subtracting E/2) by 938 pairs to 3 (52 neither; consecutive distant-field overlaps drop from 361 to 16), corroborated by 55 pixel trail strips across 12 scans (10/11 test scans beat all 4 side paths); (3) differential atmospheric refraction across 10,254 quality-passing plates yields opposite single-column peaks (1,497 BT vs 1 UT on BJ Schmidt; 1,587 BT vs 25 UT on BJ astrograph; 40 BT vs 4,088 UT at Purple Mountain; Shanghai V/S/1.56m/G held-out); (4) MPC + JPL Horizons astrometry (including station 324 Shaho for 1965 comet 62P); and (5) downstream photometric propagation affecting 10,718/15,679 exact-stem tables (10,719/15,680 exposure-level counting the verified 12,114/12,114 Gaia DR2 alias BJ8703SD2899001-B.fits to BJ87003SD2899001.out once), all 8/8 points of the official NADC worked user-guide example (100010654245248128.fits), and improving 26/29 multi-observatory Gaia DR3 RR Lyrae light curves (+169.042 joint ln L; +204.985 Beijing over UT across 206 stars / 6,645 points). Auxiliary findings document reversed phot_r_mean_mag/phot_b_mean_mag headers in .out star lists, 24 suspect records of other plates (13 supplying replacements), two nights (22 plates) plus 15 single plates with 4-quarter anomalous colour response, ZT5711T1930001 target_field_mismatch (67.76/69.05 deg, withheld), and a suspect (1148) Rarahu label on SN1577/SN1578 (outside claimed residual coverage). Honest boundaries: we do not claim 10,733 individually proven replacement starts; outputs/plates_checked.csv separates 5,306 per-plate shown from 3,185 series+agrees and 2,242 series-only, keeps 186 open events blank (incl. N601-N603 and T1293), flags 1,397 after_midnight_unchecked dates, and exposes all 18 missed predictions in the 72-row audit ledger (incl. DA1885 false single-asteroid date, Purple Mountain 91.7% refraction acceptance, SN2339/T2249 pixel misses, and Purple Mountain RR Lyrae thresholds). Independently audited across 4 rounds and certified by GPT-6.3 Astra (max) R4 (Tier S · E2 · [INFRA], VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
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
  repo: "https://github.com/Belzedar94/chinese-plate-archive-start-time-audit"
identifiers:
  - "China-VO DOI 10.12149/100742"
  - "China-VO DOI 10.12149/103032"
  - "MPC 330"
  - "MPC 324"
  - "Gaia DR2 100010654245248128"
images:
  figure: findings/assets/chinese-plate-archive-start-time-audit/fig1_what_the_field_holds.webp
  crosshair: false
  scale_label: "China-VO Plate Archive Timing Audit: Four Unlabelled Regimes Inside START_O Across All 13,975 Timed Plates (5 Observatories, 1901-1998)"
  cutout_label: "START_O Breakdown, Refraction Two-Clock Split & Series Shifts, 31 Oct 1956 Transition, RR Lyrae Likelihood Curves, Pixel Shutter Profiles & Colour Anomaly Nights"
  cutouts:
    - src: findings/assets/chinese-plate-archive-start-time-audit/fig1_what_the_field_holds.webp
      label: "Fig 1: What START_O really holds across all 13,975 timed-and-positioned plates in the 15,696-plate public China-VO census by observatory"
    - src: findings/assets/chinese-plate-archive-start-time-audit/fig3_two_clocks.webp
      label: "Fig 3: One column, two clocks: differential refraction peak at -8 h (Beijing time) for Beijing vs 0 h (UT) for Purple Mountain"
    - src: findings/assets/chinese-plate-archive-start-time-audit/fig4_the_change.webp
      label: "Fig 4: Telescope 10 convention switch on 31 Oct 1956 from start (through N600) to midpoint (from N604), with N601-N603 quarantined open"
    - src: findings/assets/chinese-plate-archive-start-time-audit/fig5_pulsating_stars.webp
      label: "Fig 5: Downstream Gaia DR3 RR Lyrae light-curve likelihood scan (-720 to +720 min): Beijing peaks at -500 min (+204.985 ln L over UT; joint 26/29 improved)"
    - src: findings/assets/chinese-plate-archive-start-time-audit/fig7_shutter.webp
      label: "Fig 7: Direct pixel brightness along asteroid trails across 12 scans measuring shutter openings and the unrecorded 10m trailing mark (SN2339/T2249 caveats shown)"
    - src: findings/assets/chinese-plate-archive-start-time-audit/fig2_start_or_middle.webp
      label: "Fig 2: Differential refraction shift in half-exposure units by plate series (hollow circles mark inconclusive/biased N and early T series)"
    - src: findings/assets/chinese-plate-archive-start-time-audit/fig6_two_nights.webp
      label: "Fig 6: Two Xinglong nights (21/22 Jan 1983, 12 plates; 11/12 Sep 1980, 10 plates) showing 4-quarter anomalous effective stellar colour response"
summary_rows:
  - label: certified grade
    value: "S · E2 · [INFRA] (Astra R4)"
    dim: "Shared timing reference audit across China-VO 10.12149/100742 & 103032 (5,306 shown / 3,185 series+agrees / 2,242 series)"
  - label: repaired batch
    value: "10,733 / 13,975 timed plates"
    dim: "5,888 UT midpoints stored as starts + 4,845 unlabelled non-UT clocks (186 open events & 41 unknown-dur kept blank)"
  - label: asteroids & rr lyrae
    value: "48 vs 0 bodies · 26/29 RRL"
    dim: "48 exact matches (41 asteroids, 14/19 BJ scans excl. Jun 1986) vs 0 UT; 938 vs 3 two-tube pairs; +169.04 joint RRL ln L"
  - label: photometry & astra r4
    value: "10,718/10,719 · 176/176 PASS"
    dim: "8/8 official NADC guide points affected; 2x cold Win32 jobs (341.9/342.8 MiB), 378/378 byte-identical, 0 prior reports"
---

## Executive Summary

- **For astronomers:** Auditing the full public **Digitized Data of China Astronomical Plates** archive (`China-VO / NADC DOI 10.12149/100742`: `15,696` scanned plates, `1901-1998`, spanning Shanghai, Purple Mountain, Beijing [Xinglong & pre-1968 sites], Yunnan, and Qingdao) and its downstream single-exposure photometric catalogue (`DOI 10.12149/103032`: `15,680` tables) reveals that the primary `START_O` timestamp (described in sampled primary FITS headers as `"Beginning time of the first observation"`, with `TIMESYS = -999`) silently mixes **four incompatible timing regimes**. Across all `13,975` timed-and-positioned plates, **`10,733`** differ by `> 0.5 min` from the true UT exposure opening under a decided clock and non-open event: **`5,888` UT exposure midpoints** stored as starts (Purple Mountain telescopes `09`, `10` from `N604` on 31 Oct 1956, `11` from 2 Apr 1957, and Qingdao `H`/comet series; median shift `-12 min`, up to `-67.5 min`; `41` additional unknown-duration UT midpoints retain `middle_ut` with blank `start_ut`) and **`4,845` unlabelled non-UT clocks** (Beijing time `-480 min`, 12-hour Beijing dial `+240 min`, or sidereal time across Beijing `3,721`, Shanghai `842`, Yunnan `381`, and Qingdao `60`). Five independent lines of evidence prove observable downstream impact: (1) moving-object recovery on ordinary Beijing scans excluding the entire fitted 2/3 June 1986 night yields **`48` exact object-scan matches of `41` distinct asteroids on `14/19` scans vs `0 / 0 / 0`** at the recorded UT reading (`65` matches / `44` bodies / `18` scans across all `23` ordinary BJ scans vs `0 / 0 / 0`); (2) Purple Mountain double-tube unequal-exposure geometry favors midpoint storage (agreeing on **common physical shutter openings** after subtracting `E/2`) by **`938` pairs to `3`** (`52` neither; consecutive distant-field overlaps fall from `361` to `16`), directly corroborated by `55` pixel trail strips across `12` scans (`10/11` test scans beat all 4 side paths); (3) differential atmospheric refraction across `10,254` quality-passing plates separates Beijing time (`1,497` vs `1` UT on BJ Schmidt; `1,587` vs `25` UT on BJ astrograph) from Purple Mountain UT (`40` BT vs `4,088` UT) in the same header column; (4) MPC + live JPL Horizons astrometry (including `324@399` Shaho for 1965 comet `62P`); and (5) direct propagation into `DOI 10.12149/103032`, affecting **`10,718/15,679`** exact-stem photometric tables (**`10,719/15,680`** exposure-level counting the verified `12,114/12,114` Gaia DR2 alias `BJ8703SD2899001-B.fits` <-> `BJ87003SD2899001.out` once), **all `8/8` timestamps** of the official NADC worked user-guide light curve (`100010654245248128.fits`), and improving **`26/29` multi-observatory Gaia DR3 RR Lyrae light curves (`+169.042` joint `ln L`, `+204.985` Beijing over UT across `206` stars / `6,645` points)**. Auxiliary findings document reversed `phot_r_mean_mag`/`phot_b_mean_mag` headers in `.out` star lists, `24` suspect records of other plates (`13` with replacement starts), two Xinglong nights (`22` plates) + `15` single plates with 4-quarter anomalous effective colour response, `ZT5711T1930001` `target_field_mismatch` (`67.76`/`69.05 deg`, withheld), and a suspect `(1148) Rarahu` target label on `SN1577`/`SN1578` (`9.39`/`9.31 deg`, outside claimed residual coverage). **Honest boundaries:** we do NOT claim `10,733` individually proven replacement starts; `outputs/plates_checked.csv` carries explicit orthogonal evidence flags (`5,306` per-plate `shown`, `3,185` `series+agrees`, `2,242` `series-only`), leaves all `186` open events blank (`N601-N603`, `T1293`), flags `1,397` `after_midnight_unchecked` dates, and exposes all `18` missed predictions in the `72`-row audit ledger. Independently audited across 4 rounds and certified by **`GPT-6.3 Astra (max)` R4 (`S · E2 · [INFRA]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** China's public historical plate archive holds `15,696` digitized glass sky photographs taken between `1901` and `1998` across five observatories, together with a major photometric catalogue built directly from them. Every plate lists an exposure start time (`START_O`), yet leaves its clock system blank (`-999`). Measuring how Earth's atmosphere slightly distorts star positions on every plate, checking historical asteroid and comet positions, cutting pixel brightness profiles right along asteroid trails, and phase-folding pulsating RR Lyrae stars shows that **`10,733` plates** do not store a Universal Time start: **`5,888`** actually record the *middle* of the exposure (mostly Purple Mountain asteroid plates after 1956-1957), and **`4,845`** record unlabelled Beijing local time (8 hours off) or sidereal time. Fixing these clocks turns `0` asteroid recoveries into **`48` exact matches of `41` distinct asteroids** on held-out Beijing scans, lines up `938` of `941` twin-camera shutter openings, corrects all `8` points of the archive's own tutorial light curve, and sharpens `26` of `29` multi-observatory variable star curves. We release the complete `15,696`-plate corrected table with explicit per-plate vs series confidence flags so astronomers and archive curators can apply the fixes safely without overclaiming uncertain rows.

## Summary of Certified Regimes, Evidence & Boundaries (`GPT-6.3 Astra max` R4)

| Regime / Verification Test | Certified Count / Metric | Key Details & Honest Caveats |
|---|---:|---|
| **UT Midpoint Stored as Start** | **`5,888`** (`+ 41` unk. dur.) | Purple Mountain `09`, `10` (from `N604`, 31 Oct 1956), `11` (from 2 Apr 1957), Qingdao `H`/comets; median `-12 min`, up to `-67.5 min`; `N601-N603` & `T1293` quarantined open |
| **Unlabelled Non-UT Clocks** | **`4,845`** (`TIMESYS = -999`) | Beijing (`3,721`, `-480 min`), Shanghai (`842`: `408` ST, `294` BT, `140` 12h BT), Yunnan (`381` BT), Qingdao (`60` BT); `1,397` `after_midnight_unchecked` dates flagged |
| **Repaired Batch Total** | **`10,733`** / `13,975` timed | `5,306` per-plate `shown`, `3,185` `series+agrees`, `2,242` `series-only`; `2,123` UT starts right (`2,135` literal), `186` open events blank, `632` undecided clocks |
| **Beijing Asteroid Recovery** | **`48` vs `0`** (`19` indep. scans) | `41` distinct asteroids on `14/19` scans excl. entire 2/3 Jun 1986 night (`65`/`44`/`18` on all `23` scans vs `0/0/0` UT); `DA1885` single-body false date disclosed |
| **Two-Tube & Pixel Shutters** | **`938` vs `3`** · `10/11` strips | Double-tube unequal exposures agree on common physical openings after `-E/2` (`52` neither); `361 -> 16` overlaps; `SN2339` (`+6m`) & `T2249` side-path misses disclosed |
| **Photometry & RR Lyrae** | **`10,718`/`10,719`** · `26/29` RRL | `DOI 10.12149/103032` (`SD2899` `12,114/12,114` Gaia DR2 alias), `8/8` official guide points, `+169.042` joint `ln L`, `+204.985` BJ over UT (PM missed `20m`/`50` cuts) |
| **Auxiliary Audit Findings** | **`24`** records · `37` colour | Reversed `phot_r`/`phot_b` in `.out` star lists; `24` suspect records (`13` replaced); `22` (2 nights) + `15` colour anomalies; `T1930` withheld & `(1148)` on `SN1577`/`SN1578` suspect |

## Prior Work, Provenance & Offline Reproducibility

- **Credits:** Shanghai Astronomical Observatory (SHAO), Sheshan Plate Archive, National Astronomical Data Center (China-VO / NADC: `10.12149/100742` & `10.12149/103032`), Shang et al. (2024, `arXiv:2403.09094`), Ma et al. (`arXiv:2507.10270`), Yu et al. (2025, `arXiv:2510.08643`), Xu et al. (`arXiv:2604.04714`), Joshua S. Bloom (`profjsb/blinddate`), MPC, NASA JPL Horizons, ESA/Gaia DPAC, VizieR (`I/355`), and MAST.
- **Permanent Zenodo Archive (`v1.0.0`, `377`-payload sealed `bundle_p2_v4/` incl. 7 vector SVGs + verbatim `ASTRA_AUDIT_R1-R4.md`):** [10.5281/zenodo.25735737](https://doi.org/10.5281/zenodo.25735737)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `8bb9cee7c813e58bbe5fe62a987b19eef6250cd5a9926bbda6918a96d0d69c30`):** [https://github.com/Belzedar94/chinese-plate-archive-start-time-audit/releases/tag/v1.0.0](https://github.com/Belzedar94/chinese-plate-archive-start-time-audit/releases/tag/v1.0.0)
