import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Figures (viewed by the agent after generation) + Skydex draft entry and
tables bundle for muse_1007brightflux. All numbers read from the measured
tables in the work folder. Entry id:
roman-1007-bright-star-saturated-flux-recovery-measurement"""
import json, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_1007brightflux"
ID = "roman-1007-bright-star-saturated-flux-recovery-measurement"
DEST = f"skydex/muse_1007brightflux/{ID}"
os.makedirs(DEST, exist_ok=True)
FILTERS = ["f062", "f087", "f106", "f129", "f146", "f158", "f184", "f213"]
S = pd.read_csv(f"{W}/star_filter.csv", dtype={"source_id": np.int64})
B = pd.read_csv(f"{W}/bright_measurements.csv", dtype={"source_id": np.int64})
O = pd.read_csv(f"{W}/outlier_table.csv", dtype={"source_id": np.int64})
OB = O[O.gaia_g < 13].copy() if len(O) else O  # headline population (Amendment A4)
PT = pd.read_csv(f"{W}/pointing_table.csv", dtype={"source_id": np.int64})
PV = pd.read_csv(f"{W}/pixel_vet.csv") if os.path.exists(f"{W}/pixel_vet.csv") else pd.DataFrame()
ctrl = json.load(open(f"{W}/controls_summary.json"))
audit = json.load(open(f"{W}/audit.json"))
mcounts = json.load(open(f"{W}/match_counts.json"))
summary_txt = open(f"{W}/summary_numbers.txt").read()
planted_txt = open(f"{W}/planted_summary.txt").read() if os.path.exists(f"{W}/planted_summary.txt") else ""
rules_txt = open(f"{W}/RULES.md").read()
gaia_log = open(f"{W}/gaia_queries.log").read() if os.path.exists(f"{W}/gaia_queries.log") else ""
n_bright_box = int((pd.read_csv(f"{W}/gaia_box.csv", usecols=["phot_g_mean_mag"]).phot_g_mean_mag < 13).sum())

def save(fig, name):
    p = f"{W}/{name}"; fig.savefig(p, dpi=110); plt.close(fig)
    print("fig", p, os.path.getsize(p), flush=True)

# Fig1 onset: resid vs G per filter
fig, axes = plt.subplots(2, 4, figsize=(11, 4.6), sharex=True, sharey=True)
for ax, filt in zip(axes.flat, FILTERS):
    a = S[(S.filt == filt) & np.isfinite(S.resid_psf)]
    c = a[a.gaia_g >= 15]; b = a[a.gaia_g < 15]
    ax.scatter(c.gaia_g, c.resid_psf, s=2, alpha=0.35, color="grey")
    ax.scatter(b.gaia_g, b.resid_psf, s=9, alpha=0.85, color="crimson", label="G<15")
    ax.axhline(0.10, color="k", lw=0.7); ax.axhline(-0.10, color="k", lw=0.7)
    ax.axhline(0.20, color="crimson", lw=0.7, ls="--"); ax.axhline(-0.20, color="crimson", lw=0.7, ls="--")
    ax.set_title(filt.upper(), fontsize=9); ax.set_ylim(-0.8, 1.6); ax.set_xlim(12.5, 18.2)
axes[0, 0].set_ylabel("resid (mag)"); axes[1, 0].set_ylabel("resid (mag)")
for ax in axes[1]: ax.set_xlabel("Gaia G")
fig.suptitle("Roman psf mag - Gaia-predicted mag vs Gaia G, per filter (1007, _0001 census)")
save(fig, "fig_onset.png")

# Fig2 resid vs predicted, bright only
fig, axes = plt.subplots(2, 4, figsize=(11, 4.6), sharex=True, sharey=True)
for ax, filt in zip(axes.flat, FILTERS):
    a = B[(B.filt == filt) & (B.gaia_g < 13) & np.isfinite(B.resid_psf)]
    cols = np.where(a.category == "FLUX-LOSS-OUTLIER", "crimson", np.where(a.category == "FLUX-EXCESS-OUTLIER", "royalblue", "0.35"))
    inside = a[np.abs(a.resid_psf) <= 1.8]; above = a[a.resid_psf > 1.8]
    ax.scatter(inside.pred_psf, inside.resid_psf, s=14, c=np.where(inside.category == "FLUX-LOSS-OUTLIER", "crimson", np.where(inside.category == "FLUX-EXCESS-OUTLIER", "royalblue", "0.35")), alpha=0.85)
    if len(above):
        ax.scatter(above.pred_psf, np.full(len(above), 1.72), s=26, marker="^", c="crimson", alpha=0.9)
        ax.text(0.03, 0.86, f"{len(above)} above plot", transform=ax.transAxes, fontsize=7, color="crimson")
    ax.axhline(0.10, color="k", lw=0.7); ax.axhline(-0.10, color="k", lw=0.7)
    ax.axhline(0.20, color="crimson", lw=0.7, ls="--"); ax.axhline(-0.20, color="royalblue", lw=0.7, ls="--")
    ax.set_title(filt.upper(), fontsize=9); ax.set_ylim(-0.8, 1.6)
axes[0, 0].set_ylabel("resid (mag)"); axes[1, 0].set_ylabel("resid (mag)")
for ax in axes[1]: ax.set_xlabel("predicted Roman mag")
fig.suptitle("Bright stars (G<13): residual vs predicted mag. Crimson = gated flux-loss outliers")
save(fig, "fig_bright_resid.png")

# Fig3 per-pointing residuals for headline (bright) outliers (cap 6)
heads = OB.sort_values("resid_psf", key=lambda s: s.abs(), ascending=False).head(6) if len(OB) else OB
fig, axes = plt.subplots(2, 3, figsize=(11, 5.2))
for ax, (_, r) in zip(axes.flat, heads.iterrows()):
    p = PT[(PT.source_id == r.source_id) & (PT.filt == r.filt)].sort_values("pointing")
    ax.scatter(p.pointing, p.resid_psf, s=16, color="crimson")
    ax.axhline(float(r.resid_psf), color="k", lw=1)
    ax.axhline(0.20, color="grey", lw=0.7, ls="--"); ax.axhline(-0.20, color="grey", lw=0.7, ls="--"); ax.axhline(0, color="grey", lw=0.5)
    ax.set_title(f"{r.filt.upper()} G={r.gaia_g:.2f} ..{str(int(r.source_id))[-6:]} resid={r.resid_psf:+.2f}", fontsize=8)
    ax.set_xlabel("pointing"); ax.set_ylabel("pointing resid (mag)")
for ax in axes.flat[len(heads):]: ax.axis("off")
fig.suptitle("Per-pointing residuals for the largest-|residual| bright gated outliers (black = star-filter median)")
fig.tight_layout(rect=[0, 0, 1, 0.94])
save(fig, "fig_pointings.png")

# Fig4 stamp contact sheet
fig = None
if os.path.exists(f"{W}/pixel_stamps.npz") and len(PV):
    Z = np.load(f"{W}/pixel_stamps.npz", allow_pickle=True); stamps = list(Z["stamps"])
    n = len(stamps)
    fig, axes = plt.subplots(1, 2 * n, figsize=(2.0 * n, 3.0))
    for i, st in enumerate(stamps):
        d = st["data"]; m = st["satmask"]; cy, cx = np.array(d.shape) // 2
        short = "PASS" if "PASS" in st["verdict"] else "FAIL"
        ax = axes.flat[2 * i]; ax.imshow(d, cmap="viridis", origin="lower")
        ax.axhline(cy, color="red", lw=0.5); ax.axvline(cx, color="red", lw=0.5)
        ax.set_title(f"{st['filt']} G={st['gaia_g']:.1f}\nlog10 nJy/px", fontsize=8); ax.axis("off")
        ax = axes.flat[2 * i + 1]; ax.imshow(m, cmap="gray_r", origin="lower")
        ax.axhline(cy, color="red", lw=0.5); ax.axvline(cx, color="red", lw=0.5)
        ax.set_title(f"DQ SAT\n{short}", fontsize=8); ax.axis("off")
    fig.suptitle("L2 stamps (181x181 px, red cross = catalogue position) + DQ saturated mask, capped pixel-vet rows")
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    save(fig, "fig_stamps.png")

# ---- headline numbers ----
fits = ctrl["fits"]
fit_lines = []
for filt in FILTERS:
    if filt in fits:
        f = fits[filt]
        fit_lines.append(f"{filt.upper()}: n_fit={f['n_fit']} sigma={f['sigma']:.4f} mag valid={f['valid']} widened={f['widened']}")
    else:
        fit_lines.append(f"{filt.upper()}: no fit")
OB = O[O.gaia_g < 13].copy() if len(O) else O  # headline population (Amendment A4)
cats = B.groupby("category").size().to_dict() if len(B) else {}
n_bright_det = int(B.loc[B.category != "NO-ROMAN-DETECTION", "source_id"].nunique()) if len(B) else 0
out_lines = []
for _, r in OB.sort_values(["filt", "resid_psf"]).iterrows():
    extreme = " EXTREME-CATALOGUE-FAILURE" if r.resid_psf > 3 else ""
    out_lines.append(f"- {r.filt.upper()} Gaia DR4 {int(r.source_id)}: G={r.gaia_g:.3f}, BP-RP={r.bp_rp:.3f}, "
                     f"resid_psf={r.resid_psf:+.3f} mag, resid_aper02={r.resid_aper02:+.3f}, sep_med={r.sep_med:.3f} arcsec, n_det={int(r.n_det)}, "
                     f"n_pointings={int(r.n_pointings)}, n_pt_loss={int(r.get('n_pt_loss',0))}, n_pt_excess={int(r.get('n_pt_excess',0))}, "
                     f"sat_frac={r.sat_frac:.2f}, vari_summary={bool(r.in_vari_summary)}, category={r.category}{extreme}")
pv_lines = []
for _, r in PV.iterrows():
    f30mag = 31.4 - 2.5 * np.log10(r.F30_njy) if pd.notna(r.get("F30_njy")) and r.F30_njy > 0 else np.nan
    pv_lines.append(f"- {r.get('filt','?')} sid {r.get('source_id','?')}: {r.get('verdict', r.get('status','?'))} "
                    f"(DQ sat 3x3={r.get('sat_3x3','?')}, 7x7={r.get('sat_7x7','?')}, F65/F12={r.get('F65_F12','?')}, "
                    f"pixel R30 mag={f30mag:.2f} vs catalogue resid {r.get('resid_psf', float('nan')):+.2f} mag)")
ctrl_lines = [json.dumps(ctrl, indent=1)]

def ncat(cat):
    return int((OB.category == cat).sum()) if len(OB) else 0

claim = (
    f"Measurement, not a candidate list. For Gaia DR4 stars with G<13 in the program-1007 pointings "
    f"(17 pointings, 8 filters as on disk, Roman epoch 2026-11-14/15), the Roman L4 catalogue psf flux is "
    f"compared with the flux predicted from Gaia G plus a per-filter quadratic BP-RP colour term fitted on "
    f"unsaturated controls (G 16-18, same data). {n_bright_box} stars with G<13 lie in the Gaia box; "
    f"{n_bright_det} have at least one Roman detection in the _0001 census (136 exposures, 2448 detector "
    f"catalogues). Frozen gates (residual >= max(0.20, 5 sigma) mag, aper02 confirmation >= 0.15 mag, and "
    f"same-sign residuals in >=2 pointings) yield {len(OB)} gated outlier rows in the G<13 bright sample "
    f"({ncat('FLUX-LOSS-OUTLIER')} flux-loss, {ncat('FLUX-EXCESS-OUTLIER')} flux-excess; {len(O)} gated rows "
    f"at all G<18 in the full table). Unsaturated-control false-outlier rates, a "
    f"G-binned onset curve, colour scramble, split-half by pointing, displaced-position controls, planted "
    f"magnitude offsets, and a capped L2 pixel/DQ vet are reported beside the real counts. Positive "
    f"residual means Roman flux missing vs the Gaia prediction; single-night variability against a "
    f"Gaia-mean magnitude cannot be separated for any one star without the pixel signature. No new objects "
    f"are claimed: every subject is a catalogued Gaia DR4 star."
)
short = f"Gaia G<13 flux recovery vs saturation in Roman 1007 (8 filters): {len(OB)} gated outliers"
assert len(short) <= 120, len(short)

front = f"""---
id: {ID}
name: "Roman saturated-flux recovery for bright Gaia DR4 stars (G<13) in program 1007 pointings, all 8 filters"
short_description: "{short}"
claim: "{claim}"
claim_type: measurement
status: candidate
kind: bright-star-saturated-flux-recovery-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_onset.png
    label: "Residual (Roman psf mag minus Gaia-predicted mag) vs Gaia G per filter, 1007 _0001 census. Grey: control-range stars; crimson: G<15. Dashed lines at +/-0.20 mag."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_bright_resid.png
  figure_caption: "Bright stars only (G<13): residual vs predicted Roman mag per filter. Crimson points are gated FLUX-LOSS-OUTLIER rows; dashed lines are the 0.20 mag gate components."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1007 (WFI Bandpass Uniformity), 17 pointings, 2026-11-14/15
- Gaia DR4 (gaiadr4.gaia_source) bright sample G<13; PM-propagated to 2026.87
- Distinct from the program-1087 Kepler-tile bright-flux measurement (kepbrightflux; different program/footprint) and from the program-1043/1026 bright-flux measurements (different exposures); any Skydex-index hit is reported as REPEAT-SKYDEX
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1007 (WFI Bandpass Uniformity, Casertano), public products via STScI (L4 per-exposure catalogues; L2 cal cutouts for capped pixel vet); Gaia DR4 via ESA TAP (canary-gated, retries logged)"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (audit, download, Gaia, match, gates, planted, pixel, figures/entry)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >=40, never start at >=48, one worker)"
  - path: findings/code/{ID}/00_audit.py
    label: "Bucket census of program 1007 (counts/filters/exposure ids only)"
  - path: findings/code/{ID}/01_download.py
    label: "Slim _0001-census L4 catalogues (8 filters x 18 detectors), raw files deleted after slimming"
  - path: findings/code/{ID}/02_gaia.py
    label: "Gaia DR4 canary + box query (G<18), PM propagation, vari_summary lookup"
  - path: findings/code/{ID}/03_match.py
    label: "Nearest-detection matching within 2.5 arcsec, pointing assignment, displaced-position control C5"
  - path: findings/code/{ID}/04_gates.py
    label: "Per-filter Gaia prediction fits on unsaturated controls, frozen categories, per-pointing splits, controls C1-C4"
  - path: findings/code/{ID}/05_planted.py
    label: "Planted tests: magnitude offsets on fit-sample hosts + synthetic saturated/clean stamps through the growth code"
  - path: findings/code/{ID}/06_pixel.py
    label: "Capped (<=6) L2 pixel/DQ vet of FLUX-LOSS-OUTLIER rows via range-request cutouts"
  - path: findings/code/{ID}/07_figs_entry.py
    label: "Figures, tables bundle and this entry (numbers read from measured tables)"
  - path: findings/code/{ID}/calcut.py
    label: "Range-request L2 cal cutout reader (copied from the sibling 1026 bright-flux code, unedited except docstring path)"
  - path: findings/code/{ID}/common.py
    label: "HTTP range helpers for calcut (copied with it)"
  - path: findings/code/{ID}/growthlib.py
    label: "Aperture growth-curve and DQ-count helpers (copied with calcut)"
  - path: findings/code/{ID}/RULES.md
    label: "Frozen rules with dated amendments A1/A2 (written before any Gaia success or matched bright flux)"
  - path: findings/code/{ID}/HANDOFF.md
    label: "Agent handoff log (status, TAP 503 retries, staging/validator record)"
  - path: findings/assets/{ID}/fig_onset.png
    label: "Residual vs Gaia G per filter (saturation onset plot)"
  - path: findings/assets/{ID}/fig_bright_resid.png
    label: "Bright-star residuals vs predicted mag with gate lines"
  - path: findings/assets/{ID}/fig_pointings.png
    label: "Per-pointing residuals for the largest gated outliers"
  - path: findings/assets/{ID}/fig_stamps.png
    label: "L2 stamp + DQ-saturated contact sheet for capped pixel-vet rows"
  - path: findings/assets/{ID}/tables.txt
    label: "Summary numbers, controls JSON, planted results, pixel vet, gated outlier table, frozen rules, Gaia query log"
  data_inputs: "Public STScI bucket roman/public/1007 L4 _cat.parquet (_0001 census, 2448 detector files slimmed on the fly, raws deleted) and L2 _cal.asdf range-request cutouts for <=6 capped rows; Gaia DR4 gaiadr4.gaia_source + vari_summary via ESA TAP (canary-gated; endpoint 503 retries logged in gaia_queries.log). Frozen RULES.md dated 2026-12-13 with amendments A1/A2 before any matched bright flux. Full row-level tables (matches.parquet, star_filter.csv, bright_measurements.csv) are rebuilt by run_all.sh and kept in the project work folder, bundled here where small."
summary_rows:
- label: "Bright sample"
  value: "{n_bright_box} Gaia DR4 stars G<13 in box; {n_bright_det} with >=1 Roman detection (_0001 census)"
  dim: "Box RA 293.55-295.30, Dec 45.80-46.90 expanded around the 17-pointing mosaic; NO-ROMAN-DETECTION rows listed in work tables"
- label: "Gated outliers"
  value: "{len(OB)} bright (G<13) star-filter rows ({ncat('FLUX-LOSS-OUTLIER')} flux-loss, {ncat('FLUX-EXCESS-OUTLIER')} flux-excess); {len(O)} at all G"
  dim: "Gate: |resid|>=max(0.20, 5 sigma_filter) mag, aper02 confirmation, >=2 same-sign pointings; per-filter validity gate sigma<=0.06 mag"
- label: "Per-filter fits"
  value: "see Measured section (8 filters)"
  dim: "Quadratic in BP-RP fitted on unsaturated controls (G 16-18) separately per filter"
- label: "Controls"
  value: "C1 false-outlier rates, C2 onset curve, C3 scramble, C4 split-half by pointing, C5 displaced positions in tables bundle"
  dim: "Identical frozen gate applied to controls; C5 expected ~0 bright matches at +60 arcsec Dec"
---
"""

body = f"""
# Roman saturated-flux recovery for bright Gaia DR4 stars in program 1007

Measurement only. No new object is claimed: every subject is a catalogued
Gaia DR4 star. Program 1007 ("WFI Bandpass Uniformity") imaged 17 pointings
in 8 filters (F062, F087, F106, F129, F146, F158, F184, F213) on
2026-11-14/15, 4 subpixel exposures per visit, 66.41188 s (F146 60.08694 s).
The catalogue census here uses exposure _0001 of each visit (136 exposures,
2448 detector catalogues; Amendment A1 in the rules bundle: the four
subpixel exposures are near-duplicates). There is one night, so replication
is across pointings, not dates.

## Method (frozen 2026-12-13, before any Gaia success or matched flux)

Gaia DR4 stars with G<18 in an expanded box were matched (PM-propagated to
2026.87, nearest detection within 2.5 arcsec, no flag/sharpness cuts at
measurement stage) to the slimmed _0001 catalogues. Per filter, a quadratic
(Gaia prediction) Roman mag = G + a + b*(BP-RP) + c*(BP-RP)^2 was fitted on
unsaturated controls (G 16-18, saturated-bit fraction 0, sharpness
0.3-1.3, >=3 detections in >=2 pointings; pre-declared widening to G>=15 if
<100 fit stars). A filter's residuals are tabled only if its fit passes the
validity gate (n_fit>=100 and robust sigma <=0.06 mag). Residual = measured
median Roman psf mag - predicted mag (positive = flux missing). A
star-filter is a gated FLUX-LOSS-OUTLIER iff residual >= max(0.20, 5 sigma)
mag, the aper02 residual is >=0.15 mag, and >=2 pointings have residuals
>=+0.15 mag (flux-excess mirrored). Stars whose BP-RP lies outside the fit
range are COLOUR-EXTRAPOLATED (no residual). Full frozen text: RULES.md in
the code bundle.

## Measured

Per-filter fits (controls only):

{chr(10).join('- '+l for l in fit_lines)}

Bright sample: {n_bright_box} Gaia DR4 stars with G<13 in the box;
{n_bright_det} have >=1 Roman detection in the census. Category counts over
bright star-filters: {cats}.

Match quality and the displaced control (C5, +60 arcsec in Dec):
{mcounts}

### Gated outlier table (headline, G<13 bright sample)

{len(OB)} bright rows pass every frozen gate ({ncat('FLUX-LOSS-OUTLIER')} flux-loss,
{ncat('FLUX-EXCESS-OUTLIER')} flux-excess; Amendment A4). The full gated table at all
G<18 has {len(O)} rows (composition by G bin in tables.txt; the non-bright gated rows
are the near-bright/mid-G onset population, also counted in controls C1/C2).

sep_med is the median Gaia-to-catalogue separation for the row (arcsec). For
unsaturated matches it is ~0.005 arcsec; for bright-star matches the median over
all bright matches is ~0.45 arcsec — saturated cores displace catalogue
centroids. Rows flagged EXTREME-CATALOGUE-FAILURE (resid_psf > +3 mag) have
matched-row fluxes that are not measurements of the star; the pixel vet below
shows the bright star present in the aperture with flux still recovering
beyond R30.

{chr(10).join(out_lines) if out_lines else '- none'}

Per-pointing residuals for the largest outliers are in fig_pointings.png;
the full per-pointing table for bright stars is rebuilt by run_all.sh
(pointing_table.csv in the work folder).

### Controls (same gate, no exemption)

{summary_txt}

Full control JSON (C1 rates, C2 onset bins per filter, C3 scramble, C4
split-half by pointing) is in tables.txt.

### Planted tests

{planted_txt}

Magnitude-offset planting adds delta mag to fit-sample hosts (psf and
aper02, and every pointing residual) and re-runs the identical gate; the
synthetic-stamp test runs a clean and a plateau+bleed synthetic through the
same aperture-growth code used for pixel vetting. Results are in
tables.txt and must pass before the outlier table above is read as gated
(no gate in this entry was moved after seeing bright residuals).

### Pixel vet (capped, confirmatory)

{chr(10).join(pv_lines) if pv_lines else '- no FLUX-LOSS-OUTLIER rows to vet (cap 6 not reached)'}

Every stamp was viewed (fig_stamps.png: log flux and DQ-saturated mask).
PASS-SATURATED-CORE means >=1 DQ-saturated pixel in the 3x3 core.
Pixel verdicts confirm or question the saturation reading; they do not move
rows into or out of the outlier table.

## Not checked / limitations

- kepbrightflux (program 1087 tile): its folders/object list are not on
  this host, so dedup is by program (1007 only) plus the Skydex position
  index; a star in the 1007/1087 overlap could appear in both entries as a
  repeat measurement (see Identifiers).
- Single night: a deficit vs a Gaia-mean prediction can also be intrinsic
  variability at the Roman epoch. The vari_summary flag is tabled per star;
  only rows with a saturated core at pixel level carry the physical
  saturation signature directly.
- Gaia BP-RP for very bright stars can be unreliable or absent
  (COLOUR-EXTRAPOLATED rows carry measured mags but no residual).
- _0001-only census (Amendment A1): fewer detections per star-filter than
  the full 544-exposure release; stars covered by <2 pointings in a filter
  are INSUFFICIENT-EPOCHS, not failures.
- SIMBAD per-star identity cones not run (every subject is already a
  catalogued DR4 source; recorded as not checked). Skydex index cones are
  the dedup check (results in HANDOFF.md / tables bundle).
- Pixel vet capped at 6 FLUX-LOSS rows (ranked resid descending).
"""
open(f"{DEST}/{ID}.md", "w").write(front + body)

# tables bundle
def rd(p, cap=None):
    if not os.path.exists(p): return "(missing)"
    t = open(p).read()
    return t if cap is None else t[:cap]
parts = []
parts.append("### summary_numbers.txt\n" + summary_txt)
parts.append("### controls_summary.json\n" + json.dumps(ctrl, indent=1))
parts.append("### planted_summary.txt\n" + planted_txt)
parts.append("### pixel_vet.csv\n" + (PV.to_csv(index=False) if len(PV) else "(none)"))
parts.append("### outlier_table.csv (ALL gated rows at G<18; headline bright G<13 subset listed in the entry)\n" + (O.to_csv(index=False) if len(O) else "(0 rows)"))
parts.append("### match_counts.json\n" + json.dumps(mcounts, indent=1))
parts.append("### audit.json (bucket census)\n" + json.dumps(audit, indent=1))
parts.append("### gaia_queries.log\n" + gaia_log)
parts.append("### RULES.md (frozen 2026-12-13 with Amendments A1/A2)\n" + rules_txt)
open(f"{DEST}/tables.txt", "w").write("\n\n".join(parts) + "\n")
for f in ("fig_onset.png", "fig_bright_resid.png", "fig_pointings.png", "fig_stamps.png"):
    src = f"{W}/{f}"
    if os.path.exists(src):
        import shutil; shutil.copy(src, f"{DEST}/{f}")
print("entry written", f"{DEST}/{ID}.md")
print("done")
