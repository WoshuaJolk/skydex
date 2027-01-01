---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1055-m13-static-defect-census
name: "Roman program 1055 (M13 stare) L2: empirical-static hot/warm pixel census in F146"
short_description: "Empirical-static hot/warm pixel census in program 1055 M13 F146 stare images"
claim: 'Empirical-static sharp-seed defect census in 216 Roman L2 detector-exposures of program 1055 (M13 stare, F146, 66.41188 s; 12 exposures x 18 detectors, two dates 2026-10-02 and 2026-11-04, DQ-blind PR1055 sharp seed): 35136 pixels are Tier-X empirical-static (sig>=10 sharp seed in >=3 of 6 exposures in EACH date, detector coordinates; per detector 384 to 6669, median 1514; 33686 at >=5/6 in each date and 32397 in 6/6 in both), of which 34792 (99.0%) carry a DQ HOT or WARM bit in >=1 of 12 exposures and 344 carry neither; analytic random-repeat expectation 1.46e-10 pixels pooled, and an inverted Tier-X count of 165234 pixels (cold/low static population, reported separately as in PR1055, not subtracted). 44483 single-date pixels are labelled RTN-like candidates only, not established defects.'
claim_type: measurement
status: candidate
kind: static-defect-pixel-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: data-plot
images:
  cutout: null
  cutouts:
  - src: findings/assets/roman-1055-m13-static-defect-census/per_detector.webp
    label: "Per-detector counts in program 1055 M13 F146 (12 exposures per detector, two dates): DQ-blind Tier-X empirical-static pixels (sharp seed in >=3 of 6 exposures in each date, detector coordinates) beside the DQ HOT union and DQ WARM union (>=1 of 12 exposures). Log scale. The per-detector table, not a pooled total, is the primary product."
  - src: findings/assets/roman-1055-m13-static-defect-census/tiers_stability.webp
    label: "Tier grades per detector: Tier X, Tier X5 (>=5/6 in each date), FULL (6/6 in both dates), RTN-pattern candidates only (persistent in one date, absent in the other), and the inverted Tier-X control. Log scale."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector-pixel census; no sky field of view"
  figure: findings/assets/roman-1055-m13-static-defect-census/per_detector.webp
  figure_caption: "Tier-X empirical-static pixel counts against DQ HOT/WARM unions per WFI detector in the 12-exposure program 1055 M13 F146 sample. DQ recovery fractions per detector are in the attached tables."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1055 M13 F146 static-defect census
summary_rows:
- label: "1055 F146 (216 det-exp): Tier-X empirical-static pixels (>=3/6 sharp seeds in each date)"
  value: "35136 pixels (33686 at >=5/6 each date, 32397 in 6/6 both dates)"
  dim: "per detector 384 to 6669, median 1514; strong tier (median seed sig>=20) 22467, weak tier 12669"
- label: "DQ HOT/WARM recovery of Tier-X pixels"
  value: "34792 of 35136 (99.0%) HOT|WARM in >=1/12"
  dim: "HOT any 34445, WARM any 347, neither 344; cross-date HOT|WARM 34792, static12 (>=10/12) 34781"
- label: "RTN-like candidates only (persistent in one date, absent in the other)"
  value: "44483 candidate pixels"
  dim: "labelled candidates only, not established defects; frozen amplitude subset (loose sig ratio>=3) 189 pixels"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1055 (M13 stare, F146; L2 calibrated detector images roman/data SCI, roman/err, roman/dq); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1055 (L2 _cal.asdf detector images)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "1055 M13 F146 Tier-X pixels: 35136 total, 99.0% DQ HOT/WARM recovered"
  plot:
    mode: scatter
    x_label: WFI detector number
    y_label: Tier-X empirical-static pixels
    series: [{"label":"1055 M13 F146 Tier-X","points":[[1, 3057],[2, 1102],[3, 1766],[4, 6669],[5, 2540],[6, 1156],[7, 4726],[8, 1607],[9, 996],[10, 2133],[11, 1836],[12, 384],[13, 1748],[14, 1420],[15, 1095],[16, 1329],[17, 593],[18, 979]]}]
reproduce:
  command: "See attached code bundle and run_all.sh. Inventory re-lists the public 1055 L2 bucket and confirms the 12 frozen exposures from wcs headers; planted validation and census fetch each _cal.asdf by ASDF range reads (full-download fallback inside the reader, nothing retained), gate on machine load (wait at >=40, never start at >=48), 1 worker, and rebuild the per-detector npz tables, which are not attached because the scripts rebuild them from the public products."
  files:
  - path: findings/code/roman-1055-m13-static-defect-census/run_all.sh
    label: attached file run_all.sh
  - path: findings/code/roman-1055-m13-static-defect-census/RULES.md
    label: attached file RULES.md
  - path: findings/code/roman-1055-m13-static-defect-census/seedlib.py
    label: attached file seedlib.py
  - path: findings/code/roman-1055-m13-static-defect-census/calio.py
    label: attached file calio.py
  - path: findings/code/roman-1055-m13-static-defect-census/gate.py
    label: attached file gate.py
  - path: findings/code/roman-1055-m13-static-defect-census/00_inventory.py
    label: attached file 00_inventory.py
  - path: findings/code/roman-1055-m13-static-defect-census/07_planted.py
    label: attached file 07_planted.py
  - path: findings/code/roman-1055-m13-static-defect-census/11_census.py
    label: attached file 11_census.py
  - path: findings/code/roman-1055-m13-static-defect-census/12_analyze.py
    label: attached file 12_analyze.py
  - path: findings/code/roman-1055-m13-static-defect-census/15_figs.py
    label: attached file 15_figs.py
  - path: findings/code/roman-1055-m13-static-defect-census/16_make_entry.py
    label: attached file 16_make_entry.py
  - path: findings/code/roman-1055-m13-static-defect-census/tables.txt
    label: attached tables bundle (headline, per-detector, planted, inventory and main-sample tables)
---

## What was measured

This entry is a detector-pixel census, not a sky-source claim. It mirrors the frozen DQ-blind sharp-seed empirical-static definition of the hotpix deep-fields census (PR1055) and applies it only to program 1055 (M13 stare), F146, 66.41188 s. A seed pixel is a valid pixel (finite SCI and ERR, ERR>0, 2 px border excluded) that is a 3x3 local maximum with (SCI - 3x3 median)/ERR >= 10, neighbour-max ratio <= 0.35, and 3x3-sum ratio <= 1.90 (the PR1055 morphology cuts, with the PR1055 NaN-fill fix for filter arithmetic only). No DQ bit plays any part in forming seeds or the static set; DQ is read afterwards.

The rich stare repeats (12 exposures per detector) use the frozen >=3-of-N tiering in RULES.md (2026-12-14, written before any 1055 pixel was counted): Tier X (headline) requires >=3 of 6 sharp seeds in EACH of the two dates; Tier X5 requires >=5 of 6 in each date (the PR1055 >=5/6 proportion, applied per date); FULL requires 6/6 in both. Amplitude tiers split Tier X by median seed significance (strong >=20, weak 10-20; empirical tier names, not DQ bits). Pixels persistent in one date and absent in the other are RTN-like candidates only.

Scope: 12 exposures x 18 detectors = 216 detector-exposures. Date 0 (2026-10-02): r0105501001001009001_0001 to _0006. Date 1 (2026-11-04): r0105502001001011001_0088 to _0091 and r0105502001001012001_0001/_0002. Within a date the pointing is a stare (wfi01 reference repeats to <0.1 arcsec); between dates the reference shifts about 0.35 deg and the roll changes from 239.001 to 206.215 deg. A sky source therefore does not stay at one detector pixel across dates, while a detector defect does: cross-date persistence, not within-date repetition alone, is the headline discriminant. Program 1055 contains 1448 staring F146 exposures in the release; this census searched 12 of them (the subsample frozen by the sibling M13 cosmic-ray census) and claims no full-stare count.

## Per-detector Tier-X counts, DQ recovery and controls

Pooled over 18 detectors: 35136 Tier-X pixels (33686 Tier X5, 32397 FULL), of which 22467 are strong tier and 12669 weak tier. Per detector the counts run from detector 12 at 384 to detector 04 at 6669 (median 1514 per detector; full table attached). Single-date persistent sets are larger: 44488 pixels seed >=3/6 on date 0 and 71706 on date 1, with Tier X their intersection (pooled Jaccard 0.433); pooled sensitivities are >=6/12: 64499, >=9/12: 34902, >=10/12: 34293, 12/12: 32397. The inverted-image arm through the identical Tier-X logic gives 165234 pixels, far more than the real Tier-X count. That asymmetry is expected and was also seen in PR1055 (64,227 inverted-persistent against 6,045 real): the inverted arm counts static cold/low pixels, a different and larger detector population, so it is reported separately and never subtracted. The chance-repeat control is instead the analytic Poisson-binomial expectation from the per-exposure seed10 fractions, 1.46e-10 pixels pooled: under independent per-exposure seeding, essentially no pixel would reach Tier X by chance.

DQ recovery (HOT bit 2048, WARM bit 4096, read after blind selection): 34792 of 35136 Tier-X pixels (99.0%) carry HOT or WARM in at least 1 of 12 exposures (HOT any 34445, WARM any 347); 344 carry neither. At cross-date level (HOT|WARM in >=1 exposure of each date): 34792 (99.0%); at the PR1055-static analogue level (a bit in >=10/12 exposures): 34781 (99.0%), and >=5/6 in each date: 34776. By amplitude tier, HOT|WARM any-level recovery is 22161 of 22467 strong-tier and 12631 of 12669 weak-tier pixels. Conversely, of the 1473867 pixels ever flagged HOT|WARM in their detector's 12 exposures, 34792 (2.4%) are Tier X; of the 1471518 pixels statically HOT|WARM (>=10/12), 34781 (2.4%) are Tier X. Both confusion directions are in the attached per-detector table. As in PR1055, most DQ HOT/WARM pixels are not sharp sig>=10 isolated excesses under this definition; that converse fraction is definition-relative and is stated, not hidden.

## Comparison with PR1055 and PR1410 (labelled, not pooled)

PR1055 (roman-wfi-static-defect-pixel-census, deep fields 1084 F158 294 s x3 dates + 1049 F158 60 s x3 dates, 108 detector-exposures, 6 exposures per detector) reported in its published claim: 6,045 pixels seed-positive in >=5 of 6 exposures (4,293 HOT-tier median sig>=20, 1,752 WARM-tier sig 10-20), 0.002% of detector pixels; DQ static HOT/WARM recovery 94.3% (any HOT/WARM/DNU static 99.9%), and 99.6% of static DQ HOT/WARM pixels not empirical-static at sig>=10. PR1410 (1087 Kepler tile F146 28 s, 4 exposures) reported 33,375 pixels seeding in >=3 of 4 exposures, 98.8% DQ HOT/WARM recovered. Those numbers use different programs, filters, exposure times, repeat bases and DQ-static definitions; they are quoted only as published references. The present entry uses the proportionate >=3-of-6-in-each-date Tier-X rule on a disjoint program (1055 M13 F146 66.41188 s, two stare dates 33 days apart) and claims no pooled rate or count with PR1055, PR1410, or any sibling hot-pixel census (LMC and bulge siblings measure their own programs).

## Date stability and RTN-like candidates

Tier X by construction is present in both dates; the stability product is its grade split: 32397 pixels seed 6/6 in both dates, 33686 seed >=5/6 in both, and the remainder of Tier X seed 3-4/6 in at least one date (per-detector table). The single-date sets (44488 and 71706, pooled Jaccard 0.433) show how much of the within-date persistence does not survive the pointing/roll change - the expected behaviour for star cores and flat features inside a stare, and the reason single-date persistence is not the headline. Pixels persistent (>=3/6) in exactly one date and absent (0/6) in the other total 44483; the frozen PR1055-amplitude subset (loose sig>=5 max/min ratio >=3 in the active date) is 189. The pattern count is concentrated in one detector: detector 14 contributes 24884 RTN-pattern pixels (56% of the pooled pattern count; see the per-detector table, where its date-1 seed counts are an order of magnitude above its date-0 counts, as expected when the cluster core falls on that detector in one visit's pointing/roll). That concentration is itself evidence that most RTN-pattern pixels are single-date sky/core repeats, not telegraph-noise defects. Both are labelled RTN-like candidates only: with a stare within each date, a single-date pattern can also be a sky/flat feature that moved in detector coordinates between dates, and no individual candidate is claimed as a telegraph-noise defect. Candidate coordinates and DQ counts are rebuilt by 12_analyze.py and are not attached as a row dump.

## Planted validation

On wfi01 real frames (all 12 exposures, 40 quiet positions per cell chosen seed-free and HOT/WARM-free in every baseline frame): static_strong: TierX 40/40, RTN-pattern 0/40; static_weak: TierX 40/40, RTN-pattern 0/40; transient: TierX 0/40, RTN-pattern 0/40; epoch0_only: TierX 0/40, RTN-pattern 40/40; moving: TierX 0/40, RTN-pattern 0/40; psf_static: TierX 1/40, RTN-pattern 2/40; negative_static: TierX 0/40, RTN-pattern 0/40. In words: a static single pixel at sig 30 is Tier-X 40/40 and at sig 12 Tier-X 40/40 (the seed floor is sig 10, so the weak tier is threshold-sensitive by construction); a sig-30 pixel planted in one exposure only is Tier-X 0/40 (transient arm, as designed); a pixel planted only in the six date-0 exposures is RTN-pattern 40/40 and Tier-X 0/40; a pixel moving (+3,+3) px per exposure is Tier-X at its nominal pixel 0/40; a static Moffat PSF (FWHM 1.7 px, peak sig 30) is sharp-seed Tier-X 1/40 (the star-core contamination channel under the PR1055 morphology cuts, reported as measured); negative static pixels appear in the inverted arm only (inverted Tier-X 39/40). Planted recovery is reported separately and is not folded into any census count.

## Limitations and what was not done

- Empirical-static is a repeat statistic under frozen cuts, not a physical defect catalogue. Pixels seeding below sig 10, broadband warm pixels without a sharp neighbour excess, and defects present in only one date are missed by the Tier-X headline by construction; the weak tier is the threshold-sensitive part of the count.
- Crowding: M13 is a dense cluster field and each date is a stare, so a bright star core repeats at one detector pixel within a date. The PR1055 sharp morphology cuts and the cross-date Tier-X requirement are the frozen protections; no per-pixel sky veto was applied, by the frozen DQ-blind design. Residual leakage can enter single-date sets (hence RTN-pattern candidates only; detector 14 alone contributes 56% of the pattern count) and, rarely, Tier X by chance cross-date alignment; the planted PSF arm bounds the star-core channel, but neither control eliminates leakage pixel-by-pixel. The inverted arm does not bound the hot population: its 165234 Tier-X pixels are the static cold/low population (cf. PR1055), reported separately.
- Only 12 of 1448 staring F146 exposures (two dates), one filter and exposure time (66.41188 s). No full-stare or full-release rate is claimed, and no count is pooled with PR1055 (deep fields), PR1410 (Kepler tile), or the LMC/bulge sibling censuses.
- The latent-image (persistence) test for single-date sky sources is not applicable: no sky source is claimed. Skydex position matching and known-object checks are likewise not applicable to detector coordinates; deduplication against PR1055/PR1410 and the running LMC/bulge siblings is by program scope as stated above.
- Not checked: behaviour in the remaining 1436 staring exposures or the mosaic/other-filter 1055 exposures, any time evolution beyond the two dates, sub-threshold (sig<10) telegraph behaviour, and per-candidate pixel-by-pixel follow-up of RTN-like candidates beyond the frozen pattern, amplitude-ratio and DQ counts.

## Attachments

run_all.sh lists every step in order. seedlib.py is the frozen PR1055 DQ-blind sharp-seed detector (real loose list; inverted arm is the same code on -SCI in the census). calio.py is the ASDF range reader copied from muse_hotpix. gate.py is the load gate (wait at >=40, never start at >=48). 00_inventory.py re-lists the public bucket and confirms the frozen sample from wcs headers. 07_planted.py is the injection test (static/transient/moving/PSF/negative arms). 11_census.py fetches L2 arrays by range reads, gates on load, and writes per-detector-exposure seed/DQ-bit tables. 12_analyze.py builds the Tier-X/X5/FULL sets, amplitude tiers, DQ confusion counts, date-stability sets and RTN-candidate lists. 15_figs.py makes the figures. 16_make_entry.py regenerates this entry and tables.txt from the csv/json products. tables.txt bundles the headline, per-detector, planted, inventory and main-sample tables with ### headers; bulky per-pixel row dumps (Tier-X pixels, RTN candidates) are rebuilt by 12_analyze.py and are not attached.
