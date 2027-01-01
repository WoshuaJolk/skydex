# muse_1061hotpixels RULES - FROZEN 2026-12-13 (kurn clock) BEFORE any program-1061 L2 pixel counting for this task
Amendments after this file must be dated with reason and what had been seen.
Pilot/planted substrates are excluded from census counts. No git/PRs by this agent.

## Seen before freezing
AGENTS_COMMON.md (kurn version incl. 2026-12-12/13 additions), progress-muse.md tail,
PLAN_BACKGROUND.md. Dedup read: hotpix PR1055 entry (skydex/muse_hotpix/
roman-wfi-static-defect-pixel-census: deep fields 1049/1084 F158, 6 exposures per
detector over 3 dates, empirical-static >=5/6), muse_kephotpix RULES/HANDOFF/entry
(program 1087 F146, 4 exposures = 2 epochs x 2, empirical-static >=3/4, RTN-like
candidates for (2,0)/(0,2) epoch patterns), muse_1061cosmic RULES (1061 structure,
seed definition, within-visit pair exclusion unions), muse_1061persistence
inventory. Repeat audit (00_audit.py -> work/muse_1061hotpixels/audit.txt/json):
headers/index only, NO cal pixel values counted. Gate for this agent (brief):
1 worker, wait while 1-min load >=40, never start at >=48, nice -n 19 ionice -c3,
OMP/OPENBLAS/MKL/NUMEXPR threads=1 in os.environ before numpy import and in shell.

## Topic and dedup
Static-defect (hot/warm pixel) census, program 1061 (Abell 3128 field) ONLY.
Mirrors the frozen DQ-blind sharp-seed empirical-static method of PR1055 and
muse_kephotpix, adapted to 1061 single-visit structure (below). No pooled
count/rate with PR1055 (1049/1084 deep fields), muse_kephotpix (1087), or the
bulge/LMC hotpixel siblings (other programs) is a headline; a labelled
comparison quoting published PR1055/kephotpix entry numbers is allowed.
Measurement entry. No sky source is claimed; latent-image test N/A.

## Repeat audit (frozen basis of the definition; audit.txt for detail)
Program 1061: one visit per imaging filter, imaging span MJD 61339.877-61340.159
= 0.282 d. Filters F213 (18 exps, 192.91069 s), F062 (36, 224.53539 s),
F106 (18, 192.91069 s), F158 (18, 192.91069 s), F146 (18, 151.79858 s); GRISM
exposures excluded by filter name (spectral traces; not this measurement).
Bucket keys.tsv: 324 cal files per 18-exp filter, 648 for F062 (18 detectors x exps).
Per filter the mosaic is 9 pointings x 2 consecutive exposures (F062: 9 x 4).
- Within-pointing consecutive target shift: 0.085-0.103 arcsec (median 0.089),
  ~0.8-0.9 px at nominal 0.11 arcsec/px. A sky source stays within ~1 px:
  same-pointing repeats are sky-confounded and are NOT used as repeats here.
- Between-pointing target shift: 205.1-205.3 arcsec, ~1865 px. Distinct mosaic
  pointings are independent sky for a detector pixel.
- Cross-filter: the same 9 mosaic pointing positions recur in every filter
  (group centroids match F158 groups at 0.00-0.03 arcsec). Same-pointing
  cross-filter repeats are therefore also sky-confounded (~same detector pixel).
  Only DISTINCT pointings count as independent repeats, within or across filters.
- WCS subset (F158 first 3 exps, wfi01/09/18): roll_ref per detector stable
  (same-detector changes ~0.02 deg between pointings); targets match the index.
Consequence (stated plainly): there is NO multi-date/multi-epoch repeat sample
in 1061 imaging (one visit per filter, 0.282 d). The defensible empirical-static
sample is detector-coordinate repeats across DISTINCT mosaic pointings inside
that single visit. Any claim needing epoch separation (e.g. kephotpix RTN-like
(2,0)/(0,2) epoch-flip candidates) is NOT made here; no such class exists in
this design.

## Frozen sample (procedural; chosen from audit group structure, no pixels seen)
Mosaic pointing groups (0-based, in filter sequence) 0, 3, 5, 8; the FIRST
exposure of each selected group in each imaging filter:
- F213: r0106101001001003001_0001, _0007, _0011, _0017
- F062: r0106101001001004001_0001, _0013, _0021, _0033
- F106: r0106101001001005001_0001, _0007, _0011, _0017
- F158: r0106101001001006001_0001, _0007, _0011, _0017
- F146: r0106101001001007001_0001, _0007, _0011, _0017
Total 20 exposures x 18 detectors = 360 detector-exposures. Per (filter,detector)
exactly 4 exposures at 4 distinct pointings; pooled per detector 20 exposures
(5 filters x 4 pointings). 00_inventory.py regenerates this list from
data/index/exposures_1061.csv and writes main_sample.csv; it does not choose
survivors. The remaining 88 imaging exposures (other reps/pointings) are not
searched and no full-programme count is claimed.

## Frozen DQ-blind sharp-seed definition (mirrors PR923/PR1055/kephotpix seedlib)
Arrays per _cal.asdf: roman/data (SCI), roman/err, roman/dq, 4088x4088.
Valid pixel: finite SCI and ERR, ERR>0, interior (2 px border excluded).
NO DQ bit at seed selection (DQ read afterwards). neigh_med = median of 8
neighbours; excN = SCI - neigh_med. Seed: 3x3 local maximum AND
excN/ERR >= 10 (sigN recorded). Inverted control: local minimum AND
excN/ERR <= -10, same code (seedlib.seeds, copied verbatim from
code/muse_kephotpix/seedlib.py with provenance note).

## Frozen empirical-static classes
PRIMARY per (filter, detector): k = # of the filter's 4 sampled exposures
(4 distinct pointings) in which the pixel seeds. EMPIRICAL STATIC: k >= 3.
stable4 k==4, stable3 k==3. Tiers by median sigN over seeded exposures:
strong >= 20, weak 10-20 (empirical tier names only, NOT the DQ bits).
SECONDARY pooled per detector (derived from same chunks, no extra data):
pixel seeds in >= 3 of the 20 pooled exposures spanning >= 3 DISTINCT mosaic
pointings AND >= 2 filters ("cross-filter distinct-pointing repeat").
Also reported per detector: static in >=1 filter (union of primary sets),
static in >=2 filters, pooled-repeat-only pixels, and the per-filter counts.
The pooled class is secondary because filters/exposure times differ; no pooled
rate is a headline above the per-(filter,detector) table.
INVERTED control: inverted seed k_inv >= 3 per (filter,detector), and the
pooled inverted analogue of the secondary class, identical logic.

## DQ recovery (frozen, after blind selection)
Bits HOT=2048, WARM=4096, DO_NOT_USE=1. Per (filter,detector) over its 4 exps:
hotcnt/warmcnt/dnucnt; recovery_any >=1/4, recovery_majority >=3/4. Per detector
pooled over 20 exps for the secondary class: any >=1/20 (also >=3/20 reported).
Tables per (filter,detector) and pooled: N_static, & HOT_any, & WARM_any,
& (HOT|WARM)_any, & neither, & HOT_majority, & WARM_majority; DQ-side recall:
N_HOTunion/N_WARMunion and fraction also empirical-static (both directions).

## Counts/rates (frozen)
Primary product: per-(filter,detector) counts (90 cells) of empirical-static,
stable4/stable3, strong/weak, DQ-recovered/neither; per-filter totals and
per-detector totals are sums shown with the cell table, not pooled headlines
across heterogeneous detectors/filters. Secondary rate: per 10^6 valid pixels
(valid = interior finite pixels, median per cell over 4 exposures).

## Planted validation (frozen; wfi01, F158 sampled 4 frames, 40 positions/cell)
Positions quiet in ALL 4 baseline F158 wfi01 frames (finite, < median+4*ERR,
no HOT/WARM DQ bit in any, not a baseline seed), >14 px apart. Cells (units of
that pixel ERR in that exposure):
- static_strong: +30 single pixel, same pixel, all 4 sampled exposures.
- static_weak: +12 single pixel, same pixel, all 4.
- single_pointing_only: +30 same pixel, FIRST sampled exposure only (expect
  seeds 1/4 there, static 0/40; the 1061 analogue of kep epochA_only).
- moving: +30, pixel shifted (+5,+5) px per exposure (expect static 0/40 at
  nominal pixel).
- psf_static: Moffat FWHM 1.7 px, peak sig 30, same pixel all 4 (contamination
  channel for sky cores repeating at one detector pixel; outcome reported as
  measured, as in kephotpix).
- negative_static: -30 same pixel all 4 (expect inverted-static only).
Recovery = planted position is a seed in stated exposures; static = primary
k>=3 in F158/wfi01 sense. Planted counts never enter census counts.

## Controls and pre-stated limitations
- Inverted-static per cell is the symmetric-noise control.
- Moving and single-pointing planted arms bound sky/one-off leakage; psf_static
  bounds the star-core channel (a sky core repeating at the same detector pixel
  across distinct pointings would need chance alignment ~1865 px apart; the
  PSF arm measures what happens if it does seed repeatedly).
- Single visit per filter (0.282 d): stability is detector repeatability across
  mosaic pointings within hours, NOT long-term/epoch stability. Defects that
  appear/disappear between visits, RTN epoch-flips, and slow drift are invisible
  by construction. No RTN-like class is claimed.
- Only 4 of 9 pointings and 1 rep per (filter,pointing) searched (20 of 108
  imaging exposures); F062's extra reps and all GRISM frames unused.
- Seed floor sigN>=10: weak tier threshold-sensitive; broadband warm pixels
  without sharp neighbour excess missed by construction (as PR1055/kephotpix).
- Exposure times differ by filter (151.8-224.5 s); sigN is ERR-normalised per
  exposure, but a fixed-flux defect seeds more easily in longer exposures;
  per-filter tables are the product, cross-filter pooling secondary only.
- Abell 3128 field is crowded; no per-pixel sky veto (frozen DQ-blind design),
  bounded by inverted/planted controls above.
- Latent-image test N/A (no sky source claimed). Skydex position matching N/A
  (detector coordinates); dedup vs PR1055/kephotpix is by program scope.

## Deliverables / staging limits
Scripts code/muse_1061hotpixels/ (00_audit, 00_inventory, 07_planted, seedlib,
11_census, 12_analyze, 15_figs, 16_make_entry, run_all.sh); outputs
work/muse_1061hotpixels/ (audit, RULES, main_sample, chunks rebuilt by scripts,
per-cell/per-detector csvs, headline.json, planted.csv, figs viewed, HANDOFF).
Skydex draft skydex/muse_1061hotpixels/roman-1061-static-defect-census/ with
claim:, reproduce: naming EVERY staged file, images.figure under viewer figure,
batch_count 90 (filter-detector cells) if used, short_description <=120 chars.
Staging: <=95 files, <4 MB total, <=500 KB/file, <=150 KB/image (script fails
otherwise); leftover-path if-grep test proven with a planted bad file in a
scratch dry run; offline validator exit 0 in scratch checkout. House credit
EXACTLY: discoverer "@pmcao"; found_by "@pmcao, with Muse Ember 1.1 (AI agent)"; measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the
public products".

## Amendment 2026-12-14 (after counting; wording/interpretation only, no threshold or sample change)
The inverted-static arm exceeds the real empirical-static counts in every filter
(per-filter inverted cell-sums 193024-229221 against real 22976-35824; pooled
inverted analogue 276340 against pooled real 37069). Unlike PR1055/kephotpix,
the inverted arm therefore does not serve as a symmetric-noise bound in program
1061, and no net real-minus-inverted defect rate is presented. The inverted
counts are reported as measured persistent negative-seed features. The real
static interpretation rests on distinct-pointing repeats, DQ HOT|WARM recovery
(93.6-97.2% any-of-4 per filter), and the planted arms. Frozen seed, sample,
classes, tiers and DQ definitions are unchanged.
