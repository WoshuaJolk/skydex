"""Shared helpers: read the records table and the downloaded exposure lists."""
import csv, gzip, io, json, re
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE, DERIVED = HERE / "cache", HERE / "derived"
if not DERIVED.is_dir(): DERIVED = HERE          # on Skydex the tables sit beside the scripts
RECORDS, EXPS = CACHE / "records", CACHE / "exposures"
UA = {"User-Agent": "skydex-plate-audit/0.1 (python-requests)"}
API = "https://api.starglass.cfa.harvard.edu/public"


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def split_id(pid):
    """'mc00796' -> ('mc', 796)"""
    m = re.match(r"([a-z]+)(\d+)", pid)
    return (m.group(1), int(m.group(2))) if m else (pid, -1)


def mjd_day(t):
    """MJD -> 'YYYY-MM-DD' ('' if unknown)."""
    t = num(t)
    return (date(1858, 11, 17) + timedelta(days=int(t))).isoformat() if t == t else ""


def read_records():
    """plate id -> what the plate database says (GAVO mirror, step 1a)."""
    rec = {}
    for f in sorted(RECORDS.glob("*.csv")):
        for r in csv.DictReader(io.StringIO(f.read_text(encoding="utf-8"))):
            rec.setdefault(r["dasch_id"], r)
    return rec


def exposure_rows(path):
    """Rows of one saved exposure-list reply (.json or .json.gz)."""
    raw = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
    return csv.DictReader(io.StringIO("\n".join(json.loads(raw))))


def row_plate(r):
    return f"{r['series']}{int(r['platenum']):05d}"
