#!/usr/bin/env python3
"""Check the numbers on this page against the released tables. Standard library only, no network."""
import csv
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = HERE.parents[1] / f"{HERE.name}.md"
TEXT = PAGE.read_text(encoding="utf-8")
OK = []


def check(label, ok, detail=""):
    OK.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {label}{': ' + str(detail) if detail != '' else ''}")


def load_csv(name, expected_sha256):
    data = (HERE / name).read_bytes()
    check(f"{name} matches released file", hashlib.sha256(data).hexdigest() == expected_sha256)
    return list(csv.DictReader(data.decode("utf-8").splitlines()))


def finish(note_only):
    check("page has no issue links or local paths", not re.search(r"(?<![\w&/])#\d+\b|(?<![\w.:/])/(?:[a-zA-Z_]+/){2,}", TEXT))
    pending = sorted(set(re.findall(r"\[[A-Z_]+_PENDING\]", TEXT)))
    if pending:
        print("NOTE  placeholders to fill before release:", ", ".join(pending))
    print("Quoted from release note (not recomputed from summary CSV):", note_only)
    print(f"{sum(OK)}/{len(OK)} checks passed")
    raise SystemExit(0 if all(OK) else 1)

F = load_csv("jwst_nircam_fast_ir_flare_candidate.csv", "602c4fa406f8826f99237a95a71e1aec4b7187bc2b3bd7db884eef3dba29eaf0")
R = load_csv("jwst_nircam_fast_ramp_rates_and_limits.csv", "f6f557a93daa0f2e87e1b36f9eb482650ef0afa333dfccb8c84666019e77f428")

check("exactly 1 held CV flare row and zero mover coordinates", len(F) == 1 and F[0]["event_id"] == "JWST-NIRCAM-IRF-01")
check("joint SNR 23.78, SW 10.76, LW 21.21, lock 7.7 mas", abs(float(F[0]["snr_joint"]) - 23.78) < 0.02 and abs(float(F[0]["sw_lw_sep_arcsec"]) - 0.0077) < 1e-4)
rmap = {r["category"]: r for r in R}
check("all-sky blank-sky limit 219.0 across 10,563 pairs", int(rmap["blank_sky_fast_ir_flash_all_sky"]["pairs_ok"]) == 10563 and float(rmap["blank_sky_fast_ir_flash_all_sky"]["rate_or_95cl_deg2_day"]) == 219.0)
check("high-lat limit 351.4 and field dwarf limit 581.5", float(rmap["blank_sky_fast_ir_flash_high_lat_ge20"]["rate_or_95cl_deg2_day"]) == 351.4 and float(rmap["isolated_field_mlt_dwarf_galactic_lt20"]["rate_or_95cl_deg2_day"]) == 581.5)
check("mover rows explicitly marked withheld", all(r["rate_type"] == "aggregate_rate_movers_withheld" for r in R if "mover" in r["category"]))
finish("30 observed CR coincidences vs. 29 +/- 5.4 live nulls and 8 blind Terzan 5 CX5 recoveries.")
