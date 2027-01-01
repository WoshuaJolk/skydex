import os, json, numpy as np, pandas as pd
ROOT="the project root"; W=ROOT+"/work/muse_1061persistence/"; SK=ROOT+"/skydex/muse_1061persistence/"
ID="roman-1061-persistence-latent-measurement"; AFIG=SK+"assets/"
os.makedirs(AFIG,exist_ok=True)
S=json.load(open(W+"summary_bracket.json"))
SQ=chr(39)
def q(s): return SQ+str(s).replace(SQ,SQ+SQ)+SQ
def br(sample,sat,b): return S["bracket"].get(sample+"|"+str(sat)+"|"+b,{})
def fmt(r):
    if not r or r.get("n",0)==0: return "no clean separated targets"
    return ("n=%d, diff-of-medians %.0f +/- %.0f nJy (bootstrap), paired-diff median %.0f nJy, raw centre median %.0f nJy, shifted median %.0f nJy" % (r["n"],r["diff_of_medians"],r["se_dom"],r["paired_diff_med"],r["centre_med"],r["shift_med"]))
def pool(sample,lab): return S.get("pooled",{}).get(sample+"_"+lab,{})
detected=[k for k,v in S["bracket"].items() if v.get("detection")]
trans_det=[]
for k,e in sorted(S.get("per_transition_B",{}).items()):
    if e.get("satlt19",{}).get("detection"): trans_det.append(k)
PL=S.get("planted",{}); PCA=S.get("poscontrol_A",{}); PCB=S.get("poscontrol_B",{})
ntot=S["counts"]["n_targets"]; nmeas=S["counts"]["n_measurements"]; nA=S["counts"].get("n_A",0); nB=S["counts"].get("n_B",0)
decA=S.get("decay",{}).get("A_satABlt19",{}); decB=S.get("decay",{}).get("B_satABlt19",{})
try:
    O=pd.read_csv(W+"outliers_vetted.csv")
    nout=len(O); nunexp=int((O.classification=="unexplained latent outlier").sum()) if nout and "classification" in O.columns else 0
except Exception:
    nout=S.get("n_outliers_amended",0); nunexp=0
short="Program 1061 sequential-filter persistence: same-filter and cross-filter lag-1 latent brackets at 152-225 s"
assert len(short)<=120, len(short)
det_txt=", ".join(detected) if detected else "none"
trans_det_txt=", ".join(trans_det) if trans_det else "none"
trans_lines=[]
for k,e in sorted(S.get("per_transition_B",{}).items()):
    r=e.get("satlt19",{}); lab=e.get("transition",k)
    trans_lines.append("%s saturated AB<19 %s (detection gate passes: %s)" % (lab,fmt(r),r.get("detection")))
trans_txt="; ".join(trans_lines)
A15=fmt(br("A",True,"<15")); A1617=fmt(br("A",True,"16-17")); A1718=fmt(br("A",True,"17-18"))
Apool=fmt(pool("A","satABlt19")); Bpool=fmt(pool("B","satABlt19"))
Auns=fmt(br("A",False,"17-18")); Buns=fmt(br("B",False,"17-18"))
def dom(d,k):
    v=d.get(k,float("nan")); return "%.0f"%v if v==v else "nan"
claim=("Measurement only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact predecessor detector pixel in the next one to three exposures, for %d predecessor targets in program 1061 (sequential filter blocks within 0.283 d: F213 193 s, F062 225 s, F106/F158 193 s, F146 152 s; 3-5 min cadence), measures two regimes frozen before any successor flux was measured: Sample A, %d targets in same-filter quadruples whose lag-1 successor is separated by over 60 arcsec (205 arcsec header steps), and Sample B, %d targets whose lag-1 successor is the first exposure of the next filter block (580 arcsec, about 4-4.8 min, successive exposures across a filter change), reported separately and never pooled silently. Under the frozen detection gate (diff-of-medians and paired-difference medians positive, diff-of-medians over twice its bootstrap error, symmetric-clean diff-of-medians positive, separated successors only), detected lag-1 groups are: %s; cross-filter transitions passing the same gate for pooled saturated AB<19 are: %s. Sample A pooled saturated AB<19: %s. Sample A saturated AB<15: %s; AB 16-17: %s; AB 17-18: %s. Sample B pooled saturated AB<19 (cross-filter, filters named in tables): %s. Per transition saturated AB<19: %s. Faint unsaturated predecessors give few-nJy brackets (Sample A AB 17-18 %s; Sample B AB 17-18 %s), near the systematics floor set by the shifted controls. Decay diagnostics on separated rows (centre median minus lag-1 shifted median): Sample A saturated AB<19 lag1 %s nJy, lag2 %s nJy, lag3 %s nJy; Sample B lag1 %s nJy, lag2 %s nJy, lag3 %s nJy, with no decay ratio claimed for a group failing its lag-1 gate. Same-pointing repeat lags (0.1 arcsec steps within pairs) are excluded from all headline brackets because the latent then sits under the predecessor star. Planted stamps are recovered with median ratio %.3f (n=%d). Under the frozen outlier gates (symmetric-clean), %d transient-like latent outliers are tabled and %d remain unexplained after same-sky and Skydex-index checks; none is claimed as a transient." % (ntot,nA,nB,det_txt,trans_det_txt,Apool,A15,A1617,A1718,Bpool,trans_txt,Auns,Buns,dom(decA,"lag1_DOM"),dom(decA,"lag2_DOM"),dom(decA,"lag3_DOM"),dom(decB,"lag1_DOM"),dom(decB,"lag2_DOM"),dom(decB,"lag3_DOM"),PL.get("med_ratio",float("nan")),PL.get("n",0),nout,nunexp))
files=[
 ("run_all.sh","Commands in the order they were run"),
 ("run_gated.sh","Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)"),
 ("RULES.md","Frozen dated rules (2026-12-13), written before any successor flux was measured"),
 ("01_inventory.py","Exposure inventory for program 1061 (pointings, filter blocks, gaps, shifts)"),
 ("02_select.py","Quadruple/transition and target selection from Level-4 catalogues by HTTP range reads, including cross-filter successors"),
 ("03_measure.py","Forced Level-2 aperture photometry at predecessor pixels, lags 1-3 in each successor filter, shifted controls"),
 ("03b_planted.py","Standalone bright-stamp planted proof of the aperture photometry (median ratio in tables; see RULES amendment)"),
 ("03c_planted.py","Compact-stamp planted proof governing the aperture arithmetic (see RULES amendment)"),
 ("04_bracket.py","Bracket estimators, bootstrap errors, detection gate, Sample A/B splits, decay, per-detector/filter/transition splits, outlier prelim table"),
 ("05_outliers.py","Same-sky (local catalogue interpolation, per-filter catalogues) and Skydex-index vetting of latent outliers"),
 ("06_fig.py","Main bracket figure (Samples A and B) and pixel-stamp figure"),
 ("07_entry.py","Generator of this entry"),
 ("calio.py","HTTP range reader for Level-2 cal images (pattern copied from the published deep-field, LMC and Kepler-tile measurements)"),
 ("catread.py","HTTP range reader for Level-4 catalogue columns (pattern copied from the project LMC light-curve code)"),
]
assets=[("persistence_1061.png","Main figure: Sample A saturated brackets by brightness, Sample B cross-filter transition brackets, Sample A per-detector brackets, decay diagnostics by lag"),
        ("latent_stamps.png","Pixel stamps for representative clean saturated targets near 100 nJy corrected flux (three Sample A and three Sample B, one per quadruple/transition; symmetric-clean, no successor catalogue source within 12 px): predecessor, lag-1 centre, lag-1 shifted control, lag-2 centre, each in its own filter"),
        ("tables.txt","Measurement tables: brackets by sample/brightness, cross-filter transitions, decay, per-detector and per-filter splits, controls, planted proof"),
        ("bracket_tables.txt","Same bracket tables as tables.txt (bundled under both names used by the scripts)"),
        ("outliers_table.txt","Frozen-gate latent outlier table with same-sky and Skydex checks")]
rep_files="\n".join("  - path: findings/code/%s/%s\n    label: %s" % (ID,n,q(l)) for n,l in files)
rep_files+="\n"+"\n".join("  - path: findings/assets/%s/%s\n    label: %s" % (ID,n,q(l)) for n,l in assets)
def row_dom(lab,r):
    if not r or r.get("n",0)==0: return (lab,"no clean separated targets","")
    return (lab,"diff-of-medians %.0f +/- %.0f nJy, paired-diff median %.0f nJy (n=%d)" % (r["diff_of_medians"],r["se_dom"],r["paired_diff_med"],r["n"]),"raw centre median %.0f nJy vs shifted median %.0f nJy; detection gate: %s" % (r["centre_med"],r["shift_med"],r.get("detection")))
rows=[
 ("Searched","10 Sample A same-filter quadruples + 4 Sample B cross-filter transitions; %d predecessor targets (%d A, %d B)" % (ntot,nA,nB),"Sequential blocks F213/F062/F106/F158/F146 within 0.283 d; separated successors only (205 arcsec same-filter, 580 arcsec cross-filter)"),
 row_dom("Lag-1 Sample A pooled saturated AB<19",pool("A","satABlt19")),
 row_dom("Lag-1 Sample A saturated AB<15",br("A",True,"<15")),
 row_dom("Lag-1 Sample B pooled saturated AB<19 (cross-filter)",pool("B","satABlt19")),
 ("Cross-filter transitions (sat AB<19)",trans_txt,"Each transition named pred->succ filter with its own bracket and gate verdict; exposure-time ratios in tables"),
 ("Decay (diagnostic, separated rows)","A lag1 %s nJy lag2 %s nJy lag3 %s nJy; B lag1 %s nJy lag2 %s nJy lag3 %s nJy" % (dom(decA,"lag1_DOM"),dom(decA,"lag2_DOM"),dom(decA,"lag3_DOM"),dom(decB,"lag1_DOM"),dom(decB,"lag2_DOM"),dom(decB,"lag3_DOM")),"No decay ratio claimed where the lag-1 gate fails; same-pointing lags excluded"),
 ("Controls","Planted stamps median %.3f (n=%d); catalogue candidates at pixel A %d/%d, B %d/%d recovered over 3 sigma in corrected flux" % (PL.get("med_ratio",float("nan")),PL.get("n",0),PCA.get("n_rec",0),PCA.get("n",0),PCB.get("n_rec",0),PCB.get("n",0)),"Shifted controls and unsaturated bins tabulated per sample in tables.txt"),
 ("Latent outliers (frozen gates)","%d tabled; %d unexplained after same-sky/Skydex checks; none claimed" % (nout,nunexp),"Tabled only as measurements at latent pixels, not transient candidates"),
]
sr="\n".join("- label: %s\n  value: %s\n  dim: %s" % (q(a),q(b),q(c)) for a,b,c in rows)
entry=open(W+"entry_template.txt").read() if os.path.exists(W+"entry_template.txt") else ""
# Build the prose sections with % formatting over a template containing %s slots in order.
prose_vars=[A15,A1617,A1718,Apool,Bpool,Auns,Buns,det_txt,trans_det_txt,trans_txt,dom(decA,"lag1_DOM"),dom(decA,"lag2_DOM"),dom(decA,"lag3_DOM"),decA.get("lag1_n",0),decA.get("lag2_n",0),decA.get("lag3_n",0),dom(decB,"lag1_DOM"),dom(decB,"lag2_DOM"),dom(decB,"lag3_DOM"),decB.get("lag1_n",0),decB.get("lag2_n",0),decB.get("lag3_n",0),PL.get("med_ratio",float("nan")),PL.get("p16",float("nan")),PL.get("p84",float("nan")),PL.get("n",0),PCA.get("n_rec",0),PCA.get("n",0),PCB.get("n_rec",0),PCB.get("n",0),PCA.get("med_ratio",float("nan")),PCB.get("med_ratio",float("nan")),nout,nunexp]
entry=("---\n"
"id: "+ID+"\n"
"name: "+q("Roman WFI persistence in program 1061 sequential filter blocks: same-filter and cross-filter latent brackets")+"\n"
"short_description: "+q(short)+"\n"
"claim: "+q(claim)+"\n"
"claim_type: measurement\n"
"status: candidate\n"
"kind: program1061-persistence-latent-measurement\n"
"batch_count: "+str(ntot)+"\n"
"moving: false\n"
"discoverer: "+q("@pmcao")+"\n"
"discovered_date: "+q("2026-12-13")+"\n"
"viewer: figure\n"
"images:\n"
"  cutout: null\n"
"  cutout_label: null\n"
"  cutouts:\n"
"  - src: findings/assets/"+ID+"/latent_stamps.png\n"
"    label: "+q("Pixel stamps for representative clean saturated targets near 100 nJy corrected flux (three Sample A same-filter and three Sample B cross-filter, one per quadruple/transition; symmetric-clean with no successor catalogue source within 12 px): predecessor exposure, lag-1 centre (predecessor pixel, successor filter), lag-1 shifted control (+37,-29 px), lag-2 centre. Cyan cross = measured pixel centre. Latents at this level are statistical and are not expected to be individually obvious in single stamps.")+"\n"
"  crosshair: false\n"
"  fov_arcsec: null\n"
"  survey: auto\n"
"  blink_surveys: []\n"
"  scale_label: null\n"
"  figure: findings/assets/"+ID+"/persistence_1061.png\n"
"  figure_caption: "+q("Top left: Sample A (same-filter) saturated lag-1 bracket by predecessor brightness (diff-of-medians with bootstrap errors, paired-diff medians, raw centre medians). Top right: Sample B cross-filter lag-1 brackets for saturated AB<19 per transition. Bottom left: Sample A per-detector diff-of-medians for saturated AB<19. Bottom right: separated-row centre-minus-shifted medians by lag for Samples A and B.")+"\n"
"coords:\n"
"  ra_deg: null\n"
"  dec_deg: null\n"
"  epoch_mjd: null\n"
"identifiers:\n"
"- Roman WFI program 1061\n"
"summary_rows:\n"+sr+"\n"
"credit:\n"
"  observed_by: "+q("Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1061 (sequential filter blocks GRISM/F213/F062/F106/F158/F146); data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.")+"\n"
"  measured_by: "+q("@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products")+"\n"
"  found_by: "+q("@pmcao, with Muse Ember 1.1 (AI agent)")+"\n"
"data:\n"
"  survey: Roman Space Telescope WFI commissioning data, program 1061\n"
"  release: First public commissioning release (bucket listing of 2026-12-09)\n"
"viewer_data:\n"
"  export_pill: "+q("Program 1061 at 152-225 s: same-filter and cross-filter (successive-exposure) lag-1 latent brackets from forced photometry at predecessor pixels, with shifted controls")+"\n"
"reproduce:\n"
"  command: "+q("sh findings/code/"+ID+"/run_all.sh")+"\n"
"  files:\n"+rep_files+"\n"
"---\n\n"
"## Evidence\n\n"
"This entry measures persistence in program 1061 only, a single sequential-filter-block visit (GRISM, then F213, F062, F106, F158 and F146 blocks in immediate succession, imaging span 0.283 d). It does not re-measure or pool the published deep-field law for programs 1084/1049 (PR920, 297 s/60 s), the 66 s LMC measurement (programs 1006/1018), the 28 s Kepler-tile measurement (program 1087) or the M13 stare measurement (program 1055). The visit design creates two regimes that those entries do not contain together: same-filter repeats within a block whose lag-1 successor is separated by a 205 arcsec dither step, and successive exposures across a filter change, where the lag-1 successor is the first exposure of the next filter (580 arcsec step, about 4-4.8 min). Within-block pointings alternate between same-pointing repeat pairs (0.1 arcsec steps, F062 groups of four) and 205 arcsec steps; same-pointing lags put the latent under the predecessor star and are excluded from every headline bracket, which use separated successors only. The method is forced Level-2 aperture photometry at the exact predecessor pixel with clipped-mean annulus sky, per-target paired differences against shifted controls, and bracketed group estimators under a frozen detection gate, all stated in the dated rules before any successor flux was measured.\n\n"
"## Measured\n\n"
"- **Samples (frozen before measuring).** Sample A: two same-filter quadruples per imaging filter (first and last greedy qualifying quadruple; lag-1 shift over 60 arcsec, equal exposure times, steps under 15 min), rotating detector blocks of six: %d targets. Sample B: the four imaging-to-imaging block transitions (last exposure of one filter to the first three of the next), all 18 detectors: %d targets. Total %d predecessor targets, %d forced measurements. Cross-filter exposure-time ratios (successor/predecessor) are 1.16 (F213->F062), 0.86 (F062->F106), 1.00 (F106->F158) and 0.79 (F158->F146), recorded per target in the working tables rebuilt by the scripts and stated with every cross-filter fraction.\n" % (nA,nB,ntot,nmeas)
+ "- **Lag-1 brackets.** Sample A saturated, AB<15: %s. AB 16-17: %s. AB 17-18: %s. Pooled Sample A saturated AB<19: %s. Sample B pooled saturated AB<19 (cross-filter): %s. Per transition: %s. Faint unsaturated brackets: Sample A AB 17-18 %s; Sample B AB 17-18 %s (bright unsaturated AB<16 brackets are larger, tabulated; they are not assumed latent-free). Detected lag-1 groups under the frozen gate: %s; Sample B transitions passing for pooled saturated AB<19: %s. Groups failing the gate are bracketed limits, not detections. Cross-filter fractions divide the successor-filter latent by the predecessor-filter kron flux and are tabulated per transition.\n" % (A15,A1617,A1718,Apool,Bpool,trans_txt,Auns,Buns,det_txt,trans_det_txt)
+ "- **Decay.** Separated-row centre medians minus the lag-1 shifted median, saturated AB<19: Sample A lag1 %s nJy (n=%s), lag2 %s nJy (n=%s), lag3 %s nJy (n=%s); Sample B lag1 %s nJy (n=%s), lag2 %s nJy (n=%s), lag3 %s nJy (n=%s). Paired lag2/lag1 medians and restricted values are in tables.txt. No decay ratio is claimed for a group whose lag-1 gate fails in its sample. Per-lag elapsed minutes are recorded per target; within-block cadence is near-constant, so lag count and elapsed time are confounded there and are stated as such, while Sample B lag-1 elapsed times are the 4-4.8 min block-transition gaps.\n" % tuple(prose_vars[10:22])
+ "- **Per-detector and per-filter splits.** Per-detector lag-1 diff-of-medians for clean separated saturated AB<19 for Samples A and B (all 18 detectors), Sample A per-predecessor-filter brackets, and Sample B per-transition brackets are tabulated in tables.txt with bootstrap errors and counts. No per-detector correction is supported unless those brackets jointly pass the gate.\n"
+ "- **Controls, planted proof, outliers.** Planted stamps of known flux added to a Sample A successor image are recovered with median ratio %.3f (16-84%%: %.2f-%.2f, n=%d). Successor-catalogue candidates at the latent pixel (within 1.5 px, aper04 S/N over 5, below the contamination threshold): Sample A %d/%d and Sample B %d/%d recovered over 3 sigma in corrected flux (median ratios %.2f and %.2f); a photometry-consistency check only. Under the frozen outlier gates (corrected flux over 5 sigma, over 8 times its sample-by-saturation-by-brightness group median, DQ-clean, symmetric-clean, separated), %d targets are tabled in outliers_table.txt, each checked for a catalogue source within 1 arcsec in the other sampled exposures of its quadruple/transition (each in its own filter catalogue, sky positions by local affine interpolation) and against the Skydex index within 10 arcsec; %d rows are not classified as sky sources seen elsewhere. No row is claimed as a transient and no new source is claimed from the outlier table. The predecessor-pixel latent test required for single-visit sources in sequential-filter visits must use the Sample B (cross-filter) bracket for a predecessor whose successor is the next filter block, not only the same-filter bracket.\n" % tuple(prose_vars[22:34])
+ "\n## Inferred\n\nA detector latent is charge trapped by the predecessor exposure and released into whatever exposure reads that pixel next, whatever filter wheel position the successor uses; Sample B therefore tests directly whether the same-filter brackets transfer across a filter change at matched elapsed times (about 4 min) and comparable exposure times, with the successor-filter flux scale and the exposure-time ratio stated per transition. Saturation is proxied by the catalogue image flag and kron brightness (as in PR920); within the bootstrap errors, the saturated brackets test whether the latent tracks predecessor fluence (capped at saturation) rather than total flux. Where a bracket fails the gate, the honest product is the bracket itself (diff-of-medians and paired-difference estimators bound the latent from the shifted-control systematics), not a scaled copy of another program fraction.\n\n"
+ "## Confidence\n\nBracket systematics are set by the shifted and unsaturated controls per sample (tabulated) and by the bootstrap errors per group; photometry code correctness by the planted stamps. Per-transition and per-detector counts are smaller, so those splits carry wider errors, visible in tables.txt. The GRISM blocks and the 12.2 d second block provide no imaging predecessor/successor pair and are excluded, as stated in the rules.\n\n"
+ "## Left out\n\n- GRISM as predecessor or successor (dispersed-light catalogues; the GRISM->F213 and F146->GRISM (12.2 d) pairs are not measured).\n- Same-pointing repeat lags (0.1 arcsec steps): the latent sits under the predecessor star; excluded from headline brackets by the separated-row rule, stated in the rules.\n- Predecessor peak-pixel fluence (saturation proxied by flag and kron flux).\n- An elapsed-time decay law beyond the recorded per-lag elapsed minutes: cadence within blocks is near-constant and Sample B lag-1 gaps span only 4.0-4.8 min.\n- The working row-level measurement table is not bundled; the scripts rebuild it from the public bucket (Level-2 and Level-4 range reads).\n\n"
+ "## Open questions\n\n- Does the cross-filter lag-1 latent match the same-filter latent at the same elapsed time and predecessor fluence, transition by transition, or does the successor exposure time / filter throughput rescale it? The per-transition brackets here are the discriminating numbers.\n- A fluence-based law from predecessor images, and long-gap imaging successors, remain open.\n\n"
+ "## Reproduce\n\nThe attached code bundle contains the dated frozen rules, the exposure inventory, the quadruple/transition and target selection, the Level-2 range-read forced photometry with its planted-stamp proof, the bracket fits with bootstrap errors, the outlier vetting, the figure scripts, and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled; the scripts rebuild them from the public bucket. Tables are in tables.txt and bracket_tables.txt, and the frozen-gate outlier table is in outliers_table.txt.\n")
open(SK+ID+".md","w").write(entry)
print("wrote entry",len(entry),"short len",len(short),"nout",nout,"nunexp",nunexp,"detected",detected,"trans_det",trans_det)
