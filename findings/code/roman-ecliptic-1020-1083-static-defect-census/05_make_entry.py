import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import csv, json
OUT="work/muse_ecliptichotpixels"
ID="roman-ecliptic-1020-1083-static-defect-census"
SKY=f"skydex/muse_ecliptichotpixels/{ID}"
os.makedirs(SKY,exist_ok=True)
summ=json.load(open(f"{OUT}/summary.json")); pooled=summ["pooled"]; sel=summ["selected"]
rows=list(csv.DictReader(open(f"{OUT}/per_detector.csv")))
pats=list(csv.DictReader(open(f"{OUT}/epoch_patterns.csv")))
planted=list(csv.DictReader(open(f"{OUT}/planted_summary.csv")))
inv=open(f"{OUT}/inventory.txt").read()
sellines=open(f"{OUT}/selected_exposures.txt").read()
def pl(prog):
    p=pooled[prog]
    return p
a,b=pl("1020"),pl("1083")
def detrange(prog):
    r=[int(x["n_static"]) for x in rows if x["prog"]==prog]
    return min(r),max(r),sorted(r)[9]
a_lo,a_hi,a_med=detrange("1020"); b_lo,b_hi,b_med=detrange("1083")
def trio(prog):
    r=[x for x in rows if x["prog"]==prog]
    return sum(int(x["trio1_n"]) for x in r),sum(int(x["trio2_n"]) for x in r),sum(int(x["trio_overlap"]) for x in r),sum(int(x["trio_union"]) for x in r)
at1,at2,aint,aun=trio("1020"); bt1,bt2,bint,bun=trio("1083")
pj={name:planted[[p["cell"] for p in planted].index(name)] for name in ("static_strong","static_weak","transient","first_trio","moving","psf_static","negative_static")}
patstr={p:sorted([x for x in pats if x["prog"]==p],key=lambda z:-int(z["n"]))[:6] for p in ("1020","1083")}
claim=(f"Empirical-static sharp-seed defect census in 216 Roman L2 detector-exposures of the ecliptic programs 1020 and 1083 "
 f"(6 exposures x 18 detectors per program; DQ-blind seed frozen as in PR1055, static = seed in >=5 of 6 exposures of its detector): "
 f"program 1020 (F062, 306.75962 s, three epoch visits Sep-Nov 2026) has {a[chr(110)+chr(95)+chr(115)+chr(116)+chr(97)+chr(116)+chr(105)+chr(99)]} empirical-static pixels "
 f"(per detector {a_lo} to {a_hi}, median {a_med}), program 1083 (stepped triples, 294.10974 s, 2026-10-08) has {b[chr(110)+chr(95)+chr(115)+chr(116)+chr(97)+chr(116)+chr(105)+chr(99)]} "
 f"(per detector {b_lo} to {b_hi}, median {b_med}). Static-DQ HOT/WARM recovery of empirical-static pixels is {a[chr(114)+chr(101)+chr(99)+chr(95)+chr(104)+chr(119)]:.1%} (1020) and {b[chr(114)+chr(101)+chr(99)+chr(95)+chr(104)+chr(119)]:.1%} (1083). "
 f"RTN-like switching pixels are labelled candidates only ({a[chr(110)+chr(95)+chr(114)+chr(116)+chr(110)]} in 1020, {b[chr(110)+chr(95)+chr(114)+chr(116)+chr(110)]} in 1083), never established defects. No sky source is claimed.")
# tables bundle
tab=[]
tab.append("### RULES.md\n"+open(f"{OUT}/RULES.md").read())
tab.append("### inventory.txt\n"+inv)
tab.append("### selected_exposures.txt\n"+sellines)
tab.append("### summary.json (pooled per program)\n"+json.dumps(pooled,indent=1))
tab.append("### per_detector.csv\n"+open(f"{OUT}/per_detector.csv").read())
tab.append("### epoch_patterns.csv\n"+open(f"{OUT}/epoch_patterns.csv").read())
tab.append("### planted_summary.csv\n"+open(f"{OUT}/planted_summary.csv").read())
tab.append("### census_log.csv (per detector-exposure)\n"+open(f"{OUT}/census_log.csv").read())
open(f"{SKY}/tables.txt","w").write("\n".join(tab)+"\n")

files=[("run_all.sh","Gated pipeline in order (load gate, inventory, planted validation, census, analysis, figures, entry build)"),
("calio.py","Range-read L2 ASDF array reader copied from muse_hotpix (data dq err only, nothing retained)"),
("seedlib.py","PR1055 DQ-blind sharp-seed detector (sig>=5 loose list, sig>=10 headline cuts, inverted arm)"),
("00_inventory.py","Repeat-structure audit from the release key index and wfi01 wcs headers (no pixel values)"),
("02_planted.py","Planted validation on the pilot frame (static transient first-trio moving PSF negative cells)"),
("01_census.py","Census over the 12 frozen exposures by 18 detectors (resumable per detector-exposure, load-gated)"),
("03_analyze.py","Per-detector static counts, DQ recovery, RTN-like candidates, inverted control, trio stability, epoch patterns"),
("04_figs.py","Per-detector and pooled-class figures"),
("05_make_entry.py","This entry and the tables bundle, numbers read from the measured tables")]
repro="\n".join([f"  - path: findings/code/{ID}/{fn}\n    label: {lab}" for fn,lab in files]+[
 f"  - path: findings/assets/{ID}/fig_perdetector.webp\n    label: Empirical-static versus DQ-static pixels per 1e6 valid pixels per detector and program",
 f"  - path: findings/assets/{ID}/fig_classes.webp\n    label: Pooled static classes, sensitivity counts, RTN-like candidates and inverted control per program",
 f"  - path: findings/code/{ID}/tables.txt\n    label: Frozen rules, inventory, selected exposures, summary, per-detector and epoch tables, planted table, census log"])
def esc(s): return str(s).replace(chr(39),chr(39)+chr(39))
entry=f"""---
id: {ID}
name: "Roman ecliptic programs 1020 and 1083 L2: empirical-static sharp-seed defect census by detector, with DQ HOT and WARM recovery"
short_description: "Empirical-static defect census in ecliptic 1020 and 1083 L2 images by detector, against DQ HOT/WARM maps"
claim: '{esc(claim)}'
claim_type: measurement
status: candidate
kind: static-defect-pixel-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_perdetector.webp
    label: "Empirical-static pixels (>=5 of 6 DQ-blind sharp seeds, detector coordinates) per 1e6 valid pixels per detector, with DQ static HOT or WARM (>=5 of 6) pixels as black dots, for program 1020 F062 306 s (left) and program 1083 stepped triples 294 s (right), log scale."
  - src: findings/assets/{ID}/fig_classes.webp
    label: "Pooled per-program empirical-static counts (>=5 of 6), the 6/6 subset, the >=4/6 sensitivity count, RTN-like candidates only, and the inverted-static control, log scale."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector-pixel census; no sky field of view"
  figure: findings/assets/{ID}/fig_perdetector.webp
  figure_caption: "Per-detector empirical-static pixel counts against DQ static HOT/WARM counts in the ecliptic 1020 and 1083 samples. Per-detector tables in the bundle are the primary product; pooled totals hide detector-to-detector scatter."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1020 (ecliptic fields, F062 306.75962 s, visits 01/03/04 in Sep-Nov 2026)
- Roman WFI program 1083 (ecliptic fields, stepped triples 294.10974 s, 2026-10-08)
summary_rows:
- label: "1020 F062 306 s (108 det-exp): empirical-static pixels (>=5/6 sharp seeds)"
  value: "{a['n_static']} pixels ({a['n_ge6']} in 6/6, {a['n_hot_tier']} HOT-tier, {a['n_warm_tier']} WARM-tier)"
  dim: "per detector {a_lo} to {a_hi}, median {a_med}; static-DQ HOT/WARM recovery {a['rec_hw']:.1%}, any-static-DQ recovery {a['rec_any']:.1%}"
- label: "1083 triples 294 s (108 det-exp): empirical-static pixels (>=5/6 sharp seeds)"
  value: "{b['n_static']} pixels ({b['n_ge6']} in 6/6, {b['n_hot_tier']} HOT-tier, {b['n_warm_tier']} WARM-tier)"
  dim: "per detector {b_lo} to {b_hi}, median {b_med}; static-DQ HOT/WARM recovery {b['rec_hw']:.1%}, any-static-DQ recovery {b['rec_any']:.1%}"
- label: "RTN-like switching candidates only (seed 2-4 of 6, loose-sig ratio >=3)"
  value: "{a['n_rtn']} pixels in 1020 and {b['n_rtn']} pixels in 1083"
  dim: "labelled candidates only, not established defects; inverted-static controls {a['n_inv']} and {b['n_inv']} pixels"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning programs 1020 and 1083 (ecliptic fields; L2 calibrated detector images roman/data SCI, roman/err, roman/dq); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, programs 1020 and 1083 (L2 _cal.asdf detector images)
  release: First public commissioning release (bucket listing of 2026-12-09)
reproduce:
  command: "See attached code bundle and run_all.sh (load gate wait at >=40, never start at >=48, 1 worker, nice 19 ionice c3, threads 1). Range reads only; no calibrated frame retained; scripts rebuild the per-detector tables from the public products."
  files:
{repro}
---
## What was measured

This is a detector-pixel census, not a sky-source claim. It mirrors the frozen DQ-blind sharp-seed empirical-static definition of the hotpix deep-fields census (PR1055, roman-wfi-static-defect-pixel-census): a sharp seed is a valid pixel (finite SCI and ERR, ERR>0, 2 px border excluded) that is a 3x3 local maximum with (SCI minus 3x3 median)/ERR >=10, neighbour-max ratio <=0.35 and 3x3 sum ratio <=1.90, with the PR1055 A2 non-finite fill used only for filter arithmetic. No DQ bit plays any part in forming seeds; DQ is read afterwards. An empirical-static pixel seeds in >=5 of the 6 exposures of its (program, detector) at the same detector pixel. Tiers split the static set by median seed significance (>=20 HOT-tier empirical, 10-20 WARM-tier empirical; empirical names only, not DQ bits). RTN-like pixels (seed in 2-4 of 6, loose sig>=5 in 2-4 of 6, loose max/min sig >=3) are labelled candidates only.

Repeat structure was audited first from the release key index and wcs01 headers (00_inventory.py; no pixel values counted before RULES.md froze). Program 1020 has 420 exposures in 140 segments: 70 four-suffix segments at 306.75962 s (pointing pairs stepped 237-290 arcsec between suffix pairs) and 70 two-suffix segments at 120.17387 s. Program 1083 has 240 exposures: 40 three-suffix stepped triples at 294.10974 s (236.7 arcsec steps) plus zero-step stare segments of 24 and 48 exposures, which were not used because same-pixel sky repeats there cannot separate sky from detector. The frozen primary sample is 6 exposures per detector per program, 216 detector-exposures in all: 1020 F062 306 s pairs from visits 01 (2026-09-15), 03 (2026-10-24) and 04 (2026-11-01), taking suffixes 0001 and 0003 of the first F062 segment of each visit (steps 236.7, 290.2 and 290.2 arcsec within pairs, different fields between visits); and 1083 stepped triples in F062 and F158 on 2026-10-08 (same three pointings in both filters, steps 236.7 arcsec). Steps of this size move a sky source by roughly 2000 detector pixels, so a sky core cannot seed at the same detector pixel in >=5 of 6 exposures except through the same-pointing filter pairs in 1083 (which contribute at most 2 of the 6 exposures).

## Per-detector counts and DQ recovery

Program 1020: {a['n_static']} empirical-static pixels pooled over 18 detectors ({a['n_ge6']} in 6/6; {a['n_hot_tier']} HOT-tier, {a['n_warm_tier']} WARM-tier; sensitivity >=4/6 count {a['n_ge4']}; analytic random-persistence expectation {a['rand_exp']:.1f} pixels pooled). Per detector the counts run from {a_lo} to {a_hi} (median {a_med}); the per-detector table is attached and is the product to use for a single-detector number. DQ static HOT bits cover {a['static_hot']} pixels, WARM {a['static_warm']}, DO_NOT_USE {a['static_dnu']} (bit in >=5 of 6). Recovery: {a['rec_hw']:.1%} of empirical-static pixels carry a static HOT or WARM bit, {a['rec_any']:.1%} carry any static bit among HOT/WARM/DO_NOT_USE; conversely {a['false_hw']:.1%} of static HOT|WARM pixels are not empirical-static at the frozen sharp-seed definition (definition-relative, not a statement that DQ is wrong).

Program 1083: {b['n_static']} empirical-static pixels pooled ({b['n_ge6']} in 6/6; {b['n_hot_tier']} HOT-tier, {b['n_warm_tier']} WARM-tier; sensitivity >=4/6 count {b['n_ge4']}; random expectation {b['rand_exp']:.1f}). Per detector {b_lo} to {b_hi} (median {b_med}). DQ static HOT {b['static_hot']}, WARM {b['static_warm']}, DO_NOT_USE {b['static_dnu']}. Recovery HOT/WARM static {b['rec_hw']:.1%}, any-static {b['rec_any']:.1%}, false rate {b['false_hw']:.1%}.

The inverted-image control through the identical repeat logic gives {a['n_inv']} inverted-static pixels in 1020 and {b['n_inv']} in 1083 (cold/low pixels, reported as control, not hot defects). Read the real static counts beside these controls and beside the random-persistence expectations in the table.

## Comparison with PR1055 (labelled, not pooled)

PR1055 reported 6,045 pixels seed-positive in >=5 of 6 exposures across deep fields 1084 F158 294 s (3 dates) and 1049 F158 60 s (3 dates), 4,293 HOT-tier and 1,752 WARM-tier, with static-DQ HOT/WARM recovery 94.3% (any static bit 99.9%) and 99.6% of static DQ HOT/WARM pixels not empirical-static. Those numbers use >=5-of-6 persistence as here, on F158 deep-field exposures; they are quoted only as the published reference. No count or rate in this entry is pooled with PR1055, PR1410 (1087), PR1426 (1054) or PR1458 (1018/1006).

## Epoch and split stability

1020 position-trio split (seed >=2/3 in suffix-0001 exposures of the three visits versus >=2/3 in suffix-0003 exposures): {at1} versus {at2} pixels pooled, overlap {aint}, Jaccard {aint/aun if aun else 0:.3f}. 1083 filter-trio split (F062 >=2/3 versus F158 >=2/3): {bt1} versus {bt2}, overlap {bint}, Jaccard {bint/bun if bun else 0:.3f}. Epoch-pattern counts for pixels seeding in >=2 exposures are in the attached epoch_patterns table (1020 patterns by visit counts, 1083 by filter counts); the largest patterns are listed in the bundle summary. For empirical-static pixels (k>=5) cross-epoch presence is automatic, so the informative stability numbers are 6/6 versus exactly-5/6 and the trio overlaps above. RTN-like candidates ({a['n_rtn']} in 1020, {b['n_rtn']} in 1083) are labelled candidates only (3105 of the 1083 candidates are on detector 04, where the F062 trio set is far larger than the F158 trio set, a concentration reported without further interpretation): six sparse epochs cannot prove random-telegraph behaviour, and no individual candidate is claimed as a defect.

## Planted validation

On copies of the pilot frame (first 1020 exposure, wfi01), 40 quiet positions per cell: static_strong (sig 30 in all 6 copies) per-copy seeds {pj['static_strong']['per_copy']}, static {pj['static_strong']['n_static_ge5']}/40; static_weak (sig 12) per-copy {pj['static_weak']['per_copy']}, static {pj['static_weak']['n_static_ge5']}/40; transient (sig 30, copy 0 only) per-copy {pj['transient']['per_copy']}, static {pj['transient']['n_static_ge5']}/40; first_trio (sig 30, copies 0-2) per-copy {pj['first_trio']['per_copy']}, static {pj['first_trio']['n_static_ge5']}/40; moving (sig 30, shifted 5,5 px per copy) per-copy at the shifted pixel {pj['moving']['per_copy']}, static at the nominal pixel {pj['moving']['n_static_ge5']}/40; psf_static (Moffat FWHM 1.7 px, peak sig 30, all copies) centre-seed per-copy {pj['psf_static']['per_copy']}, static {pj['psf_static']['n_static_ge5']}/40; negative_static (-30) inverted-static {pj['negative_static']['n_static_ge5']}/40 with per-copy inverted seeds {pj['negative_static']['per_copy']}. Planted recovery is reported separately and is not folded into any census count. The PSF arm bounds the same-pixel star-core channel under the sharp cuts: a PSF core that seeds repeatedly at one detector pixel would enter the static set, and the measured arm shows whether it does under these cuts.

## Limitations and what was not checked

Only 12 exposures are measured (6 per detector per program) of 660 ecliptic exposures in the release; 1020 is F062 at 306 s and 1083 is the stepped triples only (120 s pairs, other filters and the 1083 stare segments are not measured). Empirical-static is a repeat statistic under frozen cuts, not a physical defect catalogue: pixels seeding below sig 10, broad warm pixels without a sharp neighbour excess, and defects present in fewer than 5 of 6 exposures are missed by construction, and the WARM tier is threshold-sensitive. The latent-image test is not applicable (no sky source is claimed) and no external catalogue position check applies to detector coordinates. Sub-threshold telegraph behaviour, other filters, and any time evolution beyond the sampled epochs were not checked.

## Attachments

run_all.sh lists every step in order. calio.py is the range-read L2 reader. seedlib.py is the frozen PR1055 sharp-seed detector. 00_inventory.py is the repeat-structure audit. 02_planted.py is the planted validation. 01_census.py is the gated census. 03_analyze.py builds per-detector tables, DQ confusion counts, stability splits and candidate counts. 04_figs.py makes the figures. 05_make_entry.py regenerates this entry and tables.txt. tables.txt bundles the frozen rules, inventory, selected exposures, summary, per-detector table, epoch patterns, planted table and per-detector-exposure census log; bulky per-pixel lists are rebuilt by 01_census.py and 03_analyze.py and are not attached.
"""
open(f"{SKY}/{ID}.md","w").write(entry)
print("ENTRY DONE",ID)
print(claim[:200])
