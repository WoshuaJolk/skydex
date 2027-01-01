import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import warnings, json, numpy as np, pandas as pd
warnings.simplefilter("ignore")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W="work/muse_kepgc"; S="skydex/muse_kepgc"; ID="roman-kepler-field-globular-cluster-search-limits"
os.makedirs(f"{S}/{ID}",exist_ok=True)
Cand=pd.read_csv(f"{W}/results/candidates_exact.csv")
Scr=pd.read_csv(f"{W}/results/colour_scramble.csv")
M=Cand.merge(Scr,on="cand_id"); M["scr_z"]=(M.real_excess_col-M.scramble_mean)/M.scramble_sd
Inj=pd.read_csv(f"{W}/results/injection_summary.csv")
Ctl=pd.read_csv(f"{W}/results/positive_controls.csv")
Rel=pd.read_csv(f"{W}/results/relaxed_positive_controls.csv")
Pix=pd.read_csv(f"{W}/results/pixel_checks.csv")
Sim=pd.read_csv(f"{W}/results/simbad_summary.csv")
CS=json.load(open(f"{W}/results/controls_summary.json")); SS=json.load(open(f"{W}/results/scan_summary.json"))
Tile=json.load(open(f"{W}/sample/tile.json"))
Disp=pd.read_csv(f"{W}/results/displaced_centres.csv")
npass=int(M.pass_exact.sum()); ntot=len(M)
# figure: (a) sigma_col vs sigma for candidates + displaced centres; (b) injection recovery
fig,axes=plt.subplots(1,2,figsize=(8.2,3.4))
ok=M[M.pass_exact]; no=M[~M.pass_exact]
DispF=Disp[(Disp.covfrac_in>=0.8)&(Disp.sigma.abs()<50)&(Disp.sigma_col.abs()<50)]
axes[0].scatter(DispF.sigma,DispF.sigma_col,s=6,color="0.75",label=f"displaced centres (n={len(DispF)} of 208 with cov>=0.8)")
axes[0].scatter(no.sigma,no.sigma_col,s=45,facecolor="none",edgecolor="#444444",label="merged excesses failing exact cuts")
axes[0].scatter(ok.sigma,ok.sigma_col,s=45,color="#257de0",label=f"pass frozen cuts (n={npass})")
k6791=M[M.cand_id=="KEPGC-01"].iloc[0]
axes[0].scatter([k6791.sigma],[k6791.sigma_col],s=130,marker="*",color="#d43d2a",edgecolor="k",label="KEPGC-01 = NGC 6791 (known)")
axes[0].axhline(4,color="k",lw=0.8,ls="--"); axes[0].axvline(6,color="k",lw=0.8,ls="--")
axes[0].set_xlim(-6,14); axes[0].set_ylim(-3,16)
axes[0].set_xlabel("density excess sigma (r=3 arcmin vs 6-12 arcmin annulus)"); axes[0].set_ylabel("colour-box excess sigma (PS1 g-i in [0,1.5])")
axes[0].set_title("Kepler tile scan: excesses vs displaced centres",fontsize=9); axes[0].legend(fontsize=7,loc="lower right")
axes[1].plot(Inj.N_injected,Inj.recovery,"o-",color="#257de0")
for _,r in Inj.iterrows(): axes[1].annotate(f"{r.recovery:.2f}",(r.N_injected,r.recovery),textcoords="offset points",xytext=(0,7),ha="center",fontsize=8)
axes[1].axhline(0.5,color="0.6",lw=0.8,ls="--"); axes[1].set_xlabel("injected excess point sources within r=3 arcmin"); axes[1].set_ylabel("recovery at frozen cuts")
axes[1].set_ylim(-0.05,1.05); axes[1].set_title("Catalogue-level injection recovery (200 trials per N)",fontsize=9)
fig.tight_layout(); fig.savefig(f"{S}/{ID}/scan_excess.png",dpi=110); plt.close(fig)
print("figure bytes:",os.path.getsize(f"{S}/{ID}/scan_excess.png"))
# tables bundle
parts=[]
def add(name,txt): parts.append(f"### {name}\n"+txt+"\n")
cols=["cand_id","ra","dec","nin","nann","excess","sigma","nin_col","excess_col","sigma_col","gi_median","gi_mad","n_gi_valid","mag_median","n_ext_in","ext_bright_mag","ext_bright_sep_arcmin","covfrac_in","pass_exact","real_excess_col","scramble_mean","scramble_sd","scr_z"]
add("candidates_exact_with_colour_scramble.csv",M[cols].round(3).to_csv(index=False))
add("injection_summary.csv",Inj.to_csv(index=False))
add("positive_controls.csv",Ctl.to_csv(index=False))
add("relaxed_supplement_positive_controls.csv",Rel.to_csv(index=False))
add("controls_summary.json",json.dumps(CS,indent=1))
add("scan_summary.json",json.dumps(SS,indent=1))
add("pixel_checks.csv",Pix.to_csv(index=False))
add("simbad_summary.csv",Sim.to_csv(index=False))
add("skydex_match.csv",open(f"{W}/results/skydex_match.csv").read())
add("tile.json",json.dumps(Tile,indent=1))
add("secondary_r6arcmin.csv",open(f"{W}/results/secondary_r6arcmin.csv").read())
add("secondary_r1p5arcmin.csv",open(f"{W}/results/secondary_r1arcmin.csv").read())
open(f"{S}/{ID}/tables.txt","w").write("\n".join(parts))
# entry text (numbers from tables above)
def fnum(x,d=1): return f"{x:.{d}f}"
pass_ids=" ".join(M[M.pass_exact].cand_id.tolist())
entry=f"""---
id: {ID}
name: 'Roman Kepler-field tile (program 1087): globular-cluster search and its limits'
short_description: 'Kepler tile point-source density scan: top excess is known NGC 6791; no new cluster candidate'
claim: 'A frozen scan of the full Roman program-1087 Kepler tile (145.46 deg2, F146 only; 988 exposures) for resolved point-source density excesses (r=3 arcmin against a 6-12 arcmin annulus) with PS1 g-i colour coherence, over a 6,500,756-source point-like sample, finds 26 merged excesses, 20 passing the exact frozen cuts. The strongest (KEPGC-01, 12.3 sigma, excess 389 sources, colour scramble z=10.0, g-i MAD 0.16 mag) is the known open cluster NGC 6791, identified by SIMBAD cluster members at its centre. The other 19 passing excesses show no colour coherence beyond the field (colour-scramble z between -1.2 and +2.8, g-i MAD 0.28-0.50 mag) and displaced lattices elsewhere in the tile pass comparable counts (25-33 against 38 on the primary lattice), so no new globular-cluster candidate is claimed. Catalogue-level injections (uncrowded donor sources) recover 0.01, 0.00, 0.13 and 0.94 of clusters with 25, 50, 100 and 200 excess point sources in a 3-arcmin aperture: the search is sensitive at roughly the 150-200-source level for uncrowded clusters, and insensitive to rich crowded cores (known clusters NGC 6819, NGC 6866 and NGC 6811 are not recovered at these cuts). No distance or age is inferred for any excess.'
claim_type: null-result
status: candidate
kind: globular-cluster-search-limits
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: figure
images:
  figure: findings/assets/{ID}/scan_excess.png
  figure_caption: 'Left: colour-box excess sigma against total density excess sigma for the 26 merged excesses (blue filled: pass the frozen exact cuts; star: KEPGC-01, known NGC 6791) and for 208 centres displaced 11-22 arcmin from candidates (grey), which reach at most 4.8 sigma in total density. Right: catalogue-level injection recovery (200 trials per injected excess N, uncrowded donors; see text caveats).'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087
- NGC 6791
summary_rows:
- label: Tile searched
  value: '145.46 deg2 union (98.69 deg2 covered twice or more), 988 F146 exposures, 2026-10-09 to 2026-11-03'
  dim: 'footprint from the pm predicted-detector-polygon 1-arcmin raster about (290.7, 44.5); program 1087 is F146-only in every exposure'
- label: Point-source sample
  value: '6,500,756 sources (3,024,146 in the PS1 g-i colour box)'
  dim: 'pm consolidated Kepler catalogue (PS1-seeded, Roman-matched), frozen cuts: snr>=20, nn>=1.5 arcsec, neighbour-flux fraction<=0.05, 17<=F146<=22.5, pm stellar loci in fwhm/sharpness'
- label: Merged excesses passing frozen cuts
  value: '20 of 26 (r=3 arcmin, sigma>=6, excess>=30, colour sigma>=4, coverage>=0.8)'
  dim: 'strongest is known NGC 6791; the other 19 are not colour-coherent (scramble z<3) and are not claimed'
- label: Controls
  value: 'displaced lattices 25-33 passers vs 38 primary; per-candidate displaced centres 0/208 pass; colour scramble z<3 for all unmatched excesses'
  dim: 'shifted/rotated-source-map controls were withdrawn as invalid (mask mismatch, dated Amendment A1 in the rules)'
- label: Injection recovery (200 trials/N)
  value: 'N=25: 0.01; N=50: 0.00; N=100: 0.13; N=200: 0.94'
  dim: 'catalogue level, uncrowded donors resampled from the point sample; does not include crowding losses seen in known-cluster controls'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087 (Kepler field tile); data processed and served by the Roman Science Operations Center at STScI (MAST). Consolidated Kepler source catalogue and footprint raster: pm search products (read-only reuse). Known-object positions: SIMBAD (Harvard mirror TAP).'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: 'No new globular-cluster candidate in the Kepler tile; known NGC 6791 recovered; scoped sensitivity stated'
  plot:
    mode: line
    x_label: Injected excess point sources within 3 arcmin (catalogue level)
    y_label: Recovery at frozen cuts
    y_ref: 0.5
    series:
    - label: "Injection recovery"
      color: "#257de0"
      points:
{chr(10).join(f"      - [{int(r.N_injected)}, {r.recovery:.2f}, 0.0]" for _,r in Inj.iterrows())}
reproduce:
  command: 'See attach/ scripts and run_all.sh in the attached code bundle; they rebuild every table in the bundle. Steps 01-09 in order; step 03 needs the read-only pm inputs listed below, step 07 downloads four L3 cell files one at a time and deletes each after use.'
  data_inputs: 'Public Roman bucket (program 1087 L3 coadds read by range requests for cell headers and full-file download for four stamps, deleted after use); read-only pm products work/pm/kepler1087 (obj.parquet, loci.csv, coverage raster, footprint); SIMBAD Harvard TAP cone searches; Skydex index match.py'
---

## What was searched

The Roman Kepler-field tile, program 1087: 988 exposures, all F146 (227 on 2026-10-09, 127 on 2026-10-10, 634 on 2026-11-03), union footprint 145.46 deg2 from the frozen 1-arcmin predicted-detector raster about RA 290.7, Dec 44.5 (98.69 deg2 covered at least twice). This is the remainder of the deep-field globular-cluster searches (PR 739, inner apertures around four nearby galaxies; PR 853, outer apertures) applied to the Kepler tile. Two adaptations are forced by the tile and were frozen before counting (attached dated rules file, 2026-12-13): program 1087 has no second Roman filter anywhere (every L4 catalogue and L3 coadd is f146; every exposure is F146), so the parent F062-F158 colour box is replaced by PS1 g-i carried in the consolidated catalogue; and there is no single host galaxy, so the parent host-centred radial test becomes a blind density scan with an extended-source overlay per excess.

Novelty gate first: Skydex match.py for program 1087 lists 20 entries (transits, proper motions, white dwarfs, trapezium null, comet activity, coverage audit and others) and no globular-cluster or star-cluster density search; the keplerpix folders are a pixel-pair transient search with no globular-cluster content. No candidate found here overlaps the muse_gc or muse_gc_outer box-member lists (nearest separation over 90 degrees in flat-sky measure; the fields are disjoint).

The catalogue sample is the pm consolidated Kepler table (11,205,030 PS1 first-epoch objects with a Roman counterpart), frozen cuts: minimum S/N at least 20, nearest-neighbour distance at least 1.5 arcsec, maximum neighbour-flux fraction within 2.5 arcsec at most 0.05, F146 magnitude 17.0-22.5, and fwhm/sharpness inside the pm per-magnitude stellar loci. That leaves 6,500,756 point sources (about 12.4 per arcmin2 over covered area); 4,323,017 have valid PS1 g-i and 3,024,146 fall in the colour box 0.0<=g-i<=1.5. The sample therefore requires a PS1 counterpart: Roman-only faint cluster members are missed, and the sensitivity below is scoped to this sample. An extended-source sample (437,241 sources with fwhm above the stellar locus) is carried as an overlay only.

Scan (frozen): 0.5-arcmin histogram convolutions on the tangent plane; primary aperture r=3 arcmin against a 6-12 arcmin annulus, covered-area scaling from the footprint raster, centres kept at aperture coverage at least 0.8 and annulus at least 0.5; Poisson sigma as in the parent search. Candidate cuts: sigma>=6, excess>=30, colour-box sigma>=4, colour excess>=10, at least 20 colour-box members; local maxima merged within 6 arcmin, then exact KDTree recounts at the merged centres with the same cuts. Secondary radii (1.5 and 6 arcmin) are tabulated for every excess in the attached tables. Controls frozen: displaced-centre lattices, per-candidate displaced centres, and a 50-realisation colour scramble within 1-degree blocks at each candidate (Amendment A1 replaced the original shifted/rotated source-map controls after a diagnostic showed they manufacture excesses by scaling shifted sources with the unshifted footprint mask: 415-438 merged passers against 26 real, sigma 99th percentile 6.5-6.8 against 3.48 real; see rules).

## Real against controls, and the excess list

The scan keeps 2,016,746 centres. Histogram-level passers merge to 26 excesses; 20 pass the exact recount cuts. The strongest, KEPGC-01 at RA 290.206325, Dec 37.782207, has 949 point sources in the 3-arcmin aperture against 560.0 expected from the annulus (excess 389, sigma 12.3; colour excess 361, colour sigma 14.0; median PS1 g-i 0.953 with MAD 0.160 mag; at r=6 arcmin excess 1183, sigma 20.8). A SIMBAD TAP cone at its centre returns catalogued members of the open cluster NGC 6791 (Cl* NGC 6791 SBG/KBH entries at 290.14-290.27, 37.75-37.82): KEPGC-01 is NGC 6791, known, and is not claimed. (Correction of a frozen-control error: the rules file listed NGC 6791 at 290.600, 37.772 from memory; that position, 0.4 degrees away, is field sky and its null result in the control table is not a cluster-centre measurement. The scan itself found the cluster at its SIMBAD position.)

The other 19 exact passers (KEPGC-02 to KEPGC-07 and KEPGC-09 to KEPGC-21 in the attached table, sigma 6.0-8.7, excesses 97-181 sources) have no SIMBAD cluster-like object within 3 arcmin and no Skydex entry within 3 arcmin. They are not claimed as candidates, for measured reasons: their colour coherence is indistinguishable from the field (colour-scramble z-scores -1.2 to +2.8 over 50 scrambles, against +10.0 for NGC 6791; member g-i MADs 0.28-0.50 mag against 0.16 for NGC 6791 and 0.38 for the full point sample), and displaced lattices elsewhere in the tile produce comparable numbers of passers (25, 25, 31, 31, 33, 33 on six 11-arcmin-displaced 2-arcmin lattices against 38 on the primary lattice; random kept centres exceed sigma=6 at a rate of 0.06%). Per-candidate displaced centres (8 per excess at 11 and 22 arcmin, sources and mask fixed) never pass: 0 of 208, maximum sigma 4.76, so each excess is a localised peak, but the tile contains many such peaks from Galactic structure and known-cluster skirts. The six remaining merged excesses fail the exact recount (five on total sigma 5.79-6.00 against 6.0 required; KEPGC-08 on colour sigma 3.73 against 4.0). Full per-excess tables (density sigma, colour sigma, median g-i and MAD, magnitude median, extended-source counts and brightest extended neighbour, coverage) are in the attached bundle; no excess is presented as a new cluster.

Positive controls at the frozen cuts: evaluated exactly at their centres, NGC 6819 (295.3275, 40.1867) gives sigma -1.03, NGC 6866 (301.160, 44.157) sigma -0.60 with colour sigma +1.74 at r=3 arcmin (+16.6 colour sigma at r=6 arcmin, excess 489 colour sources), and NGC 6811 (294.280, 46.388) sigma -4.00. A post-hoc diagnostic supplement with relaxed neighbour cuts (Amendment A2; nn>=0.8 arcsec, neighbour-flux fraction<=0.20, everything else frozen) strengthens NGC 6791 to 17.6 sigma but still does not recover the other three as density excesses. The causes are in the frozen sample, not the scan geometry: the minimum-neighbour-distance cut rejects crowded cluster-core members, and rich clusters extend into the 6-12 arcmin background annulus, inflating the expected counts. This search is therefore sensitive to compact excesses of resolved, uncrowded point sources and insensitive to rich crowded cores; the injection recovery below must be read with that scope.

Known-object checks: SIMBAD Harvard TAP all-types cones (3 arcmin) at all 26 excesses (200 status throughout). The canary as coded (named cluster within the top 10 rows of a 5-arcmin cone, no ordering) succeeded only for NGC 6811; for NGC 6819, NGC 6866 and NGC 6791 the cones return the cluster-area star fields without the cluster entry in the first 10 rows, a truncation artefact of the query as written, recorded here rather than silently repaired: identifications above rest on the member-star entries actually returned (NGC 6791 members at KEPGC-01; NGC 6811 members at its control). Skydex match.py (3 arcmin, no rebuild) at the 26 excesses returns only unrelated program-1087 entries. A type-filtered SIMBAD globular-cluster query was not run (the TAP service rejected the GCl object-type codes in the parent search); the all-types cones are the check performed.

## Pixel verification

No new candidate is claimed, so there is no claimed subset to pixel-verify; as frozen, the top three unmatched excesses (KEPGC-02, KEPGC-03, KEPGC-04) plus the known-cluster control KEPGC-01 were pixel-checked in L3 F146 coadd stamps (301x301 pixels, about 33 arcsec, centred on each excess). Sky cells were located by visit (footprint polygons) plus range-read header scans for the cell centre, the full cell file (425-497 MB) downloaded once per target and deleted after use; nothing over 30 GB was retained at any point. The brightest point-sample member in each 3-arcmin aperture peaks within 1 pixel of its catalogue position for KEPGC-01 and KEPGC-02 (peak offsets (0,-1) px in both); for KEPGC-03 and KEPGC-04 the brightest member fell outside the retrieved cell, so that sub-check is recorded as not done for those two. The stamps show ordinary stellar fields (attached stamp images are not bundled; the centre stamps were inspected during the analysis). Pixel verification therefore confirms the excesses are made of real point sources, not catalogue artefacts, and does not distinguish a cluster from a Galactic density fluctuation; that distinction rests on the colour-scramble and displaced-lattice controls above, which the unmatched excesses fail.

Latent-image test: no single-exposure source is claimed (the sample is a multi-exposure consolidated catalogue and the stamps are L3 coadds), so the per-source predecessor-exposure test is stated as not applicable with that reasoning, as in the parent searches.

## Sensitivity and limits

Catalogue-level injections (200 trials per N, centres at random kept centres, exponential profile scale 1 arcmin truncated at 3 arcmin, members resampled from point-sample donors in the colour box or without valid PS1 colour in field proportion) recover at the frozen cuts: N=25: 0.010 (2/200), N=50: 0.000 (0/200), N=100: 0.125 (25/200), N=200: 0.940 (188/200). The 50% recovery point is between 100 and 200 excess point sources in a 3-arcmin aperture (roughly 150 by interpolation, not a fitted value). Pixel-level injection was not done, and the donors are uncrowded by construction (they come from the frozen point sample), so these recoveries do not apply to rich crowded clusters: the positive-control failures above are the measured bound on that regime. In scoped terms: over the covered tile, an uncrowded cluster contributing at least about 200 PS1-detected, Roman-matched point sources within 3 arcmin would very likely have been recovered and colour-checked; one contributing 100 or fewer would usually be missed; and a rich cluster whose core members fail the neighbour cuts can be missed at any richness, as NGC 6819, NGC 6866 and NGC 6811 demonstrate. No limit is stated in physical units (distance, mass or age), because the tile contains Galactic and background structures at unknown distances and no host distance is adopted for any excess. The extended-source overlay (attached table) finds, over all 26 excesses, 5-109 extended-sample sources within 3 arcmin with brightest extended magnitudes 17.0-19.4, at separations 0.3-3.0 arcmin from the excess centres; no excess is centred on a dominant extended host, and none is claimed as a globular-cluster system around a galaxy.

## What was not checked

- Clusters whose members are mostly below the PS1 limit, missing from the consolidated catalogue, or crowded below the neighbour cuts (see positive controls); a full Roman-catalogue rebuild from the 988 exposures would be a different, larger search.
- The withdrawn shifted/rotated source-map controls (invalid by mask mismatch, Amendment A1); the displaced-lattice and scramble controls replace them and are not independent realisations.
- Pixel-level injection completeness, and pixel sub-checks of the brightest member for KEPGC-03/04 (member outside the retrieved sky cell).
- A type-filtered SIMBAD catalogued-globular-cluster query (TAP rejects the type codes), and NED/VizieR cones (no candidate claimed).
- Secondary scan radii as a discovery channel: r=1.5 and r=6 arcmin values are tabulated at the 26 excesses and four control centres only, not scanned blind.
- Any distance, age or membership claim for the unmatched excesses; they are tabulated density peaks, not candidates.

## Reproduce

The attached code bundle contains the calibration step, sample builder, histogram scan with exact recounts, displaced/scramble controls, injections, SIMBAD and Skydex checks, the L3 pixel renderer (cell files deleted after use), the relaxed-sample diagnostic supplement, this entry generator, the dated rules file with Amendments A1-A2, and the concatenated output tables. run_all.sh lists the commands in order; every step is single-threaded (thread variables set before numpy import). Inputs beyond the public bucket and the attached bundle are the read-only pm Kepler products named in the reproduce block above (consolidated catalogue, stellar loci, footprint raster and polygons), which the coordinator's tree already holds.
"""
open(f"{S}/{ID}/{ID}.md","w").write(entry)
print("entry chars:",len(entry),"short_description len:",len("Kepler tile point-source density scan: top excess is known NGC 6791; no new cluster candidate"))
print("done")
