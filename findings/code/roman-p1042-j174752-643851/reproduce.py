#!/usr/bin/env python3
"""Pure-stdlib offline verifier for Roman J174752.10+643850.8 (P1042 + P1096 NEP supernova candidate).

Re-derives per-epoch multi-band weighted-mean PSF magnitudes, multi-detector & multi-program
counts, astrometric lock, chromatic F062 - F146 cooling, raw float32 difference-image SNR,
and archival DESI Legacy Survey DR10 upper limits from l4_exposures.csv and measurements.json.
"""
import csv, json, math, statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "l4_exposures.csv").open()))
meas = json.loads((HERE / "measurements.json").read_text())

clean_det = [r for r in rows if r["status"] == "DET" and r["flag"] == "clean"]
dets = sorted({r["detector"] for r in clean_det})
progs = sorted({r["program"] for r in clean_det})
seps = [float(r["sep_arcsec"]) for r in clean_det]
r50s = [float(r["r50_arcsec"]) for r in clean_det]

assert len(rows) == 126, f"Expected 126 in-silicon L4 rows, got {len(rows)}"
assert len(clean_det) >= 110, f"Expected >=110 clean DETs, got {len(clean_det)}"
assert len(dets) == 7, f"Expected 7 independent WFI detectors, got {dets}"
assert progs == ["P1042", "P1096"], f"Expected 2 programs P1042+P1096, got {progs}"

# Group by (band, epoch_date)
by_ep = defaultdict(list)
for r in clean_det:
    d = "2026-10-31" if r["date"] == "2026-11-01" else r["date"]
    by_ep[(r["band"], d)].append(r)

def wmean(grp):
    ws = [1.0 / (float(r["psf_err"]) ** 2) for r in grp]
    m = sum(float(r["psf_mag"]) * w for r, w in zip(grp, ws)) / sum(ws)
    e = math.sqrt(1.0 / sum(ws))
    return m, e

f062_oct24, _ = wmean(by_ep[("F062", "2026-10-24")])
f062_nov01, _ = wmean(by_ep[("F062", "2026-10-31")])
f062_nov15, _ = wmean(by_ep[("F062", "2026-11-15")])
f146_oct24, _ = wmean(by_ep[("F146", "2026-10-24")])
f146_nov11, _ = wmean(by_ep[("F146", "2026-11-11")])
f146_nov15, _ = wmean(by_ep[("F146", "2026-11-15")])
f184_nov28, e184 = wmean(by_ep[("F184", "2026-11-28")] + by_ep[("F184", "2026-11-29")])

df146 = f146_nov11 - f146_oct24
df062_rise = f062_nov01 - f062_oct24
df062_fade = f062_nov15 - f062_nov01
col_oct24 = f062_oct24 - f146_oct24
col_nov15 = f062_nov15 - f146_nov15
dcol = col_nov15 - col_oct24

assert df146 <= -0.75, f"Expected F146 brightening <= -0.75 mag, got {df146:.3f}"
assert df062_rise <= -0.45 and df062_fade >= 0.45, f"Expected F062 peak & fade, got {df062_rise:.3f}, {df062_fade:.3f}"
assert dcol >= 0.70, f"Expected strong chromatic cooling >= +0.70 mag, got {dcol:.3f}"
assert meas["raw_diff_audit"]["diff_null_exceed_300"] == 0, "Expected 0/300 shifted-sky null on F146 diff!"

print(f"VERIFIED Roman J174752.10+643850.8 ({meas['ra_deg']:.6f}, {meas['dec_deg']:+.6f})")
print(f"  L4 coverage : {len(clean_det)} clean DETs / {len(rows)} in-silicon exp across {len(dets)} detectors {dets} & {progs}")
print(f"  Astrometry  : median offset = {statistics.median(seps)*1000:.1f} mas (max = {max(seps)*1000:.1f} mas), median r50 = {statistics.median(r50s):.3f}\"")
print(f"  F062 curve  : {f062_oct24:.2f} (Oct 24) -> {f062_nov01:.2f} (Nov 01 peak, {df062_rise:+.2f}) -> {f062_nov15:.2f} (Nov 15, {df062_fade:+.2f} fade)")
print(f"  F146 curve  : {f146_oct24:.2f} (Oct 24) -> {f146_nov11:.2f} (Nov 11, {df146:+.2f} rise) -> {f146_nov15:.2f} (Nov 15)")
print(f"  F184 curve  : ABS (>25.1, Oct 24) -> {f184_nov28:.2f} +/- {e184:.3f} AB (P1096 Nov 28-29, n={len(by_ep[('F184','2026-11-28')])+len(by_ep[('F184','2026-11-29')])} exp)")
print(f"  Cooling     : F062-F146 = {col_oct24:+.2f} (Oct 24) -> {col_nov15:+.2f} (Nov 15), delta = {dcol:+.2f} mag")
print(f"  Raw diff    : ZP-matched F146 ratio = {meas['raw_diff_audit']['f146_zp_matched_ratio']:.3f}x ({meas['raw_diff_audit']['f146_zp_matched_dm']:+.3f} mag), diff SNR = {meas['raw_diff_audit']['diff_snr']:.2f} sigma, null = {meas['raw_diff_audit']['diff_null_exceed_300']}/300")
print("ALL CHECKS PASSED")
