import os, json, shutil
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import numpy as np, pandas as pd
W = "./work/muse_bulgebrightflux"
ID = "roman-gaia-dr4-bulge-bright-flux-recovery-measurement"
S = "./skydex/muse_bulgebrightflux/" + ID
os.makedirs(S, exist_ok=True)
def rd(name):
    p = W + "/" + name
    return pd.read_csv(p) if os.path.exists(p) else pd.DataFrame()
def rdt(name):
    p = W + "/" + name
    return open(p).read() if os.path.exists(p) else ""
law_f = rd("law_filter.csv"); law_sf = rd("law_subfield_filter.csv"); cal = rd("calibration.csv")
unk = rd("UNKNOWN-OBJECTS.csv"); bt = rd("targets_bright.csv")
n_bright_src = int(bt.source_id.nunique()) if len(bt) else 0
n_head = int(law_f.n.sum()) if len(law_f) else 0
def fmt(x, p=3):
    return "nan" if not np.isfinite(x) else f"{x:.{p}g}"
def q(s):
    return json.dumps(str(s))
law_lines = "; ".join(f"{r.filt}: median R_crowd_corr {fmt(r.med_Rcrowd)} (n={int(r.n)}, R_kron {fmt(r.med_Rkron)}, secondary F_tot R_corr {fmt(r.med_Rcorr)})" for r in law_f.itertuples()) if len(law_f) else "no Tier-A headline rows"
cal_lines = "; ".join(f"{r.filt}: ncal={int(r.n_keep)}/{int(r.n)}, RMS {fmt(r.rms_dex)} dex" for r in cal.itertuples()) if len(cal) else "none"
sub_lines = "; ".join(f"sub{int(r.subfield)}/{r.filt}: {fmt(r.med_Rcrowd)} (n={int(r.n)})" for r in law_sf.itertuples()) if len(law_sf) else "none"
cal_lines = cal_lines.replace("RMS nan dex", "no fit (n<30 clean controls)")
CODE_FILES = ["run_all.sh","gated_run.py","calio.py","est.py","l4io.py","01_select.py","02_measure.py","02b_planted.py","03_analyse.py","04_fig.py","05_build_entry.py","RULES.md","tables.txt","UNKNOWN-OBJECTS.csv"]
rep_files = ["findings/code/" + ID + "/" + f for f in CODE_FILES] + ["findings/assets/" + ID + "/" + f for f in ("fig_ratio.png","fig_growth.png","fig_nn.png","fig_subfield.png","fig_detector.png","fig_stamps.png")] + ["findings/" + ID + ".md"]
rep_lines = "\n".join("    - " + q(f) for f in rep_files)
unk_line = f"Frozen-gate outliers: {len(unk)} flagged rows, {unk.source_id.nunique() if len(unk) else 0} unique Gaia sources (UNKNOWN-OBJECTS)"
gate_txt = rdt("outlier_gate.txt")
claim = ("Measurement only; no new source is claimed. Gaia DR4 stars with G<13 in Roman bulge program 1054 "
 "(23 frozen exposures: 18 core-field exposures in F146/F087/F213 on 2026-09-29/30 plus one earliest exposure in each of F062/F106/F129/F158/F184) "
 f"were matched to Level-4 rows ({n_bright_src} unique bright sources attempted) and measured on Level-2 stamps with a crowding-aware "
 "aperture-growth estimator (neighbour masking; circular growth to R=100 px plus beyond-aperture corridors to 200 px; a truncated "
 "crowding-aware flux at Rc<=0.5*nn_sig_px is also tabulated). Gaia-predicted Roman fluxes come from per-filter calibrations "
 f"log10(psf_flux)=a+b*G+c*(BP-RP)+d*(BP-RP)^2 on unsaturated controls ({cal_lines}); stamp totals are corrected by the per-filter "
 f"control stamp/psf median. Headline rows are frozen NN Tier A (nearest source with >=1 percent of the target catalogue flux at >=10 px and not an ambiguous blend, Amendment A3) "
 f"passing quality cuts (n={n_head}): {law_lines}. Per-subfield x filter headline medians: {sub_lines}. "
 "Per-filter/G-bin/subfield/detector/NN-bin medians, growth curves, corridor fractions, Tier-B (5-10 px) secondary rows and "
 "catalogue kron/psf comparisons are in the attached tables. Frozen-gate flux-ratio outliers are listed in UNKNOWN-OBJECTS.csv "
 "with repeatability dispositions; none is claimed as a new object. A planted-PSF test on real Level-2 bulge images validates the "
 "estimator (planted_proof in tables). F146 is excluded from the headline law (Amendments A6/A8): its Tier-A median separation is 0.83 arcsec and it has zero controls within 0.5 arcsec, so catalogue matches there are mostly random neighbours and no Gaia-predicted flux can be assigned; F129 is likewise excluded for lack of calibration controls (27 within 0.5 arcsec, below the frozen n>=30 fit rule). Their rows are retained flagged in the tables. Retained headline filters are F062, F087, F106, F158, F184 and F213 (Tier-A median separations 0.024-0.151 arcsec). This is the bulge-1054 counterpart of the deep-field bright-flux measurement "
 "(muse_gaiadr4brightflux, 1049/1062/1084) and the LMC counterpart (muse_gaiadr4lmcbright, 1018/1006); it adds the frozen "
 "significant-neighbour-distance tiers that bulge crowding requires.")
short = "Gaia DR4 G<13 stars in Roman bulge 1054: crowding-aware stamp flux recovery vs Gaia-predicted fluxes, per subfield/filter"
if len(short) > 120: short = short[:120].rsplit(" ",1)[0]
obs = "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1054 (bulge time-domain survey); data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia positions and magnitudes are from the public Gaia DR4 release (cached project cone tiles, read-only)."
pts = json.dumps([[float(i+1), float(r.med_Rcrowd), 0.0] for i, r in enumerate(law_f.itertuples())]) if len(law_f) else "[]"
head = []
head.append("---")
head.append("id: " + ID)
head.append("name: " + q("Roman bulge (1054) saturated photometry of bright Gaia DR4 stars (G<13): crowding-aware stamp flux recovery vs Gaia-predicted fluxes"))
head.append("short_description: " + q(short))
head.append("claim: " + q(claim))
head.append("claim_type: measurement")
head.append("status: candidate")
head.append("kind: bright-star-flux-recovery-measurement-bulge")
if n_head >= 2:
    head.append(f"batch_count: {n_head}")
head.append("moving: false")
head.append("discoverer: " + q("@pmcao"))
head.append("discovered_date: " + q("2026-12-13"))
head.append("viewer: data-plot")
head.append("images:")
head.append("  cutout: null")
head.append("  cutout_label: null")
for src, lab in [("fig_ratio.png","Stamp-recovered/Gaia-predicted flux ratio R_crowd_corr vs Gaia G and vs Gaia-predicted Roman AB, per filter (Tier A dots, Tier B x); black line = 1."),
 ("fig_growth.png","Median aperture growth F(R)/F_pred (uncorrected) per filter: bright Tier-A G<13 stars (solid) vs unsaturated controls (dashed)."),
 ("fig_nn.png","Median R_crowd_corr by frozen nearest-significant-neighbour distance bin (px), quality rows; counts labelled."),
 ("fig_subfield.png","Per-subfield (0-5) x filter median R_crowd_corr for Tier-A headline rows."),
 ("fig_detector.png","Per-detector median R_crowd_corr for Tier-A bright stars (all filters pooled); numbers are counts."),
 ("fig_stamps.png","Level-2 stamp examples for the brightest bright star per filter present, asinh stretch; saturated cores and trails as imaged.")]:
    head.append("  cutouts:")
    head.append("  - src: findings/assets/" + ID + "/" + src)
    head.append("    label: " + q(lab))
    break
for src, lab in [("fig_growth.png","Median aperture growth F(R)/F_pred (uncorrected) per filter: bright Tier-A G<13 stars (solid) vs unsaturated controls (dashed)."),
 ("fig_nn.png","Median R_crowd_corr by frozen nearest-significant-neighbour distance bin (px), quality rows; counts labelled."),
 ("fig_subfield.png","Per-subfield (0-5) x filter median R_crowd_corr for Tier-A headline rows."),
 ("fig_detector.png","Per-detector median R_crowd_corr for Tier-A bright stars (all filters pooled); numbers are counts."),
 ("fig_stamps.png","Level-2 stamp examples for the brightest bright star per filter present, asinh stretch; saturated cores and trails as imaged.")]:
    head.append("  - src: findings/assets/" + ID + "/" + src)
    head.append("    label: " + q(lab))
head.append("  crosshair: false")
head.append("  fov_arcsec: null")
head.append("  survey: auto")
head.append("  blink_surveys: []")
head.append("  scale_label: null")
head.append("  figure: null")
head.append("  figure_caption: null")
head.append("coords:")
head.append("  ra_deg: null")
head.append("  dec_deg: null")
head.append("  epoch_mjd: null")
head.append("identifiers:")
head.append("- Gaia DR4 (cached bulge cone tiles, read-only)")
head.append("- Roman WFI program 1054")
head.append("summary_rows:")
head.append("- label: Searched")
head.append("  value: " + q("23 exposures in program 1054 (18 core F146/F087/F213 field exposures 2026-09-29/30 + 5 earliest other-filter exposures); Gaia DR4 G<13 matched to Roman L4, stamp-measured on L2 with neighbour masking"))
head.append("  dim: " + q("Cached DR4 bulge tiles from the project Gaia wave (read-only); unsaturated controls G 13-17.5 calibrate each filter"))
head.append("- label: Recovery law (Tier A)")
head.append("  value: " + q(law_lines))
head.append("  dim: " + q("R_crowd_corr = stamp F(Rc) crowding-aware truncated flux / Gaia-predicted psf-equivalent / C_Rc control correction (Amendment A5; F_tot R_corr secondary); Tier A = nearest >=1% flux neighbour >=10 px and no second row within 1.5 arcsec at >=25% of matched flux (Amendment A3), quality rows"))
head.append("- label: Per subfield x filter")
head.append("  value: " + q(sub_lines))
head.append("  dim: " + q("Subfields 0-5 are the code/bulge core field centres; other-filter exposures carry the nearest-centre label (diagnostic, distances in tables)"))
head.append("- label: Calibration")
head.append("  value: " + q(cal_lines))
head.append("  dim: " + q("Per-filter log10(psf_flux) vs G and BP-RP on unsaturated controls; G<13 use is an extrapolation along the fitted G term, stated in the entry"))
head.append("- label: Unknown objects")
head.append("  value: " + q(unk_line))
head.append("  dim: " + q("Repeatable vs single-exposure dispositions recorded; no new object claimed"))
head.append("credit:")
head.append("  observed_by: " + q(obs))
head.append("  measured_by: " + q("@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"))
head.append("  found_by: " + q("@pmcao, with Muse Ember 1.1 (AI agent)"))
head.append("data:")
head.append("  survey: " + q("Roman Space Telescope WFI commissioning data, program 1054; Gaia DR4 cached bulge cone tiles"))
head.append("  release: " + q("First public Roman commissioning release (bucket listing of 2026-12-09); Gaia DR4 release of 2026-12-02"))
head.append("viewer_data:")
head.append("  export_pill: " + q("Bulge bright-end flux recovery: tables give median R_corr per filter, subfield, G/NN bin and detector"))
head.append("  plot:")
head.append("    mode: line")
head.append("    x_label: " + q("Filter index (sorted filters present)"))
head.append("    y_label: " + q("Median R_crowd_corr, Tier A (G<13)"))
head.append("    y_ref: 1.0")
head.append("    series:")
head.append("    - label: " + q("Median R_corr per filter"))
head.append("      color: " + q("#257de0"))
head.append("      points: " + pts)
head.append("reproduce:")
head.append("  command: " + q("bash findings/code/" + ID + "/run_all.sh (run from the project root; steps are load-gated, 1 worker, nice/ionice, single-threaded; full anonymous public-archive reproduction)"))
head.append("  data_inputs: " + q("Anonymous read-only public Roman bucket (program 1054 Level-4 catalogues by HTTP range reads and Level-2 calibrated images by HTTP range reads; images not written to disk), the cached key index data/index/keys.tsv and exposures_1054.csv, and cached Gaia DR4 bulge cone tiles (read-only project inputs named in 01_select.py)"))
head.append("  files:")
head.append(rep_lines)
head.append("---")
head.append("")
body_txt = """
## Evidence

True-flux recovery for saturated stars was explicitly left out of the satbleed entry (PR1093, bleed trail lengths only) and is measured here for bulge program 1054 against Gaia DR4 fluxes, with the crowding treatment bulge fields require: the deep-field counterpart (1049/1062/1084) and the LMC counterpart (1018/1006) use the same stamp/corridor estimator without a significant-neighbour gate, whereas in 1054 the median any-flux nearest-neighbour distance is about 0.7 arcsec, so the frozen gate uses the nearest neighbour carrying at least 1 percent of the target catalogue flux (Tier A >=10 px and not ambiguous-blend, Tier B 5-10 px, Tier C <5 px or ambiguous excluded from headline ratios; Amendment A3 rescaled the original >=40/20-40/<20 px tiers before any ratio, because the >=40 px tier was empty in 1054 catalogue counts). Novelty gate, exposure rule, NN tiers, estimator, calibration, splits and the outlier gate were written in the dated RULES.md before any flux ratio was computed.

## Measured

- **Sample.** 23 frozen exposures (exposures_selected.csv): core fields 0-5 (earliest night-2 exposure per field in F146, F087, F213) plus the earliest exposure in each of F062, F106, F129, F158, F184. Gaia DR4 G<13 stars propagated to each exposure epoch and matched within 1.5 arcsec to Level-4 rows (__NBRIGHT__ unique bright sources); controls are matched G 13-17.5 stars with unsaturated catalogue photometry (image_flags bit 2 clear, S/N>20, point-like). Per-exposure counts, tiers and failures are in select_summary.txt/tables.
- **Estimator.** Level-2 range reads, sky = per-stamp local annulus median (finite neighbour-unmasked pixels at radius >50 px; Amendment A4 after control C_filt diagnostics showed detector-median sky leaves bulge crowding background in the disc), 401x401 stamps, neighbour pixels within 4 px of other catalogue sources masked (8-px core never masked). Aperture growth R=5..100 px; F_tot = F(100) + four beyond-100 corridor segments (5 px wide, to 200 px). Crowding-aware truncated flux F_crowd = F(Rc) with Rc the largest growth radius <= min(100, max(10, 0.5*nn_sig_px)), corrected per (filter,Rc) from controls. NaN saturated-core pixels contribute zero; nanfrac_core11 makes the loss auditable. Quality (Amendment A7): maskfrac100<=0.50 and all beyond-100 corridor maskfracs<=0.60, with median maskfrac100 tabulated per cell - the original 0.15/0.30 thresholds removed 100 percent of F062/F106 Tier-A rows by selecting catalogue depth (see RULES.md A7).
- **Gaia prediction.** Per filter log10(psf_flux)=a+b*G+c*(BP-RP)+d*(BP-RP)^2 on unsaturated controls with 3x4-sigma clipping (__CAL__); bright F_pred extrapolates the linear G term below G=13 (stated wherever used). Stamp totals are divided by the per-filter control stamp/psf median C_filt, so controls recover 1 by construction and bright ratios measure saturation/crowding loss beyond the measurement baseline. Catalogue kron/psf ratios to the same F_pred are tabulated alongside.
- **Recovery law.** Headline (Tier A, quality): __LAW__. Per-subfield x filter: __SUB__. Tier-B (5-10 px significant neighbour) medians, NN-bin medians, growth curves, corridor fractions per direction/G-bin, per-detector medians and the crowding-aware R_crowd law are in the attached tables (law_*.csv, growth.csv, corridors.csv concatenated in tables.txt). A shifted-stamp (+41,+41 px) control and the planted-PSF proof (small-radius F5 recovery about 0.99 in every filter; large-aperture F_tot fractions reported as the bulge crowding diagnostic, Amendment A5; clipped case reported) are in summary/planted tables. Planted centre/mask follows dated Amendment A1 (bulge catalogue density; see RULES.md).
- **Outliers / unknown objects.** Frozen gate: within each filter (Tier A; preregistered Tier A+B fallback if Tier-A n<20), flag |log10 R_corr - median| > max(0.30 dex, 5*MAD-sigma). UNKNOWN-OBJECTS.csv lists every flagged row with fluxes, NN tier/distance, flags, NaN/mask fractions and repeat counts; dispositions separate repeatable deviants from single-exposure deviants. No flagged source is claimed as new. Flagged rows should be read with their sep column: separations near 1 arcsec (vs <0.05 arcsec for clean matches in retained filters) indicate likely mismatched catalogue neighbours in these crowded fields rather than variability. Gate numbers: __GATE__ Skydex index check (match.py, 10 arcsec radius, index commit 51d3e79): 1 of the 18 flagged sources (4056601047883276800, the extreme bp_rp=6.47 row) lies 6-9 arcsec from two table rows of the published microlensing candidate roman-j174700-285411-microlensing-candidate; no other flagged source matches any Skydex finding within 10 arcsec.

## Inferred

For a G<13 star in these bulge fields/filters, the tables predict what fraction of its Gaia-predicted flux a neighbour-masked stamp sum (aperture plus corridors, or the Rc-truncated crowding-aware sum) recovers, how that fraction depends on subfield, filter and nearest-significant-neighbour distance, and how much the shipped catalogue kron/psf fluxes lose by comparison. Where Tier-A medians sit well below 1, catalogue fluxes of such stars should not be used without stamp-level recovery; Tier-B rows quantify the additional crowding sensitivity rather than hiding it behind an any-flux NN cut that would discard the whole bulge bright sample.

## Confidence

Highest where control counts are large and calibration RMS small (calibration.csv) and where n per (subfield,filter) cell is >=8 (cells below that are flagged unreliable in the tables). Lower for the brightest G bins (few sources, largest extrapolation, saturated-core NaN differences), for Tier-B/C rows (crowding), and for any single-exposure outlier. The planted test bounds estimator arithmetic on real bulge images; it is not a sensitivity claim for real saturated cores beyond the clipped case reported.

## Left out

- Programs/fields outside 1054 (deep-field and LMC counterparts are separate entries), stars fainter than G=13, apertures beyond R=100 px plus 200-px corridors, and the trailed 2026-09-15/16 first exposures (excluded by the frozen night-2 core rule).
- A parametric R(G) fit beyond binned medians; medians with MAD scatter are the law as tabulated.
- Variability/binary confirmation of flagged sources (no light-curve or Gaia NSS adjudication attempted; UNKNOWN-OBJECTS is the deliverable for coordinator follow-up).
- Known-object/TNS checks: not applicable, no new source claimed. Latent-image test: not applicable as a source-claim test (known bright Gaia stars in their own saturating exposures, not new single-date faint sources), stated here as required.

## Open questions

- Do repeatable UNKNOWN-OBJECTS deviants persist across filters/exposures consistently with variability or binarity, and do Gaia NSS indicators (not used here) explain them?
- Does the NN-tier dependence extrapolate to Tier C (<20 px), where neighbour cores enter the unmasked 8-px core region?

## Reproduce

The code bundle contains the dated frozen rules (RULES.md, with Amendment A1), the catalogue-only selection from cached Gaia DR4 bulge tiles and remote Level-4 range reads, the Level-2 range-read stamp measurement, the planted proof, the analysis, figures and this builder. run_all.sh lists every step in order (load-gated: wait while 1-min load >=40, never start at >=48; 1 worker; nice -n 19 ionice -c3; single-threaded libraries). Level-2 images are not bundled; row-level measurements are rebuilt by the scripts, derived tables are concatenated in tables.txt and UNKNOWN-OBJECTS.csv is attached separately.
"""
body_txt = body_txt.replace("__NBRIGHT__", str(n_bright_src)).replace("__CAL__", cal_lines).replace("__LAW__", law_lines).replace("__SUB__", sub_lines).replace("__GATE__", gate_txt.strip().replace(chr(10), " "))
open(S + "/" + ID + ".md", "w").write("\n".join(head) + body_txt)
parts = []
for name in ("exposures_selected.csv","calibration.csv","aperture_correction.csv","aperture_correction_Rc.csv","law_filter.csv","law_filter_Gbin.csv","law_Gbin.csv","law_subfield.csv","law_subfield_filter.csv","law_filter_predAB.csv","law_tierB_filter.csv","law_nnbin.csv","law_filter_nnbin.csv","law_crowd_filter_Rc.csv","growth.csv","corridors.csv","per_detector.csv","per_detector_filter.csv","planted_proof.csv"):
    p = W + "/" + name
    if os.path.exists(p): parts.append("### " + name + "\n" + open(p).read())
for name in ("select_summary.txt","planted_summary.txt","shifted_summary.txt","outlier_gate.txt","summary.txt"):
    p = W + "/" + name
    if os.path.exists(p): parts.append("### " + name + "\n" + open(p).read())
open(S + "/tables.txt", "w").write("\n".join(parts))
if os.path.exists(W + "/UNKNOWN-OBJECTS.csv"): shutil.copy(W + "/UNKNOWN-OBJECTS.csv", S + "/UNKNOWN-OBJECTS.csv")
print("built entry, unknown rows:", len(unk), "headline n:", n_head)
