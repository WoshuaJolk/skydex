---
id: exoplanet-archive-default-transit-times-wrong-clock
name: "Nearly one in five listed planet transit times runs a minute early"
short_description: "About 800 transit times are listed a minute early; for 17 other planets no transit is seen at the listed time"
claim: "Of 4,222 transiting planets with a default transit time in the NASA Exoplanet Archive, 807 (19%) have one listed fully or partly in UTC without a label saying so, usually 66 to 67 s early on today's TDB standard (61 of them likely, not settled); 758 inherited it from Kepler files made before the clock repair of 2013. Repaired Kepler light curves put the real transits 66.2 ± 5.3 s after the times of the largest source (Rowe et al. 2014), against 0.7 ± 1.2 s for a paper made from repaired files."
claim_type: correction
kind: transit-timing-audit
uat:
  - Exoplanet catalogs
  - Ephemerides
  - Transit photometry
  - Astronomy databases
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-25"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: findings/assets/exoplanet-archive-default-transit-times-wrong-clock/clock_faces.webp
  figure_caption: "Light of twelve stars over one orbit. Orange: real transit. Blue: listed, then corrected time. Large slips, not the clock error; the last four are not default rows."
  figures:
    - src: findings/assets/exoplanet-archive-default-transit-times-wrong-clock/one_in_five.webp
      caption: "Top: one dot per planet. Bottom: average delay of the real transits after the listed times. Grey band: the delay expected for UTC."
coords: null
identifiers:
  - "XO-3 b"
  - "Kepler-75 b"
  - "TOI-1823 b"
  - "TOI-4562 b"
  - "HD 15906 c"
  - "HD 109833 b"
summary_rows:
  - label: On UTC, not labelled
    value: "807 of 4,222 planets (19%)"
    dim: "usually 66 to 67 s early; 61 of them not settled"
  - label: Rowe et al. 2014
    value: "real transits 66.2 ± 5.3 s late"
    dim: "573 planets; UTC to TDB was 66.2 s"
  - label: Comparison paper
    value: "0.7 ± 1.2 s"
    dim: "1,181 planets, Morton et al. 2016, made from repaired files"
  - label: Wrong for other reasons
    value: "37 planets, by a minute to six years"
    dim: "for 17 no transit is seen at the listed time"
  - label: Corrected times
    value: "780 planets"
    dim: "corrections.csv, with the reason for each"
viewer_data: {}
reproduce:
  command: "python3 findings/code/exoplanet-archive-default-transit-times-wrong-clock/analyze.py"
  files:
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/corrections.csv
      label: 844 planets with wrong times, corrected times for 780, reason and evidence
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/analyze.py
      label: Recomputes the numbers of this entry from the tables
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/figures.py
      label: Draws both figures
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/kepler_timing.py
      label: Times the listed Kepler planets in Kepler's own light curves
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/tess_transit_times.py
      label: Times transits in TESS light curves, one per sector
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/fold_light_curves.py
      label: Tests whether the star dims at the listed and at the corrected time
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/notes.txt
      label: What each evidence class means, limits, changes to the plan
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/plan.md
      label: Plan and rules, written before any transit was timed
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/archive_default_times.csv
      label: The archive's default transit times on 25 December 2026
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/kepler_light_curve_offsets.csv
      label: Real transit minus listed time for each Kepler planet
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/kepler_tables_step.csv
      label: The same candidates in Kepler's tables from before and after the repair
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/light_curve_checks.csv
      label: Dimming at the listed and the corrected time
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/papers_stating_utc.csv
      label: Papers that state UTC, with their words
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/utc_papers_timing.csv
      label: Planets of those papers against independent transits
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/other_rows_not_default.csv
      label: Wrong times found outside the default rows, incomplete
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/dial_curves.csv
      label: Folded light curves behind the animation
    - path: findings/code/exoplanet-archive-default-transit-times-wrong-clock/results.json
      label: Output of analyze.py
  repo: null
  data_inputs: "NASA Exoplanet Archive (ps, keplernames, KOI tables); Kepler, K2 (K2SFF) and TESS light curves from MAST; single transits from ExoClock and Ivshina & Winn 2022; source papers from arXiv."
credit:
  observed_by: "NASA Kepler, K2 and TESS; ExoClock observers; the observers behind each source paper"
  measured_by: "Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic). The Kepler team announced its clock error in 2012; WASP-161 b and CoRoT-8 b were found by Maciejewski et al. 2023 and Southworth 2011, Kepler-56 b and c by Otor et al. 2016"
data:
  survey: "NASA Exoplanet Archive, Kepler DR25, K2, TESS"
  release: "Archive table read on 25 December 2026"
  usage_rules: "Public data; published times quoted with their sources"
known_check:
  date: "2026-12-25"
  sources:
    - "NASA Exoplanet Archive documentation, transit tips, FAQ and list of literature discrepancies"
    - "MAST notice on the Kepler clock and Kepler Data Release Notes 19 to 21"
    - "Clock error noted for single planets: arXiv:1304.6841 (Kepler-76 b), 1703.06885 (Kepler-19 b), 1403.6831 (Kepler-13A b), 1506.05685 (HAT-P-19 b); 1307.2944 (archive light curves)"
    - "Single wrong times: arXiv:2312.03319, 2204.12306 (WASP-161 b), 1107.1235 (CoRoT-8 b), 1608.03627 (Kepler-56 b, c), 2111.06678 (HAT-P-69 b, TOI-163 b)"
    - "Ephemeris surveys: arXiv:2508.03801, 2202.03401, 2012.07478, 2203.00299, 2404.07339, 2209.10752, 1908.04505"
    - "Skydex findings, including nasa-ps-transit-radius-consistency (same table, planet sizes), wasp-121b-tres-1b-period-change-clock-errors and wasp-80b-wasp-17b-hats-6b-period-change-claims"
  result: "The Kepler clock error has been public since 2012, and the Kepler team warned that published times carry it. Papers point it out for single planets. The wrong times of WASP-161 b, CoRoT-8 b and Kepler-56 b and c and offsets for HAT-P-69 b and TOI-163 b were reported before. No source found that counts which of the archive's default times still carry the clock error, or that tests those defaults by kind of error."
reported_to: "not yet"
---

## Plain-language summary
To catch a planet crossing its star, or to tell whether its orbit is changing, astronomers look up when an earlier crossing happened. We checked NASA's public table of those times against the source papers and the stars' own light: nearly one time in five is a minute early because it was kept on a different clock and not marked, and for 17 other planets no crossing is seen at the listed time.

## Introduction
Transit times are meant to share one clock, barycentric dynamical time (TDB), which since 2006 has run 65 to 69 s ahead of the UTC of everyday life. In 2012 the Kepler team announced that its files carried UTC by mistake; they were repaired in 2013, but papers based on the older files kept the old times.

## Methods
We took the 4,398 default rows with a transit time from the NASA Exoplanet Archive (the one parameter set it marks as standard for each planet; 4,222 are transiting planets), read how the source papers define their clock, and timed the planets in Kepler, K2 and TESS light curves. The Kepler timing was done blind, without the expected size of the error; artificial transits came back where they were put (0.7 ± 1.4 s). The plan was fixed before any transit was timed, and later changes are in notes.txt.

## Results
| Default times that need a correction | Planets | How we know |
| :--- | ---: | :--- |
| Kepler files from before the 2013 repair | 758 | 61 confirmed alone or through a sister planet, 664 as part of a set, 3 stated in the paper, 30 inferred |
| Paper says UTC, archive label does not | 39 | 10 confirmed with exposure logs, 29 only partly tested or not at all |
| Paper says UTC, but its light curves mix two clocks | 8 | exposure logs; shifts of 19 to 61 s |
| UTC likely, paper unclear | 2 | inferred |
| Wrong for other reasons | 37 | light curves and the papers; 2 are likely, not shown |

![Top: one dot per planet, blue and green on UTC, orange wrong for other reasons. Bottom: average delay of the real transits after the listed times. Grey band: the delay expected for UTC.](findings/assets/exoplanet-archive-default-transit-times-wrong-clock/one_in_five.webp)

- **Kepler:** 665 of the 758 come from one paper, Rowe et al. (2014). On average the real transits come 66.2 ± 5.3 s after its times (573 planets), and 0.7 ± 1.2 s after those of Morton et al. (2016), made from repaired files. The mission's own candidate tables jump by 65.5 ± 0.6 s between the version built on its first 8 quarters of data (old files) and the one built on 12.
- **Papers that say UTC:** 20 papers of the HATNet and HATSouth teams. Independent transits put their times 51 ± 15 s early; UTC predicts 67.5 s. Telescope logs show that some of their light curves are on TDB after all (see the follow-up).
- **Other slips:** 32 go back to the papers and 5 arose at the archive. Examples:

| Planet | Listed (BJD, days) | Corrected | Likely slip |
| :--- | :--- | :--- | :--- |
| XO-3 b | 2457424.98786 | 2457417.98786 | 7 days, in the journal version of the paper |
| TOI-1823 b | 2459645.70502 | 2459646.70502 | 1 day, in the paper |
| Kepler-75 b | 2455640.44030 | 2455740.44030 | 100 days, at the archive |
| HD 15906 c | 2457430.8296 | 2458430.8296 | 1,000 days, at the archive |
| TOI-4562 b | 2459476.9004 | 2458456.9004 | 1,020 days, in the paper |
| HD 109833 b | 2456437.57374 | 2458604.57374 | 2,167 days, TESS day count labelled as Kepler's, in the paper |

- **Beyond the default rows (not a complete search):** five times for planets observed with Webb are half a day off, because two day counts that differ by 0.5 were mixed up: GJ 3090 b, GJ 357 b and TOI-1685 b at the archive, TOI-260 b and TOI-270 b in the papers.

## Discussion
One minute does not matter for pointing a telescope, and only 73 of the 807 times are printed with an uncertainty smaller than the clock error; it matters for those, for studies that combine many planets, and for comparing old times with new ones in search of a changing orbit. Most authors made no mistake: they used the Kepler files as supplied, or stated UTC openly, and the archive says that it does not convert times. An average cannot vouch for each planet: some of the 664 may be unaffected (at most 4 to 10% for Rowe et al. 2014), and 61 cases are not settled: 32 inferred, 29 stated in papers whose light curves could not all be tested; five of these lean towards TDB. A paper that says UTC can be wrong about it, as Southworth et al. (2022) found for HATS-18 b. The next step is to ask the authors and the archive, who have not been contacted; for 663 of the 665 Rowe et al. planets the final Kepler catalogue already holds a time on the right clock.

## Corrections
- 2026-12-27: Exposure logs show that four of the 811 times (HATS-6 b, 64 b, 66 b, 69 b) are on TDB although their papers say UTC; they are withdrawn, leaving 807. Eight more need a smaller shift than first given, and corrections.csv no longer gives a corrected time for 61 cases that are not settled. If you added about 67 s to a HATNet or HATSouth time from the first version, please check it against the new file. Kepler-30 b and d are now counted as inferred. The Kepler-56 slip was reported before by Otor et al. (2016). Details are in the follow-up "Exposure times settle 22 listed transit times".
