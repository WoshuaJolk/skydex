---
superseded_by: roman-wfi-commissioning-archival-null-and-crossmatch-limits
id: roman-cosmos-kepler-pn-colour-search-limits
name: "Roman COSMOS and Kepler tile fields: planetary-nebula colour/morphology search, and its limits"
short_description: "COSMOS+Kepler PN colour/morphology search: no excess, Kepler PN recovery 0/6; no candidates"
claim: "A frozen catalogue colour/compactness search for planetary-nebula (PN) candidates in Roman COSMOS (program 1049, F062+F158 mosaic) and the Kepler tile (program 1087, F146 only) finds no tier passing the pre-frozen excess rule and claims no PN candidate. COSMOS (loose 560,572, parent 353,555 rows): EXT: parent rows 251438, real box rows 151 (deduped 120), shifts +0.30/+0.15/-0.15/-0.30 = 326/205/119/88 (+/-0.15 mean 162.0), mirror >+0.90 = 215972; PT: parent rows 101099, real box rows 339 (deduped 189), shifts +0.30/+0.15/-0.15/-0.30 = 2129/889/130/77 (+/-0.15 mean 509.5), mirror >+0.90 = 57556. Deduped passers 309 (EXT 120, PT 189); SIMBAD COSMOS footprint box contains 0 known PN (9 Em* only; 0 loose-matched), so COSMOS PN recovery is vacuous and the Em* contaminant staged rate through the identical box is 0/0 loose-matched. Kepler tile: 3,550,221 parent 1-arcsec cells (n>=3 detections) split by F146 morphology into K-EXT 3,041,190 and K-PT 505,358; program 1087 has no second filter in this release, so no Roman colour exists in the Kepler tile and no Kepler PN candidate can be claimed from Roman data alone. Kepler known-PN recovery (headline): 0/6 SIMBAD PN matched <1 arcsec to a parent cell in either tier (nearest separations in tables; two PN lie outside the 1087 footprint), against 0/6 for the +60 arcsec shifted control; split-half morphology agreement 0.832 vs 0.789 by chance. Pixel verification COSMOS: 39/48 pass (cap 48 deduped passers, both filters; adapted latent check 45/48). Disposition of 309 deduped COSMOS passers: artefact (pixel fail) 9; unmatched catalogue-only (pixel not checked, cap 48) 261; unmatched pixel-pass (not promoted) 39. SIMBAD cones for pixel-pass finalists (NGC 6543 and PN A66 61 canaries returned themselves): no PN/HII/Be*/Em*/WR within 2 arcsec. Skydex index matches at <10 arcsec for the pixel subset are existing blue-compact/WD-sequence table rows, not PN entries. Roman WFI has no narrowband filter; the F062-F158 signature is shared by hot stars (a 10000 K blackbody is already at -1.07), HII regions and blends, and broad-band colour alone cannot confirm a PN without spectroscopy."
claim_type: null-result
status: candidate
kind: pn-colour-search-limits
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-cosmos-kepler-pn-colour-search-limits/colour_mag.webp
    label: "Attached figure colour_mag.webp (COSMOS parent colour-magnitude with EXT/PT passers; dashed = frozen box -0.90)"
  - src: findings/assets/roman-cosmos-kepler-pn-colour-search-limits/funnel_controls.webp
    label: "Attached figure funnel_controls.webp (COSMOS real vs shifted-box and mirror counts per tier (log scale))"
  - src: findings/assets/roman-cosmos-kepler-pn-colour-search-limits/kepler_tiers.webp
    label: "Attached figure kepler_tiers.webp (Kepler 1087 morphology tier counts per magnitude bin)"
  - src: findings/assets/roman-cosmos-kepler-pn-colour-search-limits/recovery_staged.webp
    label: "Attached figure recovery_staged.webp (Kepler staged SIMBAD recovery, real vs +60 arcsec shifted control)"
  - src: findings/assets/roman-cosmos-kepler-pn-colour-search-limits/pixel_montage.webp
    label: "Attached figure pixel_montage.webp (L2 F158 cutouts for top pixel-checked COSMOS passers; red cross = catalogue position)"
  crosshair: false
  fov_arcsec: 6.1
  survey: auto
  figure: findings/assets/roman-cosmos-kepler-pn-colour-search-limits/funnel_controls.webp
  figure_caption: "COSMOS frozen-box counts per tier: real passers against shifted-box and mirror controls (log scale)"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1049
- Roman WFI program 1087
summary_rows:
- label: COSMOS searched (loose / parent rows)
  value: "560,572 / 353,555"
  dim: "1049 F062+F158 mosaic (48 exposures), matched <0.5 arcsec within epoch; parent S/N and magnitude cuts in attached rules"
- label: COSMOS real vs controls
  value: "EXT 151 vs 162; PT 339 vs 510 (+/-0.15 shifts)"
  dim: "Row counts; deduped EXT 120, PT 189; mirror side is the red locus bulk (median F062-F158 +1.4) and is not a symmetric control in this field"
- label: Kepler morphology tiers
  value: "K-EXT 3,041,190 / K-PT 505,358 of 3,550,221 cells"
  dim: "1087 F146 only (no second filter in release); split-half agreement 0.832 vs 0.789 chance; no colour, no candidate possible"
- label: Known-PN recovery (headline)
  value: "Kepler 0/6; COSMOS 0 PN in SIMBAD box"
  dim: "SIMBAD PN staged through identical cuts; +60 arcsec shifted Kepler control 0/6"
- label: Pixel verification
  value: "39/48"
  dim: "L2 cal cutouts in F062+F158 (cap 48 deduped passers); adapted latent check 45/48; stamps ranged-read, not retained"
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1049 (COSMOS mosaic) and 1087 (Kepler tile); data processed and served by the Roman Science Operations Center at STScI (MAST). Known-object positions: SIMBAD (Harvard TAP)."
data:
  survey: Roman Space Telescope WFI commissioning data, programs 1049 and 1087
  release: First public commissioning release
notes: |
  Attached: dated frozen rules (2026-12-13, Amendment A1) with the step-zero audit, literature locus disclosure, control/recovery/disposition tables (tables_bundle.txt), scripts and figures. Distinct from muse_bulgepn (PR 1039, bulge 1054 PN colours), muse_lmcpn (PR 946, LMC via program 1006), and muse_grism/prism/linesynth (PR 726/763/816, PFAC dispersed-light spectroscopy; dedupe vs those objects is 0 within 2 and 10 arcsec).
reproduce:
  command: "See run_all.sh in the attached code bundle; it lists every step in order and rebuilds the COSMOS matched sample from public L4 catalogues, the Kepler cell aggregation from the on-disk 1087 catalogues, frozen-box controls and recovery, pixel verification and tables."
  data_inputs: "Program 1049 public L4 catalogues (slimmed in-script), program 1087 on-disk F146 catalogues (read-only pm cache), SIMBAD Harvard TAP queries 2026-12-13, ranged L2 cal cutouts for pixel-checked passers only"
---
# Roman COSMOS and Kepler tile fields: planetary-nebula colour/morphology search and its limits

## What was searched
A frozen catalogue colour/compactness search for planetary-nebula (PN) candidates in Roman COSMOS (program 1049, F062+F158 mosaic) and the Kepler tile (program 1087, F146 only) finds no tier passing the pre-frozen excess rule and claims no PN candidate. COSMOS (loose 560,572, parent 353,555 rows): EXT: parent rows 251438, real box rows 151 (deduped 120), shifts +0.30/+0.15/-0.15/-0.30 = 326/205/119/88 (+/-0.15 mean 162.0), mirror >+0.90 = 215972; PT: parent rows 101099, real box rows 339 (deduped 189), shifts +0.30/+0.15/-0.15/-0.30 = 2129/889/130/77 (+/-0.15 mean 509.5), mirror >+0.90 = 57556. Deduped passers 309 (EXT 120, PT 189); SIMBAD COSMOS footprint box contains 0 known PN (9 Em* only; 0 loose-matched), so COSMOS PN recovery is vacuous and the Em* contaminant staged rate through the identical box is 0/0 loose-matched. Kepler tile: 3,550,221 parent 1-arcsec cells (n>=3 detections) split by F146 morphology into K-EXT 3,041,190 and K-PT 505,358; program 1087 has no second filter in this release, so no Roman colour exists in the Kepler tile and no Kepler PN candidate can be claimed from Roman data alone. Kepler known-PN recovery (headline): 0/6 SIMBAD PN matched <1 arcsec to a parent cell in either tier (nearest separations in tables; two PN lie outside the 1087 footprint), against 0/6 for the +60 arcsec shifted control; split-half morphology agreement 0.832 vs 0.789 by chance. Pixel verification COSMOS: 39/48 pass (cap 48 deduped passers, both filters; adapted latent check 45/48). Disposition of 309 deduped COSMOS passers: artefact (pixel fail) 9; unmatched catalogue-only (pixel not checked, cap 48) 261; unmatched pixel-pass (not promoted) 39. SIMBAD cones for pixel-pass finalists (NGC 6543 and PN A66 61 canaries returned themselves): no PN/HII/Be*/Em*/WR within 2 arcsec. Skydex index matches at <10 arcsec for the pixel subset are existing blue-compact/WD-sequence table rows, not PN entries. Roman WFI has no narrowband filter; the F062-F158 signature is shared by hot stars (a 10000 K blackbody is already at -1.07), HII regions and blends, and broad-band colour alone cannot confirm a PN without spectroscopy.

## Novelty and boundaries (checked before counting)
Skydex index match.py for programs 1049 and 1087 (2026-12-13) contains no planetary-nebula entry in either field. This search is distinct from muse_bulgepn (PR 1039: bulge field of program 1054, subfields F062/F184, F087/F213 and Oct-12 F106/F129/F158, scoped no-go with known-PN recovery 0), from muse_lmcpn (PR 946: LMC PNe via program-1006 colours, recovery 0/12), and from the PFAC dispersed-light searches muse_grism (PR 726), muse_prism (PR 763) and muse_linesynth (PR 816), which used grism/prism spectroscopy in programs 1084/1088 — different fields and a spectroscopic method. Dedupe of every COSMOS passer against the grism (23 rows), prism (23), bulgepn (2416) and lmcpn (125) position lists gives 0 matches within 2 arcsec and 0 within 10 arcsec, as expected for disjoint fields (run anyway, recorded here).

## Step-zero scope (stated plainly)
Program 1049 (COSMOS) contains only F062 and F158 in this release (24 exposures each, 3 mosaic epochs x 8 pointings, 2026-10-24 to 2026-12-08). Program 1087 (Kepler mega tile, 988 exposures) contains ONLY F146. There is therefore no Roman colour in the Kepler tile, and this search claims no Kepler PN candidate: the Kepler half is a morphology-tier census with a known-PN recovery test. A multi-filter program (1043) has a single UCD pointing inside the tile, and the pm proper-motion products include a PS1-cone colour sample; neither is the Roman Kepler-tile catalogue, and both are excluded as parents (recorded limits in the attached rules).

## Locus disclosure (box calibration source)
Thresholds were frozen in a dated rules file (attached) before any box survivor was counted, from literature/model PN colours as used in the lmcpn and bulgepn searches, recomputed in step-zero: Roman has no narrowband; F062 carries [OIII]/H-beta/H-alpha/[NII]/[SII] (cumulative EW 100 nm boosts F062 by -0.33 mag over a ~280 nm band) and F158 is essentially line-free continuum, giving model PN F062-F158 of about -1.3 to -2.2 unreddened. The degeneracy is intrinsic: blackbody continua alone give F062-F158 = -1.07 at 10000 K and -1.75 at 30000 K, so hot stars occupy the same box as line-boosted nebulae, and HII regions, Be/Em* stars, WR stars, compact galaxies and blends share the signature. COSMOS is high-latitude (smooth low extinction compared with the bulge/LMC cases); no per-source Av is used. "Unmatched" below means unmatched in the stated SIMBAD box/cone samples only. A candidate here would in any case be unconfirmed without spectroscopy.

## COSMOS 1049: frozen selection, controls, verdict
Parent (frozen): matched <0.5 arcsec within epoch, S/N158>=10, S/N062>=5, 17.5<=m158<=25, nearest neighbour >=0.8 arcsec. Tiers on the F158 row: EXT = is_extended, PT = point-like core subset (not extended, sharpness in [0.2,1.6]). Box (both tiers): F062-F158<=-0.90. Amendment A1 (dated, before any box count): a reused slim catalogue cache was found mag-window truncated (17.0-21.5), so the full public L4 catalogues were fetched and slimmed in-script instead; no threshold changed.
Counts (rows; deduped distinct positions in brackets): EXT: parent rows 251438, real box rows 151 (deduped 120), shifts +0.30/+0.15/-0.15/-0.30 = 326/205/119/88 (+/-0.15 mean 162.0), mirror >+0.90 = 215972 [120 deduped]; PT: parent rows 101099, real box rows 339 (deduped 189), shifts +0.30/+0.15/-0.15/-0.30 = 2129/889/130/77 (+/-0.15 mean 509.5), mirror >+0.90 = 57556 [189 deduped]. Real counts sit at or below the +/-0.15 mag shifted-box means in both tiers (EXT ratio 0.93, PT ratio 0.67), so the frozen excess rule fails in both tiers and no candidate is promoted. The mirror side (>=+0.90) is reported as run, but in this field the parent locus is red (median F062-F158 +1.42, p01 -0.51), so the mirror captures the locus bulk (215,972 EXT rows) and is not a symmetric control — stated plainly rather than hidden. The SIMBAD COSMOS footprint box (ra 149.4-151.1, dec 1.6-3.1) contains 0 known PN and 9 Em* stars; none of the Em* is loose-matched, so COSMOS known-PN recovery is vacuous (0/0) and the staged contaminant rate is 0/0 loose-matched — colour isolating neither PNe nor contaminants is part of the COSMOS verdict, not a pass.

## Kepler tile 1087: morphology tiers and recovery (no colour exists)
All 988 F146 catalogues were streamed (S/N>=10, 17.5<=m146<=24.5; 68,599,119 rows) and aggregated into 1-arcsec cells: 41,019,630 cells total, 3,550,221 with >=3 detections (parent). Tiers: K-EXT (extended fraction >=0.5) 3,041,190; K-PT (point-like core: ext<0.5 and best-row sharpness in [0.2,1.6]) 505,358. Split-half (odd/even exposures) tier agreement is 0.832 against 0.789 expected from the half marginals alone — the extended flag at these depths mostly separates galaxies/noise from stars, weakly. Staged SIMBAD recovery (headline): of the 6 PN in the padded Kepler footprint box, 0 match <1 arcsec to a parent cell in either tier (nearest separations 5.3 to 3736 arcsec in the tables; PN G079.8+08.6 and PN G075.6+04.3 lie outside the 1087 footprint, and the in-footprint PN have no parent cell within 1 arcsec — PN AMU 1 is 5.3 arcsec from the nearest cell), against 0/6 for the +60 arcsec Dec-shifted control. All-type staged matches: real hits are at the shifted-control level (tables). Morphology alone in a single broad filter therefore recovers none of the known Kepler-field PNe and cannot select PN candidates; no Kepler name is claimed.

## Pixel verification, latent check, disposition (COSMOS)
Pixel verification (frozen cap 48 deduped passers, round-robin EXT/PT by colour significance; ranged L2 cal cutouts in F062 and F158: peak S/N>=5 in central 7x7 px within 3 px of centre in every filter; cutouts ranged-read in memory and not retained): 39/48 pass. Adapted latent (persistence) check: 45/48 pass (brightest source within 0.66 arcsec in the preceding same-detector catalogue exposure; 1.2e-4 of its flux <20% of the passer F158 flux required). The full predecessor L2 pixel read was not run — not needed, as no candidate is claimed — and is recorded as not checked. Disposition of all 309 deduped passers: artefact (pixel fail) 9; unmatched catalogue-only (pixel not checked, cap 48) 261; unmatched pixel-pass (not promoted) 39. SIMBAD cones for the 39 pixel-pass finalists (Harvard TAP, 2026-12-13; NGC 6543 and PN A66 61 canary cones returned the canaries themselves at ~0.001 arcsec): no PN/HII/Be*/Em*/WR within 2 arcsec of any finalist; the field-box sample match <2 arcsec is 0/309 against 0/309 for the +60 arcsec shifted control. Skydex match.py (10 arcsec) on the pixel subset returns 36 matches in 10 existing findings, mostly blue-compact follow-up and WD-sequence table rows at <1 arcsec — the same blue-tail population sampled by those searches — and no PN entry. Kepler pixel checks: not run (no claimed subset exists there by construction; recorded).

## Not checked / limits
No narrowband confirmation is possible in Roman WFI broad bands; spectroscopy would be required to confirm any PN, and none is claimed. COSMOS SIMBAD completeness: the footprint box sample has 0 PN, so COSMOS recovery is vacuous rather than measured; literature PNe below that sample are not checked. Kepler: two of six box PN lie outside the 1087 footprint; PS1-cone colours and the single 1043 pointing inside the tile were excluded by frozen scope (stated above). Per-passer Gaia/DESI/NED checks were not run; disposition is against SIMBAD (box sample + finalist cones) and the Skydex index only. Full predecessor-pixel latent read not run (adapted catalogue-level check only). Mirror control is locus-dominated in COSMOS (stated). 

## Reproduce
The attached code bundle contains the step-zero audit, the SIMBAD canary/box queries (2026-12-13), the 1049 L4 fetch+slim (Amendment A1) and matched-sample build, the Kepler streaming aggregation, frozen selection with shifted/mirror/locus controls and staged recovery for both fields, pixel verification with the adapted latent check, disposition with SIMBAD cones/Skydex/dedupe, figures, this entry generator and the tables bundle. run_all.sh lists the commands in order; every number above is in the attached tables.
