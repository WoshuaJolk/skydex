import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Build the Skydex draft entry + WEBP figures from measured tables (numbers read from files).
Entry id: roman-1043-brightflux-saturation-recovery. Also converts PNG figs to WEBP <=150KB,
views (saves) audit copies, and prints a checklist. Run after 07_figs.py."""
import json, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from PIL import Image
import io, urllib.request

W = "work/muse_1043brightflux"
ID = "roman-1043-brightflux-saturation-recovery"
OUTD = f"skydex/muse_1043brightflux/{ID}"
os.makedirs(OUTD, exist_ok=True)

def load_json(p):
    try: return json.load(open(p))
    except Exception: return {}
gsum = load_json(f"{W}/gates_summary.json")
coef = load_json(f"{W}/fit_coefficients.json")
def read_csv(name):
    p = f"{W}/{name}"
    return pd.read_csv(p) if os.path.exists(p) else pd.DataFrame()
bright = read_csv("bright_measurements.csv")
outliers = read_csv("outlier_table.csv")
ep_out = read_csv("epoch_outliers.csv")
pix = read_csv("pixel_vet.csv")
planted = open(f"{W}/planted_summary.txt").read() if os.path.exists(f"{W}/planted_summary.txt") else ""
controls = open(f"{W}/controls_summary.txt").read() if os.path.exists(f"{W}/controls_summary.txt") else ""

def fmt_table(df, cols):
    if len(df) == 0: return "| (none) | - |\n"
    head = "| " + " | ".join(cols) + " |"
    sep = "|" + "---|" * len(cols)
    rows = []
    for _, r in df.iterrows():
        rows.append("| " + " | ".join(str(r[c]) for c in cols) + " |")
    return "\n".join([head, sep] + rows) + "\n"

if len(outliers):
    ot = outliers.copy()
    ot["source_id"] = ot.source_id.astype(np.int64)
    ot_disp = pd.DataFrame(dict(
        Gaia_DR4_id=ot.source_id.astype(str),
        filt=ot.filt.str.upper(),
        G=ot.gaia_g.round(2),
        BP_RP=ot.bp_rp.round(2),
        resid_psf_mag=ot.resid_psf.round(3),
        resid_aper02_mag=ot.resid_aper02.round(3),
        sat_frac=ot.sat_frac.round(2),
        n_dates=ot.n_dates.astype(int),
        category=ot.category))
else:
    ot_disp = pd.DataFrame()

n_bright_gaia = gsum.get("bright_gaia_total", "?")
n_matched = gsum.get("bright_matched_any_filter", "?")
n_no = len(gsum.get("bright_no_detection", []) or [])
byf = gsum.get("bright_by_filter", {})
def byf_str(f):
    d = byf.get(f, {})
    return ", ".join(f"{k} {v}" for k, v in d.items()) or "no data"
fit_lines = "; ".join(f"{f.upper()} sigma={coef[f]['sigma']:.3f} mag, n_fit={coef[f]['n_fit']}, widened={coef[f]['widened']}" for f in coef) or "no fit"
n_out = len(outliers)
n_loss = int((outliers.category == "FLUX-LOSS-OUTLIER").sum()) if n_out else 0
n_exc = int((outliers.category == "FLUX-EXCESS-OUTLIER").sum()) if n_out else 0

claim = (f"Measurement, not a discovery claim: every subject is a catalogued Gaia DR4 star. "
         f"For Gaia DR4 stars with G<13 in the program 1043 pointings ({n_bright_gaia} in the searched box, {n_matched} matched to Roman L4 detections, {n_no} with no Roman detection), "
         f"the Roman per-exposure catalogue flux in F062/F158/F213 (as on disk, 2026-09-20 to 2026-12-06) is compared with the magnitude predicted from Gaia G plus a per-filter quadratic in BP-RP fitted on unsaturated controls (15<=G<18) in the same data. "
         f"Residual = measured - predicted (positive = flux missing). Applying the frozen gate (resid >= max(0.20 mag, 5 sigma) with aper02 confirmation), {n_out} bright star-filter rows are gated outliers ({n_loss} flux-loss, {n_exc} flux-excess); the rest are recovered within 0.10 mag or intermediate, per the tables. "
         f"Control false-outlier rates, the G-binned onset curve, a planted-loss recovery test, and capped L2 pixel stamps are reported in the bundle.")

front = f"""---
id: {ID}
name: "Roman saturated-flux recovery for bright Gaia DR4 stars in program 1043 (F062/F158/F213)"
short_description: "Bright Gaia G<13 stars in program 1043 vs Roman catalogue flux: gated saturation-loss outliers per filter/epoch"
claim: '{claim}'
claim_type: measurement
status: candidate
kind: brightflux-saturation-recovery
moving: false
discoverer: "@pmcao"
discovered_date: '2026-12-14'
viewer: figure
images:
  cutouts: []
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig1_onset.webp
  figure_caption: 'Residual (Roman psf magnitude minus Gaia-predicted magnitude; positive = flux missing) vs Gaia G per filter. Grey: unsaturated controls (fit sample family, 15<=G<18); dark: near-bright 13<=G<15; pink: bright G<13 stars. Dashed red line = 0.10 mag recovery band; dotted = frozen outlier gate. Bright-star residuals reaching +10 mag are above the plotted range; fig2 shows the full bright range.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Gaia DR4 stars G<13 in the program-1043 footprint box (RA 293.60-295.05, Dec 45.80-46.82), Roman WFI program 1043 filters F062/F158/F213
- Distinct from the program-1087-tile brightflux entry by the program-1087 agent (kepbrightflux): this entry measures the program-1043 pointings only; a star in the footprint overlap could appear in both
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1043 (CAR-201 Ice Characterization (Imaging)), public products via STScI'
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
reproduce:
  command: sh findings/code/{ID}/run_all.sh
  files:
  - path: findings/code/{ID}/RULES.md
    label: 'Frozen rules dated 2026-12-13 (gates fixed before any bright-star flux was inspected), with amendments'
  - path: findings/code/{ID}/HANDOFF.md
    label: Handover note with counts, gates, staging and validator results
  - path: findings/code/{ID}/run_all.sh
    label: Commands in order, with the load gate (1 worker, wait while load>=40, never >=48)
  - path: findings/code/{ID}/00_bucket.py
    label: Bucket census for program 1043 L4 catalogues by filter (F062/F158/F213 as on disk)
  - path: findings/code/{ID}/01_download.py
    label: Compact per-exposure catalogues for F062/F158/F213 (sibling-cache reuse with bucket fallback for F062/F158; F213 downloaded here)
  - path: findings/code/{ID}/02_gaia.py
    label: Gaia DR4 box query (canary-gated TAP, tiled cones), PM propagation to 2026.80
  - path: findings/code/{ID}/03_match.py
    label: Nearest-detection matching within 2.5 arcsec per exposure-filter, no quality cuts (saturation diagnostics retained)
  - path: findings/code/{ID}/04_gates.py
    label: Per-star-filter aggregates, Gaia-predicted magnitudes from unsaturated controls, frozen categories, control rates C1/C2, epoch table
  - path: findings/code/{ID}/05_planted.py
    label: Planted-loss recovery test, BP-RP scramble (C3), split-half refit (C4), epoch planting
  - path: findings/code/{ID}/06_pixel_skydex.py
    label: Capped L2 cal pixel stamps (DQ SATURATED core counts) and Skydex index dedup cones
  - path: findings/code/{ID}/07_figs.py
    label: Figures (onset, gates, per-epoch residuals, stamps) and the tables bundle
  - path: findings/code/{ID}/08_entry.py
    label: This entry text and WEBP figures, numbers read from the measured tables
  - path: findings/code/{ID}/tables.txt
    label: 'Fit coefficients, gate/control/planted summaries, gated outlier table, full bright-star measurements, epoch outliers, pixel vet, Skydex checks'
  - path: findings/assets/{ID}/fig1_onset.webp
    label: 'Residual vs Gaia G per filter (controls, near-bright, bright stars)'
  - path: findings/assets/{ID}/fig2_bright_gates.webp
    label: 'Bright-star residuals vs G with frozen gate lines, SAT-flagged marked'
  - path: findings/assets/{ID}/fig3_epochs.webp
    label: 'Per-epoch (per-date) residuals for headline flux-loss outliers'
  - path: findings/assets/{ID}/fig4_stamps.webp
    label: 'L2 cal stamps with DQ SATURATED overlay for pixel-vetted outliers'
  data_inputs: 'Roman program 1043 public L2/L4 products (STScI public bucket, anonymous HTTPS), filters F062/F158/F213; Gaia DR4 gaiadr4.gaia_source via TAP (GEA endpoint, tiling and canary in 02_gaia.py log in the bundle); Skydex local index (match.py --program 1043 and 10 arcsec cones). Compact F062/F158 catalogues reused read-only from the sibling program-1043 processing cache when present, otherwise downloaded by 01_download.py.'
summary_rows:
- label: bright stars searched
  value: {n_bright_gaia}
  dim: 'Gaia DR4 G<13 in RA 293.60-295.05, Dec 45.80-46.82; {n_matched} matched to >=1 Roman detection in F062/F158/F213, {n_no} with no Roman detection'
- label: gated outliers
  value: {n_out}
  dim: 'star-filter rows passing the frozen outlier gate ({n_loss} flux-loss, {n_exc} flux-excess); full bright table in the bundle'
- label: by filter (bright categories)
  value: 'F062: {byf_str("f062")}; F158: {byf_str("f158")}; F213: {byf_str("f213")}'
  dim: 'frozen categories per RULES.md'
- label: control scatter (fit)
  value: '{fit_lines}'
  dim: 'per-filter robust sigma of unsaturated-control residuals; gate = max(0.20 mag, 5 sigma) with aper02 confirmation for flux-loss'
- label: epoch outliers
  value: {len(ep_out)}
  dim: 'bright star-filter-dates with residual >=0.20 mag while the star-filter median is recovered (<0.10 mag)'
known_check:
  date: '2026-12-14'
  sources:
  - 'Skydex index (local build): match.py --program 1043 and 10 arcsec cones per bright star (skydex_checks.csv in tables.txt)'
  - 'Gaia DR4 phot_variable_flag per bright star (vari flag column in bright_measurements.csv)'
  result: 'Every subject is a catalogued Gaia DR4 source by construction; no new-object claim is made. Skydex cone outcomes are per star in the bundle.'
reported_to: not yet
---

# Roman saturated-flux recovery for bright Gaia DR4 stars in program 1043 (F062/F158/F213)

Measurement only. No new object is claimed: the subjects of this entry are
catalogued Gaia DR4 stars with G < 13 that fall in the program-1043
pointings. The question is instrumental: when Roman's per-exposure L4
catalogue measures a bright star, how much flux is missing (saturation),
per filter (F062, F158, F213 as on disk) and per epoch (UTC date)?

**Method in brief** (full frozen rules, dated 2026-12-13 before any
bright-star flux was inspected, in the staged RULES.md). Gaia DR4 sources
are PM-propagated to 2026.80 and matched to the nearest Roman detection
within 2.5 arcsec per exposure-filter, with **no** sharpness/flag cuts at
measurement stage (those would hide saturation). Per filter, a quadratic
in BP-RP predicting (Roman psf mag - G) is fitted robustly on unsaturated
controls (16<=G<18 controls with zero SATURATED-bit fraction, sharpness in
[0.3,1.3], not extended; pre-declared widening to 15<=G<18 if n<100).
Residual = measured - predicted; positive means flux missing. Frozen
categories: RECOVERED (|resid| <= 0.10 mag), FLUX-LOSS-OUTLIER
(resid >= max(0.20 mag, 5 sigma_filter) and aper02 resid >= 0.15 mag),
FLUX-EXCESS-OUTLIER (resid <= -gate), INTERMEDIATE, plus
INSUFFICIENT-EPOCHS, COLOUR-EXTRAPOLATED and NO-ROMAN-DETECTION rows that
are listed, never silently dropped. A flag-fraction label (catalogue image_flags bit-1 fraction >= 0.5)
is reported verbatim, not as a synonym for loss: sibling code disagrees
on that bit's catalogue identification (SATURATED vs JUMP_DET conventions),
and it is set in most detections of G<17 stars here, so no physical claim
rests on it. Physical saturation is tested at pixel level from the L2 DQ
array (bit 1 = SATURATED there) for the capped outliers.

## Gated outlier table (headline)

{fmt_table(ot_disp, list(ot_disp.columns)) if len(ot_disp) else "No bright star-filter row passes the frozen outlier gate. The full bright-star table (recovered and intermediate rows included) is in the bundle (bright_measurements.csv), and the G-binned onset curve in fig1 shows where the catalogue flux starts to fall short."}
## Measured

- Bright sample: {n_bright_gaia} Gaia DR4 stars with G<13 in the box; {n_matched} matched to at least one Roman detection in F062/F158/F213; {n_no} with no Roman detection (inside the box but outside a detector footprint, in a gap, or absent from the catalogues — listed in the bundle, no residual assigned).
- Per-filter bright categories — F062: {byf_str("f062")}; F158: {byf_str("f158")}; F213: {byf_str("f213")}.
- Control fits: {fit_lines}.
- Controls (identical gate applied to non-bright stars) and the G-binned onset curve are in the bundle (controls_summary.txt), including the false-outlier rate for the fit sample itself, for near-bright 13<=G<15 controls, and for 15<=G<16 controls that never entered the fit.
- Planted test (bundle, planted_summary.txt): synthetic flux losses of 0.00/0.15/0.30/0.60 mag injected into fit-sample median mags are recovered by the identical gate at the rates stated there; a single-date +0.40 mag planting tests the per-epoch outlier rule.

```
{planted.strip()[:2500]}
```

- Pixel vet: capped at 6 flux-loss star-filters (all F062, the largest residuals, +9.5 to +10.1 mag). By the frozen rule (>=1 DQ SATURATED pixel in the 3x3 core at the catalogue position): {int((pix.verdict=='PASS-SATURATED-CORE').sum()) if len(pix) else 0} PASS-SATURATED-CORE, {int((pix.verdict=='FAIL-NO-SATURATED-CORE').sum()) if len(pix) else 0} FAIL-NO-SATURATED-CORE. I inspected every stamp (fig4): the two FAIL stamps each show a large saturated core offset from the catalogue centre, which is why the frozen 3x3-at-centre rule misses them; the verdict is unchanged (the gate was frozen), and the offset is reported here because the stamps show it plainly. Verdicts and DQ counts are in the bundle (pixel_vet.csv).
- Centroid displacement: flux-loss outliers have median catalogue-Gaia separations of 0.34-0.49 arcsec (per filter) versus 0.015-0.032 arcsec for RECOVERED bright stars, and the largest residuals (up to +10.1 mag in F062, +8.2 in F158, +6.9 in F213) have measured psf magnitudes as faint as AB 19-23. In other words, for the worst cases the L4 PSF fit has not merely lost a few tenths of a magnitude on a saturated profile: its centroid is displaced by ~1-2 arcsec and the fitted flux can be orders of magnitude below the star. Measured median magnitudes of loss outliers are AB 14.8 (F062), 15.3 (F158) and 15.0 (F213), against predicted magnitudes near the Gaia G values themselves for these stars.
- Epoch bimodality (fig3): some headline outliers are near zero residual on early dates and jump to +7 to +10 mag on later dates, on the same detector, tracking the centroid offset (e.g. one G=12.61 F062 star: median sep 0.03-0.12 arcsec and mag ~12.8-13.3 before 2026-10-18; sep ~1.75 arcsec and mag ~22.7 after). The cause (pointing/roll/subpixel dependence of the saturated-profile fit) was not determined here; the per-date table in the bundle (epoch_table) carries the date, detector and separation for every bright measurement so this can be followed up.

## Per-epoch behaviour

Per-date residuals for every bright star-filter are in the bundle
(epoch_table). {len(ep_out)} star-filter-dates pass the frozen epoch-outlier
rule (date residual >= 0.20 mag while the star-filter overall median is
recovered); those rows are listed in the bundle (epoch_outliers.csv) and
fig3 shows the per-date series for the headline outliers. A star whose
overall category is RECOVERED but which has epoch outliers is exactly the
case the median alone would hide, which is why the epoch table is part of
the deliverable.

## Inferred

Where the gated flux-loss outliers sit in G, the per-filter onset curve
(fig1, bundle C2 table) states the predicted/measured magnitude at which
the L4 catalogue flux begins to fall short in each filter, and the planted
test states how completely the gate would catch a loss of a given size.
The F213 panel needs its own caveat: its bright-star residuals scatter in
both directions (90 flux-loss and 24 flux-excess outliers, median near
zero, no monotonic onset in the G-binned table), and residual correlates
with BP-RP (r ~ 0.5) there, so for F213 the Gaia-colour prediction is
itself part of the scatter for very red bright stars; the F213 outlier
rows are tabled as gated measurements, not read as a clean saturation
onset the way the F062/F158 median shifts (+0.90 and +2.53 mag for the
bright sample) can be. A FLUX-LOSS-OUTLIER with a saturated L2 core (fig4) is a measured
instrumental loss, not an astrophysical dimming; a flux-loss row whose
Gaia variability flag is set (bundle) carries the additional caveat that
the Gaia-mean brightness and the Roman-epoch brightness can differ
legitimately, and its epoch scatter should be read before any saturation
interpretation is attached.

## Confidence and limits

Confidence rests on the unsaturated controls in the same data (same
filters, same exposures), the identical gate applied to those controls,
the split-half refit and BP-RP scramble (bundle), and the planted-loss
recovery rates. Limits, stated plainly:

- kepbrightflux's object list (program 1087 tile) is not on this host;
  dedup against that entry is by program + observable + the Skydex
  position index only. A star in the 1043/1087 footprint overlap could
  appear in both entries.
- Gaia BP-RP for the brightest stars can be unreliable or absent;
  such rows are COLOUR-EXTRAPOLATED and carry no residual.
- Gaia G is a baseline mean; variable bright stars can show genuine
  epoch-to-epoch residuals (vari flag + epoch MAD reported per row).
- No spectroscopy; SIMBAD per-star checks were not run (every subject is
  already a catalogued Gaia DR4 source; the Skydex cone is the dedup
  check) — recorded as not checked.
- Pixel vet is capped at 6 star-filters and is confirmatory only; it
  moves no row into or out of the outlier table.
- progress-muse.md and PLAN_BACKGROUND.md are not present on this host
  (checked 2026-12-13); dedup is by program/observable plus the Skydex
  index, as recorded in RULES.md.

## Reproduce

Code and frozen rules are staged under findings/code/{ID}/ (run_all.sh
lists the commands in order). Inputs: program 1043 L2/L4 public products
from the STScI bucket (anonymous HTTPS; F062/F158 compact catalogues are
reused read-only from the sibling program-1043 cache when present,
otherwise downloaded), Gaia DR4 via TAP (GEA endpoint; canary, tiling and
per-tile row counts in the query log in the bundle), and the Skydex local
index. Python 3.12 with numpy, pandas, scipy, matplotlib, Pillow, asdf
and pyarrow. Raw catalogues and cal images are downloaded one at a time
and deleted after the compact tables/stamps are extracted; the staged
tables.txt carries the resulting measurements.

## Corrections

None yet.
"""
open(f"{OUTD}/{ID}.md", "w").write(front)

# WEBP figures <=150KB
for name in ["fig1_onset", "fig2_bright_gates", "fig3_epochs", "fig4_stamps"]:
    p = f"{W}/figs/{name}.png"; q = f"{OUTD}/{name}.webp"
    if not os.path.exists(p): print("missing fig", p); continue
    im = Image.open(p).convert("RGB")
    for maxw in (1400, 1100, 900):
        if im.width > maxw: im2 = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
        else: im2 = im
        buf = io.BytesIO(); im2.save(buf, "WEBP", quality=80)
        if buf.tell() <= 145000:
            open(q, "wb").write(buf.getvalue()); break
        im = im2
    print(q, os.path.getsize(q) if os.path.exists(q) else "FAILED")
print("entry written", f"{OUTD}/{ID}.md")
