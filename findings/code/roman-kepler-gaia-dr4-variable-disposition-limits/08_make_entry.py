import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd,shutil
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work/muse_kepvar4"); RES=os.path.join(W,"results")
ID="roman-kepler-gaia-dr4-variable-disposition-limits"
S=os.path.join(ROOT,"skydex/muse_kepvar4",ID); os.makedirs(os.path.join(S,"code"),exist_ok=True); os.makedirs(os.path.join(S,"assets"),exist_ok=True)
def rd(p,**k):
    try: return pd.read_csv(os.path.join(RES,p),**k)
    except Exception as e: print("missing",p,e); return pd.DataFrame()
cnt=rd("counts.csv"); C=dict(zip(cnt.item.astype(str),cnt.n)) if len(cnt) else {}
ctl=rd("match_controls.csv"); flags=rd("flag_counts.csv")
sky=rd("skydex_out.csv",dtype={"query":str})
v0b=rd("v0b_l4check.csv",dtype={"source_id":str})
top=rd("unexplained_verified110.csv",dtype={"source_id":str})
def n(k): return f"{int(C.get(k,0)):,}"
def ctlv(lab,col="n_pm03"):
    r=ctl[ctl.control==lab] if len(ctl) else pd.DataFrame()
    return f"{int(r[col].iloc[0]):,}" if len(r) else "?"
sky_q=int(sky["query"].nunique()) if len(sky) and "query" in sky else 0
sky_hits=len(sky)
# tables.txt
lines=[]
def sec(t): lines.append(f"\n### {t}\n")
sec("counts.csv (final disposition counts)"); lines.append(cnt.to_string(index=False) if len(cnt) else "missing")
sec("match_controls.csv"); lines.append(ctl.to_string(index=False) if len(ctl) else "missing")
sec("flag_counts.csv (vari_summary flags: all cone-union / primary)"); lines.append(flags.to_string(index=False) if len(flags) else "missing")
sec("by-id fetch totals (02b logs; every table total equals its flag count, fails=0 after one rerun)")
lines.append("classifier (matched-scope) 541994; rrlyrae 1187; cepheid 57; eclipsing 29939; long_period 18341; short_timescale 54978; rotation 224556; flaring 1488; yso 1961; agn 14675; pms_oscillator 1")
sec("V1 tier counts: uncorrected / per-ie corrected (0.02 floor) / headline corrected (0.10 empirical floor)")
lines.append("uncorrected: V2_VERIFIED 9711, V1_SUGGESTIVE 94070, V0_UNCONFIRMED 529996, V0_NOPOINTS 145743")
lines.append("corrected 0.02 floor: V2 7679, V1 87119")
lines.append("headline corrected 0.10 floor: V2 947, V1 45738, V0_UNCONFIRMED 587092, V0_NOPOINTS 145743; shifted-position headline-V2 passes: 1 (of 1648 targets with a shifted neighbour within 0.3 arcsec)")
lines.append("ensemble Oct->Nov block median: uncorrected -0.229 mag (n=35333 both-block), per-ie corrected -0.011, headline -0.0098; corrected diff MAD-std 0.146 mag at snr>100")
try:
    off=pd.read_csv(os.path.join(RES,"ensemble_offsets_ie_bothblock.csv"),index_col=0)["offset_mag"]
    lines.append(f"per-exposure offsets: {len(off)} exposures estimable (of 988), std {off.std():.3f} mag, range {off.min():.3f}..{off.max():.3f}")
except Exception as e: lines.append(f"offsets missing {e}")
sec("Skydex match.py (radius 5 arcsec, index 2026-12-13T13:57Z commit 718a119b)")
lines.append(f"queried 779,520 primary+secondary propagated positions; hit rows={sky_hits}, unique query source_ids with a hit={sky_q:,}")
if len(sky):
    lines.append("hits by finding:"); lines.append(sky.finding_id.value_counts().head(15).to_string())
sec("Top unexplained-verified objects (formal headline V2 passers adjudicated as artefacts; see entry)")
if len(top):
    t=top.sort_values("v1_blockdiff_sig",ascending=False).head(25)
    lines.append(t[["source_id","ra_prop","dec_prop","phot_g_mean_mag","roman_mag","classifier_best_class_name","period_d","period_src","v1_n_good","v1_blockdiff_mag","v1_blockdiff_sig"]].round(3).to_string(index=False))
sec("V0b L4 check: top-20 brightest unmatched specific-table DR4 variables (nearest Roman L4 detection in any of 988 exposures)")
lines.append(v0b.to_string(index=False) if len(v0b) else "missing")
sec("V2 adjudication summary (11_v2points.py)")
lines.append("110 unexplained-verified: all obj ext=True; roman_mag median 15.86 (min 15.25); brightest-point exposure ie351 for 19/110, faintest-point ie225 for 18/110; top objects driven by single outlier points (mag 21.7 vs 15.6; 22.7 vs 15.8; 22.0 at x=3.4 edge px) incl. correction-injected outliers (ie351 raw 15.60 -> corrected 14.37)")
lines.append("922 primary headline-V2: all ext=True (baseline primary ext fraction 0.941), 718/922 with exactly 4 good points, Dec quartiles 41.9/42.6/~50.3 clustered")
open(os.path.join(S,"code","tables.txt"),"w").write("\n".join(lines)+"\n")
# copy code
CODE=["00_stepzero.py","01_canary.py","02_tap_tiles.py","02b_bytables.py","02c_testbig.py","02b_testcone.py","03_match.py","04_v1.py","04b_v1corr.py","04c_v1final.py","05_disposition.py","06_fig.py","07_l4check.py","08_make_entry.py","09_offset_check.py","09b_debug_offset.py","09c_debug2.py","10_examine_top.py","10b_v2stats.py","11_v2points.py","run_all.sh"]
for f in CODE:
    src=os.path.join(ROOT,"code/muse_kepvar4",f)
    if os.path.exists(src): shutil.copy(src,os.path.join(S,"code",f))
    else: print("missing code",f)
shutil.copy(os.path.join(W,"RULES.md"),os.path.join(S,"code","RULES.md"))
shutil.copy(os.path.join(W,"fig","kepvar4.png"),os.path.join(S,"assets","kepvar4.png"))
entry=f"""---
id: {ID}
name: 'Gaia DR4 variables in the Roman Kepler tile (program 1087): counterparts, unexplained subset and Roman verification limits'
short_description: 'DR4 variables x Kepler tile 1087: 748,618 primary matches vs <=1,843 shifted; no variable survives verification'
claim: 'Measurement and limits entry; no new variable is claimed. Gaia DR4 vari_summary rows were retrieved from ESA TAP (queried 2026-12-13, must-return canaries passed) in radius-2-degree tiles covering the Roman program 1087 Kepler tile (F146, 988 exposures on 2026-10-09/10 and 2026-11-03, 145.5 deg2 covered at least once): 2,794,094 unique vari_summary rows, with vari_classifier_result (matched-universe scope, 541,994 rows), the rrlyrae/cepheid/eclipsing/long-period/short-timescale/rotation period tables and flaring/YSO/AGN/pms-oscillator presence fetched by source_id for every vari_summary flag-positive row (every table total exactly equals its flag count; zero failed tables after one rerun). After proper-motion propagation from the DR4 epoch to the Roman median epoch 2026.840, primary matches within 0.3 arcsec to the pm Kepler master catalogue number 748,618 (median separation 0.010 arcsec), against shifted-position controls of 1,762-1,843; secondary no-proper-motion matches add 30,902. Of the primary matches, 119,619 are unexplained under the frozen definition (in a specific DR4 vari table or with a classifier class, no Skydex hit within 5 arcsec, classifier probability below 0.9; 105,449 of them are rotation-modulation table rows and 26,355 have a DR4 period). Roman verification uses the pm per-exposure F146 light curves: the uncorrected test is dominated by an Oct-to-Nov epoch offset (ensemble median -0.229 mag), and after per-exposure ensemble correction with an empirical 0.10 mag per-point floor, 947 objects formally pass the frozen verified tier (110 of them unexplained). Point-level inspection shows every top passer is driven by a single outlier point, frequently shared bad exposures or detector-edge points, all 922 primary passers have the master any-exposure extended flag, and they cluster in two Dec bands; none is promoted. The Roman master is PS1-anchored, so Roman sources without a PS1 counterpart are absent from the match denominator (stated). Classifications quoted are Gaia DR4 classifications, inherited and stated as such; nothing is reported to VSX.'
claim_type: measurement
status: candidate
kind: roman-kepler-gaia-dr4-variable-disposition
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/kepvar4.png
  figure_caption: 'Left: DR4 vari primary matches in tile 1087 (sampled) with the unexplained subset in red. Centre: primary match separations (median 0.010 arcsec). Right: Roman V1 per-exposure plane after per-exposure correction (headline verified passers in red); point-level inspection adjudicates them as single-point outliers (text).'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1087 Kepler tile (public commissioning release)
- Gaia DR4 gaia_source, vari_summary, vari_classifier_result and vari period/presence tables via ESA TAP, queried 2026-12-13
summary_rows:
- label: 'DR4 vari_summary unique rows (tile-union query)'
  value: '2,794,094'
  dim: '49 radius-2-degree tiles, zero failed tiles after one retry'
- label: 'Primary matches (0.3 arcsec, PM-propagated)'
  value: '748,618'
  dim: 'shifted controls 1,762-1,843; secondary no-PM matches 30,902'
- label: 'Unexplained primary matches (frozen definition)'
  value: '119,619 (105,449 rotation-table; 26,355 period-known)'
  dim: 'no Skydex hit within 5 arcsec; classifier prob < 0.9 or no class'
- label: 'Roman verified tier (headline, corrected)'
  value: '947 formal passes; 110 unexplained; 0 promoted'
  dim: 'uncorrected 9,711 dominated by -0.229 mag epoch offset; shifted control 1 pass'
- label: 'Cuts frozen'
  value: '2026-12-13 16:04 UTC'
  dim: 'dated amendments for tile geometry, chunk/classifier scope, ensemble correction, V0b trigger, V2 adjudication'
reproduce:
  command: sh findings/code/{ID}/run_all.sh
  files:
  - path: findings/code/{ID}/tables.txt
    label: 'Concatenated result tables: counts, controls, flag and fetch totals, V1 tier versions, Skydex hits, top unexplained-verified objects, V0b L4 check, adjudication summary'
  - path: findings/code/{ID}/run_all.sh
    label: 'Gated sequential chain (1 worker, load<35): step-zero, canaries, TAP tiles, match, Skydex, by-id fetches, V1 and corrections, disposition, L4 check, figure, entry'
  - path: findings/code/{ID}/RULES.md
    label: 'Frozen rules with dated amendments (footprint, tables, matching, verification tiers, claim rules)'
  - path: findings/code/{ID}/00_stepzero.py
    label: 'Roman 1087 inventory from pm parquet metadata and exposure files'
  - path: findings/code/{ID}/01_canary.py
    label: 'ESA TAP must-return canaries (Sirius gaia_source cone; Kepler-tile vari_summary cone)'
  - path: findings/code/{ID}/02_tap_tiles.py
    label: 'vari_summary JOIN gaia_source in 49 radius-2-degree tiles (cached, resumable)'
  - path: findings/code/{ID}/02b_bytables.py
    label: 'By-id fetches: classifier (matched scope) and all period/presence tables for flag-positive ids, 10000-id chunks'
  - path: findings/code/{ID}/02c_testbig.py
    label: 'Tile-size timing test (radius 1 and 2 degree) behind the geometry amendment'
  - path: findings/code/{ID}/02b_testcone.py
    label: 'Single-cone timing/size test behind the geometry amendment'
  - path: findings/code/{ID}/03_match.py
    label: 'PM propagation to Roman median epoch 2026.840, 0.3 arcsec matching to pm obj master, shifted controls, characterisation'
  - path: findings/code/{ID}/04_v1.py
    label: 'Uncorrected per-exposure F146 V1/V2 test from pm match files (target and shifted neighbour)'
  - path: findings/code/{ID}/04b_v1corr.py
    label: 'Superseded all-points ensemble attempt (killed before writing output; documented in RULES)'
  - path: findings/code/{ID}/04c_v1final.py
    label: 'Headline V1: per-exposure ensemble-corrected mags, empirical 0.10 mag floor, plus 0.02-floor and uncorrected comparison tiers'
  - path: findings/code/{ID}/05_disposition.py
    label: 'Per-object disposition table and counts (DR4 class/period precedence, unexplained definition, verdicts)'
  - path: findings/code/{ID}/06_fig.py
    label: 'Figure from the final disposition table'
  - path: findings/code/{ID}/07_l4check.py
    label: 'V0b: per-exposure L4 nearest-detection check for the top-20 brightest unmatched specific-table DR4 variables'
  - path: findings/code/{ID}/08_make_entry.py
    label: 'This entry and tables generator'
  - path: findings/code/{ID}/09_offset_check.py
    label: 'Ensemble offset diagnostics and classifier-table check; writes good-points table'
  - path: findings/code/{ID}/09b_debug_offset.py
    label: 'Offset-structure debug (both-block objects, per-exposure residuals)'
  - path: findings/code/{ID}/09c_debug2.py
    label: 'Both-block per-exposure alternating-median offsets and corrected scatter by snr stratum'
  - path: findings/code/{ID}/10_examine_top.py
    label: 'Composition of unexplained-verified subset and V0b results'
  - path: findings/code/{ID}/10b_v2stats.py
    label: 'V2 ext/magnitude/point-count statistics against the primary baseline; shifted control count'
  - path: findings/code/{ID}/11_v2points.py
    label: 'Point-level inspection of top V2 passers (outlier points, shared exposures, detector edges)'
credit:
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
  measured_by: '@pmcao, with Muse Ember 1.1 (AI agent) on the public products'
reported_to: not yet
observed_by:
  telescope: Nancy Grace Roman Space Telescope
  program: '1087 Kepler tile (public commissioning release); Gaia DR4 (ESA)'
---

## What was searched

Gaia DR4 (ESA TAP, queried 2026-12-13; generic client, sequential, read-only). Must-return canaries passed before retrieval: a Sirius-field cone in gaiadr4.gaia_source and a Kepler-tile cone in vari_summary joined to gaia_source. The searched set is the DR4 vari* space only (gaia_source is the join partner): vari_summary as the denominator, vari_classifier_result, period tables vari_rrlyrae, vari_cepheid, vari_eclipsing_binary, vari_long_period_variable, vari_short_timescale and vari_rotation_modulation, and presence fetches for vari_flaring_star, vari_yso, vari_agn and vari_pms_oscillator. Period and presence tables were fetched by source_id for every vari_summary flag-positive row; classifier rows were fetched for flag-positive ids in the matched universe (541,994 rows; the flag covers 1,901,865 of 2,794,094 rows, and unmatched rows therefore carry no fetched classifier class — stated limit). Every fetched table total exactly equals its vari_summary flag count (rrlyrae 1,187; cepheid 57; eclipsing 29,939; long-period 18,341; short-timescale 54,978; rotation 224,556; flaring 1,488; YSO 1,961; AGN 14,675; pms-oscillator 1), with zero failed chunks in the final pass. Not searched (sibling scope): vari_microlensing, vari_planetary_transit, vari_compact_companion, vari_rad_vel_statistics, the feature tables beyond their summary flags, and all NSS/SSO/XP tables.

The Roman side is program 1087: 988 F146 exposures on three dates (2026-10-09, 2026-10-10, 2026-11-03), 145.5 deg2 covered at least once. The master catalogue is the existing pm Kepler product (11,205,030 PS1-anchored objects with a Roman detection; F146 mean magnitude, exposure counts, sharpness/extended flags, PS1 grizY), and per-exposure light curves come from the pm per-exposure match files. Stated completeness limit: the master is anchored on PS1 first-epoch objects (depth about i 21.5-22), so Roman sources without a PS1 counterpart cannot appear as matches; a per-exposure L4 check of the brightest unmatched subset (below) tests the extreme cases directly and finds no counterpart within 0.6 arcsec for any of the top 20.

Matching propagated DR4 positions from ref_epoch to the Roman median epoch (2026.840 from the master tR column) and matched nearest neighbours within 0.3 arcsec: 748,618 primary (median separation 0.010 arcsec; 90th percentile 0.067), 30,902 secondary no-proper-motion catalogue-position matches, 54,093 near misses at 0.3-2 arcsec, and 1,960,481 unmatched in the tile-union query. Shifted-position controls (+10 arcsec RA/Dec, +/-60 arcsec) give 1,762-1,843 probability-matched counts against 748,618 real, so the match population is clean. This entry is the Kepler remainder of the deep-field DR4 variable search (programs 1049/1062/1084) and the LMC DR4 variable correlation; it is distinct from the parallel all-source DR4-new Kepler search, whose claim space is gaia_source rows absent from DR3 rather than vari* tables.

## Unexplained DR4 variables (headline subset)

Under the frozen definition (primary match; present in a specific vari table or carrying a classifier class; no Skydex index hit within 5 arcsec — 1,267 hit rows on the 779,520 queried primary+secondary positions; classifier probability below 0.9 or no class), 119,619 primary matches are unexplained. Composition matters: 105,449 are rotation-modulation table rows, 26,355 carry a DR4 period (rotation 17,228; short-timescale 8,268; eclipsing 670; RR Lyrae 184; Cepheid 5), and 93,264 have no period from the frozen precedence (rrlyrae pf/p1_o, cepheid pf/p1_o, eclipsing 1/frequency, long-period 1/model frequency, short-timescale 1/frequency, rotation best period). Only 64,941 matched-universe classifier rows carry a class name at all (477,053 fetched classifier rows have no best class), so most DR4 vari_summary rows in this tile are presence-level detections without a confident class — the unexplained subset is dominated by exactly that population, stated plainly rather than dressed as discrete new objects. No on-disk DR3 variable list covers the Kepler tile (the pm gaia_all table is DR3 gaia_source, used descriptively only), and VSX/SIMBAD/OGLE/K2 variable catalogues were not queried (nothing is submitted anywhere by this search); unexplained therefore means unexplained by DR4's own classifier, the Skydex index and the checks stated here.

## Roman verification (the result)

Cadence first: 1087 has three dates and one filter (F146). Roman here can test an Oct-to-Nov flux change for large-amplitude or long-period variables; it cannot confirm DR4 periods, cannot measure sub-day amplitudes from date medians, and single-epoch photometry verifies nothing about variability. The frozen tiers are therefore counterpart (V0), per-exposure scatter/change (V1 suggestive; V2 verified) requiring at least 4 good points spanning both date blocks, a block difference of at least 0.15 mag at at least 5 sigma, chi2/dof at least 5, and a failing shifted-position control.

The uncorrected test passes 9,711 objects as V2 — and is dominated by systematics: the ensemble Oct-to-Nov median difference over both-block objects is -0.229 mag. Per-exposure ensemble offsets (alternating medians over the 35,047 objects spanning both blocks; 269 of 988 exposures estimable) remove the median offset (-0.011 mag) but leave a corrected scatter of 0.146 mag (MAD std at snr>100), about 0.10 mag per point, five times the photon-noise floor assumed in the frozen test. With the empirical 0.10 mag floor, headline V2 passes fall to 947 (110 unexplained); the shifted control passes 1. Point-level inspection then adjudicates even these: the top passers are each driven by one outlier point (for example mag 21.7 against four points near 15.6, at the detector edge x=4084; mag 22.7 against 15.8; mag 22.0 at x=3.4), the faintest/brightest points concentrate in shared exposures (ie225 for 18 of the 110 unexplained passers, ie351 for 19), some corrected outliers are injected by the sparse per-exposure offsets themselves, all 922 primary passers carry the master extended flag (the any-exposure flag is set for 94.1% of all primary matches, so it does not select point-like objects here either), 718 of 922 sit at exactly the minimum 4 good points, and they cluster in two Dec bands. No passer is promoted, and pixel checks were not run because nothing is claimed and the catalogue point-level evidence is decisive. No latent-image (persistence) claim arises: no source is claimed from a single date or visit, and the latent test is recorded as not applicable to any claimed source because nothing is claimed.

For the unmatched bright end, the top-20 brightest specific-table DR4 variables with no master match (G 2.4-6.2) have no Roman L4 detection within 0.6 arcsec in any of the 988 exposures: nearest detections are either about 4-7 arcsec away (saturated bright stars in footprint) or hundreds to thousands of arcsec (tile-union corners outside the Roman footprint). They are dispositioned as outside-footprint or saturated-bright cases, not as Roman-missed variables.

## Limits and not-checked items

Roman confirmation sensitivity here is narrow by construction: only both-block objects (35,047 of 627,604 point-bearing master objects in the target+shift union) can pass V2 at all, single-block objects (the large majority, mostly November-only coverage) are untestable for block change, exposures outside the 269 with estimable offsets carry an assumed zero offset, and the empirical per-point systematic (~0.10 mag) means only ~1 mag-class changes are verifiable in practice. The PS1 anchoring of the Roman master caps completeness at the faint end as stated. Not checked: VSX, SIMBAD, OGLE and Kepler/K2 variable catalogues (by design); any on-disk DR3 variable list for the Kepler tile (none found); classifier rows for unmatched DR4 rows (matched-universe scope); feature vari tables beyond summary flags; NSS/exoplanet/microlensing vari tables (sibling scope); Roman periods or amplitudes (cadence forbids); L2 pixel verification (no object promoted to claim-ready); completeness beyond the top-20 L4 check. Query geometry note: one radius-2 tile initially failed with HTTP 503 and succeeded on rerun; all 49 tiles are present in the final denominator.
"""
open(os.path.join(S,ID+".md"),"w").write(entry)
print("entry written",len(entry),"short_description len",len("DR4 variables x Kepler tile 1087: 748,618 primary matches vs <=1,843 shifted; no variable survives verification"))
print("staged files:",sum(len(f) for _,_,f in os.walk(S)))
