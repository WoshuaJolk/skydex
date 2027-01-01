import os, json, shutil
import numpy as np, pandas as pd
ID="roman-commissioning-cosmos-compact-group-search-limits"
SRC=f"skydex/muse_cosmcompact/{ID}"; ATT=os.path.join(SRC,"attach"); os.makedirs(ATT,exist_ok=True)
for f in ["fig_real_vs_controls.webp"]:
    p=f"work/muse_cosmcompact/figs/{f}"
    if os.path.exists(p): shutil.copy(p, os.path.join(SRC,f))
res=json.load(open("work/muse_cosmcompact/group_summary.json")); e=res["E21"]; e22=res["E22"]; dg=res["DIAG_angular_E21"]
S=pd.read_csv("work/muse_cosmcompact/system_verdicts_checked.csv") if os.path.exists("work/muse_cosmcompact/system_verdicts_checked.csv") else pd.DataFrame()
npass=int((S.verdict=="PASS-GROUP").sum()) if len(S) else 0
namb=int((S.verdict=="AMBIGUOUS").sum()) if len(S) else 0
nsusp=[int(x) for x in S[S.known_group_suspect].sysidx.tolist()] if len(S) and "known_group_suspect" in S else []
nover=[int(x) for x in S[S.cluster_overlap.astype(str).str.contains("OVERLAP")].sysidx.tolist()] if len(S) else []
for fn in ["summary.txt","group_summary.json","grid_vs_C1r.csv","grid_real_E21.csv","grid_real_E22.csv","system_verdicts_checked.csv","pixel_verdicts_checked.csv","verify_summary.json","simbad_log.txt","skydex_novelty_log.txt"]:
    src=f"work/muse_cosmcompact/{fn}"
    if os.path.exists(src): shutil.copy(src, os.path.join(ATT,fn))
shutil.copy("work/muse_cosmcompact/RULES.md", os.path.join(ATT,"RULES.md"))
with open(os.path.join(ATT,"minor_tables.txt"),"w") as fh:
    fh.write("### skydex_matches.csv (match.py 10 arcsec cones on unique members, existing index)\n")
    try: fh.write(open("work/muse_cosmcompact/skydex_matches.csv").read())
    except Exception: fh.write("(none)\n")
    fh.write("\n### groups_E21.csv (all primary colour-concordant groups, ranked by Dmax; C1 range replaces z spread - no redshift exists)\n")
    try: fh.write(open("work/muse_cosmcompact/groups_E21.csv").read())
    except Exception: fh.write("(none)\n")
    fh.write("\n### angular_groups_E21.csv (diagnostic angular-only extended tier, not headline)\n")
    try: fh.write(open("work/muse_cosmcompact/angular_groups_E21.csv").read())
    except Exception: fh.write("(none)\n")
for s in ["01_verify.py","02_groups.py","03_pixel.py","03b_verdicts.py","04_checks.py","05_summary.py","06_draft.py","07_stage.py","photlib.py","run_all.sh"]:
    src=f"code/muse_cosmcompact/{s}"
    if os.path.exists(src): shutil.copy(src, os.path.join(ATT,s))
att=sorted(os.listdir(ATT))
repro="".join(f"  - path: findings/code/{ID}/{f}\n    label: attached file {f}\n" for f in att)
excess=e["primary"]-e["C1r_mean"]; sigma=excess/e["C1r_sd"]
ul95=max(0.0,excess)+1.645*np.sqrt(max(e["primary"],1)+e["C1r_sd"]**2)
thresh=e["C1r_mean"]+3*e["C1r_sd"]
short="COSMOS compact groups (extended, colour-concordant): no significant excess over randomised-colour controls; limits only"
assert len(short)<=120, len(short)
md=f"""---
id: {ID}
name: 'Roman COSMOS (program 1049): Hickson-style compact galaxy group (N>=4) search and its limits'
short_description: '{short}'
claim: 'A census of Hickson-style compact galaxy groups (at least four members, diameter at most 40 arcsec) among extended galaxies in the COSMOS field (Roman program 1049) finds no significant excess over colour-permuted controls. The frozen primary tier (catalogue-extended sources with F158<=21 and a finite F062-F158 colour; {e["Ntier"]} sources) with colour-concordant pair edges (|Delta C1|<=0.50 mag, C1=F062-F158), 4-9 members, diameter <=40 arcsec, magnitude range <=3 mag and surface density at least 20 times the field density gives {e["primary"]} groups against {e["C1r_mean"]:.2f}+/-{e["C1r_sd"]:.2f} when colours are permuted among the same positions (200 permutations): an excess of {excess:.2f} groups ({sigma:.2f} sigma), below the frozen 3-sigma excess bar (threshold {thresh:.2f}). No redshift exists for these COSMOS sources in this release (program 1049 has only F062 and F158 imaging and no census photo-z table), so the control is randomised-colour, not randomised-redshift, and no group is claimed as a physical system. All {e["primary"]} primary groups were checked at pixel level under frozen criteria: {npass} PASS-GROUP and {namb} AMBIGUOUS, none claimed; none lies within 90 arcsec of a wave-1 cluster or clusterrich centre.'
claim_type: null-result
status: candidate
kind: galaxy-compact-group-search-limits
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutout: null
  cutouts: []
  crosshair: false
  fov_arcsec: 30
  scale_label: 'No individual group is claimed, so no group stamp is presented as a candidate cutout; per-member pixel quant measures are in the attached verdict tables'
  figure: findings/assets/{ID}/fig_real_vs_controls.webp
  figure_caption: 'Real counts (black dots) against control means (grey bars, whiskers are the control standard deviation): randomised-colour (C1r, 200 permutations of the F062-F158 colour among fixed positions) and colour-scatter controls for the primary E21 and secondary E22 tiers, and the magnitude-shuffle control for the angular-only diagnostic tier. Displaced-position controls (0 in all 20 realisations) are not plotted; they also destroy ordinary clustering.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1049 (COSMOS extended compact-group remainder)
- Roman WFI program 1084 compact-group search (muse_compactgroups, PFAC primary; boundary stated in text)
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1049 (COSMOS); data processed by the Roman Science Operations Center at STScI (MAST).'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1049 (PR 700 sample2 catalogue and cached L3 F062/F158 catalogues reused read-only; is_extended and cell x/y recovered from those catalogues)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: No significant COSMOS compact-group excess over randomised-colour controls ({e["primary"]} vs {e["C1r_mean"]:.1f}+/-{e["C1r_sd"]:.1f} expected)
  plot:
    mode: scatter
    x_label: Control set (0=C1r randomised-colour, 1=C3 colour scatter)
    y_label: Primary groups (E21)
    series: [{{"label":"real","points":[[0,{e["primary"]}],[1,{e["primary"]}]]}},{{"label":"control mean","points":[[0,{e["C1r_mean"]:.2f}],[1,{e["C3_mean"]:.2f}]]}}]
reproduce:
  command: 'See attach/ scripts and run_all.sh in the attached code bundle; step 01 verifies the parent catalogue read-only (including an exact reproduction of the prior star-retained angular count) and the remaining steps rebuild every table in the bundle.'
  files:
{repro}---

## What was searched

This is the COSMOS field remainder of the PFAC compact-group search (muse_compactgroups, program 1084 primary). That search already published a COSMOS secondary ANGULAR-ONLY census (sample2 catalogue, F158<=21, stars retained because sample2 carries no extendedness, no pixel check possible): 13 groups against a magnitude-shuffle mean of 12.06. That count is NOT re-claimed here; step 01 reproduces it exactly (13 primary, 1215 components with at least 4 members) only as a provenance check. The present search is scoped to what was not covered: catalogue-EXTENDED galaxies only in COSMOS (program 1049), with a colour-concordance pair edge and a randomised-colour control, and pixel verification from cell positions recovered from the cached L3 catalogues. It is distinct from the wave-1 cluster search (PR 700), which used COSMOS for red-sequence clusters in a 90 arcsec aperture (at least 15 slice sources), not Hickson systems with at most 40 arcsec diameter and 4-9 members.

A stated gap shapes the whole design. The wave-3 photo-z table exists only for PFAC 1084 (five-filter DESI-trained estimator, held-out NMAD 0.086). Program 1049 has only F062 and F158 imaging in this release (1337 L4 catalogues in each filter, no other filter), no DESI training field on disk, and no census photo-z table (the only COSMOS photo-z rows on disk are 3 lens per-candidate checks). Rather than invent an uncalibrated one-colour photo-z, this search derives no redshift: the PFAC dz term is replaced by an explicit colour term, |Delta(F062-F158)|<=0.50 mag on each pair edge plus a whole-group colour range <=0.50 mag, and the randomised-z control is replaced by its exact analogue, permuting the colour among fixed positions. Every group row therefore reports a colour mean and range INSTEAD of a redshift spread (reported as not available). A real excess here would still not prove physical association.

## Sample and group definition (frozen before counting)

Frozen rules were written on 2026-12-13 before any extended COSMOS group was counted (attached RULES.md; two dated pre-count/pre-verdict clarifications are recorded there). The parent is the PR 700 sample2 COSMOS catalogue (140,022 sources) joined read-only to the 398 cached L3 sky-cell catalogues: a source is extended if at least half its F158 detections within 1 arcsec have is_extended true, and its cell and x/y come from the nearest F158 detection. The primary tier E21 reuses the PFAC P21 magnitude cut: F158<=21, finite F062-F158 colour, extended ({e["Ntier"]} sources over RA {149.64:.2f}-{150.86:.2f} deg, Dec {1.67:.2f}-{2.89:.2f} deg, bounding-rectangle area {e["A_fp_as2"]/3600**2:.2f} square degrees; the true cell-union area is smaller, so surface-density ratios are upper bounds, applied identically to controls). The secondary tier E22 uses F158<=22 ({e22["Ntier"]} sources) and is never sufficient alone for a claim.

A primary compact group is a connected component of colour-concordant pair edges (1.5-20 arcsec, |Delta colour|<=0.50 mag) with 4-9 members, diameter (maximum pairwise separation) <=40 arcsec, minimum pairwise separation >=1.5 arcsec, magnitude range <=3.0 mag, whole-group colour range <=0.50 mag, and surface density at least 20 times the tier field density. Mean surface brightness mu_G is reported per group, not gated (same rationale as the PFAC search). Isolation (no other tier member brighter than brightest+3 within 3 R_G of the centroid) is a reported sub-flag, not a gate. Components with at least 10 members or diameter above 40 arcsec are reported as excluded-large systems, not compact groups.

## Real against controls (the headline result)

In E21 there are {e["spatial_pairs_lt40"]} spatial pairs within 40 arcsec and {e["comps_ge4"]} colour-edge components with at least 4 members; {e["N_ge10"]} have at least 10 members, {e["Dmax_gt40"]} have diameter above 40 arcsec, {e["mag_gt3"]} exceed the magnitude range and {e["colour_gt05"]} exceed the colour range (overlapping diagnostics), leaving {e["primary"]} primary compact groups ({e["primary_iso"]} isolated). The randomised-colour control (200 permutations of the colour among fixed positions, preserving clustering, magnitudes, geometry and the colour distribution exactly) gives {e["C1r_mean"]:.2f} +/- {e["C1r_sd"]:.2f} (maximum {e["C1r_max"]}): excess {excess:.2f} groups at {sigma:.2f} sigma, below the frozen significant-excess bar (real must exceed mean+3sd = {thresh:.2f} and exceed every displaced control). Perturbing each colour by Gaussian scatter of 0.10 mag (200 realisations) gives {e["C3_mean"]:.2f} +/- {e["C3_sd"]:.2f}, close to the real count, so even the nominal gap is not robust to colour scatter. Displaced-position controls (300 arcsec, 20 realisations) give 0 every time, but they destroy clustering below 300 arcsec as well, so they measure clustering, not groups specifically. The approximate 95% upper bound on an excess over the randomised-colour rate is ~{ul95:.0f} groups in E21. In E22: {e22["primary"]} real vs {e22["C1r_mean"]:.2f} +/- {e22["C1r_sd"]:.2f} randomised-colour (excess {e22["primary"]-e22["C1r_mean"]:.2f}), colour-scatter {e22["C3_mean"]:.2f} +/- {e22["C3_sd"]:.2f}. No grid cell is claimed: the largest naive cell sigma uses a near-zero control standard deviation (one permutation in 200 produced that cell; empirical per-cell p=0.005, which does not survive the 36-cell trial factor; see attached grid_vs_C1r.csv with empirical p-values). As a diagnostic, the angular-only extended E21 tier (no colour edge) gives {dg["primary"]} groups against a magnitude-shuffle mean of {dg["magshuffle_mean"]:.2f} +/- {dg["magshuffle_sd"]:.2f}: also no excess, consistent with the already-published star-retained angular count.

## Pixel verification and catalogue checks

All {e["primary"]} E21 primary groups were pixel-checked (frozen cap 40, not reached). Per member, an own-cell F158 stamp quant (peak offset within 3 px in a 7x7 px window, r=5 px aperture S/N>=5 against an annulus) was measured, with x/y taken from the same visit's catalogue row (a dated mechanical fix after the first montage showed visit-mismatch offsets; counts unchanged). Verdicts under the frozen quant rule: {npass} PASS-GROUP, {namb} AMBIGUOUS (each ambiguous group has at least one member with peak offset 3.16-4.24 px or aperture S/N below 5), 0 FAIL. PASS would only mean distinct projected galaxies at the catalogue positions; with no significant excess, no group is claimed in any case. Members are multi-visit linked catalogue sources; the latent-image test is NOT_APPLICABLE where n158>=2 and NOT_CHECKED where n158=1, per row in the attached tables, and no claim rests on a single exposure.

Cluster-fragment dedupe (frozen): no primary centroid lies within 90 arcsec of any PR 700 v3 COSMOS cluster centre or any clusterrich COSMOS centre (nearest distances 154-1160 arcsec; see attached checked verdicts), so none of the ten is a fragment of a known cluster-scale system under that test. SIMBAD cones (10 arcsec members, 60 arcsec centroids; Harvard TAP, NGC 6543 control passed, 2026-12-13) find ordinary galaxy counterparts for most members; groups {nsusp if nsusp else 'none'} have a member matching a ClG within 10 arcsec ([KLI2012] 471 for group 7, which is also the sole pixel PASS-GROUP), so those groups are flagged known-group-suspect and are not claimed in any case. Skydex index cones (10 arcsec, existing index) are in the attached minor tables; the only matches are unrelated table rows of other searches. NED was not checked (SIMBAD path worked; recorded as not checked in the rules).

## What was not checked / limits

- No redshift: this is a colour-concordant angular census. Projected alignments cannot be separated from physical groups beyond the randomised-colour null, and there is only one colour (F062-F158). A census photo-z for COSMOS does not exist in this release subset and was not invented.
- is_extended is a catalogue flag: faint or small galaxies classified point-like are lost and some bright stars classified extended contaminate. The lost fraction is not measured (no injection; this is a deterministic count against permuted/displaced/scattered controls, as in the PFAC pair/triplet/group searches).
- The footprint density uses a bounding rectangle (gaps included), so the 20x surface-density gate is optimistic in absolute terms; it is applied identically to every control.
- Pixel stamps are quant-checked for the E21 primary tier only (all {e["primary"]} groups). E22 groups, diagnostic angular groups and excluded-large components were not individually imaged, and panel stretches dominated by a bright star can hide faint members (the quant table, not the panel stretch, carries the verdict).
- SIMBAD coverage is incomplete at these magnitudes; absence of a ClinG match is not evidence of novelty (and no novelty is claimed). VizieR/NED were not checked.

## Reproduce

The attached bundle contains the frozen rules (with dated clarifications), the catalogue verification (including the exact reproduction of the prior angular count), group counting and all controls, pixel quant and verdict scripts, catalogue checks, summary/figure and draft/staging scripts (run_all.sh rebuilds every table), plus reduced tables (grid counts real and vs controls with empirical p-values, per-group and per-member pixel verdicts with cluster-dedupe and SIMBAD flags, group summary, verification, novelty log). Full component lists are rebuilt by the scripts from the PR 700 sample2 catalogue and the cached L3 catalogues verified read-only in step 01. L3 coadd images are not bundled; the pixel script range-reads only the needed sky cells.
"""
open(os.path.join(SRC,ID+".md"),"w").write(md)
print("wrote entry",len(md),"attach",att,"short len",len(short))
print("pass/amb/susp/over",npass,namb,nsusp,nover)
