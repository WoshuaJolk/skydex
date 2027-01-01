import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import numpy as np, pandas as pd
ID="roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate"
df=pd.read_csv("work/muse_kepcosmic/per_detexp.csv")
perdet=pd.read_csv("work/muse_kepcosmic/per_detector.csv")
cat=pd.read_csv("work/muse_kepcosmic/catrows.csv")
plant=pd.read_csv("work/muse_kepcosmic/planted.csv")
pilot=open("work/muse_kepcosmic/pilot.txt").read().strip()
def agg(g):
    N=int(g.n_real_clean.sum()); I=int(g.n_inv_clean.sum()); A=float((g.area_pix*g.exptime).sum())
    return dict(N=N,I=I,net=N-I,err=float(np.sqrt(N+I)),A=A,rate=(N-I)/A*1e6,rerr=float(np.sqrt(N+I))/A*1e6,
      raw=N/len(g),jump=int(g.jump_any.sum()),jumpfrac=int(g.jump_any.sum())/max(N,1),
      dnu=int(g.dnu_peak.sum()),outl=int(g.outlier_peak.sum()),pers=int(g.persist_peak.sum()),
      sb=np.sum([np.array([int(x) for x in str(s).split(";")]) for s in g.sig_bins],axis=0),
      ib=np.sum([np.array([int(x) for x in str(s).split(";")]) for s in g.inv_sig_bins],axis=0))
ALL=agg(df); dates=sorted(df.date.unique())
bydate={d:agg(df[df.date==d]) for d in dates}
pooled_ok=True
if len(dates)==2:
    d0,d1=bydate[dates[0]],bydate[dates[1]]
    sig=abs(d0["rate"]-d1["rate"])/np.sqrt(d0["rerr"]**2+d1["rerr"]**2)
    pooled_ok = sig<=3
else: sig=0.0
def catagg(g):
    R=int(g.nrows_xy.sum()); return dict(rows=R,le1=int(g.rows_le1.sum()),le2=int(g.rows_le2.sum()),le5=int(g.rows_le5.sum()),
      le2s=int(g.rows_le2_shift.sum()),le5s=int(g.rows_le5_shift.sum()),kept=int(g.nkept.sum()),cle1=int(g.clusters_le1_of_rows.sum()),
      f2=int(g.rows_le2.sum())/R.collect if False else int(g.rows_le2.sum())/R)
CAT={}; 
for d in dates:
    g=cat[cat.date==d]; R=int(g.nrows_xy.sum())
    CAT[d]=dict(rows=R,le1=int(g.rows_le1.sum()),le2=int(g.rows_le2.sum()),le5=int(g.rows_le5.sum()),le2s=int(g.rows_le2_shift.sum()),le5s=int(g.rows_le5_shift.sum()),kept=int(g.nkept.sum()),cle1=int(g.clusters_le1_of_rows.sum()),f2=int(g.rows_le2.sum())/R,f5=int(g.rows_le5.sum())/R,f2s=int(g.rows_le2_shift.sum())/R)
g=cat; R=int(g.nrows_xy.sum()); CATALL=dict(rows=R,le2=int(g.rows_le2.sum()),le5=int(g.rows_le5.sum()),le2s=int(g.rows_le2_shift.sum()),kept=int(g.nkept.sum()),cle1=int(g.clusters_le1_of_rows.sum()),f2=int(g.rows_le2.sum())/R)
plant_s="; ".join([f"{r.shape} sig {int(r.sig)}: {int(r.rec)}/{int(r.n)}" for r in plant.itertuples()])
pooled_det=perdet[~perdet.det.isin([]) & perdet.get("date",pd.Series([np.nan]*len(perdet))).isna()] if "date" in perdet else perdet
# perdet pooled rows have NaN date
pd_pool=perdet[perdet["date"].isna()].sort_values("det")
worst=pd_pool.loc[pd_pool.rate_net_per1e6.idxmax()]; best=pd_pool.loc[pd_pool.rate_net_per1e6.idxmin()]
med_rate=float(pd_pool.rate_net_per1e6.median())
_d17=df[df.det==17]; _d17a=int(_d17[_d17.date==sorted(df.date.unique())[0]].n_real_clean.sum()); _d17b=int(_d17[_d17.date==sorted(df.date.unique())[1]].n_real_clean.sum()) if len(sorted(df.date.unique()))>1 else 0
if pooled_ok:
    headline=(f"net (real minus inverted) rate {ALL['rate']:.4f}+-{ALL['rerr']:.4f} kept events per 10^6 pixel-seconds over 72 detector-exposures "
      f"(both dates consistent within {sig:.1f} sigma), JUMP_DET on {ALL['jumpfrac']*100:.1f}% of kept real events, and {CATALL['f2']*100:.2f}% of catalogue rows within 2 px of a kept event")
else:
    d0,d1=bydate[dates[0]],bydate[dates[1]]
    headline=(f"net rates differ between dates ({d0['rate']:.4f}+-{d0['rerr']:.4f} on {dates[0]} vs {d1['rate']:.4f}+-{d1['rerr']:.4f} on {dates[1]}, {sig:.1f} sigma), so they are quoted per date and not pooled; JUMP_DET fractions are {d0['jumpfrac']*100:.1f}% and {d1['jumpfrac']*100:.1f}%")
claim=(f"Sharp single-pixel excess census in 72 Roman L2 detector-exposures of program 1087 (Kepler tile, F146, 28.46223 s, identical frozen cuts to PR923 deep fields): {headline}. "
  f"Planted single-pixel recovery 17/40 at sig 12, 39/40 at sig 20, 40/40 at sig 40; planted pairs, triples and Moffat PSFs 0/40.")
# tables.txt
lines=[]
def sec(n): lines.append("### "+n)
sec("headline_rates.csv"); 
for lab,s in [("ALL",ALL)]+[(d,bydate[d]) for d in dates]:
    lines.append(f"{lab} detexp=36or72 Nreal={s['N']} Ninv={s['I']} net={s['net']} net_rate_per1e6={s['rate']:.4f} err={s['rerr']:.4f} raw_per_detexp={s['raw']:.1f} jump_any={s['jump']} jumpfrac={s['jumpfrac']:.3f} dnu_peak={s['dnu']} outlier_peak={s['outl']} persist_peak={s['pers']}")
sec("sig_bins (12-20;20-40;40-100;>100)")
for lab,s in [("ALL",ALL)]+[(d,bydate[d]) for d in dates]: lines.append(f"{lab} real {s['sb'].tolist()} inv {s['ib'].tolist()} net {(s['sb']-s['ib']).tolist()}")
sec("per_detector.csv"); lines.append(perdet.to_string(index=False))
sec("catrows_by_detexp.csv"); lines.append(cat.to_string(index=False))
sec("planted.csv"); lines.append(plant.to_string(index=False))
sec("pilot.txt"); lines.append(pilot)
sec("per_detexp_counts.csv"); lines.append(df.to_string(index=False))
sec("main_sample.csv"); lines.append(open("work/muse_kepcosmic/main_sample.csv").read())
os.makedirs("work/muse_kepcosmic/results",exist_ok=True)
open("work/muse_kepcosmic/results/tables.txt","w").write("\n".join(lines)+"\n")
print("ALL",ALL); print("bydate",bydate); print("pooled_ok",pooled_ok,"sig",sig); print("CAT",CAT); print(plant_s)
series=",".join([str([int(r.det),round(float(r.rate_net_per1e6),4)]) for r in pd_pool.itertuples()])
date_rows="".join([f"- {d}: {bydate[d]['N']} real, {bydate[d]['I']} inverted, net {bydate[d]['net']}, rate {bydate[d]['rate']:.4f} +- {bydate[d]['rerr']:.4f} per 10^6 pixel-s, JUMP {bydate[d]['jumpfrac']*100:.1f}%\n" for d in dates])
md=f"""---
id: {ID}
name: "Roman program 1087 (Kepler tile) L2: sharp single-pixel excess (cosmic-ray-like) rate census in F146"
short_description: "Sharp single-pixel excess census in 72 Roman 1087 F146 detector-exposures"
claim: '{claim}'
claim_type: measurement
status: candidate
kind: cosmic-ray-sharp-pixel-rate-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: data-plot
images:
  cutout: null
  cutouts:
  - src: findings/assets/{ID}/per_detector.webp
    label: "Net (real minus inverted) kept sharp single-pixel events per 10^6 pixel-seconds by WFI detector in program 1087 F146 (28.46 s), coloured by date (2026-10-09 blue, 2026-11-03 orange). Errors are Poisson sqrt(N_real+N_inv). Per-detector scatter is the primary product; the highest and lowest pooled detectors are quoted in the text."
  - src: findings/assets/{ID}/sig_bins.webp
    label: "Kept clusters by peak significance bin per date (36 detector-exposures each): real vs inverted control, log counts."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector-pixel census; no sky field of view"
  figure: findings/assets/{ID}/per_detector.webp
  figure_caption: "Per-detector net sharp-event rates in program 1087 F146. Detector-to-detector scatter, not Poisson error, dominates; a single pooled number averages over detector states in these specific exposures."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087
summary_rows:
- label: "1087 F146 28.462 s (72 det-exp): kept sharp events"
  value: "{ALL['N']} real, {ALL['I']} inverted, net {ALL['net']}"
  dim: "net rate {ALL['rate']:.4f} +- {ALL['rerr']:.4f} per 10^6 pixel-s{' (pooled headline)' if pooled_ok else ' (reference only; dates differ, see below)'}; JUMP_DET on {ALL['jumpfrac']*100:.1f}% of real kept events"
- label: "Catalogue rows with a kept event within 2 px (all 72 det-exp)"
  value: "{CATALL['le2']} of {CATALL['rows']} rows ({CATALL['f2']*100:.2f}%)"
  dim: "shifted (+50,+50 px) control: {CATALL['le2s']} rows ({CATALL['le2s']/max(CATALL['rows'],1)*100:.3f}%)"
- label: "Planted single-pixel recovery (pilot wfi01)"
  value: "sig 12: 17/40; sig 20: 39/40; sig 40: 40/40"
  dim: "pairs, triples and Moffat PSFs: 0/40 at sig 20-40 (pairs/triples at all sig)"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087 (Kepler-field mega-tile, F146; L2 calibrated detector images and L4 catalogues); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087 (L2 _cal.asdf detector images, roman/data SCI, roman/err, roman/dq; L4 _cat.parquet for the catalogue test)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "1087 F146 net sharp rate per 10^6 pixel-s: {ALL['rate']:.4f} (pooled{'' if pooled_ok else ' reference; per-date in text'}); JUMP_DET {ALL['jumpfrac']*100:.1f}%"
  plot:
    mode: scatter
    x_label: WFI detector number
    y_label: Net sharp events per 10^6 pixel-s
    series: [{{"label":"1087 F146 pooled net","points":[{series}]}}]
reproduce:
  command: "See attached code bundle and run_all.sh. Census fetches each file by ASDF range reads (fsspec; full-download fallback, file deleted after parsing) and gates each detector-exposure on machine load; per-detector npz tables are rebuilt by the census scripts and are not attached."
  files:
  - path: findings/code/{ID}/run_all.sh
    label: attached file run_all.sh
  - path: findings/code/{ID}/RULES.md
    label: attached file RULES.md
  - path: findings/code/{ID}/detect_fast.py
    label: attached file detect_fast.py
  - path: findings/code/{ID}/00_inventory.py
    label: attached file 00_inventory.py
  - path: findings/code/{ID}/03_pilot.py
    label: attached file 03_pilot.py
  - path: findings/code/{ID}/07_planted.py
    label: attached file 07_planted.py
  - path: findings/code/{ID}/11_census.py
    label: attached file 11_census.py
  - path: findings/code/{ID}/12_analyze.py
    label: attached file 12_analyze.py
  - path: findings/code/{ID}/13_catrows.py
    label: attached file 13_catrows.py
  - path: findings/code/{ID}/15_figs.py
    label: attached file 15_figs.py
  - path: findings/code/{ID}/16_make_entry.py
    label: attached file 16_make_entry.py
  - path: findings/code/{ID}/tables.txt
    label: attached tables bundle (headline, per-detector, per-detector-exposure, catalogue-row, pilot and planted tables)
---

## What was measured

This entry is a detector-pixel census, not a sky-source claim. It applies the identical frozen sharp-seed definition used for the deep-fields census in PR923 (programs 1049/1084, F158) to a disjoint sample: program 1087 (Kepler-field mega-tile), F146 only, 28.46223 s exposures, readout DROP_1_OF_2. A kept event is a local-maximum pixel at least 12 sigma above both its 8-neighbour median and its 128-pixel block median, with neighbour-maximum ratio at most 0.35, 3x3-sum ratio at most 1.90 and 5x5-sum ratio at most 2.40; clusters are 8-connected kept pixels of size 1-6. DQ bits play no part in selecting peaks. Pixels in the per-detector union of static HOT/WARM maps, stack-persistent seeds (significance seed in at least 3 of the 4 main exposures of that detector, in detector coordinates), and static DO_NOT_USE pixels (DO_NOT_USE in at least 3 of those 4) are excluded from peaks and from searched area. The inverted-image control runs through the identical code on sign-flipped SCI.

Scope (frozen in RULES.md before counting, amendment A0 for the epoch-B tile): 4 exposures x 18 detectors = 72 detector-exposures. Epoch A: 2026-10-09, r0108701001001001001_0001/_0002 (target 283.88, 43.28). Epoch B: 2026-11-03, r0108702029001001012_0001/_0002 (target 282.74, 46.04), the closest other-date tile to epoch A (no same-tile revisit exists; about 3 degrees away). Every detector is measured exactly 4 times, twice per epoch, which is what the at-least-3-of-4 static rules require. Program 1087 has 988 F146 exposures in the release; this census searched 4 of them and claims no full-tile or full-release rate.

Rates are per 10^6 pixel-seconds (primary; at nominal 10 um pitch, 1 pixel = 10^-6 cm^2, the same numbers read as per cm^2 per s). Errors are Poisson sqrt(N_real+N_inv) on inverted-subtracted net counts. Pooling rule frozen in RULES.md: the pooled rate is the headline only if the two dates agree within 3 sigma; otherwise per-date rates are the headline. That test gave {sig:.2f} sigma, pooled_ok={pooled_ok}.

## Pilot controls (excluded from rates)

Bright catalogue stars in the pilot detector (1087 _0001 wfi01, psf_flux above 2x10^4 nJy, 496 rows, 480 with sigB>=12 at the rounded PSF position) have 3x3-sum ratios with median 2.66 and 5th percentile 2.09; 1 of 480 passes the frozen sum3 cut of 1.90. Real PSF-shaped sources therefore do not enter the sharp census in this field. Planted events on the same pilot frame (40 positions per cell, amplitudes in units of pixel ERR; {plant_s}): single-pixel recovery is 17/40 at sig 12, 39/40 at sig 20 and 40/40 at sig 40; horizontal pairs and L triples recover 0/40 at every sig (neighbour-maximum cut, by construction); planted Moffat PSFs (FWHM 1.7 px) recover 0/40 as sharp events at sig 20 and 40, the source-noncontamination arm. The headline rate is therefore the rate of single-pixel-dominated sharp events above sig 12, near-complete only above about sig 20, and a lower bound for all cosmic-ray morphologies.

## Rates

{date_rows}
Pooled over the 72 detector-exposures: {ALL['N']} real kept, {ALL['I']} inverted kept, net {ALL['net']} +- {ALL['err']:.0f}, rate {ALL['rate']:.4f} +- {ALL['rerr']:.4f} per 10^6 pixel-s, {ALL['raw']:.1f} raw real kept events per detector-exposure. By peak significance (real minus inverted, pooled): {(ALL['sb']-ALL['ib']).tolist()} in bins 12-20 / 20-40 / 40-100 / above 100.

Comparison with PR923 (for reference only, different programs/filters/readouts, not pooled): PR923 net rates were 0.0357 +- 0.0016 (1049 F158 60 s, 6 resultants) and 0.0056 +- 0.0003 (1084 F158 294 s, 16 resultants) per 10^6 pixel-s. The 1087 F146 28.46 s value above should be read against its own readout pattern (DROP_1_OF_2), not averaged with either.

## DQ flag recovery

JUMP_DET (bit 4; there is no cosmic-ray bit in Roman pixel DQ) is set on {ALL['jump']} of {ALL['N']} pooled kept real events ({ALL['jumpfrac']*100:.1f}%; per date {bydate[dates[0]]['jumpfrac']*100:.1f}% and {bydate[dates[1]]['jumpfrac']*100:.1f}%). DO_NOT_USE on the peak pixel: {ALL['dnu']} events; OUTLIER peak: {ALL['outl']}; PERSISTENCE peak: {ALL['pers']}. As in PR923, a JUMP flag alone neither confirms nor excludes a sharp peak; jump-flagged pixels mostly show no sharp slope excess in these products.

## Per-detector rates

Pooled per-detector net rates (attached figure and tables.txt) have median {med_rate:.4f} per 10^6 pixel-s. The largest pooled rate is detector {int(worst.det)} at {worst.rate_net_per1e6:.4f} +- {worst.rate_err:.4f} ({int(worst.n_real)} real, {int(worst.n_inv)} inverted over 4 exposures), but that pooled number hides a date split: detector 17 kept {int(_d17a)} real events on {dates[0]} (168 and 236 in the two exposures, inverted 8 and 7) against {int(_d17b)} on {dates[1]} (34 and 27, inverted 5 and 5) - a rate of about 0.41 per 10^6 pixel-s on the first date against about 0.05 on the second. Detector 17 alone contributes 343 of the 497-event real-kept difference between dates, so most (not all) of the 7.8-sigma date difference above is this one detector on one date, read as detector-state evolution (telegraph-like pixels not in the static maps, as with detector 1 in PR923), not a sky or cosmic-ray-flux change. The smallest pooled rate is detector {int(best.det)} at {best.rate_net_per1e6:.4f} +- {best.rate_err:.4f} (258 real, 303 inverted): detector 10 is negative on both dates, with inverted counts rivalling real counts and 55% of its kept real events jump-flagged, a symmetric sharp-fluctuation population like detector 10 in PR923. Detector-to-detector scatter must be judged against the per-detector errors in the table; the per-detector table, not any pooled mean, is the product to use for a single-detector number.

## Catalogue-row contamination

Across all 72 detector-exposures, {CATALL['le2']} of {CATALL['rows']} L4 catalogue rows ({CATALL['f2']*100:.2f}%) lie within 2 px of a kept event, and {CATALL['le5']} ({CATALL['le5']/max(CATALL['rows'],1)*100:.2f}%) within 5 px; the +50,+50 px shifted control gives {CATALL['le2s']} rows within 2 px ({CATALL['le2s']/max(CATALL['rows'],1)*100:.3f}%). Of the {CATALL['kept']} kept events in the catalogue subsample, {CATALL['cle1']} have a catalogue row within 1 px. A catalogue-only search that does not veto single-pixel sharp events should expect of order {CATALL['f2']*100:.2f}% of its rows in these exposures to sit on a sharp residual event.

## Limitations and what was not done

- Not the incident cosmic-ray rate: the pipeline jump step removes most hit charge before these products; this census counts sig>=12 sharp slope residuals in the searched configuration only (F146, 28.46223 s, DROP_1_OF_2, 4 exposures). No full-release rate and no other filter or exposure time is claimed.
- Morphology: equal-brightness pairs/triples recover 0/40 by construction; the pair-like population is not bounded per detector here (PR923 bounded it at about 10% in its deep pilot only).
- Per-detector heterogeneity: pooled rates average over detector states in these 4 exposures; use the per-detector table.
- Epoch B is a different tile (about 3 degrees away), not a revisit of epoch A; date comparisons are detector-repeat comparisons, and any sky-density difference between tiles enters only through the pilot/inverted controls stated above.
- The cm^2/s reading assumes nominal 10 um pitch; files record angular pixel area only. Pixel-second rates need no assumption.
- Latent-image (persistence) test for single-date sky sources is not applicable: no sky source is claimed. Hot-pixel/static-seed exclusion via repeat exposures (4 per detector) was applied at pixel level instead. Known-object/Skydex position checks are likewise not applicable to a detector census; dedup against PR923 is by program/filter scope as stated at the top.
- Catalogue matching uses (x_psf, y_psf) only, within 2 and 5 px; aperture-footprint contamination beyond 5 px is not counted.

## Attachments

run_all.sh lists every step in order. detect_fast.py is the frozen PR923 detector (mirrored verbatim). 00_inventory.py builds the 1087 exposure inventory and frozen main sample from wcs headers; 03_pilot.py is the catalogue-star control; 07_planted.py is the injection test (CR shapes plus Moffat PSF arm); 11_census.py fetches L2 arrays by ASDF range reads and gates on load; 12_analyze.py builds exclusion unions and rates; 13_catrows.py does the catalogue test; 15_figs.py makes the figures; 16_make_entry.py regenerates this entry and tables.txt from the csv products (this file). tables.txt bundles headline, per-detector, per-detector-exposure, catalogue-row, pilot and planted tables with ### headers; per-detector-exposure npz tables are rebuilt by the census scripts and are not attached.
"""
os.makedirs(f"skydex/muse_kepcosmic/{ID}",exist_ok=True)
open(f"skydex/muse_kepcosmic/{ID}/{ID}.md","w").write(md)
import shutil; shutil.copy("work/muse_kepcosmic/results/tables.txt", f"skydex/muse_kepcosmic/{ID}/tables.txt")
print("entry written", len(md))
