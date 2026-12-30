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

C = load_csv("gaia_dr4_distant_d6_candidates.csv", "4b8628754ecd95080cf8e0cc98146d692f56cd09a3fe3ed9616d4c0bcb1a74f9")
F = load_csv("gaia_dr4_d6_hvs_search_funnel.csv", "90895b7af3b75c1a10b23cb34c500836fb772154007352a5c0701ae19fb865dd")

check("exactly 2 new distant D6 candidates", len(C) == 2 and [r["candidate_id"] for r in C] == ["D6-Cand1", "D6-Cand2"])
check("both G ~ 20.3 and PM in [25, 80)", all(20.0 <= float(r["g_mag"]) <= 20.5 and 25.0 <= float(r["pm_mas_yr"]) < 80.0 for r in C))
check("both > 5 sigma above WD track", all(float(r["wd_track_sigma_above"]) > 5.0 for r in C))
check("both candidates present in page table", all(r["gaia_dr4_source_id"] in TEXT for r in C))
fmap = {(r["arm"], r["stage"]): int(r["count"]) for r in F}
check("funnel totals match 2,000,033,276 and 84,325,724", fmap[("distant_d6_mu_25_80", "total_gaia_dr4_sources")] == 2000033276 and fmap[("hot_oba_6d_hvs", "total_gaia_dr4_6d_rvs")] == 84325724)
check("zero new mu>=80 and hot 6D HVS", fmap[("high_pm_d6_mu_ge_80", "new_mu_ge_80_survivors")] == 0 and fmap[("hot_oba_6d_hvs", "new_frozen_6d_hvs")] == 0)
finish("Calibration gates (3/3 controls, 188/200 clones, 22/22 traps, 998/1,000 impostors) and multi-decade cutout QA.")
