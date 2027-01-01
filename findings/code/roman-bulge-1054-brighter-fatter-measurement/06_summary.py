#!/usr/bin/env python3
"""Tables bundle + Skydex entry + HANDOFF numbers, read from measured tables.
Wording branches on the frozen detection rule (detection.csv, gated groups)
and frozen pixel rule (pixel_summary.csv vs per-subfield F146 catalogue
slopes) only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd

WORK = "work/muse_bulgebf"
ID = "roman-bulge-1054-brighter-fatter-measurement"
SKY = f"skydex/muse_bulgebf/{ID}"
os.makedirs(SKY, exist_ok=True)


def fmt(x, nd=5):
    try:
        return f"{float(x):+.{nd}f}"
    except Exception:
        return "nan"


def main():
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    per_sf_det = pd.read_csv(f"{WORK}/slopes_per_subfield_detector.csv")
    amp = pd.read_csv(f"{WORK}/amplitudes.csv")
    det = pd.read_csv(f"{WORK}/detection.csv")
    ctl = pd.read_csv(f"{WORK}/controls.csv")
    iso = pd.read_csv(f"{WORK}/slopes_isolation.csv")
    try:
        sens = pd.read_csv(f"{WORK}/slopes_sensitivity.csv")
    except Exception:
        sens = pd.DataFrame()
    try:
        pixs = pd.read_csv(f"{WORK}/pixel_summary.csv")
    except Exception:
        pixs = pd.DataFrame()
    summ = open(f"{WORK}/summary_numbers.txt").read()
    gate_groups = [f"sf{sf}_F146" for sf in range(6)] + ["ALL_F146"]
    gated = det[det["gate_status"] == "GATED"] if "gate_status" in det else det.iloc[0:0]
    nbf = int(gated["BF_SIGNAL"].sum()) if len(gated) else 0
    ngated = len(gated)
    prim_pool = pool.copy()
    nprim = int(prim_pool.loc[prim_pool["group"] == "ALL_F146", "n"].iloc[0]) if "ALL_F146" in prim_pool["group"].values else 0
    # total primary rows = ALL_F146 + other filters (groups are disjoint except ALL_F146 overlaps sf groups)
    other = prim_pool[~prim_pool["group"].str.contains("_F146|ALL_F146")]
    nprim_total = nprim + int(other["n"].sum()) if len(other) else nprim
    ncells = len(per_sf_det)
    gpool = prim_pool[prim_pool["group"].isin(gate_groups)]
    bvals = gpool["b_lnfwhm"].to_numpy(dtype=float)
    brange = f"{np.nanmin(bvals):+.3f} to {np.nanmax(bvals):+.3f}" if len(bvals) else "nan"
    avals = amp[amp["group"].isin(gate_groups)]["A_lnfwhm"].to_numpy(dtype=float) if len(amp) else np.array([])
    arange = f"{np.nanmin(avals):.3f} to {np.nanmax(avals):.3f}" if len(avals) else "nan"

    pix_lines, pixpass = [], {}
    if len(pixs):
        for r in pixs.itertuples():
            sf = int(r.subfield); gv = f"sf{sf}_F146"
            cat = prim_pool[prim_pool["group"] == gv]
            catb = float(cat["b_lnfwhm"].iloc[0]) if len(cat) else np.nan
            ok = (np.isfinite(r.slope_lnR_per_mag) and np.isfinite(catb)
                  and np.sign(r.slope_lnR_per_mag) == np.sign(catb) and float(r.spearman_lnR_lnfwhm) > 0.3)
            pixpass[sf] = bool(ok)
            pix_lines.append(f"sf{sf} (exp {r.exp}): n={int(r.n_stars)} slope_lnR_per_mag={fmt(r.slope_lnR_per_mag)} "
                             f"Spearman(lnR, ln fwhm_cat)={float(r.spearman_lnR_lnfwhm):.3f} "
                             f"catalogue {gv} b={fmt(catb)} pixel_PASS={ok}")
    npixpass = sum(pixpass.values())
    if npixpass >= 2:
        pix_interp = (f"The pixel moments agree in sign with the catalogue slopes in {npixpass} of {len(pixpass)} "
                      "subfields at the frozen pixel rule, so flux-dependent size is present in the L2 images themselves "
                      "on this subset, not only in catalogue fit columns.")
    elif len(pixpass) and npixpass == 0 and len(pixs) and int(pixs["n_stars"].sum()) == 0:
        pix_interp = ("The frozen pixel subset retained ZERO stars in every subfield/detector (pixel_counts.csv: every "
                      "catalogue-selected star has a DQ!=0 pixel in the central 5x5, the bfdeepfields long-exposure "
                      "precedent), so the pixel agreement rule is NOT_MEASURED here, not failed: no in-image moment "
                      "slope exists to agree or disagree. The catalogue-level measurement stands as measured; a "
                      "physical brighter-fatter interpretation is not claimed from pixels in this entry.")
    elif len(pixpass) and npixpass == 0:
        pix_interp = ("The pixel moments do NOT agree with the catalogue slopes at the frozen pixel rule in any subfield: "
                      "the catalogue-level flux dependence is therefore a property of the Level-4 catalogue fit/size "
                      "columns on this subset, not a demonstrated in-image broadening of the same size. The catalogue "
                      "measurement stands as measured; a physical brighter-fatter interpretation is not claimed from it.")
    else:
        pix_interp = (f"The pixel moments agree at the frozen rule in {npixpass} of {len(pixpass)} subfields; "
                      "per-subfield numbers are reported above and the interpretation is stated subfield by subfield.")

    measured = []
    for r in prim_pool.itertuples():
        d = det[det["group"] == r.group]
        a = amp[amp["group"] == r.group]
        a_val = float(a["A_lnfwhm"].iloc[0]) if len(a) else np.nan
        bf = bool(d["BF_SIGNAL"].iloc[0]) if len(d) else False
        gs = str(d["gate_status"].iloc[0]) if len(d) and "gate_status" in d else "?"
        detmed = getattr(r, "detmed_b_lnfwhm", np.nan); detneg = getattr(r, "detnegfrac_b_lnfwhm", np.nan)
        a_txt = (f"bright-minus-faint amplitude A = {a_val:+.3f} in ln fwhm (n_bright={int(a['n_bright'].iloc[0])}, n_faint={int(a['n_faint'].iloc[0])})"
                 if len(a) and np.isfinite(a_val) else
                 "bright-minus-faint amplitude A NOT DEFINED (no primary rows in mag 20-21 faint bin for this group; see amplitudes.csv)")
        measured.append(f"- **{r.group}** (n={int(r.n)}): pooled b(ln fwhm) = {fmt(r.b_lnfwhm)} +- {fmt(r.se_lnfwhm)} per mag; "
                        f"per-detector median {fmt(detmed)}, negative in {detneg:.2f} of detectors; "
                        f"b(ln semimajor) = {fmt(r.b_lnsemi)}; b(sharpness) = {fmt(r.b_sharpness)}; "
                        f"b(ellipticity) = {fmt(r.b_ellipticity)}; b(ln aper01/psf_flux) = {fmt(r.b_lnaper01ratio)}; "
                        f"{a_txt}. Frozen BF gate: {'PASS' if bf else ('fail' if gs=='GATED' else 'NOT_MEASURED (single-exposure descriptive only)')}.")
    measured_txt = "\n".join(measured)

    def getv(c, s, gv):
        d = ctl[(ctl["control"] == c) & (ctl["stat"] == s) & (ctl["group"] == gv)]
        return float(d["value"].iloc[0]) if len(d) else np.nan
    c_lines = []
    for gv in gate_groups + sorted(other["group"].tolist()):
        def get(c, s, gv=gv):
            return getv(c, s, gv)
        c_lines.append(f"{gv}: scramble SD {get('C1_scramble','scramble_sd_b_lnfwhm'):.5f}, |b| ratio {get('C1_real','ratio_absb_over_sd'):.1f}; "
                       f"C3 spatial b {fmt(get('C3_spatial_demean','b_lnfwhm'))}; halves {fmt(get('C2_half0','b_lnfwhm'))}/{fmt(get('C2_half1','b_lnfwhm'))}; "
                       f"C4 bright {fmt(get('C4_mag17_19','b_lnfwhm'))}, faint {fmt(get('C4_mag19_21','b_lnfwhm'))}; "
                       f"C5 recovery lnfwhm {fmt(get('C5_planted','recovery_b_lnfwhm_minus_real'))} (planted -0.020), ellipticity {fmt(get('C5_planted','recovery_b_ellipticity_minus_real'))} (planted +0.010)")
    c6 = ctl[ctl["control"] == "C6_seeing"]
    c6_txt = c6.to_string(index=False) if len(c6) else "(none)"
    controls_txt = "\n".join("- " + s for s in c_lines)
    iso_lines = []
    for gv, g in iso.groupby("group"):
        iso_lines.append(f"{gv}: " + "; ".join(f"nn>{float(r.nn_min):.0f} b={fmt(r.b_lnfwhm)} (n={int(r.n)})" for r in g.sort_values("nn_min").itertuples()))
    iso_txt = "\n".join("- " + s for s in iso_lines)
    sens_lines = []
    if len(sens):
        for r in sens.itertuples():
            sens_lines.append(f"- {r.sample} {r.group}: b(ln fwhm) = {fmt(r.b_lnfwhm)} (n={int(r.n)})")
    sens_txt = "\n".join(sens_lines) if sens_lines else "- (no sensitivity rows)"
    pix_txt = "\n".join("- " + s for s in pix_lines) if pix_lines else "- (no pixel subset rows)"

    pix_n0 = bool(len(pixs) and int(pixs["n_stars"].sum()) == 0)
    pix_claim = ("retained zero stars under the frozen DQ rule, so pixel agreement is NOT_MEASURED (see Measured)"
                 if pix_n0 else f"{npixpass} of {len(pixpass)} subfields pass the frozen pixel agreement rule (see Measured)")
    short_desc = "Flux-dependent catalogue PSF size (brighter-fatter) per detector/subfield in crowded Roman bulge 1054 (F146 gated)"
    claim = (f"Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars "
             f"(AB 17.0-21.0, S/N>50, neighbour beyond 2 arcsec MANDATORY in this crowded field) in Roman bulge program 1054: "
             f"{nprim_total} primary rows, {ngated} gated groups (F146 subfields sf0-sf5 + pooled F146), {ncells} subfield-filter-detector cells. "
             f"The pooled exposure-demeaned slope of ln fwhm against magnitude in the gated F146 groups spans {brange} per mag "
             f"(brighter stars have larger catalogue fwhm where negative), bright-minus-faint ln-size amplitude {arange} where the mag20-21 bin is populated (undefined otherwise, see Measured), and "
             f"{nbf} of {ngated} gated groups pass the frozen brighter-fatter gate mirrored from the deep-fields measurement "
             f"(200x magnitude scramble, spatial-bin demeaning, exposure split halves). Ellipticity slopes are near zero and "
             f"sharpness/aperture-ratio slopes are small, so the trend is a size trend in catalogue columns. An isolation ladder "
             f"(neighbour beyond 1/2/3 arcsec) is reported because crowding is the bulge confounder: only the nn>2 primary is gated. "
             f"Other filters (one sf2-nearest exposure each) are descriptive only, gate NOT_MEASURED. A frozen pixel-moment subset "
             f"(index-0 F146 exposure of sf0/sf2/sf5, detectors 1/9/18, nn>2) is measured in L2: {pix_claim}. No source is claimed. Distinct from deep-fields "
             f"bfdeepfields (1049/1062/1084) and from the psfspatial series (spatial PSF variation at fixed flux).")
    if len(short_desc) > 120:
        short_desc = short_desc[:120]

    entry = f"""---
id: {ID}
name: "Brighter-fatter test in the Roman bulge (program 1054): flux-dependent catalogue PSF size per detector and subfield"
batch_count: {ncells}
short_description: "{short_desc}"
claim: "{claim}"
claim_type: measurement
status: candidate
kind: brighter-fatter-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_amplitudes.png
    label: "Relative catalogue PSF size vs magnitude, per group. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right. Primary isolation neighbour beyond 2 arcsec."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per group (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (crosses), exposure split-half slopes C2 (triangles), planted -0.020/mag reference (dotted). Middle: per-detector F146 slopes by subfield. Right: C8 isolation ladder, slope vs neighbour-distance cut."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI bulge program 1054 (Galactic bulge time-domain survey, six core subfields sf0-sf5)
- Crowded field: primary isolation neighbour beyond 2 arcsec is MANDATORY (deep-field 1 arcsec cut is reported only as sensitivity S-deep and in ladder C8)
- Distinct from muse_bfdeepfields (deep fields 1049/1062/1084, same method, nn>1 arcsec) and from the muse_*psfspatial series (spatial variation at fixed flux); here the observable is flux dependence within a detector-exposure/subfield
- No brighter-fatter product for 1054 was found in the Skydex index at freeze time (checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument bulge program 1054, public products via the STScI public bucket; slim catalogue built in-folder from L4 columns read by HTTP range requests, L2 cal only for the pixel subset (deleted after extraction)"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1054 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_audit.py
    label: "Counts-only inventory audit before freezing (no shape-vs-flux statistic)"
  - path: findings/code/{ID}/02_build1054.py
    label: "Build the 1054 slim for the frozen exposure subset from L4 columns (range reads)"
  - path: findings/code/{ID}/l4io.py
    label: "Remote parquet column reader by HTTP range requests (copied helper, see header)"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen flux-slope measurement: per-detector/subfield and pooled slopes, amplitudes, controls C1-C8, detection gate"
  - path: findings/code/{ID}/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): L2 moment sizes vs catalogue magnitudes, nn>2"
  - path: findings/code/{ID}/05_figures.py
    label: "Amplitude, slope/isolation-ladder and pixel figures"
  - path: findings/code/{ID}/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per group (nn>2 primary)"
  - path: findings/assets/{ID}/fig_slopes.png
    label: "Pooled and per-detector flux slopes with controls, plus isolation ladder C8"
  - path: findings/assets/{ID}/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, isolation ladder, controls, detection, pixel summary, frozen rules"
  data_inputs: "Self-built slim (frozen stride subset: F146 core exposures per subfield sf0-sf5 on/after 2026-09-29 plus one sf2-nearest exposure per other filter) from L4 _cat.parquet columns read remotely from the public bucket; 2026-09-15/16 excluded (trailed first exposures). Frozen rules dated 2026-12-14 in the bundle; crowded-field isolation nn>2 arcsec is the stated primary deviation from the deep-fields method."
summary_rows:
- label: "Sample"
  value: "{nprim_total} primary rows; {ngated} gated F146 groups; {ncells} subfield-filter-detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >2 arcsec MANDATORY (crowded bulge), not extended, 20 px edge margin; no flag cuts"
- label: "Pooled ln fwhm slope vs mag (gated F146)"
  value: "{brange} per mag"
  dim: "Exposure-demeaned within detector; sign convention negative = brighter broader"
- label: "Bright-minus-faint amplitude"
  value: "{arange} in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "{nbf} of {ngated} gated groups pass (scramble + spatial demean + exposure halves)"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2. Other filters NOT_MEASURED (single exposure)"
- label: "Isolation ladder C8"
  value: "pooled F146 slope at neighbour >1, >2, >3 arcsec in tables bundle"
  dim: "Crowding check: a slope present only at nn>1 is crowding-consistent, not gated"
- label: "Pixel subset P1"
  value: "{pix_claim}"
  dim: "Index-0 F146 exposure of sf0/sf2/sf5, detectors 1/9/18, nn>2, L2 second moments"
- label: "Shape controls"
  value: "ellipticity slopes near zero; sharpness and aperture-ratio slopes small"
  dim: "Size trend without a matching shape trend in catalogue columns"
---

# Brighter-fatter test in the Roman bulge (program 1054)

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of measured PSF size: charge in a bright pixel repels later
charge, so bright stars look broader than faint ones. This entry measures
that flux dependence in Level-4 catalogue size/shape columns (fwhm,
semimajor, semiminor, sharpness, ellipticity, central-aperture fraction) per
detector and subfield in the crowded Galactic bulge commissioning program
1054, mirroring the frozen deep-fields method (muse_bfdeepfields,
1049/1062/1084) with one stated strengthening: **in this crowded field the
isolation cut is mandatory and stricter — primary rows must have their
nearest catalogue neighbour beyond 2 arcsec** (the deep-field cut was
1 arcsec). A neighbour inside ~1 arcsec can bias a catalogue size fit in a
flux-correlated way, so the 1-arcsec sample is reported only as sensitivity
and in the isolation ladder (C8), never as the gated primary. The gated
groups are F146 in subfields sf0-sf5 plus pooled F146; other filters are
single-exposure descriptive rows with gate NOT_MEASURED. No brighter-fatter
product for 1054 was found in the Skydex index when the rules were frozen
(2026-12-14).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any shape-vs-flux statistic
(bundle). A counts-only audit first showed the pre-existing 1054 slim covers
only subfield sf5 in F146 with a sparse faint end, so a slim was built
in-folder from L4 catalogue columns (HTTP range reads, public bucket) for a
frozen exposure subset: F146 core exposures per subfield (stride 6 on/after
2026-09-29; 2026-09-15/16 excluded as trailed), plus one sf2-nearest exposure
for each other filter. Primary sample: AB 17.0-21.0, S/N>50, neighbour beyond
2 arcsec (mandatory), not extended, 20 px from a detector edge, no flag cuts.
The estimator is the slope of each catalogue observable against magnitude
after demeaning both by (filter, detector, exposure, subfield), so exposure
seeing, detector reference size and the magnitude mix of each exposure
cannot drive it. Controls: 200 within-cell magnitude scrambles (C1, binding
null), exposure split halves (C2), 4x4 spatial-bin demeaning (C3),
bright/faint subrange slopes (C4), planted slopes (C5), pooled-F146
per-exposure slope vs faint-star seeing proxy (C6), aperture-ratio column
(C7), and the isolation ladder at neighbour >1/>2/>3 arcsec (C8). A gated
group is a BF-signal only if it passes the frozen gate (scramble, spatial
demeaning within factor 0.5-2 same sign, both exposure halves negative).

## Measured

{measured_txt}

Sensitivity samples (reported beside primary, never substituted):

{sens_txt}

Isolation ladder C8 (pooled F146 b(ln fwhm) by neighbour cut; primary nn>2 is the gated row):

{iso_txt}

Controls per group (from controls.csv in the bundle):

{controls_txt}

C6 seeing interaction (pooled F146 only):

{c6_txt}

Pixel verification subset P1 (frozen rule: index-0 F146 exposure of
sf0/sf2/sf5, detectors 1/9/18, stars AB 17-20 with neighbour beyond 2 arcsec,
DQ-clean central 5x5, 11x11 second-moment size R in L2 cal images):

{pix_txt}

{pix_interp}

## Inferred

Separate measured from inferred. (1) Catalogue level: whether the Level-4
size columns are flux-dependent in the bulge at the stated isolation, per
subfield/detector, and whether that trend survives scramble, spatial
demeaning, exposure halves and the isolation ladder, is exactly the tables
above. Practical consequence if the gated slopes are negative: any
size-based selection on these bulge catalogues must be magnitude- and
isolation-matched, because catalogue size changes across AB 17-21 and with
neighbour distance in a crowded field. (2) Pixel level: see P1 numbers;
the in-image statement is only as strong as that subset. (3) Physical
attribution: genuine brighter-fatter broadening, saturation-adjacent core
clipping, flux-dependent catalogue fit bias, and residual crowding can all
produce a negative ln-size slope; the isolation ladder and subrange slopes
are the discriminators reported here, and no brighter-fatter coefficient is
quoted from catalogue slopes alone.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null,
exposure split-half agreement, spatial-demeaning stability, planted-slope
recovery at frozen bands (C5), and the isolation ladder (C8). Limits: slim
window AB 17.0-21.5 truncates the bright/saturated regime (nothing
extrapolated); catalogue fwhm/semimajor are Level-4 fit outputs, not raw
moments (only P1 is pixel-measured, subfield by subfield); other filters are
single-exposure descriptive (gate NOT_MEASURED, no C2/C6); 2026-09-15/16
excluded (trailed); per-detector claims descriptive (gate at subfield/
pooled-F146 level); no latent-image test applies because no source is
claimed; no external queries were made.
"""
    with open(f"{SKY}/{ID}.md", "w") as fh:
        fh.write(entry)
    parts = []
    parts.append("### summary_numbers.txt\n" + summ)
    for name in ("slopes_pooled.csv", "slopes_sensitivity.csv", "slopes_per_detector.csv",
                 "slopes_per_subfield_detector.csv", "amplitudes.csv", "amplitudes_bins.csv",
                 "detection.csv", "controls.csv", "slopes_subrange.csv", "slopes_isolation.csv",
                 "per_exposure_slopes.csv", "pixel_summary.csv", "pixel_counts.csv"):
        try:
            parts.append(f"### {name}\n" + open(f"{WORK}/{name}").read())
        except Exception as e:
            parts.append(f"### {name}\n(missing: {e})")
    parts.append("### exposures_1054_subset.csv\n" + (open(f"{WORK}/exposures_1054_subset.csv").read() if os.path.exists(f"{WORK}/exposures_1054_subset.csv") else "(missing)"))
    parts.append("### RULES.md\n" + open(f"{WORK}/RULES.md").read())
    bundle = "\n".join(parts)
    with open(f"{SKY}/tables_bundle.txt", "w") as fh:
        fh.write(bundle)
    import shutil
    for fn in ("fig_amplitudes.png", "fig_slopes.png", "fig_pixel.png"):
        src = f"{WORK}/{fn}"
        if os.path.exists(src):
            shutil.copy(src, f"{SKY}/{fn}")
    print(f"entry written: {SKY}/{ID}.md")
    print(f"primary rows {nprim_total}, gated {ngated}, BF gated {nbf}, cells {ncells}, pixel pass {npixpass}/{len(pixpass)}")
    print("SUMMARY_DONE")


if __name__ == "__main__":
    main()
