# Prior-claim check (Deviation 2 scope), 2026-12-16

Sources: Gaia DR3 (gaia_source, NSS tables; lit/dr3_status.csv), SIMBAD TAP CfA mirror (lit/simbad_status.csv,
lit/simbad_refs.csv), VizieR CfA mirror multiplicity catalogues (lit/vizier/, lit/vizier_dump.txt), arXiv API name
search (lit/arxiv_hits.csv), arXiv HTML of 2601.18905 and 2009.00121 (rows quoted in lit/excerpts.md), NASA Exoplanet
Archive (GJ 649 b), DR4 gaia_exoplanet_candidates for all 345 detections (lit/dr4_gec_detections.csv; 24 rows) and
the merged Skydex entry gaia-dr4-known-planet-hosts-census (lit/census_hosts_skydex.csv). Our P, e, m are from vet_C.py (dark-companion mass; unreliable where e = 0.95 clip or P > 2900 d).

## Full check: 17 stars ('clean' + 'unconstrained_fit'; covers the adopted scaled K2b, amendment 6)

| Star | Ours: P (d), e, m (MJ) | Prior claim | Verdict |
|---|---|---|---|
| RX J0448.7+1003 | 981, 0.00, 59 | SB2 (Cifuentes+2025); SOAR orbit P 2.692 yr = 983 d, e 0.20 (Vrijmoet+2026) | known; P agrees (0.3%) |
| BD+25 3173 (GJ 649) | 595, 0.95 clip, 0.9 | RV planet GJ 649 b, P 598-605 d, Msini 0.26-0.33 MJ (Johnson+2010 etc.) | known planet; P agrees; ESA DR4 known-system fit (Skydex census entry); our e at the 0.95 bound |
| LEHPM 4771 | 1608, 0.00, 63 | RECONS orbit 5.79 yr = 2115 d, e 0.30 (Vrijmoet+2020); SOAR 6.00 yr (2026) | known; our P 24% short (P > DR4 span) |
| USN 2101+0307 ([MFL2000] J2101+0307) | 5653, 0.70, 64 | RECONS orbit 7.53 yr = 2750 d, e 0.55 (Vrijmoet+2020) | known; our fit unconstrained |
| G 154-43 | 52, 0.87, stellar | SOAR orbit 19.7 yr (Vrijmoet+2026); resolved 0.2" | known; our 52 d not the known orbit (S 44.6 vs T 41.1, only with scaled K2b) |
| LP 716-10 | 2188, 0.37, 47 | SOAR resolved 0.24", dI 2.8 (Vrijmoet+2022) | known binary, no published orbit |
| L 106-15 | 972, 0.71, 96 | SOAR resolved 0.17", dI 3.9 (Vrijmoet+2022) | known binary, no published orbit |
| LP 848-50 | 2009, 0.25, 50 | RECONS astrometric perturbation (Winters+2019); SOAR unresolved | known binary, no published orbit |
| LSR J1809-0219 | 1994, 0.30, 66 | SOAR first resolution, unequal-mass pair, "P <~ 6 yr" (Vrijmoet+2026); no DR3 5-p solution | known binary, no published orbit; our P consistent |
| LP 443-17 (LSPM J1534+1800) | 5303, 0.95 clip | DR3 NSS Acceleration9; brown-dwarf companion (arXiv 2612.19800, 2026-12-12) | known |
| G 250-34 | edge, 0.95 clip | HGCA accelerator (Brandt 2021) | known |
| LSPM J1925+0938 | edge, 0.95 clip | common-proper-motion double, dK 0.29 (Kirkpatrick+2024) | known binary |
| LP 440-17 | edge, 0.95 clip | RUWE-flagged only (Kirkpatrick+2024 Bin?) | suspected only |
| LEHPM 3115 | 99, 0.38, stellar | "No astrometric solution in DR2 or EDR3. Likely a binary." (Kirkpatrick+2024); DR4 plx 27 mas vs LIFE 17.4 pc | suspected only |
| V* V1274 Her | edge, 0.95 clip (curv) | speckle candidate judged background (Kirkpatrick+2024 note on Clark+2022) | no confirmed companion |
| G 205-47 | 2754, 0.95 clip, 14 | none (single in CARMENES, 20 pc census; RUWE 1.83) | no prior claim |
| StM 193 | 3699 edge, 0.95 clip, 16 | none (single in 20 pc census; RUWE 1.69) | no prior claim |

## Quick check: flagged / paired / NSD classes (105 stars)
- in_NSD (20): Gaia DR4 nearest_stars_dynamics acceleration solutions; all 20 have SIMBAD multiplicity support.
- both_components (12): both members of a known pair detected; all 12 SIMBAD-supported.
- flagged_binary_or_blend (73): 62 with SIMBAD multiplicity support; 5 more carry the LIFE binary flag (LSPM J0505+4648,
  HD 214100 [SIMBAD planet host], G 70-43, LP 411-18, G 13-33). 6 are blend-only (another DR4 source within 2", dG < 3)
  with no literature companion found: UPM J0151+4652, L 744-10, LP 846-7, L 108-87, L 159-126, PM J21142-7633. Their
  signal may be blending; the neighbour is itself a possible companion.

Added after red team r1 (2026-12-16):
- DR4 gaia_exoplanet_candidates: 24 of the 345 detections have rows; 3 have no NSS-table row (G 272-61A, BD+16 2708B,
  both in_NSD class; CD-51 10924 = GJ 676 A, not vetted-non-NSS). None of the 17 fully checked stars has a row.
- Skydex census entry (census_hosts.csv): among the candidate pool, G 234-45 (GJ 3512, in_NSD class) and GJ 649 have
  ESA known-system fits; BD+13 2618 (Ross 458) is a known planet host.
- Limits of the quick check: a LIFE binary flag or a known wide companion does not exclude an inner companion. For
  some quick-checked stars the known companion is too wide to produce the fitted orbit (e.g. CD-42 15640A, fitted
  461 d, B at 3.0"; FBS 0444-113B, 169 d, A at 1.5"; Ross 776, 907 d, neighbour at 3.8"). The six blend-only stars
  (another DR4 source within 2", dG < 3) have no literature companion; LP 846-7 (1861 d, e 0.72) and L 108-87
  (2005 d, e 0.36) are not at the e bound but their periods match the ~5-yr data span.
- Not checked: the 32 detections without an NSS-table row that fail vetting.

**Added after final review r2.** Ghavami (2026; Zenodo 10.5281/zenodo.25138179, public GitHub tables): of 36 DR4
orbital signals not in the DR4 tables and 10 secondary signals, only GJ 3512 b (G 234-45, a known planet host, in_NSD
class here) is in this sample; none of the 17 (lit/ghavami_check.py, prior_ghavami_xmatch.csv). Skydex census entry:
RV-constrained 95% upper masses for GJ 687 c (0.09 M_J), G 192-15 c (0.06), GJ 163 d (0.16), GJ 1151 c (0.05); all four
hosts are without a detection here (prior_census_limits.csv).

**Notes on individual fits (moved from the entry page at the owner's choice after final review r8).**
- The 52-d fit of G 154-43 (not its known 19.7-yr orbit) would need a dark companion of 11872 M_J, so it is not a physical orbit.
- LEHPM 3115's 99-d fit would need a dark companion of 1.4-2.2 M_sun at the parallaxes DR4 and the fit itself give (27-33 mas); the published 57.5 mas (Finch et al. 2018, giving 441 M_J) is inconsistent with the DR4 epochs, which an unresolved companion may have corrupted, so the fit is unreliable (it passes vetting only under the post hoc split-halves rule). (diag/lehpm_plx.py, attached lehpm_plx.csv; the 441 M_J uses the published parallax.)
- StM 193's signal is strong (S 869 against a threshold of 41) and V1274 Her has a DR4 RUWE of 62.

**Correction, 2026-12-31.** DR4's nss_multiple_orbits and nss_multiple_orbits_supp had not been queried. Counts above are
those of 2026-12-16; "no NSS-table row" there means none in nss_two_body_orbit(_supp) or nss_acceleration_astro. The two
tables hold 44 of the 1,546 targets, 25 of them detections without another NSS row (nss_multiple_orbits.csv; query and
table: code/diag/nss_multiple.py). Of the 129 other detections, 57 are in nss_resolved_pair(_supp) and two in
nss_non_linear_spectro (G 250-34, L 358-24), none in nss_acceleration_astro_supp or nss_vim_fl (nss_other_tables.csv,
code/diag/nss_bulk.py). Four of the six blend-only stars are there as bound pairs: UPM J0151+4652 (0.27"), L 744-10 (0.54"),
LP 846-7 (0.40") and PM J21142-7633 (0.66"). None of the 12 fully checked stars without another solution is in the pair tables.
The trend listed for G 250-34 is not
significant (both derivatives are smaller than their errors). Of the 17 fully checked stars:
- L 106-15: 972 d, e 0.71, significance 202; our fit gives the same (972 d, 0.71). It is now a known orbit.
- RX J0448.7+1003: 913 +- 12 d, e 0.62; ours is 981 d with e 0, the SOAR orbit 983 d with e 0.20.
- LSR J1809-0219: two orbits (OrbitalAlternativeMultiple), the first of 1805 +- 53 d, significance 3.1; ours 1994 d.
- LP 716-10: 103 d plus jerk, significance 3.3; ours 2188 d.
- LP 440-17: 83 d plus jerk, significance 5.1. DR4 could not measure the eccentricity (set to 0, error replaced, flag bit 40).
Of the 15 quick-checked fits below 1800 d and e below 0.95, eight have orbits there: BD+16 2708B, CD-42 15640A, LP 331-57 A,
LP 756-19, Ross 188 and Ross 776 within 10% of our period; G 165-61 (DR4 861 d, ours 1130 d) and G 78-28 (DR4 1895 +- 272 d,
significance 2.1, ours 1556 d) not. CD-42 15640A's 461 d, given above as unexplained by its wide companion, is DR4's 464-d orbit.
