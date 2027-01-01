# muse_edfhotpixels RULES - FROZEN 2026-12-14T09:11Z (before any counting for this census; write time recorded in HANDOFF)
Amendments after this file must be dated with reason. No candidate/Source claims: instrumental measurement only.
Design is copied read-only from muse_hotpix (PR1055, work/muse_hotpix/RULES.md frozen 2026-12-12, incl. Amendments A1/A2)
and applied unchanged in every threshold to program 1062 (EDFS), the field omitted there. Comparison values for
1049/1084 are QUOTED from the published census outputs (work/muse_hotpix/per_detector.csv, PR1055), never re-measured here.

## Novelty check FIRST (2026-12-14, before freezing; Skydex index rebuilt 2026-12-14T09:03Z, 975 findings)
- roman-wfi-static-defect-pixel-census (PR1055, muse_hotpix): empirical static hot/warm census in 1084 F158 x3 dates +
  1049 F158 x3 dates, 108 det-exp, all 18 detectors. 1062 is NOT included (confirmed: no "1062" in muse_hotpix RULES/HANDOFF;
  exposure lists are 1084+1049 only). This census is the direct remainder.
- Per-program hotpixel agents on disk cover 1007/1043/1061/m13/lmc/bulge/kep only (grep of all work/muse_*hotpix*/RULES.md
  for "1062": no match).
- Skydex index query --program 1062: no static-defect/hot-pixel census entry exists for 1062.
- Related but distinct observables: roman-wfi-hot-pixel-false-transients (six case-by-case false-transient pixels, not a
  census); cosmicrate PR923 (transient sharp events, static pixels used only as exclusions); persistence PR920 and the
  muse_*persistence family (latent-image decay at sky positions after saturated stars); skyflat PR1428 (reproducible
  large-scale sky-flat patterns, including 1062 F106/F184 wfi12 - a flat-field structure measurement, not a per-pixel
  sharp-seed defect census); readnoise PR1084 (pixel noise covariance). muse_edfpersistence (sibling agent) measures
  1062 latent decay - different observable, different folders.
Conclusion: no duplicate static-defect census for 1062 exists. Scope = empirical static defective-pixel (hot/warm/RTN-like)
census for program 1062 in detector coordinates, per detector, cross-checked against measured DQ static maps.

## Frozen primary sample (exact exposures, from on-disk data/index/exposures_1062.csv inventory; L2 key existence verified
## in data/index/keys.tsv on 2026-12-14: 18 detectors each; all quality OK, dither NONE)
Program 1062 (EDFS) F158 306.75962 s. 96 exposures exist: 2 dates (2026-09-29, 2026-10-11) x 2 visits/date x 6 filters x
2 pointings/visit x 2 co-pointed exposures/pointing. Chosen 6 primary exposures (one per distinct visit-pointing, never
both members of a co-pointed _0001/_0002 pair, which repeat sky at the same detector pixel to ~0.13 px):
  E1 2026-09-29 r0106201001001005001_0001  visit 01001 pointing A (58.6202,-49.3630), roll 115.71
  E2 2026-09-29 r0106201001001005002_0001  visit 01001 pointing B (59.1496,-49.1243), roll 115.71
  E3 2026-09-29 r0106201002001005001_0001  visit 01002 pointing A' (58.6159,-49.3484), roll 120.25
  E4 2026-10-11 r0106202001001005001_0001  visit 02001 pointing A2 (58.6132,-49.3323), roll 125.22
  E5 2026-10-11 r0106202001001005002_0001  visit 02001 pointing B2 (59.1956,-49.1538), roll 125.22
  E6 2026-10-11 r0106202002001005001_0001  visit 02002 pointing A2' (58.6127,-49.3160), roll 130.22
6 exposures/detector, 18 detectors = 108 det-exp.
Exposure-selection justification (frozen): (a) F158 to match the published 1049/1084 census filter and exposure-time regime
(306.76 s vs 1084's 294 s; 1049 was 60 s), so per-detector rates are directly comparable; (b) 1062 has only 2 dates, so the
6 exposures are drawn from 4 visits x 2 pointings under 4 rolls (115.7/120.3/125.2/130.2 deg); (c) any two chosen exposures
differ either in pointing by >=0.42 deg (within a visit: A vs B) or in roll by >=4.5 deg together with a >=0.016 deg
(58 arcsec) target shift (across visits). A sky source landing on the same detector pixel in >=5 of 6 exposures would need
near-zero displacement on >=5 of these distinct geometries simultaneously - excluded by construction; the sharp-seed cuts
below additionally reject PSF profiles (planted 3x3 PSF stamps: 0/10 recovered in the PR1055 census and required to be
re-proven here). Co-pointed pairs (_0001/_0002, sky repeat to ~0.13 px) are never both used; the same-pixel repeat argument
of PR1055 carries over per pointing.
Order for splits: early = E1,E2,E3 (2026-09-29); late = E4,E5,E6 (2026-10-11). Date split replaces the prior early/late
date-ordering; the prior program split (1084 vs 1049) has no single-program analog, so instead ALL 15 pairwise seed10
overlap counts between the 6 exposures are reported (frozen table), which subsumes any within-field split.

## Frozen second-filter subset (validation only, 6 det-exp)
1062 F062 r0106201001001001001_0001 (2026-09-29, visit 01001, pointing A, roll 115.71; exptime 306.75962 s = same as F158,
isolating wavelength as the changed variable), detectors wfi01,wfi04,wfi07,wfi10,wfi13,wfi16 only (same 6 detectors as the
PR1055 second-filter subsets). Fraction of primary empirical-static pixels seed-positive there.

## Frozen per-exposure seed definition (DQ-blind; DQ read afterwards; copied verbatim from PR1055 incl. A2 fix)
Valid: finite data and err, err>0, interior 2px border excluded.
Neighbour statistics use scipy filters on data filled with the finite median ONLY for filter arithmetic (A2 fix, inherited);
the candidate valid mask still requires ORIGINAL finite data/err, so filled pixels are never seeds.
neigh_med = 3x3 median of data (centre-included median equals 8-neighbour median for an isolated spike).
excN = data - neigh_med; sigN = excN/err.
Seed pixel (all): local maximum in 3x3; sigN>=10; neigh_max_ratio=(max of 8 neighbours - neigh_med)/excN <=0.35;
sum3_ratio=(3x3 sum of excN)/excN <=1.90.
Loose list saved per det-exp: same cuts with sigN>=5 (for RTN low-state and persistence counts); headline uses >=10.
Inverted control: identical code on -data (same err), sig>=10; persistent inverted reported separately (cold/low pixels).

## Frozen static / tier / RTN definitions (detector coordinates, primary 6 exposures; copied verbatim from PR1055 incl. A1)
- Empirical static: seed (sig>=10) in >=5 of 6 primary exposures at same (detector,y,x).
- HOT-empirical: static AND median sigN over seed exposures >=20.
- WARM-empirical: static AND 10<=median sigN<20.
- Also report counts for >=6/6 and >=4/6 (sensitivity, not headline).
- RTN-like switching candidate (labelled candidate, NOT proven RTN with 6 sparse epochs): seed in 2-4 of 6,
  loose-list (sig>=5) count 2-4, and among loose-list exposures max(sigN)/min(sigN)>=3 (A1 operational substitute for the
  amplitude test; labelled as such).
- Transient-like: seed in exactly 1 of 6 (cosmicrate-like control population; not a static defect).

## Frozen DQ cross-check (measured, per detector; copied verbatim from PR1055)
Per det-exp DQ bit counts for bits 1(DO_NOT_USE),4(JUMP_DET),32,128,2048(HOT),4096(WARM) as present. Static-DQ pixel:
bit set in >=5 of 6 primary exposures (same pixel/detector). Report per detector: static-HOT, static-WARM, static-DNU
counts/fractions; HOT/WARM static-map identity across exposures via Jaccard of E1 vs E6 masks (42 days, 14.5 deg roll apart).
Overlap (per detector and pooled):
  recovery_any = empirical-static pixels with any static bit in {HOT,WARM,DNU} / all empirical-static
  recovery_HOTWARM = same with {HOT,WARM}
  false_rate_HOTWARM = static HOT|WARM pixels not empirical-static / all static HOT|WARM
Cross-tabs by tier reported. No assumption that DQ maps are complete or correct.

## Frozen controls / stability (copied verbatim from PR1055, with the split substitution stated above)
- Inverted persistent >=5/6 count per detector (expect cold pixels, reported as control, not hot).
- Analytic random-persistence expectation: from per-det-exp seed fractions p_i, P(>=5/6 by chance) per pixel x Npix per detector.
- Time split: A=seed>=2/3 in early{E1,E2,E3}, B=seed>=2/3 in late{E4,E5,E6}; report |A|,|B|,|A&B|, overlap fractions.
- Pairwise overlaps: all 15 pairs of the 6 exposures, seed10 set intersection sizes (replaces the prior two-program split).
- Planted proof (first primary det-exp processed, in-memory only): single-pixel spikes at sig 12/20/40 at sky-empty pixels
  and 3x3 PSF-like stamps; report seed recovery/rejection. Planted pixels are in-memory only (never written into census
  outputs; the modified array is discarded after the proof).
- Second-filter subset recovery fraction (above).

## Headline (frozen)
Per-detector empirical static-defect rates (counts and per-1e6-pixel fractions, HOT/WARM tiers) for program 1062, stated
AGAINST the published 1049/1084 per-detector values from PR1055 (quoted from its per_detector.csv; not re-measured), with
inverted control, random expectation, planted-seed recovery, DQ overlap accounting, and the F062 second-filter subset.

## Machine / deliverables
1 computing worker; nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR threads=1 set in shell and at top of scripts before numpy;
load gate: check 1-min load before EACH det-exp launch/download-parse, start only if <27 (outer plan bound: wait at >=40,
never start at >=48 - the <27 gate is stricter and governs); 1 worker only;
range reads only (calio pattern copied into own code dir); frames never written to disk; downloads deleted after use
(nothing is downloaded to disk at all - arrays are in-memory only);
retained: per-det-exp loose-seed npz + DQ static masks per detector + tables + figures (<2 GB; PR1055 retained 79 MB).
Own folders only: code/muse_edfhotpixels, work/muse_edfhotpixels, skydex/muse_edfhotpixels. No git/PR/publishing. No candidate claims.
Draft entry: measurement entry, id roman-edfs-wfi-static-defect-pixel-census, house credit EXACT per brief:
discoverer "@pmcao"; found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".
Staging limits <=95 files/<4MB total/<=500KB per file/<=150KB per image with in-script failure; if-grep-then-exit leftover-path
test proven by planted bad file in scratch dry run; offline validator scripts/check_finding.py --offline exit 0 in scratch
checkout under work/muse_edfhotpixels (never /tmp clones, never shared skydex_repo).
Figures are generated but NOT viewed by the agent (text-only model); verified by file size and numeric tables only;
HANDOFF states this and the coordinator views figures via scp.
