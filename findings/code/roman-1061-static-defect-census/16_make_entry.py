import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import json
import pandas as pd

ID = "roman-1061-static-defect-census"
OUT = "skydex/muse_1061hotpixels/" + ID
os.makedirs(OUT, exist_ok=True)
W = "work/muse_1061hotpixels"
hl = json.load(open(W + "/headline.json"))
cell = pd.read_csv(W + "/per_cell.csv")
pool = pd.read_csv(W + "/per_detector_pooled.csv")
planted = pd.read_csv(W + "/planted.csv")
FILTS = ["F213", "F062", "F106", "F158", "F146"]
EXPT = {"F213": "192.91069 s", "F062": "224.53539 s", "F106": "192.91069 s", "F158": "192.91069 s", "F146": "151.79858 s"}

def fmt(n):
    return format(int(n), ",")

def pl(cellname):
    return planted[planted.cell == cellname].iloc[0]

parts = []
def add(name, path):
    parts.append("### " + name + "\n" + open(path).read().rstrip() + "\n")
add("audit.txt", W + "/audit.txt")
add("main_sample.csv", W + "/main_sample.csv")
add("planted.csv", W + "/planted.csv")
add("per_cell.csv", W + "/per_cell.csv")
add("per_detector_pooled.csv", W + "/per_detector_pooled.csv")
add("headline.json", W + "/headline.json")
open(OUT + "/tables.txt", "w").write("\n".join(parts))

tot_static = int(cell.n_static.sum()); tot_hw = int(cell.static_hw_any.sum()); tot_inv = int(cell.inv_static.sum())
pool_n = int(pool.pooled_repeat_n.sum()); pool_hw = int(pool.pooled_repeat_hw_any20.sum()); pool_inv = int(pool.inv_pooled_repeat_n.sum())
per_filt_txt = "; ".join("%s (4 exposures x 18 detectors, %s): %s empirical-static pixels (strong %s, weak %s; DQ HOT|WARM any-of-4 %s, %.1f%%; inverted-static %s)" % (
    f, EXPT[f], fmt(hl[f]["n_static"]), fmt(hl[f]["n_strong"]), fmt(hl[f]["n_weak"]), fmt(hl[f]["static_hw_any"]),
    100.0 * hl[f]["frac_static_hw_any"], fmt(hl[f]["inv_static"])) for f in FILTS)

claim = (
    "Empirical-static sharp-seed defect census in 360 Roman L2 detector-exposures of program 1061 "
    "(Abell 3128 field; 20 exposures = 5 imaging filters x 4 distinct mosaic pointings, one exposure per "
    "filter-pointing, DQ-blind frozen seed, empirical-static = seed in >=3 of the 4 exposures of a filter at "
    "4 distinct pointings, within the single 0.282 d visit): " + per_filt_txt + ". "
    "Summed over the 90 (filter,detector) cells without pooling across filters: "
    + fmt(tot_static) + " cell-static pixels, " + fmt(tot_hw) + " (" + ("%.1f" % (100.0 * tot_hw / max(tot_static, 1))) + "%) "
    "DQ HOT|WARM recovered in >=1 of 4 exposures and " + fmt(tot_inv) + " inverted-static control pixels. "
    "A secondary cross-filter distinct-pointing repeat class (>=3 of 20 exposures spanning >=3 pointings and "
    ">=2 filters) gives " + fmt(pool_n) + " pixels per detector summed (" + fmt(pool_hw) + " DQ HOT|WARM in >=1 of 20; inverted analogue " + fmt(pool_inv) + "). "
    "No multi-date or epoch stability is claimed: 1061 has one visit per filter."
)

sd = "Empirical-static hot/warm pixel census in program 1061 in five filters, distinct-pointing repeats"
assert len(sd) <= 120, len(sd)

sr1 = "; ".join("%s %s" % (f, fmt(hl[f]["n_static"])) for f in FILTS)
summary_rows = [
    ("1061 empirical-static pixels per filter (>=3/4 distinct pointings, 18 detectors)",
     sr1,
     "per-(filter,detector) cells range %s to %s; full 90-cell table attached; strong/weak split in headline table" % (fmt(cell.n_static.min()), fmt(cell.n_static.max()))),
    ("DQ HOT/WARM recovery of empirical-static pixels (cell sums, unpooled)",
     "%s of %s (%.1f%%) HOT|WARM in >=1/4 exposures" % (fmt(tot_hw), fmt(tot_static), 100.0 * tot_hw / max(tot_static, 1)),
     "neither-bit pixels %s cell-sum; majority (>=3/4) HOT %s, WARM %s (cell sums)" % (fmt(cell.static_neither.sum()), fmt(cell.static_hot_maj.sum()), fmt(cell.static_warm_maj.sum()))),
    ("Cross-filter distinct-pointing repeats (secondary, pooled over 20 exposures)",
     "%s pixels (>=3/20 exps, >=3 pointings, >=2 filters), summed over detectors" % fmt(pool_n),
     "%s also primary-static in >=1 filter; %s pooled-only; DQ HOT|WARM any-of-20 %s; inverted analogue %s" % (fmt(pool.pooled_repeat_in_any_primary.sum()), fmt(pool.pooled_repeat_only.sum()), fmt(pool_hw), fmt(pool_inv))),
    ("Inverted-static control (primary cells)",
     "%s pixels cell-sum (>=3/4 inverted seed)" % fmt(tot_inv),
     "inverted arm exceeds the real static counts in program 1061 (unlike PR1055/kephotpix); reported as measured, not used as a symmetric noise bound"),
]

def sr_yaml(rows):
    out = []
    for lab, val, dim in rows:
        out.append("- label: \"%s\"" % lab.replace("\"", "'"))
        out.append("  value: \"%s\"" % val.replace("\"", "'"))
        out.append("  dim: \"%s\"" % dim.replace("\"", "'"))
    return "\n".join(out)

files_list = ["run_all.sh", "RULES.md", "seedlib.py", "00_audit.py", "00_inventory.py", "07_planted.py",
              "11_census.py", "12_analyze.py", "15_figs.py", "16_make_entry.py", "tables.txt"]
labels = {
    "run_all.sh": "attached file run_all.sh",
    "RULES.md": "attached file RULES.md (frozen 2026-12-13 before counting, with the repeat audit)",
    "seedlib.py": "attached file seedlib.py (frozen DQ-blind seed detector, real and inverted arms)",
    "00_audit.py": "attached file 00_audit.py (repeat audit - pointing groups, shifts, cross-filter matching)",
    "00_inventory.py": "attached file 00_inventory.py (frozen main-sample regeneration from the exposure index)",
    "07_planted.py": "attached file 07_planted.py (planted validation on real F158 wfi01 frames)",
    "11_census.py": "attached file 11_census.py (per-detector-exposure seed/DQ tables by range reads)",
    "12_analyze.py": "attached file 12_analyze.py (per-cell static sets, DQ confusion counts, pooled secondary)",
    "15_figs.py": "attached file 15_figs.py (figures)",
    "16_make_entry.py": "attached file 16_make_entry.py (regenerates this entry and tables.txt)",
    "tables.txt": "attached tables bundle (audit, main sample, planted, per-cell, pooled and headline tables)",
}
repro_files = "\n".join("  - path: findings/code/%s/%s\n    label: %s" % (ID, f, labels[f]) for f in files_list)

p_ss = pl("static_strong"); p_sw = pl("static_weak"); p_sp = pl("single_pointing_only")
p_mv = pl("moving"); p_ps = pl("psf_static"); p_ng = pl("negative_static")

entry = """---
id: %s
name: "Roman program 1061 L2: empirical-static hot/warm pixel census, distinct-pointing repeats in five filters"
short_description: "%s"
claim: '%s'
claim_type: measurement
status: candidate
kind: static-defect-pixel-census
batch_count: 90
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  cutouts:
  - src: findings/assets/%s/per_filter_detector.webp
    label: "Per-(filter,detector) empirical-static counts in program 1061 (seed in >=3 of 4 sampled exposures at 4 distinct mosaic pointings, detector coordinates). Log scale. The 90-cell table, not a pooled total, is the primary product."
  - src: findings/assets/%s/stability_by_filter.webp
    label: "Persistence grades by filter summed over detectors: seed in 4/4 exposures, exactly 3/4, and the inverted-static control (>=3/4 inverted seed). Log scale."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector-pixel census; no sky field of view"
  figure: findings/assets/%s/per_filter_detector.webp
  figure_caption: "Empirical-static pixel counts per WFI detector and filter in the 20-exposure program 1061 sample (4 distinct pointings per filter). DQ recovery fractions per cell are in the attached tables."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1061
summary_rows:
%s
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1061 (Abell 3128 field, imaging filters F062/F106/F146/F158/F213; L2 calibrated detector images roman/data SCI, roman/err, roman/dq); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1061 (L2 _cal.asdf detector images)
  release: First public commissioning release (bucket listing of 2026-12-09)
reproduce:
  command: "See attached code bundle and run_all.sh. 00_audit.py audits the repeat structure from the exposure index and WCS headers; 00_inventory.py regenerates the frozen 20-exposure sample; planted validation and census fetch each _cal.asdf by ASDF range reads (full-download fallback, file deleted after parsing), gate on machine load (wait at >=40, never start at >=48), 1 worker, and rebuild the per-detector-exposure npz tables, which are not attached because the scripts rebuild them from the public products."
  files:
%s
---

## What was measured

This entry is a detector-pixel census, not a sky-source claim. It mirrors the frozen DQ-blind sharp-seed empirical-static definition of the hotpix deep-fields census (PR1055) and the Kepler-tile census (muse_kephotpix, program 1087), adapted to program 1061, and applies it only to program 1061 (Abell 3128 field). A seed pixel is a valid pixel (finite SCI and ERR, ERR>0, 2 px border excluded) that is a 3x3 local maximum with (SCI - median of its 8 neighbours)/ERR >= 10. No DQ bit plays any part in forming seeds or the static set; DQ is read afterwards. Secondary tiers frozen in RULES.md before counting split the static set by median seed significance over its seeded exposures (strong tier >=20, weak tier 10-20).

Scope and the repeat problem, plainly: program 1061 has ONE visit per imaging filter (imaging span MJD 61339.877-61340.159, 0.282 d; filters in sequential blocks F213, F062, F106, F158, F146). There is no multi-date or multi-epoch repeat sample in 1061 imaging, so the kephotpix two-epoch design and its RTN-like epoch-flip candidate class cannot be used here and are not claimed. What 1061 does have is a 9-pointing mosaic per filter (2 exposures per pointing, 4 for F062). The pre-counting audit (00_audit.py; header/index values only) measured: within-pointing consecutive target shifts 0.085-0.103 arcsec (about 0.8-0.9 px), so a sky source repeats at essentially the same detector pixel within a pointing - those repeats are sky-confounded and are NOT used; between-pointing shifts 205.1-205.3 arcsec (about 1865 px); and the same 9 mosaic positions recur in every filter (centroids match within 0.03 arcsec), so same-pointing cross-filter repeats are sky-confounded too. The frozen empirical-static definition therefore uses only DISTINCT mosaic pointings: per (filter, detector), a pixel is empirical-static if it seeds in at least 3 of the filter's 4 sampled exposures, one exposure at each of 4 distinct pointings (mosaic groups 0, 3, 5, 8, first exposure of each group). A secondary pooled class (seed in >=3 of the 20 pooled exposures spanning >=3 distinct pointings and >=2 filters) is derived from the same chunks and labelled secondary, because filters and exposure times differ.

Sample: 20 exposures x 18 detectors = 360 detector-exposures (F213/F106/F158 192.91069 s, F062 224.53539 s, F146 151.79858 s). Program 1061 contains 108 imaging exposures in the release (plus GRISM, excluded here by filter name); this census searched 20 of them (4 of 9 pointings, 1 rep per filter-pointing) and claims no full-programme count.

## Per-(filter,detector) empirical-static counts and DQ recovery

%s Per-detector and per-filter numbers are in the attached 90-cell table; the per-cell product, not a pooled total, is the headline. Across filters the exposure-time/sensitivity differences are visible in the cell table and are why no cross-filter pooled rate is headlined.

DQ recovery (HOT bit 2048, WARM bit 4096, read after blind selection; per cell over the filter's 4 exposures): the cell-summed HOT|WARM any-of-4 recovery is %s of %s cell-static pixels (%.1f%%), with %s carrying neither bit in any of the 4 exposures; majority (>=3/4) HOT %s and WARM %s cell-sums are in the table. Both confusion directions (fraction of empirical-static also DQ-flagged, and fraction of ever-HOT/ever-WARM pixels that are empirical-static) are in the attached per-cell table. The inverted-image control through the identical >=3/4 logic gives %s inverted-static pixels cell-summed (per filter: %s), which EXCEEDS the real static counts in every filter - unlike PR1055 and the Kepler census, where the inverted arm was far below the real counts. Persistent negative-seed features are therefore abundant in these 1061 frames, and the inverted arm is reported as measured; it is NOT used here as a symmetric-noise bound on the real static counts. The real static interpretation rests instead on the distinct-pointing repeat design, the DQ HOT|WARM recovery above, and the planted arms below.

## Comparison with PR1055 and the Kepler census (labelled, not pooled)

PR1055 (roman-wfi-static-defect-pixel-census, deep fields 1084 F158 294 s x3 dates + 1049 F158 60 s x3 dates, 108 detector-exposures, 6 exposures per detector) reported 6,045 pixels seed-positive in >=5 of 6 exposures (4,293 strong tier, 1,752 weak tier), DQ static HOT/WARM recovery 94.3%% (any-of HOT/WARM/DNU static 99.9%%). The Kepler-tile census (muse_kephotpix, program 1087 F146 28.46223 s, 4 exposures = 2 epochs x 2, >=3/4) reported 33,375 empirical-static pixels, 98.8%% DQ HOT|WARM recovered (any-of-4), 1,659 inverted-static, and 12,499 RTN-like epoch-flip candidates. Those numbers use multi-date epochs, longer or shorter exposures, and their own persistence rules; they are quoted here only as published references. The present entry uses >=3-of-4-distinct-pointings within a single 0.282 d visit in five filters of a disjoint program (1061) and claims no pooled rate or count with PR1055 or the Kepler census, and no RTN-like candidate class (no second epoch exists here).

## Within-visit stability and the pooled secondary class

Within a filter, the informative stability split is 4/4 versus exactly 3/4 seeded exposures (per filter in the table and figure; %s 4/4 and %s exactly-3/4 cell-summed over the five filters). The secondary pooled class (per detector over the 20 sampled exposures: >=3 seeds spanning >=3 distinct pointings and >=2 filters) gives %s pixels summed over detectors, of which %s were already primary-static in at least one filter and %s are pooled-only (they reach the pooled rule without reaching >=3/4 in any single filter); %s of them carry a DQ HOT|WARM bit in at least 1 of the 20 exposures, and the inverted analogue of the pooled rule gives %s. Because the pooled class mixes exposure times 151.8-224.5 s, it is reported as a repeat cross-check, not as a rate. Pixels seeding at the same pointing in several filters, or in both reps of a pointing, do NOT enter any class here by construction (only one rep per filter-pointing was sampled, and distinct pointings are required in both the primary and pooled rules).

## Planted validation

On wfi01 real F158 frames (the 4 sampled F158 exposures, 40 quiet positions per cell chosen seed-free and HOT/WARM-free in every baseline frame): static_strong (+30 sig, all 4): per-exposure %d,%d,%d,%d, static %d/40; static_weak (+12 sig, all 4): per-exposure %d,%d,%d,%d, static %d/40; single_pointing_only (+30 sig, first sampled exposure only): per-exposure %d,%d,%d,%d, static %d/40, seeded-once %d/40 (the 1061 analogue of an epoch-only plant: confined to one pointing/exposure, it must not and does not enter the static set); moving (+5,+5 px per exposure): per-exposure %d,%d,%d,%d at the planted (moving) pixel, static at the nominal pixel %d/40; psf_static (static Moffat PSF, FWHM 1.7 px, peak sig 30, all 4): per-exposure %d,%d,%d,%d, static %d/40 (a PSF core that seeds at the same detector pixel in >=3 exposures would enter the static set; this bounds the star-core contamination channel for same-pixel repeats across pointings, which otherwise needs chance alignment about 1865 px apart); negative_static: inverted-static %d/40 with 0 real static (per-exposure inverted hits %d,%d,%d,%d). Planted recovery is reported separately and is not folded into any census count.

## Limitations and what was not done

- Single visit per filter, 0.282 d span: stability here is detector repeatability across mosaic pointings within hours, NOT long-term or epoch stability. There is no second epoch, so no epoch-flip/RTN-like candidate class, no defect lifetime, and no cross-date confirmation can be made from 1061 imaging. A defect that turned on or off between visits would be invisible here.
- Only 4 of 9 mosaic pointings and 1 of 2 reps per (filter, pointing) were searched (20 of 108 imaging exposures; the other F062 reps and all GRISM frames unused). No full-programme static-defect count or rate is claimed.
- Empirical-static is a repeat statistic under frozen cuts, not a physical defect catalogue. Pixels seeding below sig 10, broadband warm pixels without a sharp neighbour excess, and defects seeding in fewer than 3 sampled exposures are missed by construction; the weak tier (median sig 10-20) is the threshold-sensitive part of the count.
- Filters and exposure times differ (151.8-224.5 s): sigN is ERR-normalised per exposure, but a fixed-flux defect seeds more easily in a longer exposure. Per-(filter,detector) tables are the product; the pooled cross-filter class is secondary only.
- Chance sky alignment: a sky source landing on the same detector pixel in 3 sampled exposures at distinct pointings (about 1865 px apart) would enter the static set; the psf_static/moving planted arms bound this channel but do not remove it pixel-by-pixel. No per-pixel sky veto was applied, by the frozen DQ-blind design. The Abell 3128 field is crowded.
- The inverted control does not bound the false-static rate in this field: inverted-static counts exceed real static counts in every filter (see above), so persistent negative-seed features are common in these frames and no net (real minus inverted) count is presented as a defect rate. Counts are reported as measured repeat statistics with DQ recovery, per filter and detector.
- Latent-image (persistence) test for single-date sky sources is not applicable: no sky source is claimed. Skydex position matching and known-object checks are likewise not applicable to detector coordinates; deduplication against PR1055 and the Kepler census is by program scope as stated above.
- Not checked: behaviour in the remaining 88 imaging exposures, any time evolution beyond the 0.282 d visit, sub-threshold (sig<10) telegraph behaviour, and GRISM-frame detector behaviour.

## Attachments

run_all.sh lists every step in order. seedlib.py is the frozen DQ-blind seed detector (real and inverted arms). 00_audit.py is the pre-counting repeat audit. 00_inventory.py regenerates the frozen sample. 07_planted.py is the injection test. 11_census.py fetches L2 arrays by ASDF range reads, gates on load, and writes per-detector-exposure seed/DQ-bit tables. 12_analyze.py builds the per-cell static sets, DQ confusion counts and the pooled secondary class. 15_figs.py makes the figures. 16_make_entry.py regenerates this entry and tables.txt from the csv/json products (this file). tables.txt bundles the audit, main-sample, planted, per-cell, pooled and headline tables with ### headers; bulky per-pixel row dumps (static pixels) are rebuilt by 12_analyze.py and are not attached.
""" % (
    ID, sd, claim, ID, ID, ID, sr_yaml(summary_rows), repro_files,
    per_filt_txt + ".",
    fmt(tot_hw), fmt(tot_static), 100.0 * tot_hw / max(tot_static, 1), fmt(cell.static_neither.sum()),
    fmt(cell.static_hot_maj.sum()), fmt(cell.static_warm_maj.sum()), fmt(tot_inv),
    "; ".join("%s %s" % (f, fmt(hl[f]["inv_static"])) for f in FILTS),
    fmt(cell.n4.sum()), fmt(cell.n3.sum()),
    fmt(pool_n), fmt(pool.pooled_repeat_in_any_primary.sum()), fmt(pool.pooled_repeat_only.sum()), fmt(pool_hw), fmt(pool_inv),
    int(p_ss.rec_e0), int(p_ss.rec_e1), int(p_ss.rec_e2), int(p_ss.rec_e3), int(p_ss.n_static_or_invstatic),
    int(p_sw.rec_e0), int(p_sw.rec_e1), int(p_sw.rec_e2), int(p_sw.rec_e3), int(p_sw.n_static_or_invstatic),
    int(p_sp.rec_e0), int(p_sp.rec_e1), int(p_sp.rec_e2), int(p_sp.rec_e3), int(p_sp.n_static_or_invstatic), int(p_sp.n_seeded_once),
    int(p_mv.rec_e0), int(p_mv.rec_e1), int(p_mv.rec_e2), int(p_mv.rec_e3), int(p_mv.n_static_or_invstatic),
    int(p_ps.rec_e0), int(p_ps.rec_e1), int(p_ps.rec_e2), int(p_ps.rec_e3), int(p_ps.n_static_or_invstatic),
    int(p_ng.n_static_or_invstatic), int(p_ng.inv_e0), int(p_ng.inv_e1), int(p_ng.inv_e2), int(p_ng.inv_e3),
)
open(OUT + "/" + ID + ".md", "w").write(entry)
print("entry written", OUT + "/" + ID + ".md")
print("claim chars", len(claim), "short_description chars", len(sd))
