import os, sys, json, subprocess, datetime
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
"""Figures (viewed after generation), tables bundle, summary numbers and the
Skydex draft entry. Numbers only from staged CSVs in work/muse_1007nss/."""
sys.path.insert(0, "code/muse_1007nss")
from common import W
from nsslib import parse_sregion
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MplPoly

ID = "roman-1007-gaia-dr4-nss-orbital-disposition"
EDIR = f"skydex/muse_1007nss/{ID}"; os.makedirs(EDIR, exist_ok=True); os.makedirs(f"{W}", exist_ok=True)

D = pd.read_csv(f"{W}/disposition.csv", low_memory=False)
FP = pd.read_csv(f"{W}/footprint.csv", low_memory=False)
SH = pd.read_csv(f"{W}/shifted_controls.csv")
SIM = pd.read_csv(f"{W}/simbad_results.csv", low_memory=False) if os.path.exists(f"{W}/simbad_results.csv") else pd.DataFrame()
X = pd.read_csv(f"{W}/characterization_filter.csv", low_memory=False)
audit = json.load(open(f"{W}/audit.json"))
nbox = len(D); nin = int((D.disposition != "BOX-ONLY-OUTSIDE-FOOTPRINT").sum())
ndet = int((D.disposition == "IN-FOOTPRINT-ROMAN-DETECTED").sum())
nno = int((D.disposition == "IN-FOOTPRINT-NO-ROMAN-DETECTION").sum())
area = float(FP.area_deg2.sum())
nexp_used = len(pd.read_csv(f"{W}/exposures_used.csv")) if os.path.exists(f"{W}/exposures_used.csv") else 0
fin_all = pd.read_csv(f"{W}/simbad_finalists.csv", low_memory=False) if os.path.exists(f"{W}/simbad_finalists.csv") else D.iloc[0:0]
nfin = len(fin_all); ncap = int((fin_all.simbad_check == "IN_CAP").sum()) if len(fin_all) else 0
planted = open(f"{W}/planted_results.txt").read() if os.path.exists(f"{W}/planted_results.txt") else "(not run)"
p1 = next((l for l in planted.splitlines() if l.startswith("P1 planted")), "")
p2 = next((l for l in planted.splitlines() if l.startswith("P2 magnitude")), "")
s3l = next((l for l in planted.splitlines() if l.startswith("S3")), "")
real_det = int(SH.loc[SH["shift"] == "REAL", "n_roman_detected_2p5as"].iloc[0]) if len(SH) else 0
shifts_txt = "; ".join(f"{r['shift']}: {int(r.n_roman_detected_2p5as)}/{int(r.n_cohort)} detected, {int(r.n_in_footprint)} in footprint" for _, r in SH.iterrows())
# Skydex program check
try:
    cp = subprocess.run([sys.executable, "code/skydex/match.py", "--program", "1007"], capture_output=True, text=True, timeout=120)
    sky_prog = (cp.stdout or cp.stderr or "").strip()
except Exception as e:
    sky_prog = f"match.py failed {e!r}"
sky_first = sky_prog.splitlines()[0] if sky_prog else ""

def savefig(fig, name):
    path = f"{EDIR}/{name}"
    for dpi in (170, 140, 110, 90):
        fig.savefig(path, dpi=dpi); 
        if os.path.getsize(path) <= 145000: break
    print(name, os.path.getsize(path), flush=True)
    plt.close(fig)

# Fig1 map
fig, ax = plt.subplots(figsize=(9, 5.2))
for _, r in FP.iterrows():
    poly = parse_sregion(r.s_region)
    if len(poly) >= 3:
        ax.add_patch(MplPoly(poly, closed=True, fill=False, ec="#cccccc", lw=0.4))
sub = D[D.disposition == "BOX-ONLY-OUTSIDE-FOOTPRINT"]; ax.scatter(sub.ra_p, sub.dec_p, s=14, c="#999999", label=f"box-only ({len(sub)})")
sub = D[D.disposition == "IN-FOOTPRINT-NO-ROMAN-DETECTION"]; ax.scatter(sub.ra_p, sub.dec_p, s=34, c="#d95f02", marker="x", label=f"in-fp no Roman det ({len(sub)})")
sub = D[D.disposition == "IN-FOOTPRINT-ROMAN-DETECTED"]; ax.scatter(sub.ra_p, sub.dec_p, s=30, c="#2166ac", label=f"in-fp Roman detected ({len(sub)})")
if len(fin_all):
    cap = fin_all[fin_all.simbad_check == "IN_CAP"]
    ax.scatter(cap.ra_p, cap.dec_p, s=120, marker="*", c="#e31a1c", edgecolors="k", linewidths=0.5, label=f"SIMBAD finalists cap ({len(cap)})")
ax.set_xlabel("RA (deg, PM-propagated to 2026.87)"); ax.set_ylabel("Dec (deg)")
ax.set_title("Gaia DR4 NSS two-body-orbit systems in/near program 1007 footprint\n(detector polygons F213 _0001, grey)", fontsize=10)
ax.legend(fontsize=8, loc="best"); ax.ticklabel_format(useOffset=False, style="plain")
fig.tight_layout(); savefig(fig, "fig1_map.png")

# Fig2 funnel + characterization
fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))
cats = ["BOX-ONLY-OUTSIDE-FOOTPRINT", "IN-FOOTPRINT-NO-ROMAN-DETECTION", "IN-FOOTPRINT-ROMAN-DETECTED"]
vals = [int((D.disposition == c).sum()) for c in cats]
axes[0].barh(range(3), vals, color=["#999999", "#d95f02", "#2166ac"])
axes[0].set_yticks(range(3)); axes[0].set_yticklabels(["box-only", "in-fp\nno det", "in-fp\ndetected"], fontsize=8)
axes[0].set_xlabel("DR4 NSS systems (primary solution)"); axes[0].set_title(f"Disposition funnel\nbox n={nbox}", fontsize=9)
for i, v in enumerate(vals): axes[0].text(v+0.3, i, str(v), va="center", fontsize=9)
detD = D[D.disposition == "IN-FOOTPRINT-ROMAN-DETECTED"]
if len(detD):
    axes[1].hist(detD.n_filt_det, bins=np.arange(0.5, 9.5), color="#2166ac", edgecolor="white")
    axes[1].axvline(2.5, color="k", ls="--", lw=1)
axes[1].set_xlabel("Filters with >=1 Roman detection (of 8)"); axes[1].set_ylabel("Detected systems")
axes[1].set_title("Roman characterization:\nfilters per detected system\n(dashed = finalist >=3)", fontsize=9)
dd = detD[detD.f146_mag.notna() & detD.g_mag.notna()]
if len(dd):
    axes[2].scatter(dd.g_mag, dd.f146_mag, s=26, c="#2166ac")
    lo = min(dd.g_mag.min(), dd.f146_mag.min()); hi = max(dd.g_mag.max(), dd.f146_mag.max())
    axes[2].plot([lo, hi], [lo, hi], "k--", lw=0.8)
axes[2].set_xlabel("Gaia DR4 G (mag)"); axes[2].set_ylabel("Roman F146 PSF mag (median)")
axes[2].set_title("Detected systems:\nGaia G vs Roman F146 (descriptive)", fontsize=9)
fig.tight_layout(); savefig(fig, "fig2_funnel_char.png")

# Fig3 shifted controls
fig, ax = plt.subplots(figsize=(9, 4.2))
x = np.arange(len(SH)); w = 0.36
ax.bar(x-w/2, SH.n_in_footprint, w, label="in footprint", color="#bdbdbd")
ax.bar(x+w/2, SH.n_roman_detected_2p5as, w, label="Roman detected <=2.5as", color="#2166ac")
ax.set_xticks(x); ax.set_xticklabels(SH["shift"].tolist(), fontsize=9)
ax.set_ylabel("Systems (in-fp cohort)"); ax.set_title("Shifted-position controls (60 arcsec): real vs shifted, identical pipeline", fontsize=10)
ax.legend(fontsize=8)
for i, r in SH.iterrows():
    ax.text(list(SH.index).index(i), max(r.n_in_footprint, r.n_roman_detected_2p5as)+0.4, str(int(r.n_roman_detected_2p5as)), ha="center", fontsize=8)
fig.tight_layout(); savefig(fig, "fig3_shifted.png")

# tables bundle
with open(f"{EDIR}/tables.txt", "w") as f:
    f.write("### summary_counts\n")
    f.write(f"box_systems={nbox}\nin_footprint={nin}\nin_fp_no_roman_detection={nno}\nin_fp_roman_detected={ndet}\n")
    f.write(f"footprint_polygons={len(FP)} exposures_polys={FP.exp.nunique()} summed_area_deg2={area:.4f}\n")
    f.write(f"roman_cells_downloaded_or_reused={nexp_used}\nfinalists_ge3filt={nfin} simbad_cap={ncap}\n\n")
    f.write("### disposition.csv\n" + D.to_csv(index=False) + "\n")
    f.write("### characterization_filter.csv\n" + (X.to_csv(index=False) if len(X) else "(empty)\n") + "\n")
    f.write("### nss_systems_primary.csv\n" + pd.read_csv(f"{W}/nss_systems.csv", low_memory=False).to_csv(index=False) + "\n")
    f.write("### shifted_controls.csv\n" + SH.to_csv(index=False) + "\n")
    f.write("### planted_results.txt\n" + planted + "\n")
    f.write("### simbad_finalists.csv\n" + (fin_all.to_csv(index=False) if len(fin_all) else "(none)\n") + "\n")
    if len(SIM): f.write("### simbad_results.csv\n" + SIM.to_csv(index=False) + "\n")
    f.write("### simbad_queries.log\n")
    if os.path.exists(f"{W}/simbad_queries.log"): f.write(open(f"{W}/simbad_queries.log").read())
    f.write("\n### gaia_queries.log\n")
    if os.path.exists(f"{W}/gaia_queries.log"): f.write(open(f"{W}/gaia_queries.log").read())
    f.write("\n### skydex_program_1007.txt\n" + sky_prog + "\n")
    f.write("\n### exposures_used.csv\n")
    if os.path.exists(f"{W}/exposures_used.csv"): f.write(open(f"{W}/exposures_used.csv").read())
    f.write("\n### audit.json (summary)\n" + json.dumps({k: {kk: audit[k][kk] for kk in ("nkeys","filters","nexp_ids") if kk in audit[k]} if isinstance(audit.get(k), dict) else audit.get(k) for k in ("L2","L3","L4","visit_index")}, indent=1) + "\n")

summary = (f"box NSS systems (primary)={nbox}\nin_footprint={nin}\nBOX-ONLY={nbox-nin}\nIN_FP_NO_DET={nno}\nIN_FP_DETECTED={ndet}\n"
           f"finalists_ge3={nfin} cap={ncap}\nfootprint_area_deg2={area:.4f} polygons={len(FP)}\n{cats}\n{vals}\n{shifts_txt}\n{p1}\n{p2}\n{s3l}\nskydex_program_first_line={sky_first}\n")
open(f"{W}/summary_numbers.txt","w").write(summary)
print(summary)

# --- entry text ---
ra_c = float(FP.ra_c.mean()); dec_c = float(FP.dec_c.mean())
# epoch MJD: median start of used exposures if parseable else night mid 2026-11-14T19Z
epoch_mjd = 61358.79
try:
    eu = pd.read_csv(f"{W}/exposures_used.csv")
    t = pd.to_datetime(eu.start, errors="coerce")
    if t.notna().any():
        med = t.median(); epoch_mjd = (med - pd.Timestamp("1858-11-17")).total_seconds()/86400.0
except Exception:
    pass
def fmt(v, nd=3):
    try:
        v = float(v); return f"{v:.{nd}f}" if np.isfinite(v) else "—"
    except Exception: return "—"
dis_lines = []
for _, r in D.sort_values(["disposition","g_mag"]).iterrows():
    dis_lines.append(f"| {int(r.source_id)} | {r.ra_p:.5f} | {r.dec_p:.5f} | {fmt(r.g_mag,2)} | {r.solution_type} | {fmt(r.period,3)} | {fmt(r.eccentricity,3)} | {int(r.n_filt_det)} | {int(r.n_det_total)} | {fmt(r.f146_mag,2)} | {r.disposition} | {r.char_label} |")
sim_lines = []
if len(SIM):
    for _, r in SIM.iterrows():
        sim_lines.append(f"| {int(r.source_id)} | {r.ra_p:.5f} | {r.dec_p:.5f} | {int(r.finalist_rank)} | {r.simbad_n if pd.notna(r.simbad_n) else '—'} | {fmt(r.simbad_minsep,1)} | {r.simbad_verdict} | {r.skydex_verdict} |")
else:
    sim_lines.append("| (none) | — | — | — | — | — | — | — |")
sim_ok = (SIM.simbad_verdict.astype(str).str.startswith("NOT_CHECKED").sum() if len(SIM) else 0)
short = "Gaia DR4 NSS orbital systems in Roman 1007 footprint: disposition and one-night characterization"
assert len(short) <= 120, len(short)
claim = (f"Tables and gates only; no new object and no Roman orbital claim. In the expanded program-1007 box "
         f"(RA 293.55–295.30, Dec 45.80–46.90) Gaia DR4 nss_two_body_orbit joined to gaiadr4.gaia_source gives {nbox} primary NSS systems "
         f"(one per source_id); {nin} lie inside the actual 1007 detector footprint ({area:.3f} deg2 summed, F213 _0001 polygons), "
         f"of which {ndet} have a Roman L4 detection within 2.5 arcsec in the targeted _0001 cells (8 filters, one night 2026-11-14/15) "
         f"and {nno} have none. {nfin} detected systems meet the frozen finalist rule (>=3 filters) and {ncap} were SIMBAD-cone checked "
         f"(cap 12; {sim_ok} NOT CHECKED). Shifted controls (60 arcsec): {shifts_txt}. Roman adds one-night photometric characterization "
         f"only and cannot confirm or refute any DR4 orbit.")
# escape single quotes for YAML single-quoted claim
claim_q = claim.replace("'", "''")
files = [
 ("run_all.sh","Commands in order, with the load gate (wait >=40, never >=48, 1 worker)"),
 ("gated_run.py","Load-gated single-worker launcher"),
 ("common.py","TAP client, load gate, PM propagation, separations"),
 ("nsslib.py","Polygon parsing / point-in-polygon / edge distance"),
 ("00_audit.py","Bucket census of program 1007 + visit-index rows"),
 ("01a_probe.py","DR4 NSS schema probe (tables/columns, canaries; no box counts)"),
 ("01_gaia_nss.py","Gaia DR4 box + NSS join, primary-system selection"),
 ("02_footprint.py","Actual detector footprint from L2 _wcs s_region polygons"),
 ("03_roman.py","Targeted Roman L4 cells, matching, characterization, disposition"),
 ("04_controls_planted.py","60-arcsec shifted controls, box-only S3, planted P1/P2"),
 ("05_simbad.py","SIMBAD finalist cones + Skydex cones, canary-gated"),
 ("06_figs_entry.py","Figures, tables bundle, summary numbers and this entry"),
 ("RULES.md","Frozen dated rules 2026-12-13 with Amendments A1 (schema/dedup mechanics)"),
 ("HANDOFF.md","Handover note with counts, gates and what was not checked"),
 ("tables.txt","Disposition table, characterization, shifted/planted results, SIMBAD/Skydex logs"),
]
repro_files = "\n".join(f"  - path: findings/code/{ID}/{fn}\n    label: '{lab}'" for fn, lab in files)
repro_files += f"\n  - path: findings/assets/{ID}/fig1_map.png\n    label: 'Footprint map: box cohort vs in-footprint categories, SIMBAD finalists starred'\n  - path: findings/assets/{ID}/fig2_funnel_char.png\n    label: 'Disposition funnel, filters-per-system histogram, Gaia G vs Roman F146'\n  - path: findings/assets/{ID}/fig3_shifted.png\n    label: 'Shifted-position controls: real vs 60-arcsec shifts'"
entry = f"""---
id: {ID}
name: 'Gaia DR4 NSS orbital systems in the Roman program-1007 footprint: disposition and characterization'
short_description: '{short}'
claim: '{claim_q}'
claim_type: measurement
status: candidate
kind: roman-1007-gaia-dr4-nss-disposition
moving: false
discoverer: "@pmcao"
discovered_date: '2026-12-13'
viewer: figure
images:
  cutout: null
  cutouts: []
  cutout_label: null
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig1_map.png
  figure_caption: 'Program-1007 detector polygons (F213 _0001 s_region, grey) with Gaia DR4 NSS primary systems PM-propagated to 2026.87: box-only (grey dots), in-footprint with no Roman detection (orange x), in-footprint Roman-detected (blue dots), SIMBAD finalists within cap (red stars).'
coords:
  ra_deg: {ra_c:.5f}
  dec_deg: {dec_c:.5f}
  epoch_mjd: {epoch_mjd:.5f}
identifiers:
- Roman program 1007 (WFI Bandpass Uniformity), 17 pointings x 8 filters, 2026-11-14/15
- Gaia DR4 gaiadr4.nss_two_body_orbit (main table only) joined to gaiadr4.gaia_source
summary_rows:
- label: NSS systems in expanded box (primary per source)
  value: {nbox}
  dim: 'RA 293.55-295.30, Dec 45.80-46.90; all DR4 two-body-orbit solutions kept in tables (n_solutions per source)'
- label: inside actual 1007 footprint
  value: {nin}
  dim: 'F213 _0001 detector polygons ({len(FP)} polygons, {FP.exp.nunique()} exposures), summed area {area:.3f} deg2; PM-propagated positions'
- label: in-footprint, Roman detected (<=2.5as, targeted _0001 cells)
  value: {ndet}
  dim: 'one night only; characterization is photometric, not orbital'
- label: in-footprint, no Roman detection
  value: {nno}
  dim: 'nearest targeted-cell row >2.5as (or no row); see disposition table'
- label: SIMBAD finalists (>=3 filters, cap 12)
  value: '{ncap} checked of {nfin} eligible'
  dim: '30as cone, 2as identity; NOT CHECKED rows recorded per row in tables'
- label: shifted controls (60as)
  value: '{shifts_txt}'
  dim: 'identical footprint+match pipeline at shifted positions (S1/S2); S3 box-only spillover in tables'
viewer_data:
  export_pill: '1007 DR4 NSS: {nbox} in box, {nin} in footprint, {ndet} Roman-detected (one night)'
reproduce:
  command: sh findings/code/{ID}/run_all.sh
  files:
{repro_files}
  repo: null
  data_inputs: 'Roman program 1007 public L2 _wcs (footprint) and L4 per-detector catalogues via the STScI public bucket (anonymous HTTPS; targeted _0001 cells only, sibling muse_1007brightflux slim cache read-only where a needed cell already existed, logged in exposures_used.csv); Gaia DR4 via ESA TAP (gaiadr4.nss_two_body_orbit + gaiadr4.gaia_source, canary-gated); SIMBAD Harvard TAP mirror cones (generic client name, canary-gated); Skydex index via match.py. Release visit index work/transients/followup/CT1_third_roman_visits.csv for per-filter exposure mapping. Frozen RULES.md dated 2026-12-13 with Amendment A1.'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1007 (WFI Bandpass Uniformity, 17 pointings x 8 filters, 2026-11-14/15), public products via STScI; Gaia DR4 (ESA TAP)'
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman WFI commissioning (public release) + Gaia DR4
  release: program 1007 L2/L4 as listed 2026-12-13; Gaia DR4 TAP queried 2026-12-13
  usage_rules: Public NASA mission data via STScI; Gaia DR4 via ESA. Cite the missions and archives.
known_check:
  date: '2026-12-13'
  sources:
  - 'Gaia DR4 (this entry, ESA TAP): gaiadr4.nss_two_body_orbit joined to gaiadr4.gaia_source in the expanded box; canaries logged in tables.txt'
  - 'SIMBAD Harvard TAP mirror: 30as cones per cap finalist (2as identity), canary-gated; failures NOT CHECKED per row'
  - 'Skydex index: match.py --program 1007 and 10as cones per cap finalist; outcomes in tables.txt'
  result: 'Subjects are catalogued DR4 NSS systems by construction. SIMBAD/Skydex outcomes are identity checks only and do not confirm or refute any orbit; per-row outcomes in the SIMBAD-finalists table below and tables.txt.'
reported_to: not yet
---

## Evidence
This entry dispositions Gaia DR4 non-single-star orbital systems against Roman program 1007. It starts from the DR4 side: every primary NSS system in the expanded box (one row per source_id, Orbital-containing solution types preferred per frozen Amendment A1, all solutions retained in tables.txt) is tested against the actual detector footprint, then against targeted Roman L4 catalogue cells. No new Roman object is claimed and no orbit is tested with Roman data: program 1007 spans a single night (2026-11-14/15), so Roman contributes a one-epoch, eight-filter photometric characterization (detections, PSF/aperture magnitudes, sharpness/extended/flags) and nothing orbital.

**Footprint coverage.** The footprint is real geometry, not the box: s_region polygons from the L2 _wcs.asdf of every F213 _0001 exposure (17 exposures × 18 detectors). {nin} of {nbox} box systems fall inside at PM-propagated (2026.87) positions; {nbox-nin} are box-only. Edge cases (within 2 arcsec of a polygon edge) are flagged in tables.txt; the _0002–_0004 subpixel exposures shift footprints by only ~0.1 arcsec (sibling visit-index check) and are not used.

**Roman characterization.** Targeted cells are the containing detector (plus 0.02-degree neighbours) of each in-footprint system, for the matched per-filter _0001 exposure of that pointing: {nexp_used} cells. A system is Roman-detected if any cell has a row within 2.5 arcsec at S/N>=5 (no flag cut at match stage). {ndet} systems are detected, {nno} in-footprint systems are not. Per-filter medians, MAD scatter, sharpness and extended/saturation fractions are in tables.txt (characterization_filter.csv section); Figure 2 shows filters-per-system and Gaia G versus Roman F146 descriptively (no zero-point or variability claim is made from a single night).

**Shifted controls.** The identical footprint+match pipeline at 60-arcsec shifted positions gives: {shifts_txt}. These counts are the chance-match context for the detected fraction; they do not promote or demote any catalogued NSS system. Box-only systems matched in the downloaded cells at their true positions (S3 edge-spillover check): {s3l}.

**Planted tests (run before finalists were tabled).** {p1} {p2}.

## Disposition table (one row per primary NSS system)

| source_id | RA_p | Dec_p | G | solution_type | period (d) | ecc | n_filt | n_det | F146 | category | char |
|---|---|---|---|---|---|---|---|---|---|---|---|
""" + "\n".join(dis_lines) + f"""

Categories: BOX-ONLY-OUTSIDE-FOOTPRINT (in expanded box, in no detector polygon); IN-FOOTPRINT-NO-ROMAN-DETECTION; IN-FOOTPRINT-ROMAN-DETECTED (char labels POINT-LIKE / EXTENDED-LEANING, +SAT-FLAGGED where saturated-bit fraction >=0.5). Orbital parameters are DR4 table values exactly as published, attributed to DR4; they are not refit here. n_solutions, errors, semi-amplitudes, significance and gof are in tables.txt.

## SIMBAD finalists

Frozen finalist rule: in-footprint, Roman-detected, >=3 filters with a detection; ranked by n_filters descending, then Gaia G ascending, then period ascending; cap 12. {nfin} systems are eligible, {ncap} checked. SIMBAD is a Harvard-mirror 30-arcsec cone with 2-arcsec identity; a hit records prior catalogue identity only.

| source_id | RA_p | Dec_p | rank | n_in_30as | min_sep (as) | SIMBAD verdict | Skydex verdict |
|---|---|---|---|---|---|---|---|
""" + "\n".join(sim_lines) + f"""

## Measured
- Box cohort: {nbox} primary DR4 NSS systems (all solutions in tables.txt); {nin} in actual footprint, {nbox-nin} box-only.
- Footprint: {len(FP)} polygons over {FP.exp.nunique()} F213 _0001 exposures, summed area {area:.3f} deg2 (planar, cos(dec) applied).
- Roman targeted cells: {nexp_used} (exp, detector, filter) _0001 cells; {ndet} detected, {nno} in-footprint undetected (2.5 arcsec, S/N>=5).
- Controls: {shifts_txt}. {s3l}
- Planted: {p1} {p2}
- Skydex program check (match.py --program 1007): {sky_first}

## Inferred
- The detected fraction among in-footprint NSS systems is a coverage/brightness statement about this one-night targeted census, read against the shifted-position counts — not a binary-confirmation rate. A non-detection means no targeted-cell row within 2.5 arcsec on 2026-11-14/15; it says nothing about the DR4 orbit.
- No period, eccentricity or multiplicity conclusion is drawn from Roman data, and DR4 completeness in this box is not assessed.

## Confidence
Dispositions rest on (a) canary-gated TAP queries logged in tables.txt, (b) parsed s_region polygons from the _0001 _wcs files, and (c) targeted catalogue matches with achieved separations tabled per system. The main judgements are the frozen ones in RULES.md (2.5 arcsec radius from muse_1007brightflux; _0001-only census; primary-solution priority in Amendment A1); each is stated where it bites.

## Left out
- Other DR4 NSS tables (nss_two_body_orbit_supp, nss_multiple_orbits, nss_masses, nss_multiplicity, nss_resolved_pair, acceleration/non-linear/variability-induced-motion tables): not queried; scope is the main two-body-orbit table only (Amendment A1).
- NSS systems in the box with Gaia G>=18: outside the cohort (Amendment A3; the all-magnitude TAP box query failed after 8 attempts under server load, logged in tables.txt, so the G<18 parent was used). Any G>=18 NSS system in the footprint is therefore not dispositioned here; this is a stated coverage limit, not a non-detection.
- _0002–_0004 subpixel exposures: not used (near-duplicates, sibling census); a system whose only detection would be in those exposures could be missed — bounded by the shifted controls and stated here.
- Pixel vetting / L2 stamps: not run. No new Roman object is claimed, so stamps would confirm only that a catalogued star is on pixels; the latent/persistence test is likewise not a gate (subjects are catalogued multi-filter Gaia sources, not faint single-date claims).
- NED: not queried (SIMBAD only, per brief). Orbital refitting, radial-velocity or epoch-astrometry checks: not done.
- progress-muse.md and PLAN_BACKGROUND.md: not present on this host (checked 2026-12-13); dedup is by program+observable plus Skydex cones, and against sibling muse_1026nss (program 1026, single exposure) structurally by disjoint footprints (see RULES.md Amendment A1).

## Open questions
- If later Roman programs revisit these pointings at other epochs, the same frozen disposition can be extended to a multi-epoch characterization; orbital testing would still need the DR4 epoch astrometry/spectroscopy, not Roman photometry alone.
- Whether the _supp / multiple-orbits tables add systems in this footprint is a stated scope question for a follow-up, not assessed here.

## Reproduce
Code and rules are staged under findings/code/{ID}/ (run_all.sh lists the commands in order, 1 worker, load-gated: wait while 1-min load >=40, never start at >=48). Inputs: Roman program-1007 L2 _wcs and targeted L4 catalogues from the STScI public bucket, Gaia DR4 via ESA TAP, SIMBAD Harvard TAP, Skydex index. Python 3.12 with numpy, pandas, scipy, matplotlib, pyarrow and asdf. Raw catalogues are downloaded one at a time and deleted after slimming; tables.txt carries every resulting table.

## Corrections
None yet.
"""
open(f"{EDIR}/{ID}.md","w").write(entry)
print("entry written", len(entry), "short len", len(short))
