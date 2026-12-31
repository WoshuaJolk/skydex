"""Correction of 2026-12-31: detections without a DR4 orbit, acceleration or multiple-motion solution, looked up in DR4's other
non-single-star tables (bulk parquet files; about 450 MB, one request at a time). Writes nss_other_tables.csv.
Usage (in the attachments folder): python code/diag/nss_bulk.py      needs pyarrow"""
import bisect
import csv
import io
import re
import sys
import time
import urllib.parse
import urllib.request

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

LIST, DATA, UA = "https://gaia-dr4.eu-1.cdn77-storage.com/", "https://cdn.gea.esac.esa.int/", {"User-Agent": "skydex-analysis"}


def rd(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def get(u):
    for a in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read()
        except OSError as e:
            print("retry", u[-50:], repr(e)[:100])
            time.sleep(10 * 2 ** a)
    sys.exit("three failures: stop")


def files(tab):
    out, tok = [], None
    while True:
        q = {"list-type": "2", "prefix": f"Gaia/gdr4/Non-single_stars/{tab}/data/"}
        if tok:
            q["continuation-token"] = tok
        x = get(LIST + "?" + urllib.parse.urlencode(q)).decode()
        out += re.findall(r"<Key>([^<]+\.parquet)</Key>", x)
        m = re.search(r"<NextContinuationToken>([^<]+)<", x)
        if not m:
            return out
        tok = m[1]
        time.sleep(1)


def region(i):  # base HEALPix pixel as one hex digit, then one base-4 digit per level (the folder names cut this short)
    p = i >> 35
    return "0123456789AB"[p >> 24] + "".join(str((p >> (22 - 2 * k)) & 3) for k in range(12))


mult = {r["source_id"] for r in rd("nss_multiple_orbits.csv")}
name = {int(r["source_id"]): " ".join(r["name"].split()) for r in rd("detections.csv") if not r["nss_types"] and r["source_id"] not in mult}
ids, regs, rows = pa.array(list(name), pa.int64()), sorted(map(region, name)), []
for tab in ("NssAccelerationAstroSupp", "NssNonLinearSpectro", "NssVimFl", "NssResolvedPair", "NssResolvedPairSupp"):
    for k in files(tab):
        r = re.search(r"region=([0-9A-B]+)", k)[1]
        j = bisect.bisect_left(regs, r)
        if j == len(regs) or not regs[j].startswith(r):
            continue
        t = pq.read_table(io.BytesIO(get(DATA + urllib.parse.quote(k, safe="/="))))
        for c in ("source_id", "source_id_secondary"):
            if c in t.column_names:
                for x in t.filter(pc.is_in(t[c].cast(pa.int64()), value_set=ids)).to_pylist():
                    sep = x.get("separation")
                    rows.append(dict(source_id=int(x[c]), name=name[int(x[c])], table=tab, solution_type=x["solution_type"],
                                     separation_arcsec=f"{float(sep) / 1000:.2f}" if sep is not None else ""))
        time.sleep(0.2)
rows.sort(key=lambda r: (r["table"], r["name"], r["separation_arcsec"]))
with open("nss_other_tables.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(len(rows), "rows,", len({r["source_id"] for r in rows}), "stars")
