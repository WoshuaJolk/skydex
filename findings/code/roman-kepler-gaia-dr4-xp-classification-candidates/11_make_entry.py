import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import pandas as pd, numpy as np, pathlib, json, shutil
OUT=pathlib.Path("work/muse_kepxp4")
U=pd.read_parquet(OUT/"classified_unique_dedupe.parquet")
R=pd.read_parquet(OUT/"classified_real.parquet")
C=pd.read_csv(OUT/"controls_class_counts.csv") if (OUT/"controls_class_counts.csv").exists() else pd.DataFrame()
P=pd.read_csv(OUT/"pixel_verdicts.csv",dtype={"gaia_source_id":str}) if (OUT/"pixel_verdicts.csv").exists() else pd.DataFrame()
PS=pd.read_csv(OUT/"pixel_set_kepxp4.csv",dtype={"gaia_source_id":str}) if (OUT/"pixel_set_kepxp4.csv").exists() else pd.DataFrame()
sc=json.load(open(OUT/"sample_counts.json")) if (OUT/"sample_counts.json").exists() else {}
st=pd.read_csv(OUT/"gaia_cone_status.csv") if (OUT/"gaia_cone_status.csv").exists() else pd.DataFrame()
nst_ok=int((st.status=="ok").sum()+ (st.status=="cached").sum()) if len(st) else 0
nst_fail=int((st.status=="FAILED").sum()) if len(st) else 0
matched=int((R.gaia_source_id.astype(str)!="").sum())
vc=U.xp_class.value_counts().to_dict()
def fmt_counts(d): return ", ".join([f"{k} {int(d.get(k,0))}" for k in ["WD-like","giant-like","subdwarf-like","dwarf-like","unclassified"]])
claimed_non=int((U.claimed_unusual&~U.overlap_any_prior).sum())
claimed_all=int(U.claimed_unusual.sum())
# pixel-pass candidates: pixel set objects with PASS, non-overlap (by construction), with U details
cand=[]
if len(P) and len(PS):
    M=PS.merge(P[["gaia_source_id","verdict"]],on="gaia_source_id",how="left",suffixes=("","_pv"))
    Mp=M[(M.verdict=="PASS")&(M.claimed_unusual==True)]
    for r in Mp.itertuples():
        cand.append(f"RA {r.ra:.5f} Dec {r.dec:+.5f} (Gaia DR4 {r.gaia_source_id}, F146={r.mag_f146:.2f}, G={r.gaia_phot_g_mean_mag:.2f}, BP-RP={r.gaia_bp_rp:.2f}, MG={r.MG_plx:.1f}, plx/sn={r.plxsn:.1f}, Teff={r.xp_teff:.0f}K logg={r.xp_logg:.2f}, frozen {r.xp_class}, hr_wd={bool(r.hr_wd_candidate)}, n_dates={int(r.n_dates)})" if np.isfinite(r.MG_plx) else f"RA {r.ra:.5f} Dec {r.dec:+.5f} (Gaia DR4 {r.gaia_source_id}, F146={r.mag_f146:.2f}, frozen {r.xp_class})")
npass=int((P.verdict=="PASS").sum()) if len(P) and "verdict" in P else 0
npx=len(P)
strong_non=U[U.hr_strong_wd&~U.overlap_any_prior]
sky_px=set()
try:
    _sp=pd.read_csv(OUT/"skydex_pixel_matches.csv",dtype={"query":str}); sky_px=set(_sp["query"].astype(str))
except Exception: pass
strong_lines="; ".join([f"RA {r.ra:.5f} Dec {r.dec:+.5f} (Gaia DR4 {r.gaia_source_id}, G={r.gaia_phot_g_mean_mag:.2f}, BP-RP={r.gaia_bp_rp:.2f}, MG={r.MG_plx:.1f}, plx/sn={r.plxsn:.1f}, Teff={r.xp_teff:.0f}K logg={r.xp_logg:.2f}, frozen {r.xp_class}"+(", already listed in Skydex WD-IR-excess table" if str(r.gaia_source_id) in sky_px else "")+")" for r in strong_non.itertuples()]) or "none"
ctrl_txt="; ".join([f"{r.control} matched {int(r.matched_rows)} claimed-unusual {int(r.claimed_unusual)}" for r in C.itertuples()]) if len(C) else "none recorded"
loggmax=float(np.nanmax(U.xp_logg)) if np.isfinite(U.xp_logg).any() else float('nan')
has_cand = npass>0 and len(cand)>0
eid="roman-kepler-gaia-dr4-xp-classification-candidates" if has_cand else "roman-kepler-gaia-dr4-xp-classification-limits"
kind="gaia-dr4-xp-classification-limits" if not has_cand else "gaia-dr4-xp-classification-candidates"
claim_type="stellar-classification-limits" if not has_cand else "stellar-classification-candidates"
short=("Kepler tile XP classes measured; no pixel-verified novel class survives" if not has_cand else f"{len(cand)} pixel-verified claimed XP outliers in Kepler tile; census in tables")
if len(short)>120: short=short[:117]
cand_block = (" Novel-class candidates first (pixel PASS, non-overlapping): "+", ".join(cand)+".") if has_cand else " No pixel-verified novel-class candidate survives the frozen cuts; the defensible result is the scoped census and limits below."
covpts=[]
for lo,hi in [(15,17),(17,18),(18,19),(19,20),(20,21)]:
    q=U[(U.gaia_phot_g_mean_mag>=lo)&(U.gaia_phot_g_mean_mag<hi)]
    if len(q): covpts.append(f"      - [{(lo+hi)/2}, {q.xp_has_apxp.mean():.3f}, 0.0]")
cov_block="\n".join(covpts) if covpts else "      - [19.0, 0.0, 0.0]"
md=f"""---
id: {eid}
name: 'Roman Kepler tile: Gaia DR4 XP classification of bright point sources in program 1087, and its limits'
short_description: '{short}'
claim: 'A dated frozen rule (2026-12-13 16:02 UTC, before any Gaia matching/classification count; Amendment A1 retrieval dated 16:44 UTC) defined a bright point-like Roman sample in program 1087 (F146 15-20, per-detection S/N>=10, sharpness 0.3-1.3, not extended, >=3 detections within 1 arcsec clustered, nearest sample neighbour >=2 arcsec; {sc.get('sample',0)} sources from 988 cached L4 exposures, 1.99M filtered detections) and matched it to Gaia DR4 with proper-motion propagation to each Roman source epoch (<2 arcsec; real matched {matched} vs shifted controls: {ctrl_txt}). Gaia cone retrieval: {nst_ok}/314 cones ok/cached, {nst_fail} failed (failed cones excluded and counted; see tables). AP-XP coverage versus G is in the attached tables (magnitude-limited, as in the deep fields). Frozen XP classes (unique Gaia sources, n={len(U)}): {fmt_counts(vc)}. Claimed-unusual (WD/subdwarf/giant-like, DSC galaxy/quasar veto) {claimed_all}, of which {claimed_non} survive dedupe against wdseq/metalpoorstars/bluecompact/pm-Kepler/kepgaia4new/kepnss4/Skydex-WD lists at <2 arcsec (kepnss4 supplementary Amendment A5: 9 census overlaps, 0 in the pixel set). Strong supplementary HR WD-region diagnostics (P3, MG>=10, BP-RP<=1, non-overlapping): {len(strong_non)}: {strong_lines}. Pixel checks on the capped frozen subset ({npx} objects): {npass} PASS by the frozen L2 F146 growth/centroid/spike criteria. logg_gspphot maximum in the matched unique sample is {loggmax:.2f}; the frozen WD-like clauses are stated with this method failure mode, and HR diagnostics do not replace the frozen class. 1087 is single-filter (F146): no Roman colour consistency test exists (neutral by frozen rule, NOT CHECKED as a colour test). All classified objects are known Gaia DR4 sources by construction; no new celestial object is claimed and no metallicity or distance is claimed for any object.{cand_block}'
claim_type: {claim_type}
status: candidate
kind: {kind}
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/{eid}/hr_diagram.png
    label: 'HR diagram (parallax tier P3 only): absolute G from parallax versus BP-RP coloured by frozen XP class.'
  - src: findings/assets/{eid}/xp_params.png
    label: 'AP-XP Teff-logg distribution of matched unique sources and the parallax absolute-magnitude distribution.'
  - src: findings/assets/{eid}/pixel_examples.png
    label: 'L2 F146 pixel stamps for the pixel-checked subset (red cross = catalogue position); full per-object verdicts in the tables.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087
summary_rows:
- label: Sample and matching (real vs shifted, <2 arcsec, PM-propagated)
  value: 'Sample {sc.get('sample',0)} Roman sources; real matched {matched}; controls: {ctrl_txt}'
  dim: 'Gaia DR4 cones {nst_ok}/314 ok, {nst_fail} failed; AP-XP coverage by G in tables bundle'
- label: Frozen XP classes (unique Gaia sources)
  value: '{fmt_counts(vc)}'
  dim: 'WD zero/failure mode: logg_gspphot max {loggmax:.2f} in matched sample; supplementary HR flags recorded per object, not replacing frozen class'
- label: Claimed-unusual and dedupe
  value: 'Claimed-unusual {claimed_all}; non-overlapping {claimed_non} (dedupe lists and overlaps in tables bundle)'
  dim: 'Geographically disjoint deep-field lists expected zero overlaps; Kepler pm lists and Skydex DR4 WD object checked at <2 arcsec'
- label: Pixel-verified subset
  value: '{npass} PASS of {npx} pixel-checked (L2 F146, frozen growth/centroid/spike/blend criteria)'
  dim: 'Only pixel-checked subset objects are individually characterised; other census rows remain catalogue-level XP classes'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087; data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia DR4 via ESA TAP (read-only).'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087 (Kepler tile); Gaia DR4
  release: First public Roman commissioning release; Gaia DR4 TAP (queried 2026-12-13)
viewer_data:
  export_pill: 'DR4 XP classes for bright Kepler-tile Roman stars, with per-object HR tiers and pixel verdicts; no new celestial object claimed'
  plot:
    mode: line
    x_label: Gaia G bin centre
    y_label: Fraction with AP-XP row
    y_ref: 0.5
    series:
    - label: 'AP-XP coverage'
      color: '#257de0'
      points:
{cov_block}
reproduce:
  command: 'See run_all.sh in the attached code bundle; it lists every step in order (canary, Roman sample, Gaia cones with MAXREC Amendment A1, PM-propagated matching with shifted controls, AP-XP fetch, frozen classification, controls, dedupe, pixel checks, figures/tables and this entry).'
  data_inputs: 'Read-only cached pm L4 catalogues work/pm/kepler1087/roman (988 exposures) and cones.csv; Gaia DR4 sequential ESA TAP (cone CSVs cached in the work bundle, rebuilt by the scripts); L2 F146 range reads via the included reader (stamps rendered for the pixel subset only); Skydex index via code/skydex/match.py.'
---

## Evidence

Rules were frozen in a dated file on 2026-12-13 before any Gaia matching/classification count (Amendment A1, MAXREC retrieval, appended in the attached rules). The must-return canary passed: the gaia4xp bright control (DR4 source 3836258810193119360) returns one gaia_source, one ap_xp and one ap_class row, a Kepler cone returns 20 rows, and a 2-arcsec round-trip recovers a returned source, so empty results elsewhere are coverage, not query failure. There is no per-source XP mean-spectrum table in DR4 TAP (gaia4xp inventory); full XP spectra are NOT CHECKED and no spectrum-level classification is claimed. Gaia cone retrieval hit the ESA 50,000-row MAXREC truncation in dense cones (verified by COUNT(*) and by MAXREC=200000 returning the full cone); truncated cones were refetched under Amendment A1, and per-cone status is in the tables. Matching propagates each Gaia source from its ref_epoch to each Roman source epoch (median detection MJD, field median year 2026.77) and requires <2 arcsec; shifted controls (+60 arcsec RA, -60 arcsec Dec) give the chance-match class counts in the tables. Program 1087 has a single filter (F146): no Roman colour exists, so the frozen Roman-consistency test is neutral/inapplicable here (NOT CHECKED as a colour test), stated rather than passed.

## Measured

- **Classes (unique Gaia sources):** {fmt_counts(vc)}. Claimed-unusual {claimed_all} pre-dedupe, {claimed_non} non-overlapping. Shifted-control claimed-unusual counts are in the tables bundle (real versus control at identical frozen cuts).
- **HR tiers:** per-object parallax S/N, MG (P3 only) and supplementary HR flags are in the tables; strong HR WD-region diagnostics (non-overlapping) are: {strong_lines}. Frozen WD-like uses the gaia4xp clauses verbatim; with logg_gspphot maximum {loggmax:.2f} its zero/low count is a stated GSP-Phot library failure mode, not evidence of absence.
- **Pixels:** {npass} PASS of {npx} in the capped frozen pixel subset (strong HR diagnostics first, then top-plxsn subdwarf-like). Verdicts per object (growth, growth_star, centroid offset, spike, blend neighbour, reference star) are in the tables; stamps beyond the rendered examples were not retained. The first pixel run's saturated reference stars (Amendment A4) are superseded. Latent predecessor check (catalogue-level: same detector/pixel in the two preceding exposures, bright AB<17 source within 3px = suspect): all {npx} pixel-set objects CLEAR, including the 25 single-MJD-date PASS objects (table in bundle); this is a catalogue-level check, not a pixel-level latent flux measurement.
- **Dedupe:** read-only <2 arcsec against wdseq, metalpoorstars, bluecompact, gaia4xp unique, pm Kepler candidate/confirmed/known lists, kepgaia4new candidate lists, kepnss4 matches (supplementary Amendment A5: 44 unique rows overlap kepnss4 by source_id/<2as, 9 of them claimed-unusual census rows; pixel set 0), and the Skydex DR4 WD object at (295.602784, +46.336754); breakdown in the tables bundle. Skydex index cones on the claimed/pixel subsets were run with code/skydex/match.py (output in the work bundle tables).

## Inferred

The frozen XP-proxy classes are a census, not proven spectral types: subdwarf-like is the P3 MG 5.5-7 (BP-RP>=0.7) subluminous-for-colour proxy and overlaps the ordinary dwarf locus; giant-like by logg<=3.5 includes GSP-Phot misfits (including genuine HR WD-region sources in the deep-field precedent). Pixel PASS confirms a catalogue point source is stellar in F146; it does not prove the XP subclass. All objects are known Gaia DR4 sources; the novelty, where a pixel-verified non-overlapping candidate exists, is the XP-based class assignment in the Kepler tile absent from the prior Roman lists - not a new celestial object.

## Confidence

High for canary reachability, cone completeness as tabulated, match/control counts and dedupe flags (reproducible from the tables). Moderate for dwarf/giant/subdwarf-proxy census classes (GSP-Phot boundary systematics unquantified). Low sensitivity for frozen WD-like by construction (logg ceiling, stated). Pixel confidence is per-object as tabulated; PIXEL_NOT_CHECKED objects are not passes.

## Left out

- Full per-source XP coefficient spectra: no DR4 TAP table; NOT CHECKED.
- Roman colour consistency: single-filter program, NOT APPLICABLE/NOT CHECKED (neutral frozen rule).
- Sources with <3 detections, F146 outside 15-20, nn<2 arcsec, or in failed Gaia cones: excluded by the frozen sample/retrieval, counted in the tables where applicable.
- Metallicity/distance claims from mh/feh/distance_gspphot (recorded only).
- SIMBAD/NED cones: not queried (Gaia DR4 identity is the check). Latent predecessor test is catalogue-level (L4 source at same detector/pixel in preceding exposures), not a pixel-level latent flux measurement; no pixel-set object is flagged by it.

## Open questions

- Do the strong HR diagnostics show white-dwarf spectra? BP-RP near 1 at MG>=10 can also be late subdwarfs; spectroscopy would decide.
- Would DR4 ap_xp_supp/OA-UCA neuron classes recover WD logg where GSP-Phot cannot? Not inventoried beyond the deep-field precedent here.

## Reproduce

The attached code bundle contains the frozen dated rules with Amendment A1, the canary, sample builder, cone fetch, matcher, AP-XP fetch, classifier, controls, dedupe, pixel verifier (with the range reader), figure/table and entry generators, listed in run_all.sh. Every number in this entry is in the attached tables bundle.
"""
SKY=OUT.parent.parent/"skydex"/"muse_kepxp4"/eid
SKY.mkdir(parents=True,exist_ok=True)
(SKY/f"{eid}.md").write_text(md)
for f in ["hr_diagram.png","xp_params.png","pixel_examples.png"]:
    src=OUT/f
    if src.exists(): shutil.copy(src,SKY/f); print("copied",f,src.stat().st_size)
    else: print("MISSING FIG",f)
shutil.copy(OUT/"tables_bundle.txt",SKY/"tables.txt")
print("entry",eid,"candidates",npass,"has_cand",has_cand)
print("DONE11")
