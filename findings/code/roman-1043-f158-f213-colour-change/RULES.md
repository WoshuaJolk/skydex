# RULES — muse_1043colvar213 (F158–F213 colour-changing sources, program 1043)

Frozen: 2026-12-13, BEFORE any source is clustered across the F158/F213
pair, any epoch colour is computed, or any survivor is seen.
Step-zero only before this freeze: `code/muse_1043colvar213/00_audit.py`
(bucket census counts for program 1043 L4 by filter; local sibling compact-cache
meta counts and date lists; release visit-index dates for 1043 F158/F213;
Skydex `--program 1043`; glob for kepcolvar / PLAN_BACKGROUND.md /
progress-muse.md). Audit verdict (2026-12-13): **F213_PRESENT** — bucket
88 F213 and 88 F158 exposure-filters, 17 distinct dates in each filter in
both the local caches and the visit index. No flux was inspected in step zero.

Amendments: appended dated, with reason and what had already been seen.
No frozen gate is loosened after seeing survivors.

## Dedup vs kepcolvar (checked first, on this host, 2026-12-13)
- `code/muse_kepcolvar*/`, `work/muse_kepcolvar*/`, `skydex/muse_kepcolvar*/`,
  `PLAN_BACKGROUND.md` and `progress-muse.md` do NOT exist on this host
  (00_audit.py globs, 2026-12-13). The kepcolvar colour-change entry
  (brief: PR1360, program-1043 overlap pointings, F062–F158 colour) is
  therefore NOT re-derived here and its object list is NOT available to
  dedupe against row-by-row; this is recorded as a limitation, not papered over.
- Distinct observable (brief): kepcolvar = F062−F158 colour change.
  This search = **F158−F213 colour change only** (the F158–F213 pair;
  F062 is not used anywhere). Any source found here is cross-checked
  against the Skydex position index (10 arcsec) before any UNKNOWN
  verdict; a hit is reported as a repeat, not re-claimed.
- Program 1043 in the local Skydex index (commit a43b032, 2026-12-12;
  see audit.json): a trapezium search, a blazar entry and transients.
  Finalists are matched, not assumed new.

## Scoped-stop rule (brief, evaluated in step zero)
If F213 were absent on disk (0 bucket exposure-filters, or <3 distinct
F213 dates), the search would stop after the audit with this HANDOFF and
no entry. It is present (88 exposure-filters, 17 dates), so the search
proceeds on the F158–F213 pair only.

## Question
In program 1043 (one repeatedly visited pointing, RA~294.37 Dec~46.32,
2026-09-20 to 2026-12-06), are there point sources whose F158−F213 colour,
measured per epoch (UTC date) from the repeated per-exposure catalogues,
changes between epochs by more than the repeat-exposure floor — passing
frozen gates, beating pairing/split repeat controls, recovered by planted
colour steps at a stated efficiency, pixel-verified in both extreme
epochs and both filters, with no Gaia DR4 variable or SIMBAD variable
counterpart and no Skydex repeat? No physical class is asserted for any
surviving row: the headline is an UNKNOWN table with catalogue
dispositions, exactly as briefed.

## Data (frozen)
- Program 1043 per-exposure L4 catalogues (`_cat.parquet` only; sky-cell
  coadds are NOT used), filters **F158 and F213 only**, all 18 detectors,
  all visits in the public release as listed on 2026-12-13 (88
  exposure-filters per filter, 17 UTC dates per filter, identical date sets).
- Compact cache reuse (read-only, documented): F158 compact files from the
  sibling `work/muse_1043deepvar/cache/catcompact/` and F213 compact files
  from `work/muse_1043brightflux/cache/catcompact/` when present and complete;
  otherwise downloaded from the public bucket into
  `work/muse_1043colvar213/cache/catcompact/` by 01_download.py (full
  reproducibility path; raw parquet streamed, reduced, deleted).
- Columns kept: ra_psf, dec_psf, x_psf, y_psf, psf_flux, psf_flux_err,
  aper02_flux, aper02_flux_err, sharpness, is_extended, image_flags,
  psf_flags, label, nn_distance, det, filt, exp, mjd_mid (from each raw
  file's `roman.meta.exposure.start/end_time`), date (UTC date of mjd_mid).
- Per-detection cuts (frozen, applied before clustering counts; the
  deepvar/m13 convention): psf_flux > 0 and psf_flux/psf_flux_err >= 5;
  sharpness in [0.3, 1.3]; is_extended == False; (image_flags & 1) == 0;
  (psf_flags & BAD) == 0 with BAD = (1<<1)|(1<<12). The OTHER_BAD_PIXEL bit
  is NOT cut on (project lesson: it costs real sources). image_flags is
  retained per detection so the SATURATED bit (value 2) fraction can be
  reported. Cuts counted per stage.
- Clustering (frozen): detections grouped within 1.0 arcsec on the sky
  (greedy sequential matching to running-mean centres, as in the sibling
  deepvar build; position = median ra_psf/dec_psf of the cluster). One row
  per (source, detector-exposure): if duplicates survive clustering in one
  detector-exposure, the highest-S/N row is kept and the duplicate counted.

## Parent sample (frozen)
A clustered source enters the parent iff, after per-detection cuts:
  P1 n_F158 >= 8 and n_F213 >= 8 valid detections;
  P2 >= 5 distinct UTC dates ("epochs") on which BOTH filters have >= 2
     detections that date;
  P3 median psf_flux > 0 in each filter (AB magnitudes reported).
No magnitude cut is applied at parent stage (reported by tier). Blend and
saturation risks are measured (nn_distance, SATURATED-bit fraction) and
gate the UNKNOWN verdict, not parent entry.

## Epoch colours and repeat floors (frozen formulae)
For each parent source, per epoch (UTC date) d and filter f in {F158, F213}:
  F_med = median psf_flux over that date's repeats (>= 2 required);
  m_f,d = 31.4 - 2.5*log10(F_med);  colour C_d = m_158,d - m_213,d.
  aper02 colour C^a_d defined identically from aper02_flux medians.
Errors (all in magnitudes, frozen):
  sigma_cat,f,d = (2.5/ln 10) * median(flux_err)/sqrt(n) / F_med
                  (catalogue error of the epoch median, per filter).
  Population repeat floor: pool every parent source's within-(date,filter)
  repeat deviations (repeat mag - epoch median mag) in 1-mag bins of the
  source's median magnitude in that filter; floor_f(mag) = 1.4826*MAD of the
  pooled deviations in the bin (single-repeat scatter). Bins with <50
  deviations fall back to the neighbouring populated bin (recorded).
  sigma_rep,f,d = floor_f(median mag of source in f) / sqrt(n_f,d).
  sigma_m,f,d = max(sigma_cat,f,d, sigma_rep,f,d, 0.008 mag).
  sigma_C,d = sqrt(sigma_m,158,d^2 + sigma_m,213,d^2).
  Source repeat floor (its OWN repeats): pool the source's within-epoch
  repeat deviations per filter over all its epochs; s_f = 1.4826*MAD
  (single-repeat scatter); epoch-scale sigma_Csrc =
  sqrt( (s_158/sqrt(nbar_158))^2 + (s_213/sqrt(nbar_213))^2 ), nbar = median
  repeats per epoch in that filter. aper02 errors use the same formulae on
  aper02 fluxes/errors (suffix a).
The floor *values* are measured from the parent population in 02_build.py;
the formulae and gates below are frozen now and are not moved afterwards.

## Frozen colour-change gates (finalist = passes ALL)
Let C_d (epochs with both filters, >= 2 repeats each) have range
D = max C - min C, at epochs dmax/dmin with errors sigma_C.
  A1 amplitude: D >= 0.20 mag.
  A2 catalogue+population significance: D >= 6 * sqrt(sigma_C,dmax^2 + sigma_C,dmin^2).
  A3 own-repeat floor: D >= 6 * sigma_Csrc.
  A4 sustained (not one bad epoch): mean(top-2 C) - mean(bottom-2 C) >= 0.15 mag
     AND >= 5 * sqrt( (sum sigma_C^2 over top2)/4 + (sum sigma_C^2 over bottom2)/4 ).
  A5 scatter: chi2_red of C_d about its sigma-weighted mean >= 4.0.
  A6 aper02 confirmation: D^a >= 0.15 mag, and the aper02 top2-bottom2
     difference taken at the psf-selected extreme epochs (top2/bottom2 by C)
     has the same sign as the psf difference and magnitude >= 0.12 mag.
  A7 split-repeat replication: splitting each epoch's repeats into odd/even
     subsets (chronological order within date+filter), recomputing epoch
     colours per half, each half's range >= 0.15 mag, and each half's
     (mean colour at psf-top2 epochs - mean at psf-bottom2 epochs) >= 0.10 mag
     with the psf sign. Epochs with <2 repeats in a half are dropped in that
     half (counts reported).
  A8 risk flags for UNKNOWN (not for finalist listing): median nn_distance
     >= 1.0 arcsec AND SATURATED-bit fraction < 0.5 in each filter.
Counts passing each gate cumulatively are reported (funnel).

## Ranking and pixel cap (frozen)
Finalists ranked by D / sqrt(sigma_C,dmax^2+sigma_C,dmin^2) (A2 significance)
descending, tie-break sid ascending. Pixel cap = 12.

## Controls (frozen)
  C1 Pairing scramble (population): for every parent source, permute the
     F213 epoch medians across its epochs (3 seeds, 213/214/215), keep F158
     fixed, recompute C_d and gates A1-A5 (errors follow the permuted epoch
     slots). Report pass counts per seed vs real.
  C2 Displaced pairing: shift F213 epoch medians by +1 epoch (circular)
     within each source; recompute A1-A5; report count.
  C3 Split-repeat (population): the A7 odd/even construction applied to the
     whole parent: count sources whose BOTH halves pass "range >= 0.15 and
     extremes-difference >= 0.10 at the psf extremes" — real vs the same
     construction on C1-scrambled pairings (1 seed). (A7 is also a per-source gate.)
  C4 Positive control: known variables. Gaia DR4 / SIMBAD variables among
     finalists (queried per frozen known-checks below) are reported with
     their catalogue classifications; a known-variable finalist is a
     positive control for the gates, not an UNKNOWN.
Population statement (frozen): an UNKNOWN is claimed only if the real
A1-A5 pass count exceeds every C1 seed count and the C2 count. If it does
not, the headline table is empty and the entry says so.

## Planted test (frozen)
- Hosts: 300 parent sources NOT passing A1 (range < 0.20 mag), chosen by
  deterministic stride over sid-sorted quiet ids (seed 213, stated).
- Signals: a colour step applied to the F213 repeat fluxes in the second
  half of each host's epochs (epochs >= median epoch date of that host):
  multiply F213 fluxes by 10^(-0.4*(-/+Delta)) i.e. shift m_213 by -/+Delta
  mag so |Delta C| = Delta, Delta in {0.10, 0.20, 0.40} mag, both signs
  in rotation (6 cells x 50 hosts = 300 injections, one per host).
  Recompute epoch medians/colours/errors from the planted repeat fluxes
  (repeat-floor inputs unchanged except the planted epoch medians; the
  source's own repeat scatter is unchanged by a constant factor per epoch)
  and run the identical gate function A1-A5 (+A7).
- Recovery (frozen): passes A1-A5 (primary) and A1-A7 (secondary);
  efficiency table by (|Delta|, sign) and by median magnitude tier.
  The unplanted hosts' pass rate (0 by construction for A1) is stated.

## Pixel vetting (frozen; capped finalists, both epochs/filters)
- For each capped finalist: best-S/N detection in the minimum-colour epoch
  and in the maximum-colour epoch, in EACH filter (up to 4 stamps):
  fetch the L2 `_cal.asdf` (streamed into memory, never written), 61x61 px
  stamp at (x_psf, y_psf). I inspect every stamp.
  PASS = on-centre point-like source in every fetched stamp, no
  spike/bleed/trail through the centre, no neighbour within ~1 arcsec that
  could produce the epoch difference. FAIL = artefact/neighbour explains
  it. UNCLEAR otherwise. Only PASS can be UNKNOWN.
- Latent/persistence catalogue check (AGENTS_COMMON 2026-12-12): for each
  stamp detection, same detector and pixel (±3 px) in preceding exposures
  within 72 min in the F158/F213 cache (other-filter predecessors are NOT
  in this cache — recorded as a limitation); a predecessor with AB < 17.5
  flags LATENT-RISK for that stamp. Multi-epoch sources: outcome stated
  per finalist; a LATENT-RISK stamp makes the pixel verdict at best UNCLEAR.

## Known-object checks (per pixel finalist, frozen)
(a) Gaia DR4 variability: TAP cone 2 arcsec-effective as in the sibling
    implementation (gea.esac.esa.int, fallback gaia.aip.de/tap; canaries on
    gaiadr4.vari_rrlyrae + RR Lyrae source_id must succeed first, else
    NOT CHECKED with reason). gaiadr4.gaia_source cone 5 arcsec,
    PM-propagated to 2026.87, nearest match <= 2 arcsec; presence queries by
    source_id in vari_summary and the specific vari_* tables. Any hit =
    KNOWN-VARIABLE-GAIA with the table name(s).
(b) SIMBAD TAP cone 30 arcsec (Harvard mirror then CDS; canary on M31 first;
    failures NOT CHECKED with reason). Any SIMBAD object within 2 arcsec
    with a variable-star type or explicit variability is
    KNOWN-VARIABLE-SIMBAD; all hits within 30 arcsec reported verbatim.
(c) Skydex index `code/skydex/match.py` cone 10 arcsec per finalist.
(d) A Skydex hit within 2 arcsec in (c) output = REPEAT-SKYDEX.
Query dates, radii, generic User-Agent `colvar213/1.0`, sequential
(<=1 concurrent per host). Responses cached only as small per-finalist extracts.

## Verdicts (frozen)
UNKNOWN-OBJECTS headline row iff: gates A1-A7 pass + pixel PASS + A8 risk
flags clean + population statement holds (real A1-A5 count > all C1/C2
counts) + (a) no DR4 variable hit + (b) no SIMBAD variable hit within
2 arcsec + (c)/(d) no Skydex repeat. Otherwise, per finalist:
KNOWN-VARIABLE-GAIA / KNOWN-VARIABLE-SIMBAD / REPEAT-SKYDEX / PIXEL-FAIL /
PIXEL-UNCLEAR / BLEND-RISK (nn) / SATURATION-RISK (satbit) /
NOT-PIXEL-VETTED-CAP / SINGLE-EPOCH-EXTREME (fails A4) — listed in the
full finalist table with reasons. No physical class is asserted for any
UNKNOWN row; "unknown" means: a Roman point source with a gated
F158-F213 colour change, pixel-verified in both extreme epochs and both
filters, with no variable counterpart in the catalogues actually queried.

## Deliverables (frozen)
- Headline UNKNOWN-OBJECTS table (sid, RA/Dec, median mags F158/F213,
  median colour, n_epochs, D and its epochs, A2 significance, chi2_red,
  aper02 D, split-half ranges, nn_med, sat_fracs, pixel verdict,
  Gaia DR4 / SIMBAD / Skydex dispositions) + full finalist table
  (all A1-A7/A1-A5 passers, cap marked, counts beyond the cap).
- Repeat-floor tables (population floor by magnitude bin per filter;
  per-source floors for finalists); real vs C1/C2/C3 counts per gate;
  planted efficiency table.
- Figures (PNG <=150 KB each, every one viewed by me):
  (1) funnel counts (catalogues -> detections -> clusters -> parent ->
      epochs -> A1..A7 -> pixel cap -> UNKNOWN);
  (2) D vs A2 sigma scatter for the parent (gate lines, finalists marked);
  (3) colour vs date for capped finalists (epoch colours with errors,
      extreme epochs marked);
  (4) pixel stamp contact sheet (both extreme epochs x both filters).
- Draft entry `skydex/muse_1043colvar213/<id>/` with `claim:` and
  `reproduce:` naming ALL staged files; staged payload <=95 files,
  <4 MB total, <=500 KB/file, <=150 KB/image; staging script fails on
  limits and uses the if-grep leftover-path test, proven with a planted
  bad file in a scratch dry run; offline validator exit 0 logged.
  House credit EXACTLY:
  discoverer "@pmcao";
  found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
  measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".
- No git/PR. HANDOFF.md in work/muse_1043colvar213/ kept current.

## Machine gates (brief, this agent)
1 worker process; start a worker only while 1-minute load < 40, never
at >= 48 (wait while >= 40); nice -n 19 (macOS: ionice unavailable —
recorded), OMP/OPENBLAS/MKL/NUMEXPR threads = 1 set in shell and at the
top of every script before numpy import. Sequential downloads, 1 worker.
Short single steps (validator, plots, staging dry run) exempt per
AGENTS_COMMON; downloads <=4 concurrent to any non-bucket host (1 here).

## Not checked / limitations (to state in the entry)
kepcolvar's object list is not on this host (dedup by filter-pair +
observable + Skydex index only; a source could in principle appear in
both the F062-F158 and F158-F213 entries — different colour, stated).
Latent predecessors in other filters (F062 etc.) are not in the F158/F213
cache searched for the latent check. Epoch = UTC date: dates with two
visit sets ~18 h apart are merged into one epoch (repeat scatter then
includes any intraday change; stated). No spectroscopy. Gaia DR4 vari
coverage is incomplete for faint/red sources (a non-hit is "no DR4
variable", not "not variable"). Pixel cap 12 (further gate passers, if
any, are listed with NOT-PIXEL-VETTED-CAP).

## Amendments
- 2026-12-13 (AMENDMENT 1, tightening; written after 03_gates.py had run and
  after seeing its funnel counts, the top of the A1-A7 finalist table, and the
  population diagnostics below; before any pixel stamp, Gaia or SIMBAD query
  for this search). What was seen: parent 82,863; A1 42,181; A1-A5 21,113;
  A1-A7 1,230. C1 pairing scrambles passed MORE sources (40,716-40,812) and C2
  displacement 41,164 than real A1-A5 (21,113). Diagnostics on the parent
  epoch colours: the 2026-09-20 epoch is population-anomalous (12.7% of
  sources have |C - source median C| > 0.3 mag on 2026-09-20, 3.1% on
  2026-09-21, ~0.1-0.2% on every later date); per-epoch colour scatter across
  the parent (~0.08 mag robust) is far larger than the within-date repeat
  errors sigma_C (~0.011-0.02 mag), i.e. there is an epoch-systematic floor
  the repeat floors alone do not capture; the top A1-A7 finalists are driven
  by one anomalous early epoch in one filter (e.g. a single epoch 2 mag off
  in F213, all other epochs stable to ~0.1 mag). Also, the C1 design is
  invalid as a small-is-good control for one-filter colour changers:
  permuting one filter's epoch values preserves that filter's range, and it
  destroys genuine common-mode cancellation between the paired filters, so
  scrambles pass *more* sources than real data even when real changers exist.
  Changes (all tightening or replacing a mis-specified control; no A1-A7
  threshold is loosened, no date is dropped, no source is rescued):
  (i) A9 second-range gate: after removing the min-C and max-C epochs, the
      remaining colour range D2 must be >= 0.15 mag and >= 5 * its amended
      sigma. This kills single-anomalous-epoch drivers that A4's top2/bottom2
      means let through.
  (ii) A10 epoch-systematic floor in all significances: sigma_C is replaced
      by sigma_C' = sqrt(sigma_C^2 + sigma_sys^2), where sigma_sys(mag) is the
      robust (1.4826*MAD) scatter of (C_d - source median C) pooled over the
      parent in 1-mag bins of source median magnitude, measured in
      03b_amended.py from the parent epoch colours (formula frozen here,
      value measured from the population, as with the repeat floors).
      A2/A4/A5/A9 use sigma_C'.
  (iii) Population statement replaced: an UNKNOWN is claimed only if the
      amended real gate-pass count exceeds a displaced-source control (C2b):
      each parent source's F213 epoch series is paired with the F158 series
      of the next parent source in sid order with >=5 common epochs
      (dates aligned), amended gates recomputed, count reported. C1/C2/C3
      original counts are still reported as diagnostics with the flaw above
      stated. The original 03_gates.py outputs are retained unchanged.
  Pixel-cap finalists are the amended-gate (A1-A7+A9, A10 significances)
  passers ranked by amended D/sigma_D', cap 12 (unchanged cap).
