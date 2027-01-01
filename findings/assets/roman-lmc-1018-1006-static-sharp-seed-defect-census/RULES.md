# RULES — muse_lmchotpixels: static-defect (empirical-static sharp-seed) census, LMC programs 1018/1006

Frozen 2026-12-13 BEFORE any program-1018/1006 L2 pixel was counted for
this task. Seen before freezing: AGENTS_COMMON.md; progress.md; the
PR923 deep-fields sharp-pixel census definition and its mirrored
detector (`code/muse_kepcosmic/detect_fast.py`, `code/muse_m13cosmic/`
RULES/detect_fast, PR923 programs 1049/1084 F158); the
muse_lmcpersistence handover/RULES (inventory-level facts about programs
1018/1006 pointings, filters, exposure times only — no pixel value from
that work is used here); and this task's own key-level inventory
(`code/muse_lmchotpixels/01_inventory.py`: L2 key counts and
segment-representative _wcs pointing/time/filter headers only, no pixel
values). Amendments after this file must be dated with reason; pilot
data are excluded from all counts.

## Topic and dedup
Static-defect census of the LMC fields: count detector pixels that are
empirical-static sharp seeds — the same seed-repeat statistic the
hot-pixel cosmic-ray censuses use as an *exclusion* (PR923 deep fields,
and its companions), here measured as the *object* of the census —
per detector, against DQ-flag recovery, with epoch stability for
program 1018. Scope is LMC programs 1018 and 1006 ONLY, as briefed:
(a) vs the hotpix deep-fields census (PR1055/PR923 family, programs
1049/1084 and companions): no deep-field detector-exposure is counted
here and no rate is pooled with them; this entry measures the static
population those censuses exclude, on disjoint LMC data.
(b) vs muse_lmcpersistence (1018/1006 latent/persistence measurement):
that work measures successor-exposure latent flux of catalogue stars;
this work measures detector-coordinate seed-repeat pixels and their DQ
flags. Different statistic, different exposures (mid-series blocks
below, not predecessor/successor pairs), no shared target list.

## Frozen empirical-static sharp-seed definition (mirroring PR923)
Arrays per detector-exposure: L2 roman/data (SCI), roman/err, roman/dq
(4088x4088), fetched by range reads (calio.py, copied from
muse_lmcpersistence), parsed, never retained.
Seed pixel (PR923 definition): valid pixel (finite SCI/ERR, ERR>0,
2 px border excluded), local maximum in 3x3, excN/ERR >= 10, where
neigh_med = median of the 8 neighbours and excN = SCI - neigh_med
(detect_fast.detect_both seed arm, mirrored verbatim).
Empirical-static sharp seed: a pixel that is a seed pixel in at least
3 of the 4 frozen exposures of its (group, detector), in detector
coordinates. Subsets reported: seed in 4/4, seed in exactly 3/4.
No DQ bit plays any part in forming seeds or the static set; DQ is
read afterwards (below). Valid-count denominator per detector-exposure
is recorded.
Control: inverted static seeds — local minima with excN/ERR <= -10
(same maps, sign-flipped, mirrored cuts) seeding in >=3 of 4 — through
the identical repeat logic.
Secondary (context, PR923 verbatim): kept sharp clusters (sig>=12 cuts:
excN/ERR>=12, excB/ERR>=12 vs 128-px block median, neighbour-max ratio
<=0.35, sum3<=1.90, sum5<=2.40, 8-connected clusters size 1-6) per
detector-exposure, and the fraction of their pixels falling on the
group's static set. No cosmic-ray rate headline is claimed.

## Frozen groups / exposure selection (procedural, from key inventory)
Three groups, each 4 consecutive same-filter exposures x all 18
detectors = 72 detector-exposures; 216 total. Every detector is
measured exactly 4 times per group, which the >=3-of-4 rule requires.
- G1018A: program 1018 F146 segment r010180100300 (216 exposures,
  2026-11-17, 66.41188 s), sorted exposure ids indices 106-109:
  r0101801003001001107_0001, _1108, _1109, _1110.
- G1018B: program 1018 F146 segment r010180200100 (648 exposures,
  2026-11-29/30, second epoch 12 days later), sorted indices 106-109:
  r0101802001001001107_0001, _1108, _1109, _1110 (parallel counters to
  epoch A, first 216-exposure block).
- G1006: program 1006 F146 block of visit 1 (segment r010060100100,
  49 F146 exposures, 60.08694 s, 2026-11-09), sorted F146 ids indices
  22-25: r0100601001001007023_0001, _7024, _7025, _7026.
  This is a SINGLE pointing block/visit for program 1006: no second
  epoch is searched for 1006 and no epoch-stability number for 1006 is
  claimed (stated in the entry). Consecutive 1006 scan exposures are
  shifted pointings (muse_lmcpersistence inventory: >60 arcsec steps;
  verified here from the selected exposures' _wcs headers, recorded
  in the tables), so a detector-coordinate repeat in G1006 cannot be
  the same sky source — the discriminant the stare groups lack.
Inventory facts (headers only): 1018 epoch-A wcsinfo ref
(80.49950,-69.50004), epoch-B ref (80.49915,-69.49988) — within ~2
arcsec — so sky sources also land at near-identical detector pixels
in both 1018 epochs (pointing drift within a 4-exposure block is
small); 1018 epoch overlap therefore does NOT by itself separate
detector defects from star cores, and the entry says so. The DQ
overlap and the G1006 shifted-pointing group are the discriminants.
Pilot (excluded from all counts): G1018A index-0 exposure
r0101801003001001001_0001 wfi01, used only for fetch/detect timing
and as the planted-test frame.

## Per-detector counts and DQ recovery (frozen)
Per (group, detector) — the primary table (54 cells):
- n_static_pix (>=3/4), n_static4 (4/4), n_exact3; static clusters
  (8-connected static pixels): count, size median/max.
- DQ on static pixels (pixel-level, across the group's 4 exposures):
  fraction with HOT(2048)|WARM(4096) in >=1 of 4 and in >=3 of 4;
  fraction with DO_NOT_USE(1) in >=3 of 4 and >=1 of 4;
  fraction with JUMP_DET(4) in >=1 of 4. Headline "DQ recovery" =
  HOT/WARM in >=1 of 4 (any-exposure flag), with the >=3-of-4
  (static-flag) fraction beside it.
- Converse: n_HOTWARM_union_pix (HOT/WARM in >=1 of 4) and fraction of
  those that are static seeds; n_DNUSTATIC_pix (DO_NOT_USE in >=3 of
  4) and fraction static. JUMP is not a static flag and gets no
  converse.
- Inverted static count (control), same cell.
- Secondary: kept sharp clusters per detector-exposure (real and
  inverted), fraction of kept-cluster pixels on the static set,
  JUMP_DET (any-pixel and peak) fractions on kept real clusters
  (PR923 definitions) — context only.

## Epoch stability, program 1018 (frozen)
Per detector and pooled over 18 detectors: |A|, |B|, |A∩B|,
Jaccard |A∩B|/|A∪B|, overlap coefficient |A∩B|/min(|A|,|B|), for the
full static sets and separately for the DQ-flagged (HOT/WARM >=1/4)
and unflagged subsets. No pooled cross-program dominance claim;
per-detector scatter is reported. Program 1006: not measured (single
group, stated above).

## Planted validation (frozen, on the excluded pilot frame)
Frame: pilot detector-exposure above (1018A index 0, wfi01), fetched
once. 40 quiet positions per cell (seed 20261213; PR923 placement:
finite, below median+4*ERR, not HOT/WARM in frame DQ, 7x7 finite,
>14 px Manhattan apart). Amplitudes in units of pixel ERR at the
planted pixel. Cells:
- static single pixel: planted at the same pixel in all 4 copies of
  the frame, sig 12 / 20 / 40 -> expected static (>=3/4 by construction
  if detected as seed each time);
- transient single: sig 20 in copy 1 only -> expected NOT static;
- two-of-four single: sig 20 in copies 1-2 -> expected NOT static;
- static Moffat PSF (FWHM 1.7 px) sig 40 in all 4 copies ->
  source-rejection/contamination arm: report seed and static outcome
  (a PSF core seeding repeatedly IS a static seed under the frozen
  definition; this quantifies the star-core contamination channel).
Recovery = planted pixel (single/transient arms) is a seed in the
planted copy/copies and, for static cells, is in the >=3-of-4 set
built from the 4 planted copies. Reported per cell; not folded into
any count.

## Machine / gates (brief, binding)
1 computing worker. Wait while 1-min load >= 40 before starting any
compute step; never start at >= 48 (gated launcher waits until <40,
re-checked per launch; census re-checks before each (group,detector)
unit). nice -n 19 (ionice -c3 where available; absent on macOS,
noted); OMP/OPENBLAS/MKL/NUMEXPR threads=1 in os.environ before
numpy/scipy import and in the shell. Own folders only:
code/muse_lmchotpixels/, work/muse_lmchotpixels/,
skydex/muse_lmchotpixels/. No git/PRs. Other agents' files read-only.
No calibrated file retained; per-(group,detector) static/DQ tables
only.

## Deliverables
Entry draft in skydex/muse_lmchotpixels/<id>/, claim_type measurement,
viewer figure, images.figure set, reproduce.files naming EVERY staged
file, short_description <=120 chars. House credit EXACTLY:
discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".
Staging enforces <=95 files, <4 MB total, <=500 KB/file, <=150 KB/image,
if-form leftover-path grep proven by a planted bad file in a scratch
dry run; offline validator exit 0. Figures viewed. HANDOFF.md.

## Limitations pre-stated
- Static seeds are an empirical repeat statistic, not a physical
  defect catalogue: star cores (1018 stare; G1006 shifted scan
  mitigates), telegraph/hot pixels below seed sig, and any genuinely
  static sky-aligned signal enter/miss by the frozen cuts.
- 1018 epochs share near-identical WCS reference (headers above), so
  epoch overlap mixes detector-static and sky-static pixels; the
  DQ-flagged/unflagged split and G1006 are the stated discriminants,
  and neither is claimed as proof per pixel.
- Only 4 exposures per group (12 of 1609 exposures in the two
  programs); no full-release census.
- F146 only (1006 F146 60.09 s vs 1018 F146 66.41 s — exposure-time
  difference stated wherever the two programs are compared; static
  counts are per-4-exposure repeats, not rates per second).
- Latent-image test n/a (no sky source claimed; detector census).
  Known-object/Skydex position checks n/a (no sky coordinates);
  dedup is by program scope above.
- Seed sig>=10 threshold is PR923's; pixels seeding at sig 8-10 are
  not counted (stated sensitivity limit, not measured here).

## Amendments
- 2026-12-14 (wording/lookup fix, after the first 07_make_entry.py run;
  no sample, cut, seed, static set, or count changed): the first entry
  build printed planted recoveries as "n/a" (the copies column
  0123/01/0 was read by pandas as integers 123/1/0, so the string
  lookup missed — root cause on re-check: DataFrame.shape attribute
  shadowing in the planted lookup, fixed to bracket access) and
  carried pre-results prose stating the wrong
  direction for two measured quantities: HOT/WARM >=1/4 actually
  covers 84-89% of static pixels pooled per group (not a minority),
  and the inverted-static control counts (200,591 / 205,659 / 202,505)
  exceed the real static counts (49,349 / 52,583 / 53,657), not near
  zero. The entry text (claim, caption, Measured, Inferred,
  Limitations) was corrected to the measured values above and the
  planted lookup fixed (dtype=str for copies); 07_make_entry.py was
  rerun on kurn. All tables/summary numbers are unchanged.
