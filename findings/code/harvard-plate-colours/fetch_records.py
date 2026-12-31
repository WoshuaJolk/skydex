"""Step 1a. Download what the records say about every Harvard plate.

Source: GAVO Data Center, table dasch.plates (a mirror of Harvard's plate
database), read through its public TAP service in slices by plate series.
Every reply is kept in cache/records/ and never asked for twice.
"""
import csv, io, sys, time
from pathlib import Path
import requests

HERE = Path(__file__).resolve().parent
OUT = HERE / "cache" / "records"
TAP = "https://dc.g-vo.org/tap/sync"
UA = {"User-Agent": "skydex-plate-audit/0.1 (python-requests)"}
COLS = ("dasch_id, plate_class, plate_comment, s_ra, s_dec, s_fov, t_min, "
        "t_exptime, instrument_name, facility_name")
# Slice edges on the plate ID (series letters first), chosen to keep each reply small.
EDGES = ["a", "ab", "ac", "ac2", "ac4", "ad", "ai", "ai3", "aj", "am", "an", "b", "b3", "b6", "ba",
         "bi", "bj", "c", "d", "e", "f", "fa", "fb", "g", "h", "i", "i2", "i4", "i6", "ia", "j", "k",
         "kb", "l", "m", "mb", "mc", "mc2", "md", "me", "mf", "mf2", "mg", "n", "p", "q", "r", "rb",
         "rc", "rh", "ri", "s", "t", "x", "y", "zzzz"]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    s = requests.Session(); s.headers.update(UA)
    total = 0
    for lo, hi in zip(EDGES[:-1], EDGES[1:]):
        f = OUT / f"{lo}__{hi}.csv"
        if not f.exists():
            q = f"SELECT {COLS} FROM dasch.plates WHERE dasch_id >= '{lo}' AND dasch_id < '{hi}'"
            for attempt in range(4):
                r = s.get(TAP, params=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", MAXREC=400000, QUERY=q), timeout=100)
                if r.ok and r.text.startswith("dasch_id"):
                    break
                print("retry", lo, r.status_code, r.text[:150].replace("\n", " "), flush=True)
                time.sleep(60 * (attempt + 1))
            else:
                sys.exit(f"gave up on slice {lo}")
            f.write_text(r.text, encoding="utf-8", newline="\n")
            time.sleep(1)
        n = sum(1 for _ in csv.reader(io.StringIO(f.read_text(encoding="utf-8")))) - 1
        total += n
        print(lo, hi, n, total, flush=True)


if __name__ == "__main__":
    main()
