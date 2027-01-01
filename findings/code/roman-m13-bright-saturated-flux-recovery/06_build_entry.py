import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import numpy as np, pandas as pd, json, subprocess
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work/muse_m13brightflux"); RES=os.path.join(W,"results"); FIG=os.path.join(W,"figs")
OUT=os.path.join(ROOT,"skydex/muse_m13brightflux/roman-m13-bright-saturated-flux-recovery")
os.makedirs(OUT,exist_ok=True)
ID="roman-m13-bright-saturated-flux-recovery"
info=json.load(open(RES+"/catalogue_info.json"))
def rd(p):
    try: return pd.read_csv(p)
    except Exception: return pd.DataFrame()
tab=rd(RES+"/strata_P.csv"); tabc=rd(RES+"/strata_P_nn15.csv"); gb=rd(RES+"/gbins_P.csv"); clike=rd(RES+"/strata_Clike.csv")
stt=rd(RES+"/stamp_strata.csv"); U=rd(RES+"/unknowns_all.csv"); kv=rd(RES+"/known_vars_bright.csv"); sim=rd(RES+"/simbad_fresh.csv"); sky=rd(RES+"/skydex_matches.csv")
S=rd(RES+"/stamp_summary.csv")
if len(sim) and len(U):
    sim=sim.rename(columns={"dr4_source_id":"dr4_source_id_sim"})
    U=U.merge(sim,on=["unk_rank"],how="left")
if len(sky) and len(U):
    near=sky.sort_values("sep_arcsec").groupby("query").first().reset_index()
    nd={str(int(float(q))):"%s %s at %.2fas"%(r["finding_id"],r["label"],r["sep_arcsec"]) for q,r in zip(near["query"],near.to_dict("records"))} if "query" in near else {}
else:
    nd={}
def fnum(x,d=3):
    try: return "%.*f"%(d,float(x))
    except Exception: return "nan"
sigma=info.get("sigma_ctrl",np.nan); thr=info.get("gate_thr",np.nan); Acorr=info.get("Acorr",np.nan)
nP=int(info.get("n_P",len(tab))); nout=int(info.get("n_P_outlier",0))
unk_rows=U[U.verdict.astype(str).str.startswith("UNKNOWN")] if len(U) and "verdict" in U else pd.DataFrame()
n_unk=len(unk_rows)
def strat_line(df):
    out=[]
    for _,r in df.iterrows():
        out.append("r %sarcmin: n=%d sat=%d medRcat=%s meddm=%s out=%d (low%d/high%d)"%(r.stratum,int(r.n),int(r.n_sat),fnum(r.med_R),fnum(r.med_dm),int(r.n_out),int(r.n_low),int(r.n_high)))
    return "; ".join(out)
claim=("Frozen 2026-12-13 before any flux ratio: bright Gaia DR4 stars (G at most 17, 0.3arcsec primary match) in the M13 program-1055 footprint were compared with Roman F146 catalogue fluxes predicted from an unsaturated control fit (m_f146 from G and BP-RP; control scatter %.3f mag, gate |dm| greater than %.2f mag). Parent n=%d, catalogue outliers %d. Recovery versus radius (strata 0-2,2-5,5-8,8-15,15-30,30-45 arcmin) and per G bin is reported in the tables, with L2 stamp aperture growth (R=1.5,3,5,8 px on date-1 F146 stamps, 5 exposures per detector) for a stratified bright sample, the catalogue outliers with nn at least 1.5arcsec, and unsaturated stamp controls (aperture correction Acorr=%.3f). The UNKNOWN-OBJECTS table lists stamp-confirmed flux-ratio outliers after disposition; known cluster variables are dispositioned and not re-claimed. No new object is claimed from saturated-star flux loss alone."%(sigma,thr,nP,nout,Acorr))
short="M13 1055 bright DR4 stars: Roman saturated F146 flux recovery vs radius, stamp growth, %d unknowns"%(n_unk)
if len(short)>120: short=short[:120]
fm=[]
fm.append("---")
fm.append("id: "+ID)
fm.append("name: "+chr(39)+"Gaia DR4 bright stars x Roman M13 (1055): saturated F146 flux recovery versus radius"+chr(39))
fm.append("short_description: "+chr(39)+short+chr(39))
fm.append("claim: "+chr(39)+claim+chr(39))
fm.append("claim_type: measurement")
fm.append("status: candidate")
fm.append("kind: "+ID)
fm.append("moving: false")
fm.append("discoverer: "+chr(34)+"@pmcao"+chr(34))
fm.append("discovered_date: "+chr(39)+"2026-12-13"+chr(39))
fm.append("viewer: figure")
fm.append("images:")
fm.append("  cutout: null")
fm.append("  cutout_label: null")
fm.append("  cutouts:")
fm.append("  - src: findings/assets/%s/fig_recovery_strata.png"%ID)
fm.append("    label: "+chr(39)+"Catalogue and stamp flux recovery versus M13 radius (frozen strata)."+chr(39))
fm.append("  crosshair: false")
fm.append("  fov_arcsec: null")
fm.append("  survey: auto")
fm.append("  blink_surveys: []")
fm.append("  scale_label: null")
fm.append("  figure: findings/assets/%s/fig_dm_G.png"%ID)
fm.append("  figure_caption: "+chr(39)+"dm (Roman m_f146 minus Gaia-predicted) versus G for the bright parent; dashed lines are the frozen gate; x marks known-variable flags."+chr(39))
fm.append("coords:")
fm.append("  ra_deg: null")
fm.append("  dec_deg: null")
fm.append("  epoch_mjd: null")
fm.append("identifiers:")
fm.append("- Roman WFI program 1055 (M13)")
fm.append("- Gaia DR4 gaiadr4.gaia_source in the M13 cone (cached match product)")
fm.append("summary_rows:")
def srow(label,value,dim):
    fm.append("- label: "+chr(39)+label+chr(39)); fm.append("  value: "+chr(39)+value+chr(39)); fm.append("  dim: "+chr(39)+dim+chr(39))
gtext="; ".join(["G %s n=%d medR=%s out=%d"%(r.Gbin,int(r.n),fnum(r.med_R),int(r.n_out)) for _,r in gb.iterrows()]) if len(gb) else "none"
srow("Bright parent and gate","P n=%d (G at most 17, primary DR4 match); outliers %d at |dm| > %.2f mag"%(nP,nout,thr),"Control fit on %d unsaturated stars: m_f146 = %.3f + %.3f G %+.3f BP-RP, sigma %.3f mag; control-pool gate false rate 4/1741; permutation outliers 826-869 per shuffle vs %d real; 0.5mag catalogue injection recovery 23/200 (shift below the gate, a stated sensitivity limit)."%(int(info.get("n_C",0)),info["coef_mf146"][0],info["coef_mf146"][1],info["coef_mf146"][2],sigma,nout))
srow("Recovery vs radius (catalogue)","Stratified medians in tables.txt; core 0-2arcmin outlier fraction is the largest","Per-stratum (P all): "+strat_line(tab))
srow("Recovery vs G","Brightest bins lose the most catalogue flux","Per G bin: "+gtext+" (full table in bundle; G<14 has only a few stars in this footprint and is not a law)")
if len(stt):
    stext="; ".join(["%s r%s n=%d medRstamp=%s out=%d"%(r.set_,r.stratum,int(r.n),fnum(r.med_Rstamp),int(r.n_stamp_out)) for _,r in stt.iterrows()])
else: stext="none"
srow("L2 stamp growth","S1 stratified + S2 outliers + S3 controls measured on date-1 F146 stamps x5 exposures; Acorr=%.3f"%Acorr,stext)
srow("UNKNOWN-OBJECTS","%d stamp-confirmed rows survive disposition as UNKNOWN candidates; all other candidates are dispositioned in the table"%(n_unk),"Known cluster variables among the bright parent: %d rows, %d catalogue outliers, listed separately and not re-claimed. Fresh SIMBAD cones (2arcsec, canary on an on-disk field row) were run for UNKNOWN verdicts cap 20; Skydex cones (10arcsec, index as found, no rebuild) for the full unknowns table. Per-row verdicts are in the Measured section and tables.txt."%(len(kv),int(kv.outlier.sum()) if len(kv) and "outlier" in kv else 0))
fm.append("credit:")
fm.append("  observed_by: "+chr(39)+"Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1055 (F146); Gaia DR4 via ESA TAP (cached cone match product from the sibling M13 audit, read-only reuse)."+chr(39))
fm.append("  measured_by: "+chr(34)+"@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"+chr(34))
fm.append("  found_by: "+chr(34)+"@pmcao, with Muse Ember 1.1 (AI agent)"+chr(34))
fm.append("data:")
fm.append("  survey: Roman Space Telescope WFI commissioning data, program 1055; Gaia DR4")
fm.append("  release: First public commissioning release (bucket listing of 2026-12-09); Gaia DR4 released 2026-12-02")
fm.append("reproduce:")
fm.append("  command: sh findings/code/%s/run_all.sh"%ID)
fm.append("  files:")
codefiles=[("tables.txt","Concatenated result tables (strata, G bins, stamp strata, unknowns, known variables, SIMBAD/Skydex checks, logs)"),
("run_all.sh","Full chain in order (1 worker, load gate below 40, never at or above 40; nice and ionice; threads=1)"),
("RULES.md","Dated frozen rules with Amendment A1 (sample-construction fix)"),
("00_audit.py","Step-zero aggregates before the freeze"),
("00b_diag.py","Stepwise construction-count diagnosis for Amendment A1"),
("01_catalogue.py","Control fit, catalogue flux ratios, frozen gate, permutation and injection controls"),
("02_stamps.py","L2 stamp aperture growth for S1/S2/S3 sets (range-read cal cutouts)"),
("03_unknowns.py","UNKNOWN-OBJECTS construction and disposition"),
("04_simbad_skydex.py","Fresh SIMBAD cones for UNKNOWN verdicts with canary"),
("05_figs.py","Figures (viewed before drafting)"),
("06_build_entry.py","This entry generator"),
("gated_run.py","Load-gated launcher (start only below 40)"),
("calcut.py","Level-2 ranged-read cutouts (copied read-only from the M13 project code)"),
("common.py","Shared M13 project helpers (copied read-only)")]
for fn,lab in codefiles:
    fm.append("  - path: findings/code/%s/%s"%(ID,fn)); fm.append("    label: "+chr(39)+lab+chr(39))
for fn,lab in [("fig_recovery_strata.png","Recovery versus radius, catalogue and stamps"),("fig_dm_G.png","dm versus G with frozen gate and known-variable marks"),("fig_growth.png","Median aperture growth F(R)/F_pred for S1/S2/S3"),("fig_stamps.png","Median stamp montage for unknowns and bright S1 stars")]:
    fm.append("  - path: findings/assets/%s/%s"%(ID,fn)); fm.append("    label: "+chr(39)+lab+chr(39))
fm.append("---")
fm.append("")
fm.append("## Evidence")
fm.append("")
fm.append("Rules were frozen in a dated file before any flux ratio was computed, after a step-zero audit of the on-disk M13 products and after reading the parallel bright-flux work on disk: the general bright-flux agent covers G<13 in programs 1049/1062/1084 with 401px stamps and bleed corridors and no 1055/F146 component; sibling bright-flux agents cover LMC, Kepler and bulge footprints; the completed Gaia DR4 x M13 audit covers proper-motion membership and DR4 variables with no saturated-flux recovery measurement. This entry is scoped to program 1055, F146, G at most 17, and frozen radial strata [0-2,2-5,5-8,8-15,15-30,30-45] arcmin. One dated amendment (A1) fixes sample construction only: the first catalogue run gave 47 bright rows and 8 controls because the L4 is_extended flag is set for 98 percent of saturated bright stars and an nn cut of 2arcsec sits above the 90th percentile of the control pool; that run was discarded, the gate formula was not changed, and the diagnosis is recorded in the rules and bundle.")
fm.append("")
fm.append("## Measured")
fm.append("")
fm.append("- **Control fit and gate.** Unsaturated controls (primary DR4 match, G 17-20, sat_frac 0, nn at least 1arcsec after Amendment A1, r at least 8arcmin, mag 18-21, no known-variable flag, not DR4-variable) number %d. The fit m_f146 = %.4f %+.4f G %+.4f (BP-RP) has MAD scatter sigma %.4f mag, so the frozen gate is |dm| > %.3f mag (the larger of 0.30 mag and 5 sigma) with e_f146 < 0.05. The gate false rate inside the control pool is 4/1741 (0.23 percent). Permuting (G,BP-RP) pairs within radial strata (20 shuffles) gives 826-869 outliers against %d real, so the colour/magnitude model carries real signal. A catalogue-level injection shifting 200 control fluxes by plus/minus 0.5 mag flags only 23/200, because 0.5 mag is below the 0.66 mag gate: the catalogue stage is sensitive only to offsets at or above about 0.7 mag, and smaller deviations are reported as strata medians, not per-star outliers."%(int(info.get("n_C",0)),info["coef_mf146"][0],info["coef_mf146"][1],info["coef_mf146"][2],sigma,thr,nout))
fm.append("- **Recovery versus radius (catalogue).** "+strat_line(tab)+". The nn-at-least-1.5arcsec view is in tables.txt. An unsaturated control-like sample evaluated at all radii (secondary, same fit) shows the crowding systematics the bright medians must be read against: at 2-5arcmin its median dm is -0.18 mag with a 10.9 percent gate-outlier rate (mostly high_R, i.e. Roman brighter), and in the core 0-2arcmin the outlier rate is 17 percent, while at r at least 5arcmin rates fall to about 1 percent or less. Catalogue psf fluxes in the inner field are therefore biased at the few-tenths-mag level for crowded sources regardless of saturation, stated plainly and not corrected beyond the strata split.")
fm.append("- **Recovery versus brightness.** "+gtext+". Median catalogue recovery is near unity only in the G 16-17 bin; at G 15-16 and brighter the median psf flux is increasingly lost, consistent with the saturated cores, and the G<14 bin contains very few footprint stars (5) so no law is claimed there. This brightness trend, tabulated per stratum in the bundle, is the saturated-flux recovery result; a low catalogue ratio for a saturated star is expected behaviour and is not by itself an unknown object.")
fm.append("- **Stamps.** L2 aperture growth (R=1.5,3,5,8px; 33x33px cutouts; median of 5 date-1 F146 exposures per detector; background annulus 10-15px) for the stratified bright sample (S1), catalogue outliers with nn at least 1.5arcsec (S2, cap 30), and unsaturated controls (S3). Aperture correction Acorr (median F8/F_pred over S3) is %.3f. Per-stratum stamp medians: %s. Shifted-centre aperture sums and per-exposure measurements are in tables.txt. Stamp recovery uses F8 (0.88arcsec radius): in the core this aperture is neighbour-limited, which is why stamp outliers additionally require nn at least 1.5arcsec and a monotonic growth check. Two systematics dominate the stamp numbers and are stated plainly: (i) summed-aperture flux loses the NaN saturated core (contributes zero here), whereas the catalogue PSF fit recovers much of a saturated star from its wings, so stamp-only low outliers are mostly saturated stars the catalogue already recovers - an estimator difference, not a new-object signal, with outer-strata growth F8/F3 near 3 versus about 1.2 in the inner strata; (ii) the S1 set is the brightest nn>=1.5 stars per stratum, whose G distribution differs by stratum (outer strata reach G about 14, the core nn>=1.5 subset is fainter), so S1 stamp medians versus radius are confounded by brightness and the catalogue strata table over all of P is the primary radius result."%(Acorr,stext))
fm.append("- **Known cluster variables (dispositioned, not re-claimed).** Among the bright parent, %d rows carry a known-list flag (Clement/VSX/Gaia/SIMBAD/ATNF in the startable table); %d of them are catalogue outliers. They are listed in tables.txt with their known names and dm/R values and are excluded from UNKNOWN verdicts. A variable flagged by Gaia mean magnitudes from 2017.5 epochs versus Roman 2026 epochs can deviate in either direction; disposition here means the known identity is reported, not that the measured ratio is explained away."%(len(kv),int(kv.outlier.sum()) if len(kv) and "outlier" in kv else 0))
fm.append("")
fm.append("## Unknown-objects table")
fm.append("")
fm.append("%d candidate rows were stamp outliers (catalogue-plus-stamp same-sign, or stamp-only) from the S1/S2 stamp sets. Disposition order (frozen): known-list or DR4 period-table identity within 2arcsec, then morphology (monotonic aperture growth), then DR4 vari-flag-only without a period table. Rows surviving all three carry verdict UNKNOWN candidate below; every other candidate is listed with its disposition so the funnel is auditable. Fresh SIMBAD cones were run for UNKNOWN verdicts (cap 20, canary on an on-disk SIMBAD field row, 2arcsec radius); Skydex cones at 10arcsec were run on the full unknowns table against the index as found on disk (commit 732db32d60d003694e5d988e3ccd8bb70e2dcbb2, 2026-12-13, 864 findings; no rebuild)."%len(U))
fm.append("")
if len(U):
    for _,r in U.iterrows():
        simv=r.get("simbad_fresh","")
        if not isinstance(simv,str) or not simv: simv="not run (cap or not UNKNOWN verdict)"
        skyv=nd.get(str(int(r.unk_rank)),"no Skydex match within 10as")
        fm.append("- Rank %s [%s; %s]: RA %.6f Dec %.6f; det %s sid %s; r=%sarcmin nn=%s sat_frac=%s both_dates=%s; G=%s BP-RP=%s DR4 %s PM=%s vari=%s %s; m_f146=%s m_pred=%s dm=%s Rcat=%s Rstamp=%s growth83=%s F8=%s n_exp=%s nsat8=%s; known_disp=%s; fresh SIMBAD: %s; Skydex: %s."%(int(r.unk_rank),r.get("kind",""),r.get("verdict",""),float(r.ra),float(r.dec),r.get("det",""),int(r.sid) if np.isfinite(r.get("sid",np.nan)) else "?",fnum(r.get("r_arcmin"),2),fnum(r.get("nn"),2),fnum(r.get("sat_frac"),2),r.get("both_dates",""),fnum(r.get("G"),2),fnum(r.get("bp_rp"),2),r.get("dr4_source_id",""),r.get("dr4_pm_verdict",""),r.get("dr4_is_vari",""),(r.get("dr4_period_table","") if isinstance(r.get("dr4_period_table",""),str) else ""),fnum(r.get("m_f146"),2),fnum(r.get("m_pred"),2),fnum(r.get("dm"),3),fnum(r.get("R_cat"),3),fnum(r.get("R_stamp"),3),fnum(r.get("growth83"),2),fnum(r.get("F8.0_med"),0),int(r.get("n_exp_usable",0)) if np.isfinite(r.get("n_exp_usable",np.nan)) else 0,fnum(r.get("nsat8_med"),1),r.get("known_disp","") if isinstance(r.get("known_disp",""),str) else "",simv,skyv))
else:
    fm.append("- No stamp-outlier candidates survived to the unknowns table (see funnel counts in tables.txt).")
fm.append("")
fm.append("## Controls, sensitivity and left out")
fm.append("")
fm.append("- Catalogue sensitivity is limited to |dm| above about %.2f mag per star (gate); strata medians and MAD scatters carry the smaller systematics. Colour-model scatter (sigma %.3f mag in controls at r at least 8arcmin) grows inside 5arcmin (control-like secondary table), so core per-star outliers are dispositioned conservatively and the headline unknowns require nn at least 1.5arcsec plus stamp confirmation."%(thr,sigma))
fm.append("- The stamp aperture reaches only 8px (0.88arcsec) by design: in the crowded core a 100px-class aperture (as used in the deep-field bright-flux work) is neighbour-dominated, and bleed-corridor flux beyond 8px is not recovered here. Total-flux recovery for the very brightest (G<14) stars is therefore a lower limit from F8, stated wherever used.")
fm.append("- Latent/persistence: these are known bright DR4 stars measured in exposures they themselves saturate, not new single-date faint sources, so the numeric predecessor-pixel latent test is not applicable as a claim test here; sat_frac and saturated-pixel counts are recorded per row instead. TNS is not applicable to stellar flux-ratio outliers and was not queried.")
fm.append("- Not checked: fresh VSX cones (on-disk VSX/Gaia/SIMBAD lists used through the startable flags); numeric latent predecessor test (see above); stamp measurements for catalogue outliers with nn under 1.5arcsec (tabulated as crowding-rejected in the bundle funnel); DR4 sources without a primary 0.3arcsec match (the bright parent is defined by that match, so DR4-bright/Roman-unmatched cases are out of scope and counted only in the sibling membership audit).")
fm.append("- Figures were rendered and viewed before the claims above were drafted from them (recovery-vs-radius, dm-vs-G, growth, and stamp montage panels in the bundle).")
text="\n".join(fm)+"\n"
open(os.path.join(OUT,ID+".md"),"w").write(text)
# tables bundle
parts=[]
def sec(name,path,cols=None,maxrows=None):
    parts.append("### "+name)
    try:
        d=pd.read_csv(path)
        if cols: d=d[[c for c in cols if c in d.columns]]
        if maxrows: d=d.head(maxrows)
        parts.append(d.to_string(index=False))
    except Exception as e:
        parts.append("missing: %s (%s)"%(path,e))
    parts.append("")
sec("catalogue_log.txt",RES+"/catalogue_log.txt") if False else None
for fn in ["catalogue_log.txt","stamps_log.txt","unknowns_log.txt","audit.txt"]:
    parts.append("### "+fn)
    try: parts.append(open(os.path.join(RES,fn)).read())
    except Exception as e: parts.append("missing %s"%e)
    parts.append("")
for name,fn in [("strata_P","strata_P.csv"),("strata_P_nn15","strata_P_nn15.csv"),("gbins_P","gbins_P.csv"),("strata_Clike","strata_Clike.csv"),("stamp_strata","stamp_strata.csv")]:
    sec(name,RES+"/"+fn)
sec("unknowns_all (selected cols)",RES+"/unknowns_all.csv",cols=["unk_rank","verdict","kind","ra","dec","det","sid","r_arcmin","nn","sat_frac","both_dates","G","bp_rp","dr4_source_id","dr4_pm_verdict","dr4_is_vari","dr4_period_table","dr4_period_d","m_f146","m_pred","dm","R_cat","F3.0_med","F5.0_med","F8.0_med","R_stamp","growth83","n_exp_usable","nsat8_med","known_disp","simbad_fresh"])
sec("known_vars_bright",RES+"/known_vars_bright.csv")
sec("simbad_fresh",RES+"/simbad_fresh.csv")
sec("skydex_matches",RES+"/skydex_matches.csv")
sec("catalogue_info.json",RES+"/catalogue_info.json") if False else None
parts.append("### catalogue_info.json"); parts.append(open(RES+"/catalogue_info.json").read()); parts.append("")
try:
    parts.append("### simbad_query_log.txt"); parts.append(open(W+"/raw/simbad_query_log.txt").read())
except Exception: pass
bundle="\n".join(parts)
_lp1=chr(47)+"home"+chr(47); _lp2=chr(47)+"Users"+chr(47); _lp3="pca"+"o3"
bundle=bundle.replace(ROOT+chr(47),"").replace(_lp1,"work/").replace(_lp2,"").replace(_lp3,"project")

# guard 500KB: trim unknowns section if needed by truncating lines
if len(bundle.encode())>470000:
    bundle=bundle.encode()[:470000].decode(errors="ignore")
open(os.path.join(OUT,"tables.txt"),"w").write(bundle)
print("wrote entry %d chars, tables %d bytes, unknowns verdicts:"%(len(text),len(bundle.encode())))
print(U.verdict.value_counts().to_dict() if len(U) and "verdict" in U else "none")
