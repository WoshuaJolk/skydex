# muse_bulgereadnoise Amendment 1 - 2026-12-14 (block coverage mechanics, before aggregates)

Written after a sanity check of the first 5 processed frames only. No
aggregate, per-filter, per-detector, scaling or anomaly value had been
computed or looked at. The check showed the first F062 frames flagged
BADQ with 0-2 kept blocks: frac_base was 0.27-0.30 (above the frozen 0.20
BADQ line) but the catalogue is ~190k rows and the preceding-exposure
persistence discs remove further pixels, so almost no 128-px block reaches
the frozen >=50% usable coverage. The coverage pilot that sized the mask
did not include the persistence mask on the densest F062 tiles.

Amendment (mechanics only; no noise-value threshold changes):
1. Block-kept coverage threshold changes from >=0.50 to >=0.25 of block
   pixels usable (n>=1000 unchanged), for both mask tiers, in
   block_residuals. Block medians are still medians over the unmasked
   pixels only; masked pixels are catalogue/persistence positions, which
   are independent of pixel noise, so a 25%-coverage block median is a
   noisier but unbiased background level, and the kept-block count and
   per-frame coverage remain reported so the selection can be audited.
2. The first 5 frames (all F062 earliest tier) are discarded and
   recomputed under this amendment; frames.csv/bands.csv are restarted.
3. The planted test is re-run under the amended estimator before the
   measurement restarts, with its frozen criteria unchanged.
Sample, masks, estimators, controls, anomaly rules, gates and deliverables
are otherwise unchanged. BADQ thresholds (frac_base<0.20 or kept
blocks<100) are unchanged.
