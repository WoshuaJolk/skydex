#!/usr/bin/env python3
"""Check the numbers, plotted points, and table rows on this page against the released CSV table(s).
Standard library only, no network."""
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


def table(name, sha256):
    data = (HERE / name).read_bytes()
    check(f"{name} matches the released file", hashlib.sha256(data).hexdigest() == sha256)
    return list(csv.DictReader(data.decode("utf-8").splitlines()))


def col(rows, name):
    return [float(x[name]) for x in rows if x[name] != ""]


def plotted(label):
    block = re.search(r'- label: "' + re.escape(label) + r'"\n(.*?)(?=\n    - label:|\nreproduce:)', TEXT, re.S)
    lines = block[1].splitlines() if block else []
    return [[float(x) for x in line.strip()[3:-1].split(",")] for line in lines if line.strip().startswith("- [")]


def page_rows(first_cell):
    rows = [[c.strip() for c in line.split("|")[1:-1]] for line in TEXT.splitlines() if line.startswith("|")]
    return [c for c in rows if c and re.fullmatch(first_cell, c[0])]


def finish(not_tested):
    batch = re.search(r"^batch_count: (\d+)", TEXT, re.M)
    print(f"      page lists batch_count {batch[1]}")
    check("page has no issue links or file-system paths", not re.search(r"(?<![\w&/])#\d+\b|(?<![\w.:/])/(?:[a-z_]+/){2,}", TEXT))
    pending = sorted(set(re.findall(r"\[[A-Z_]+_PENDING\]", TEXT)))
    if pending:
        print("NOTE  still to be filled in before publication:", ", ".join(pending))
    print("Quoted from the note, not recomputable from the table:", not_tested)
    print(f"{sum(OK)}/{len(OK)} checks passed")
    raise SystemExit(0 if all(OK) else 1)


NV = table("gaia_dr4_novel_two_body_dark_companions.csv", "4a9f9e77effea81118f42a9994a2157ef98709a1eeb532aa7de9ad4d1c87ccae")
AC = table("gaia_dr4_novel_wide_accel_candidates.csv", "fa52f3ecf48cf4645ee9dc277a7b8f753eeadfb926d7df657b5e0057231f208d")
hc = [r for r in NV if r["classification"] == "high_confidence"]
ca = [r for r in NV if r["classification"] != "high_confidence"]
check("7 unannounced candidates: 3 two-body (1 HC, 2 RV) + 4 wide-accel", (len(NV), len(hc), len(ca), len(AC)) == (3, 1, 2, 4))
check("3 two-body IDs match the surviving unannounced cohort", [r["gaia_dr4_source_id"] for r in NV] == ["6388944520600431744", "537489322871170304", "1293857493467063168"])
check("lead two-body P=20.944 d, M2=1.41 Msun, 41 valid RVs, chi2=0.81", (hc[0]["period_d"], hc[0]["m2_msun"], hc[0]["rvs_valid_epochs"], hc[0]["rvs_chi2_red"]) == ("20.944", "1.41", "41", "0.81"))
check("two-body RV-follow-up P 187.701 to 1000.202 d and M2 1.61 to 1.70 Msun", (min(col(ca, "period_d")), max(col(ca, "period_d")), min(col(ca, "m2_msun")), max(col(ca, "m2_msun"))) == (187.701, 1000.202, 1.61, 1.70))
check("wide-accel P_est 19.49 to 25.00 yr and M2_min_2d 2.62 to 5.50 Msun", (min(col(AC, "p_est_yr")), max(col(AC, "p_est_yr")), min(col(AC, "m2_min_2d_msun")), max(col(AC, "m2_min_2d_msun"))) == (19.49, 25.00, 2.62, 5.50))
check("all 4 wide-accel PM cos >= 0.952", min(col(AC, "pm_cos_dr4_dr3")) == 0.952)
check("plotted points: Two-body high-confidence candidate (1)", plotted("Two-body high-confidence candidate (1)") == [[float(r["period_d"]), float(r["m2_msun"]), float(r["m2_err_msun"])] for r in hc])
check("plotted points: Two-body RV-follow-up NS candidates (2)", plotted("Two-body RV-follow-up NS candidates (2)") == [[float(r["period_d"]), float(r["m2_msun"]), float(r["m2_err_msun"])] for r in ca])
check("plotted points: Wide-orbit acceleration exploratory candidates (4)", plotted("Wide-orbit acceleration exploratory candidates (4)") == [[float(r["p_est_days"]), float(r["m2_min_2d_msun"])] for r in AC])
want_tb = [[r["gaia_dr4_source_id"], r["classification"], r["solution_type"], r["period_d"], r["eccentricity"], r["m1_msun"], f"{r['m2_msun']} ± {r['m2_err_msun']}", r["rvs_snr_med"], r["rvs_valid_epochs"]] for r in NV]
want_ac = [[r["gaia_dr4_source_id"], r["phot_g_mag"], r["distance_pc"], r["m1_msun"], r["a_perp_au_yr2"], r["p_est_yr"], r["m2_min_2d_msun"], r["pm_cos_dr4_dr3"]] for r in AC]
all_tbl = page_rows(r"\d{16,19}")
check("both markdown tables match the 3 two-body + 4 wide-accel CSV rows", all_tbl == want_tb + want_ac)
finish("5,938,714 two-body orbits, 3,365,947 accelerators, 69/69 3D-jerk null, 5 excluded impostors, 11 prior postings credited in Zenodo, and live 2026-12-29 SIMBAD check.")
