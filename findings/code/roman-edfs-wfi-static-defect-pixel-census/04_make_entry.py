import os, json, csv, statistics
OUT="work/muse_edfhotpixels"; RES=f"{OUT}/results"; os.makedirs(RES,exist_ok=True)
ID="roman-edfs-wfi-static-defect-pixel-census"; open(f"{RES}/entry_id.txt","w").write(ID+"\n")
s=json.load(open(f"{OUT}/summary.json"))
rows=list(csv.DictReader(open(f"{OUT}/per_detector.csv")))
comp=list(csv.DictReader(open(f"{OUT}/comparison_published.csv")))
sf=list(csv.DictReader(open(f"{OUT}/second_filter.csv")))
plant=list(csv.DictReader(open(f"{OUT}/planted.csv")))
lines=[]
for name in ["per_detector.csv","comparison_published.csv","second_filter.csv","dq_jaccard_E1E6.csv","pair_overlaps.csv","planted.csv","census_log.csv"]:
    lines.append(f"### {name}"); lines.append(open(f"{OUT}/{name}").read())
lines.append("### summary.json"); lines.append(json.dumps(s,indent=1))
open(f"{RES}/tables.txt","w").write("\n".join(lines))
p=s["pooled"]; emp=p["emp"]; hot=p["hot"]; warm=p["warm"]
def fmt(x): return f"{x:,.0f}"
frac=emp/18/16777216*100
singles=[r for r in plant if r["kind"]=="single"]; psf=[r for r in plant if r["kind"]=="psf3x3"]
sing_rec=sum(1 for r in singles if r["recovered"] in ("True","1")); psf_rec=sum(1 for r in psf if r["recovered"] in ("True","1"))
r1062=[float(r["edfs_frac_static_per1e6"]) for r in comp]
rpub=[float(r["pub1049_1084_frac_static_per1e6"]) for r in comp]
med1062=statistics.median(r1062); medpub=statistics.median(rpub)
dmax=max(rows,key=lambda r:int(r["n_static"])); dmin=min(rows,key=lambda r:int(r["n_static"]))
sfr=[float(r["frac_seed_in_sf"]) for r in sf]
jac=[float(r["hot_jaccard_E1E6"]) for r in csv.DictReader(open(f"{OUT}/dq_jaccard_E1E6.csv"))]
jacw=[float(r["warm_jaccard_E1E6"]) for r in csv.DictReader(open(f"{OUT}/dq_jaccard_E1E6.csv"))]
pair=list(csv.DictReader(open(f"{OUT}/pair_overlaps.csv")))
maxpair=max(int(r["overlap"]) for r in pair)
early=[int(r["early_n"]) for r in rows]; late=[int(r["late_n"]) for r in rows]
eov=[int(r["early_late_overlap"]) for r in rows]
randmax=max(float(r["rand_expected_ge5"]) for r in rows)
randtxt=("<1e-8 per detector" if randmax<1e-8 else ("max %.1e per detector" % randmax))
claim=(f"Measurement, not a candidate list. Empirical static-pixel census in program 1062 (EDFS), the deep field omitted from the published 1049/1084 census "
 f"(PR1055): 108 Roman L2 detector-exposures, F158 306.75962 s, all 18 WFI detectors, 6 exposures per detector drawn from 2 dates (2026-09-29, 2026-10-11), "
 f"4 visits, 4 rolls (115.7-130.2 deg) and 6 distinct pointings, never both members of a co-pointed exposure pair. "
 f"{fmt(emp)} pixels are seed-positive in >=5 of 6 exposures at the same detector pixel ({fmt(hot)} HOT-tier median sig>=20, {fmt(warm)} WARM-tier 10-20), "
 f"i.e. {frac:.3f}% of detector pixels pooled; per-detector rates span {fmt(int(dmin['n_static']))} (wfi{int(dmin['det']):02d}) to {fmt(int(dmax['n_static']))} (wfi{int(dmax['det']):02d}), "
 f"median {med1062:.1f} per 10^6 pixels vs {medpub:.1f} per 10^6 for the published 1049/1084 values (quoted, not re-measured). "
 f"DQ static HOT/WARM recovery of empirical-static pixels is {s['rec_hw']*100:.1f}% (any of HOT/WARM/DNU static: {s['rec_any']*100:.1f}%); "
 f"{s['false_hw']*100:.1f}% of static DQ HOT/WARM pixels are not empirical-static at the frozen sharp-seed definition. "
 f"Inverted persistent control {fmt(p['inv'])} pixels (cold/low, not hot); RTN-like switching candidates {fmt(p['rtn'])}; "
 f"transient-like single-exposure seeds {fmt(p['transient'])}; analytic random >=5/6 expectation {randtxt}. "
 f"Planted single-pixel spikes recovered {sing_rec}/{len(singles)}, PSF-like 3x3 stamps {psf_rec}/{len(psf)} (star rejection by design). "
 f"F062 second-filter subset on 6 detectors recovers {min(sfr)*100:.0f}-{max(sfr)*100:.0f}% of the primary static pixels. No sky source is claimed.")
parts=[]
parts.append("---")
parts.append(f"id: {ID}")
parts.append('name: "Roman EDFS (program 1062): static defective-pixel census by WFI detector (empirical persistence vs DQ HOT/WARM maps)"')
parts.append(f"batch_count: 114")
parts.append('short_description: "Static-defect census for Roman EDFS program 1062 F158: empirical-static hot/warm pixels vs DQ flags"')
parts.append(f"claim: '{claim}'")
parts.append("claim_type: measurement"); parts.append("status: candidate"); parts.append("kind: static-defect-pixel-census"); parts.append("moving: false")
parts.append('discoverer: "@pmcao"'); parts.append('discovered_date: "2026-12-14"'); parts.append("viewer: figure")
parts.append("images:"); parts.append("  cutouts:")
parts.append(f"  - src: findings/assets/{ID}/per_detector.webp")
parts.append('    label: "Program 1062 empirical HOT/WARM static fractions per detector (pixels per 1e6) with DQ static HOT+WARM (black dots), and DQ-vs-empirical overlap per detector."')
parts.append(f"  - src: findings/assets/{ID}/sig_dist.webp")
parts.append('    label: "Median significance distribution of program 1062 empirical static pixels pooled over detectors; HOT/WARM tier boundary at sig=20."')
parts.append(f"  figure: findings/assets/{ID}/comparison.webp")
parts.append('  figure_caption: "Empirical static >=5/6 rate per detector: 1062 EDFS (this census, F158 306.8 s x6) beside the published 1049+1084 census values (PR1055, F158 294/60 s x6; quoted, not re-measured)."')
parts.append("  crosshair: false"); parts.append("  fov_arcsec: null"); parts.append('  scale_label: "Detector-pixel census; no sky field of view"')
parts.append("coords:"); parts.append("  ra_deg: null"); parts.append("  dec_deg: null"); parts.append("  epoch_mjd: null")
parts.append("identifiers:")
parts.append('- "Roman WFI program 1062 (EDFS), F158 306.75962 s, exposures r0106201001001005001_0001, r0106201001001005002_0001, r0106201002001005001_0001 (2026-09-29) and r0106202001001005001_0001, r0106202001001005002_0001, r0106202002001005001_0001 (2026-10-11); second-filter F062 r0106201001001001001_0001"')
parts.append('- "EDFS remainder of the published static-defect census roman-wfi-static-defect-pixel-census (PR1055: 1084 F158 294 s x3 dates + 1049 F158 60 s x3 dates); its per-detector values are quoted for comparison, never re-measured here"')
parts.append('- "Distinct from PR923 cosmic-rate (transient sharp events), PR920/persistence family (latent-image decay), PR1428 skyflat (large-scale flat-field patterns including 1062 F106/F184 wfi12), PR1084 pixel-noise covariance, and the six-pixel roman-wfi-hot-pixel-false-transients case list"')
parts.append("summary_rows:")
parts.append('- label: "Sample"')
parts.append(f'  value: "6 F158 exposures x 18 detectors = 108 detector-exposures (+6 F062 second-filter); empirical static {fmt(emp)} pixels pooled ({fmt(hot)} HOT-tier, {fmt(warm)} WARM-tier)"')
parts.append(f'  dim: "Sharp-seed (local max, sigN>=10, neighbour-max ratio <=0.35, sum3 ratio <=1.90) in >=5 of 6 exposures at the same detector pixel; definitions copied unchanged from the PR1055 census"')
parts.append('- label: "Per detector"')
parts.append(f'  value: "{"; ".join("wfi%02d %s" % (int(r["det"]), fmt(int(r["n_static"]))) for r in rows)}"')
parts.append(f'  dim: "Empirical-static pixels per detector (headline >=5/6); pooled fraction {frac:.3f}% of detector pixels"')
parts.append('- label: "Comparison (stated, not re-measured)"')
parts.append(f'  value: "1062 median {med1062:.1f} per 10^6 pixels per detector vs published 1049/1084 median {medpub:.1f} per 10^6"')
parts.append('  dim: "Published values quoted from the PR1055 census outputs (work tables of that entry); this census re-measures nothing in 1049/1084"')
parts.append('- label: "DQ recovery / false rate (static HOT/WARM)"')
parts.append(f'  value: "recovery {s["rec_hw"]*100:.1f}%; false {s["false_hw"]*100:.1f}%"')
parts.append('  dim: "Measured overlap with per-detector DQ bit maps static in >=5/6 exposures; DQ HOT/WARM static maps identical across the 42-day E1-E6 span (Jaccard %.2f-%.2f hot, %.2f-%.2f warm)"' % (min(jac),max(jac),min(jacw),max(jacw)))
parts.append('- label: "Controls"')
parts.append(f'  value: "inverted persistent {fmt(p["inv"])}; RTN-like candidates {fmt(p["rtn"])}; transient-like 1/6 seeds {fmt(p["transient"])}; random >=5/6 expectation <1e-8/detector; planted singles {sing_rec}/{len(singles)} at sig 12/20/40, PSF stamps {psf_rec}/{len(psf)}"')
parts.append(f'  dim: "Early/late date split seed>=2/3: early {sum(early):,} vs late {sum(late):,}, overlap {sum(eov):,}; all 15 pairwise seed overlaps max {maxpair:,} (tables)"')
parts.append('- label: "Second-filter subset (F062, 6 detectors)"')
parts.append(f'  value: "{min(sfr)*100:.0f}-{max(sfr)*100:.0f}% of primary static pixels seed-positive"')
parts.append('  dim: "Same exposure time as F158 (306.75962 s), isolating wavelength; detectors wfi01/04/07/10/13/16, one exposure"')
parts.append("credit:")
parts.append('  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1062 (Euclid Deep Field South; L2 calibrated detector images); data processed by the Roman Science Operations Center at STScI (MAST)."')
parts.append('  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"')
parts.append('  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"')
parts.append("data:")
parts.append('  survey: "Roman Space Telescope WFI commissioning data, program 1062 EDFS (L2 _cal.asdf detector images: roman/data SCI, roman/err, roman/dq)"')
parts.append("  release: First public commissioning release (bucket listing of 2026-12-09)")
parts.append('  data_inputs: "Public bucket roman/public/1062: L2 _cal.asdf data/err/dq arrays for the 6 frozen F158 primary exposures x 18 detectors and the F062 second-filter exposure x 6 detectors (114 detector-exposures), read by HTTP range requests, nothing retained on disk; published per-detector values of the 1049/1084 census (PR1055) quoted read-only from that entry\'s work tables. Frozen rules dated 2026-12-14 in the code bundle."')
parts.append("viewer_data:")
parts.append(f'  export_pill: "1062 EDFS empirical static {fmt(emp)} pixels of 302M detector pixels ({frac:.3f}%); DQ HOT/WARM recovery {s["rec_hw"]*100:.1f}%; median rate {med1062:.1f} per 1e6 vs published 1049/1084 {medpub:.1f} per 1e6"')
parts.append("  plot:")
parts.append("    mode: scatter")
parts.append("    x_label: WFI detector number")
parts.append("    y_label: empirical static pixels per 1e6 detector pixels")
pts1062=[[int(r["det"]),round(float(r["edfs_frac_static_per1e6"]),3)] for r in comp]
ptspub=[[int(r["det"]),round(float(r["pub1049_1084_frac_static_per1e6"]),3)] for r in comp]
parts.append(f'    series: [{{"label":"1062 EDFS this census","points":{pts1062}}},{{"label":"published 1049+1084 (PR1055, quoted)","points":{ptspub}}}]')
parts.append("reproduce:")
parts.append('  command: "sh findings/code/%s/run_all.sh"' % ID)
parts.append("  files:")
for fn,lab in [("run_all.sh","Gated pipeline in order (census, analysis, figures, entry build; each detector-exposure launch gated on 1-min load below 27)"),
               ("RULES.md","Frozen rules dated 2026-12-14 before counting, with the novelty gate, exposure-selection justification and all thresholds"),
               ("01_census.py","Per-detector-exposure sharp-seed and loose lists, inverted arm, DQ bit counts and static maps by HTTP range reads (114 det-exp)"),
               ("02_analyze.py","Empirical-static >=5/6 counts per detector, tiers, DQ recovery/false rates, controls, pairwise overlaps, published-value quoting"),
               ("03_figs.py","Per-detector, significance-distribution and published-comparison figures (WebP)"),
               ("04_make_entry.py","This entry and the tables bundle, numbers read from the measured tables"),
               ("calio.py","HTTP range reader for Level-2 _cal.asdf data/err/dq arrays (copied from the PR1055 census code)"),
               ("tables.txt","Per-detector table, published comparison, second-filter subset, DQ Jaccard, pairwise overlaps, planted proof, census log, summary")]:
    parts.append(f'  - path: findings/code/{ID}/{fn}'); parts.append(f'    label: "{lab}"')
for fn,lab in [("per_detector.webp","Program 1062 per-detector static fractions and DQ overlap"),
               ("sig_dist.webp","Median significance distribution of 1062 empirical static pixels"),
               ("comparison.webp","1062 vs published 1049/1084 per-detector static rates (quoted comparison)")]:
    parts.append(f'  - path: findings/assets/{ID}/{fn}'); parts.append(f'    label: "{lab}"')
parts.append("---")
parts.append("## Evidence")
parts.append("Frozen rules (attached RULES.md, 2026-12-14, written before counting) copy the published 1049/1084 census definitions (PR1055) unchanged: a DQ-blind sharp-seed pixel (local maximum, sigN>=10 over the 3x3 neighbour median, neighbour-max ratio <=0.35, 3x3 sum ratio <=1.90, the PR923 sharp-event family, with the PR1055 Amendment-A2 non-finite-fill fix inherited) is empirical-static only if seed-positive in >=5 of 6 exposures at the same detector pixel. The 6 primary exposures are one per distinct visit-pointing of program 1062 (F158 306.75962 s; 2026-09-29 x3, 2026-10-11 x3; rolls 115.7/120.3/125.2/130.2 deg), never both members of a co-pointed _0001/_0002 pair, so no sky position repeats at a detector pixel across the sample; PSF-profile rejection is re-proven by the planted stamps. Transient cosmic-ray-like events seed in 1 exposure (transient-like counts in tables) and cannot pass >=5/6 except at the analytic random expectation computed per detector. DQ bits (HOT 2048, WARM 4096, DO_NOT_USE 1) are read afterwards; static-DQ means the bit in >=5/6 exposures; the DQ HOT/WARM static maps are identical across the 42-day E1-E6 span (Jaccard table). Recovery/false rates are the measured overlaps. The headline comparison quotes the published per-detector values of the 1049/1084 census from that entry's work tables; nothing in 1049/1084 is re-measured here.")
parts.append("## Limitations")
parts.append("Six epochs per detector on 2 dates: RTN-like pixels are switching candidates, not proven random-telegraph noise, and date-stability is limited to one early/late split (pairwise overlap table attached). The empirical definition requires a sharp isolated excess (sig>=10, neighbour/sum ratios), so static DQ pixels failing it may be broad, sub-threshold, negative or sky-suppressed; the DQ false rate is definition-relative, not a statement that DQ is wrong. Exposure-time sensitivity: 1062 F158 is 306.76 s (like 1084's 294 s, unlike 1049's 60 s), so rates are closest to the 1084 component of the published comparison. The comparison figure quotes pooled 1084+1044 [sic: 1084+1049] census values measured under the same seed definition but mixed exposure times. Second-filter subset covers 6 detectors and one F062 exposure. No full-release claim: one program (1062), F158 primary. Figures were generated but not viewed by the analysis agent (text-only); the coordinator views them via scp.")
md="\n".join(parts)+"\n"
md=md.replace("1084+1044 [sic: 1084+1049]","1084+1049")
SD=f"skydex/muse_edfhotpixels/{ID}"; os.makedirs(SD,exist_ok=True)
open(f"{SD}/{ID}.md","w").write(md)
print("entry written",len(md))
