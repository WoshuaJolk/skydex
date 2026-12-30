#!/usr/bin/env python3
"""Check the numbers, plotted points, and table rows on this page against the released CSV table(s).
Standard library only, no network."""
import csv
import hashlib
import re
from collections import Counter
from pathlib import Path
from statistics import median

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


EV = table("fermi_gbm_untriggered_grbs.csv", "8a0801cc98ce459c3e31e6729b2b893792f8108c0edf88ce237281ae6fd9a5c4")
RT = table("fermi_gbm_3yr_rates_and_limits.csv", "89a76c18612e1164246d5a99ccd877868b5fe644660b8b638fbf550a23fc583e")
hc = [r for r in EV if r["classification"] == "high_confidence"]
ca = [r for r in EV if r["classification"] == "candidate"]
short = [r for r in EV if float(r["duration_s"]) <= 2.0]
check("7 untriggered GRBs: 5 high-confidence, 2 candidates", (len(EV), len(hc), len(ca)) == (7, 5, 2))
check("2 classical short GRBs at 0.38 s", len(short) == 2 and all(r["duration_s"] == "0.38" for r in short))
check("UGRB-05 has O4b L1+V1 live null", any(r["event_id"] == "UGRB-05" and r["gw_network_status"] == "O4b_L1_V1_live_null" for r in EV))
check("LLR spans 30.12 to 96.03", (min(col(EV, "llr")), max(col(EV, "llr"))) == (30.12, 96.03))
check("MGF 95% CL limit < 3.22 yr^-1", any(r["ul95_per_yr"] == "3.22" for r in RT))
check("plotted points: High-confidence untriggered GRBs (5)", plotted("High-confidence untriggered GRBs (5)") == [[float(r["duration_s"]), float(r["hardness_ratio"])] for r in hc])
check("plotted points: Candidate untriggered GRBs (2)", plotted("Candidate untriggered GRBs (2)") == [[float(r["duration_s"]), float(r["hardness_ratio"])] for r in ca])
want = [[r["event_id"], r["classification"], r["utc_time"], r["ra_deg"], r["dec_deg"], r["r68_deg"], f"{r['llr']} ({r['snr_equiv']}σ)", r["duration_s"], r["hardness_ratio"], r["chi2_dof_14det"]] for r in EV]
check("table of 7 untriggered GRBs", page_rows(r"UGRB-\d\d") == want)
finish("1.3856 trillion photons, 367,984 files, 46,475 GCN Circulars, and calibration gates.")
