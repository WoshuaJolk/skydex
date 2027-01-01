# muse_kepcrosstalk RULES - FROZEN 2026-12-14 before victim counting
Amendments after this file must be dated with reason and state what had
already been seen. Pilot/inventory substrates are excluded from victim
counts. No git/PRs by this agent. Compute on kurn only, 1 worker.
Gates (task brief, overrides older values for this run): wait while
1-min load >=40 before each compute unit; NEVER start a unit at >=48
(exit 3 = rerun resumes from saved chunks). nice -n 19 ionice -c3.
OMP/OPENBLAS/MKL/NUMEXPR threads =1 set before numpy import in every
script and in run_all.sh. Disk: fetch each _cal.asdf by remote/range
read, delete any full-download fallback file after parsing; retain
only chunk tables, never retained images.

## Topic and dedup (checked 2026-12-14)
Crosstalk ghost COEFFICIENT measurement, Kepler tile, program 1087
F146 only. Distinct from transients2 program-1062 xtalk VETTING of
candidates D1062_017/018 (code/transients2/d1062_xtalk.py,
d1062_shape.py: "is this candidate a ghost?"), which is not a
coefficient measurement and is program 1062. No code/muse_* crosstalk
measurement exists (grep 2026-12-14: only scratch Skydex mirrors).
This entry measures coefficients/limits; it claims no sky source.

## Sample (frozen; inventory confirms IDs, does not choose survivors)
2 exposures x 18 detectors = 36 detector-exposures, F146, 28.46223 s:
- E-A: r0108701001001001001_0001 (2026-10-09, first of kephotpix epoch A pair)
- E-B: r0108702029001001012_0001 (2026-11-03, first of kephotpix epoch B pair)
Deterministic choice (first exposure of each of the two pre-existing
1087 census epochs; different dates/tiles ~3 deg apart, detector
readout repeats). No same-tile revisit exists in the release.
00_inventory.py re-lists the public bucket, confirms these 2 exposure
IDs exist with 18 F146 cal files each, fetches only their 2 wfi01
_wcs.asdf headers (times, exptime, filter), and reports aggressor-side
scale only (saturated-pixel counts, median ERR, median recorded
saturated excess in data units) for the 36 det-exp. NO victim-position
flux is examined by the inventory. Program 1087 has 988 F146
exposures; this measurement uses 2 and claims no full-release rate.

## Readout geometry (frozen hypotheses, from d1062_shape.py)
Science image 4088x4088 (x = column 0..4087, y = row 0..4087).
Read through 32 outputs of 128 columns; raw column = x + 4;
output c = (x+4)//128 (0..31); offset o = (x+4) % 128 (0..127).
Neighbouring outputs are expected to read in opposite directions.

### Intra-detector families (same detector, same row y_a)
For aggressor pixel (x_a, y_a) in output c, offset o, and every other
output ch != c, victim science column is 128*ch + off - 4, row y_a,
with off chosen by family:
- ALT-A (primary alternating hypothesis): off = o if (ch-c) even else 127-o
- ALT-B (flipped alternating):           off = 127-o if (ch-c) even else o
- SAME: off = o for all ch.  MIRR: off = 127-o for all ch.
ALT-A/ALT-B are the two possible global direction assignments;
SAME/MIRR are the non-alternating alternatives. All four are frozen
and reported; none is selected after seeing victims. (Note ALT-A and
ALT-B partition the same 62 candidate columns per aggressor, as do
SAME/MIRR, so family comparisons are internal controls as well.)

### Inter-detector families (other detectors, same exposure)
All 18 detectors are read together. For aggressor (x_a, y_a) on
detector Da and victim detector Dv != Da, victim science positions:
- SAMEPOS: (x_a, y_a)
- XMIRR:   (4087-x_a, y_a)
- YMIRR:   (x_a, 4087-y_a)
- XYMIRR:  (4087-x_a, 4087-y_a)
(the four flip families of d1062_xtalk.py; detector mounting flips
are unknown per pair, so the true family, if any, may differ by pair).
All four frozen and reported per detector pair (Da,Dv): 18*17=306
ordered pairs x 4 families.

## Aggressor gate (frozen, aggressor side only)
A pixel is an aggressor iff ALL hold:
- DQ SATURATED bit (2) set;
- SCI finite, ERR finite and >0;
- excess a = SCI - blockmed128(SCI at pixel) > 0, where blockmed128
  is the median of its 128x128 block (finite pixels);
- interior: 20 <= x <= 4067 and 20 <= y <= 4067.
a is the RECORDED saturated excess. True (unsaturated) aggressor flux
is unknown (recorded value is clipped at saturation), so every
coefficient below is "per unit recorded saturated excess" and is a
lower bound in magnitude on a coefficient defined per unit true flux
for the saturated core; this is stated wherever coefficients appear.
No victim information enters aggressor selection.

## Victim gate (frozen, applied identically to real and controls)
A victim pixel is usable iff ALL hold:
- in bounds (0..4087 both axes) and finite SCI, finite ERR>0;
- DQ == 0 at victim (no bit set);
- no SATURATED pixel within Chebyshev distance 3 in the victim
  detector image (3 iterations of 3x3 binary dilation of the
  saturated mask of that detector-exposure);
- victim is not the aggressor pixel itself.
Victim flux v = SCI_v - blockmed128(SCI at victim pixel), same
128-block median definition; sigma_v = ERR_v (same data units).
Pairs failing the gate are counted as excluded, never silently kept.

## Controls (frozen, computed for every family)
- INTRA row-shift controls: y_v = y_a + dy for dy in {+37,-37,+101,-101}
  (skip if out of bounds), same column mapping. Real ghost must be
  confined to the aggressor row; row-shifted positions sample the
  same output columns one instant class away.
- INTER shift controls: apply the family transform to shifted
  aggressor coords (x_a+37, y_a+101) and (x_a-101, y_a+37), i.e. CSR-1
  and CSR-2. (Band excludes the two shift vectors; no other shift is
  substituted.) These sample victim-detector pixels at readout
  positions unrelated to any aggressor, with identical gates.
Control coefficients are reported beside real ones for every table.

## Estimator (frozen)
For a set of pairs i with aggressor excess a_i, victim flux v_i,
sigma_i: weighted least squares through the origin, v = C * a:
  C = sum(a_i v_i / sigma_i^2) / sum(a_i^2 / sigma_i^2)
  sigma_formal = 1/sqrt(sum(a_i^2/sigma_i^2))
No outlier rejection, no clipping, no sigma rescaling after the fact.
Secondary (reported, never headline-selected): unweighted mean of
v_i / a_i and median of v_i are tabulated in analysis text.
Uncertainty reported per coefficient:
  sigma_cons = max(sigma_formal, RMS of the matched control-family
  coefficients for that grouping, |C_altflip - 0|/2 for intra pairs
  where the flipped family is a matched null).
A coefficient is called DETECTED only if |C| >= 4*sigma_cons AND
|C| >= 4*sigma_formal AND the sign/magnitude is consistent between
the two exposures (same sign, each |C_exp| >= 2*sigma_cons_exp for
that family/pair grouping when the grouping exists in both).
Otherwise it is reported as a limit: |C| < 2*sigma_cons (approx 95%)
for that grouping, labelled LIMIT. Pooling across detectors/outputs
is reported only beside the per-pair table, never instead of it.
Intra primary pooling: per (aggressor output c, victim output ch)
over both exposures and all detectors (32*31 ordered output pairs),
and pooled-over-all-output-pairs per family. Inter primary pooling:
per ordered detector pair (Da,Dv) per family (the 306x4 table), and
pooled per family over all ordered pairs.

## Planted recovery (frozen; same measurement code path)
Substrate: real frames E-A wfi01 (aggressor) and E-A wfi02 (victim
detector for inter), in memory only. Planted aggressor positions:
quiet pixels (DQ==0, finite, no saturated pixel within 10 px,
|SCI-blockmed| < 4*ERR), >20 px apart (greedy scan, row-major),
interior 150..3937. Per cell N=240 positions (first 240 of the scan).
Planted aggressor excess A_p = 2000 * median(ERR over wfi01 frame)
added as a single pixel (aggressor-side only; its DQ unchanged).
Cells (coefficient = ghost excess / A_p at the frozen victim spot):
- INTRA ALT-A ghosts at planted C in {0, 1e-4, 3e-4, 1e-3, 3e-3}:
  ghost added at ALT-A victim columns (all ch != c) in wfi01.
  Recovery = estimator C on planted aggressors vs ALT-A victims,
  same gates (planted aggressors are injected into the saturated
  list supplied to the measure function; they are not DQ-saturated).
- INTER SAMEPOS ghosts wfi01->wfi02 at C in {0, 1e-3}:
  ghost added at (x,y) in wfi02. Recovery likewise.
- Negative/identity arms: ALT-B victims measured on ALT-A-planted
  frames (expect C consistent with 0); row-shift controls on planted
  frames (expect 0).
Pass criterion (frozen): for C >= 3e-4 intra and C=1e-3 inter,
|C_rec - C_true| <= max(0.35*C_true, 3*sigma_formal). For C=1e-4 the
recovered value and sigma are reported without a pass claim.
Efficiency is reported per cell (usable planted pairs / planted
pairs), not assumed 100%.

## Two-pass measurement (frozen mechanics)
Pass A (per det-exp, 36 units): load SCI/ERR/DQ by remote asdf read
(full-download fallback deleted after parse); compute saturated
aggressor list (x,y,a) with cluster id = connected saturated
component id (scipy.ndimage.label, 8-connectivity) for later
split-half checks; measure INTRA families+controls into aggregate
sums keyed (exp,det,c,ch,family,control). Save aggressor lists npz.
Pass B (per exposure): using Pass-A aggressor lists of the other 17
detectors, load each victim detector image and measure INTER
families+controls into aggregate sums keyed
(exp,Da,Dv,family,control). Save per-exp aggregates csv.
Each unit gates on load (exit 3 if >=40 before starting unit; exit 4
if >=48), is resumable (existing chunk/aggregate file = skip), and
prints its load. Aggregates, not per-pair rows, are retained.

## Limitations pre-stated
- Coefficients are per unit RECORDED saturated excess (see above).
- Saturated aggressors cluster in star cores; pixel pairs within a
  core share victim-region systematics. Split-half by exposure and
  by component parity is reported; pooled sigma_formal alone is
  never the headline uncertainty.
- Only 2 of 988 exposures, one filter (F146), one exposure time.
- Victim gate DQ==0 and 3-px saturated exclusion are conservative;
  usable-pair fraction is reported per table.
- Latency/persistence is a different mechanism (next-exposure
  latents); this measurement is within-exposure readout crosstalk
  only and claims no separation from any same-row flat/background
  artefact beyond the frozen row-shift controls.

## Amendments 2026-12-14 (before any victim counting; mechanics + correction)
- CORRECTION to the aggressor-gate paragraph above: v = C_true*a_true
  = C_recorded*a_recorded with a_true > a_recorded (clipped), so
  C_recorded = C_true * (a_true/a_recorded) EXCEEDS C_true in
  magnitude. Coefficients per recorded excess are upper-magnitude
  relative to per-true-flux coefficients, not lower bounds. The
  earlier sentence was wrong in direction; no data had been seen.
- Inventory scope: 00_inventory.py does bucket listing + wcs headers
  only. Aggressor-side scale (saturated counts, median ERR, median
  recorded excess) is recorded per det-exp by 11_passA_intra.py chunks
  and reported by 13_analyze.py. No victim flux in either.
- Planted mechanics: the planted aggressor excess A_p is supplied to
  the measurement functions as the aggressor amplitude (the same code
  path that receives the recorded excess in real passes); only the
  ghost increments are added to victim pixels in the frame copy. The
  aggressor pixel itself is not modified, so a planted aggressor
  cannot contaminate another planted victim.
- Split-half: intra aggregates retain a cluster-parity axis
  (connected saturated component id mod 2); inter aggregates are
  split by exposure. Both are reported in analysis tables.
- Planted-position fix (2026-12-14, after the FIRST planted run only;
  no real victim result had been examined): the first planted run
  FAILED its pass criterion with recovered/planted slope 1.669 for
  intra ALT-A cells. Diagnosis: the greedy quiet positions put ~180
  planted aggressors in a single row, so several planted aggressors
  are read at the same slot and their ghosts legitimately sum on
  shared victim pixels -- the planted substrate, not the estimator,
  was wrong (a victim science pixel is read once, at one slot).
  Fix: planted positions must have DISTINCT rows (whole accepted row
  blocked). Geometry, gates, estimator and pass criterion unchanged.
  The first run is reported in HANDOFF.md; the rerun with distinct
  rows is the planted result used in the entry. Real-data passes
  (11/12) do not use planted positions and are unaffected.
- Fetch mechanics (2026-12-14, after 2 Pass-A chunks; no victim
  coefficient had been examined): serial remote-asdf reads took
  87-106 s per cal file. Fetch now tries calio.py HTTP range reads
  (nchunk=4 parallel sub-ranges to the Roman bucket; calio.py copied
  from code/transients2/calio.py into this folder) with the remote
  asdf and full-download fallbacks retained. Range reads return the
  identical data/dq/err arrays (calio module docstring records its
  full-read verification); one test file took 28 s. The 2 existing
  chunks (mode "remote") are retained; later chunks record mode
  "calio-range". Measurement functions, gates and estimator are
  unchanged.
