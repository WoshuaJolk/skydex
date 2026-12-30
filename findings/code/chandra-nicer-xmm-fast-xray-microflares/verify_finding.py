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

X = load_csv("xmm_2023_2025_triple_camera_flares.csv", "af657c59c5c2b45ac86014d62b72e5308a7c054af58f3f0eaeed215dbf32132a")
N = load_csv("nicer_33p95ms_microburst_rate_limits.csv", "9275fa02d47f48dbe74d4d066506ef1ef45c13255d32d1ca7d27cfb783400c35")
L = load_csv("xmm_extragalactic_fxt_rate_limits.csv", "49801c0f652fc04aec79eda9e3c43ab0bfbfda5d992c6bf6a6536d6b4233e532")

check("8 XMM flares tabulated", len(X) == 8, len(X))
check("all XMM flares in 2023-2025", all("2023" <= r["obs_date_utc"][:4] <= "2025" for r in X))
check("8 NICER rows with pooled 33.946 Ms and < 0.0086", len(N) == 8 and any(r["target_class"] == "Pooled_All_Classes" and float(r["combined_live_ms"]) == 33.946 and float(r["rate95_50ms_ge60ph_day"]) == 0.0086 for r in N))
check("6 XMM extragalactic limit bins, 0 observed FXTs, range 51.4-56.7", len(L) == 6 and all(int(r["observed_fxts"]) == 0 for r in L) and min(float(r["rate95_deg2_yr"]) for r in L) == 51.4 and max(float(r["rate95_deg2_yr"]) for r in L) == 56.7)
check("all 8 XMM flare IDs appear in page table", all(f"| {r['flare_id']} |" in TEXT for r in X))
finish("Chandra 910.8 ks localization, 120 resolved sources, and NICER 27,304 inline null slides.")
