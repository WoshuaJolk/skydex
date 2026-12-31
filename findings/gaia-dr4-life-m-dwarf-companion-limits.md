---
id: gaia-dr4-life-m-dwarf-companion-limits
name: Gaia DR4 companion search of 1542 LIFE M dwarfs within 20 pc, with mass limits for 1197
short_description: Gaia DR4 search for unseen companions of the 1542 LIFE target-list M dwarfs within 20 pc, with limits for 1197
claim: Gaia DR4 epoch astrometry would have detected, with 90% completeness, a dark companion (e up to 0.5, isotropic
  orientation) above a median 1.0 M_J at 243 d and 0.51 M_J at 854 d around the 1197 LIFE M-dwarf targets within 20 pc
  without a detection above our thresholds (0.52 M_J and at most 0.3 M_J for the 139 within 10 pc). None of the 12 vetted detections not already
  known as DR4 solutions, flagged binaries, blends or pair members, or DR4 nearby-star accelerators is a new companion with a
  constrained orbit.
claim_type: null-result
status: candidate
kind: m-dwarf-astrometric-detection-limits
moving: false
discoverer: '@lbillings-pixel with Claude (Anthropic)'
discovered_date: '2026-12-16'
viewer: data-plot
viewer_data:
  export_pill: Median 90% completeness mass vs period, stars without a detection
  plot:
    mode: scatter
    title: Median M90 of stars without a detection (0.3 M_J is the grid floor, read as at most 0.3)
    x_label: Orbital period (d)
    y_label: Companion mass detected at 90% completeness (M_J)
    x_log: true
    y_log: true
    legend_pos: top-right
    series:
    - label: 'Within 10 pc (139 stars)'
      style: line
      points: [[30, 2.580], [46, 1.789], [69, 1.387], [105, 0.967], [160, 0.810], [243, 0.520], [370, 0.632], [562, 0.300], [854, 0.300], [1299, 0.300], [1974, 0.300], [3000, 0.300]]
    - label: '10-20 pc (1,058 stars)'
      style: line
      points: [[30, 5.662], [46, 3.504], [69, 3.044], [105, 1.880], [160, 1.676], [243, 1.013], [370, 1.175], [562, 0.632], [854, 0.514], [1299, 0.401], [1974, 0.340], [3000, 0.524]]
summary_rows:
- label: Stars searched
  value: '1542 (LIFE M dwarfs within 20 pc with DR4 epochs)'
  dim: '213 within 10 pc; 4 not searched (fewer than 20 transits)'
- label: Median M90 at 243 d / 854 d
  value: 1.0 / 0.51 M_J
  dim: 'Within 10 pc: 0.52 / at most 0.3 M_J (grid floor); dark companion, e up to 0.5; amendment 3 post hoc'
- label: Detections
  value: '345 (216 in the DR4 tables of orbits, accelerations or multiple motions; corrected 31 December 2026)'
  dim: '289 pass vetting; perspective acceleration explains 10 (Barnard, Kapteyn, Teegarden...)'
- label: New companions
  value: none claimed
  dim: 'Unexplained signals: G 205-47, StM 193, V1274 Her (unconstrained orbits), suspected binaries LP 440-17 (DR4 lists a weak orbit) and LEHPM 3115, six possible blends (DR4 lists four as bound pairs) and 9 quick-checked binaries with unmatched orbit fits; false alarms up to about 1% per star'
reproduce:
  command: python3 findings/code/gaia-dr4-life-m-dwarf-companion-limits/verify.py findings/code/gaia-dr4-life-m-dwarf-companion-limits findings/gaia-dr4-life-m-dwarf-companion-limits.md
  files:
  - path: findings/code/gaia-dr4-life-m-dwarf-companion-limits/verify.py
    label: Recomputes the headline numbers from the bundled tables
  - path: findings/code/gaia-dr4-life-m-dwarf-companion-limits/limits_grid.csv
    label: Per-star M90 and M50 on the 30-3000 d period grid
  - path: findings/code/gaia-dr4-life-m-dwarf-companion-limits/vetting.csv
    label: Vetting of all 345 detections
  - path: findings/code/gaia-dr4-life-m-dwarf-companion-limits/nss_multiple_orbits.csv
    label: The 44 sample stars in DR4's tables of multiple solutions (correction)
  - path: findings/code/gaia-dr4-life-m-dwarf-companion-limits/nss_other_tables.csv
    label: The 59 other detections in DR4's tables of resolved pairs and velocity trends (correction)
  data_inputs: LIFE target database (Menti et al. 2024, arXiv 2410.23892; life_td.star_basic, GAVO TAP); Gaia DR4 EPOCH_ASTROMETRY from the Gaia DataLink
    service; DR4 gaia_source, nss_two_body_orbit, nss_acceleration_astro, nss_multiple_orbits, nss_resolved_pair (each with its supplement), nss_non_linear_spectro, nss_vim_fl and nearest_stars_dynamics.
credit:
  observed_by: ESA Gaia Mission (DR4)
  measured_by: AI-assisted archival analysis (Claude)
  found_by: '@lbillings-pixel with Claude (Anthropic)'
data:
  survey: Gaia DR4
  release: Gaia DR4 epoch astrometry and non-single-star tables
  usage_rules: Public archive data (ESA Gaia Archive); LIFE target database (GAVO)
known_check:
  date: '2026-12-16'
  sources:
  - Skydex findings and PRs (M dwarf, LIFE, detection limits); Skydex PRs searched by the names of the unexplained signals
  - arXiv API title and abstract search (Gaia DR4 with M dwarfs, detection limits, LIFE)
  - Skydex entry gaia-dr4-known-planet-hosts-census (RV-constrained 95% upper masses of 0.05-0.16 M_J for GJ 687 c, G 192-15 c, GJ 163 d and GJ 1151 c, all without a detection here; blind search of planet hosts)
  - DR4 gaia_exoplanet_candidates for all detections
  - Skydex entry trappist-1-gaia-dr4-joint-outer-planet-limits (TRAPPIST-1 is in this sample; different statistics)
  - Skydex entries gdr4-mdwarf-astrometric-bd-candidates and gaia-dr4-bd-companions-late-m-hendrik (DR4 searches within 100 pc; their candidates, at 67-98 pc, are outside this sample)
  - Gaia Collaboration, Kervella et al. 2026 (arXiv 2612.03619), DR4 dynamics of the stars within 10 pc
  - Destriez et al. 2026 (arXiv 2610.31006), GaiaPMEX V, DR3-based detection limits for 50 M-dwarf hosts within 15 pc
  - Ghavami 2026 (Zenodo 10.5281/zenodo.25138179), DR4 orbit search of 26,588 stars within 50 pc (36 signals not in DR4 tables; in this sample only GJ 3512 b, none of the 17) and the DR4 error excess of red dwarfs after mid-2018
  - 'Skydex companion entries for sample stars (gaia-dr4-fifteen-exoplanet-astrometric-orbits, gj-1128-gaia-dr4-cold-jupiter, lp-368-128-gaia-carmenes-jwst, lp-768-113-b, upm-j1358-2752, elg-25-j103239): all six stars are detected here with DR4 non-single-star solutions, none among the 17'
  - For the 17 fully checked detections, SIMBAD and VizieR (CfA mirrors), Gaia DR3, arXiv and the NASA Exoplanet Archive
  result: No per-star DR4 detection limits for the LIFE M dwarfs found, except the TRAPPIST-1 entry and the census entry's limits for four known planets. Of the 17 fully checked detections (5 have DR4 solutions, see Correction), 12 are known
    binaries or companion hosts, 2 are suspected binaries, and 3 (G 205-47, StM 193, V1274 Her) have no confirmed
    companion.
reported_to: not yet
---

## Evidence

**Correction (31 December 2026).** We had not queried all of DR4's non-single-star tables. Those of stars
with more than one motion (nss_multiple_orbits and its supplement) list 25 of the 154 detections that we had given as
having no DR4 solution, and six stars without a detection (nss_multiple_orbits.csv). The counts below now include them;
"non-single-star solution" below means an entry in the tables of two-body orbits, accelerations or multiple motions.
We also looked up the other 129 detections in DR4's remaining tables: 57 are in those of resolved pairs and two in that
of velocity trends (nss_other_tables.csv);
G 205-47, StM 193 and V1274 Her, the three without a confirmed companion, are in none of them. The limits, the thresholds and the conclusion are unchanged. Of the orbits with multiple motions, 14 are strong
(significance above 20, periods of 30-3000 d); our search had detected all 14 stars, each at a period within 10% of
DR4's. The others have lower significance (down to 0.7) or periods of 1-18 d, so a listing does not always explain our
signal.

**Sample and search.** The LIFE target database lists 1558 M dwarfs within 20 pc with G 6-16 and a Gaia DR3
identifier; 1546 have a DR4 source and 1542 have the 20 transits needed. For each star the DR4 along-scan epochs were
searched for an orbit (30-3000 d) and for an acceleration with jerk, using the statistics of the white-dwarf entry
gaia-dr4-polluted-white-dwarf-companion-limits. Each star is judged against its own scatter. Thresholds come from 100
noise-only simulations per star, pooled by number of transits, with an exponential tail fit, at a false-alarm
probability of 0.025 per statistic over all stars. Design, thresholds, vetting and claim wording were committed before any epoch data were read; six
amendments and three deviations are logged in prereg.md.

**Post hoc changes.** The DR4 scatter of M dwarfs is 1.2-2.0 times larger after 2018.5 (control stars, per G bin), as
the pre-registered test found and as Ghavami (2026) reported earlier (2.7 times at G 11-13). The pre-registered fix rescaled each star's errors by its own residuals, which
absorbed real signals too: for 99% of stars the orbit statistic could not exceed the number of transits, so stars with fewer
than about 41 transits could not be detected by it. It was replaced, after the results were seen, by one late-era factor per G bin
taken from the controls (amendment 3); the superseded run had 283 detections. The pre-registered acceleration check
failed (49 of 68 agree, against the DR4 acceleration-only model); it now compares against the DR4 model with jerk, the
same model as ours (amendment 4). The pre-registered split-halves test, with formal errors, passed only 27 of 65 stars
with orbits in DR4's two-body tables (236 detections vetted, 90 of them without a DR4 non-single-star solution); its errors are now scaled
to the residuals of each half (amendment 6).

**Calibration.** 1 of 364 control M dwarfs at 20-30 pc exceeds a threshold, the most the pre-registered check allows;
false alarms are therefore bounded at about 1% per star, not zero, and the controls are cleaner (RUWE below 1.4) than
the targets. All 48 targets with a significant orbit at 30-3000 d in DR4's two-body tables are detected, 46 at a
period within 10% of DR4's; so are ten more that have one only in the multiple-motion tables, all within 10%. For 60 of 68 stars within 10 pc with a significant DR4 acceleration (Gaia Collaboration, Kervella et al.
2026), our acceleration agrees within 3 sigma.

**Limits.** For every star, 1920 simulated dark companions (12 periods from 30 to 3000 d x 10 masses, 0.3-80 M_J, e
up to 0.5) were added to its real data and searched with the same rule. At each period, M90 is the mass at which 90% are detected. For
the 1197 stars without a detection (66 of them have DR4 non-single-star solutions that we did not detect) the
median M90 is 1.0 M_J at 243 d and 0.51 M_J at 854 d (the grid periods); within
10 pc it is 0.52 M_J and the 0.3 M_J grid floor. Sensitivity drops near a one-year period, where an orbit mimics
parallax. Stars with and without a LIFE binary flag have the same medians (1.01 / 0.50 and 1.00 / 0.51 M_J); 38% and 11% of
them are detected. Per-star limits on the full period grid are in limits_grid.csv.

**Detections.** 345 stars pass a threshold; 216 have DR4 non-single-star solutions. Vetting used a time-block
jackknife, a scan-angle model, split halves and perspective acceleration from the DR4 radial velocity; 289 pass.
Perspective acceleration explains 10, among them Barnard's, Kapteyn's and Teegarden's stars. Of the 99 vetted
detections without a DR4 non-single-star solution, 12 are not already flagged as binaries, blends, pair members or DR4
nearby-star accelerators. These 12, and five more that do have DR4 solutions (LP 440-17, RX J0448.7+1003, L 106-15,
LP 716-10 and LSR J1809-0219), were checked against the literature in full. Of the 17, twelve are known binaries or companion hosts (G 250-34
only through astrometric acceleration, e.g. Brandt 2021); RX J0448.7+1003 (981 d against a published 983 d; DR4 gives 913 +- 12 d) and GJ 649 (595 d against the 598-605 d of its radial-velocity planet,
which also has an ESA DR4 known-system fit; our e is at the bound) are recovered at their known periods. LP 440-17 and LEHPM 3115 are
suspected binaries; for LP 440-17 DR4 lists a weak 83-d orbit (significance 5.1, eccentricity not measured) with a
changing acceleration. G 205-47, StM 193 and V1274 Her have no confirmed companion; their orbits are unconstrained (e at
the 0.95 bound, periods beyond each star's data span) and they are not claimed as companions.
Notes on individual fits are in prior_claims.md.

**Not fully checked.** The other 87 vetted detections got only a quick check (a known binary, blend, pair or DR4
nearby-star acceleration).
That does not exclude an inner companion: for some, the known companion is too wide to give the fitted orbit (e.g.
FBS 0444-113B, 169 d, with its companion at 1.5"). For 14 of the 87, DR4's pair model leaves an acceleration that the
visible pair does not explain, which DR4 reads as a likely third body. Six have only a second DR4 source within 2" and no literature
companion: UPM J0151+4652, L 744-10, LP 846-7, L 108-87, L 159-126 and PM J21142-7633; their signals may come from the
blend, but DR4 lists four of them (all except L 108-87 and L 159-126) as bound pairs. In all, 7 quick-checked detections have fits with periods below 1800 d and e below 0.95 that were not
compared with a published orbit; two with DR4 orbits (G 165-61 and G 78-28) have fits that differ from DR4's by more than 10%. The 30 detections without a DR4 solution that fail vetting were not checked against
the literature. See prior_claims.md.

**Caveats.** Companions are assumed dark, so limits and masses are underestimates for luminous companions. Injected
orbits have e up to 0.5. Detected stars get no limits. Eight stars without a detection do not reach 90%
completeness below 80 M_J at some periods (three at any period). Periods beyond the about 5-year DR4 span are poorly
constrained. For 10 stars a real signal just below a threshold lifts 10-25% of the small short-period injections
over it, so their short-period completeness is optimistic (flagged in limits_summary.csv).
61 stars (13 without a detection) lack a DR4 parallax and use the LIFE distance; 19 searched stars (6 without a
detection) are beyond 20 pc by DR4 parallax.
