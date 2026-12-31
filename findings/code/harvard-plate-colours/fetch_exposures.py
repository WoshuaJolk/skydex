"""Step 2. Download DASCH's measured colour terms for the whole sky, position by position.

Asks the public DASCH DR7 exposure list for every position in derived/fields.csv and keeps
the rows that carry a colour term. DASCH's own guidance for heavy users is to raise the
request rate until the server answers 429 and then back off. WORKERS requests run at once and any
refusal makes all of them wait. A failed request is logged as failed, never as "no plates", and
is tried again on the next run.
"""
import csv, gzip, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
import requests
from plates import *

KEEP = ["series", "platenum", "scannum", "mosnum", "expnum", "solnum", "expdate", "exptime", "ra", "dec",
        "wcssource", "centerdist", "edgedist", "limMagApass", "limMagAtlas", "medianColortermApass", "medianColortermAtlas"]
WORKERS = 24
lock, pause_until = threading.Lock(), 0.0


def get(field):
    global pause_until
    k, ra, dec = field["field"], float(field["ra_deg"]), float(field["dec_deg"])
    out = EXPS / f"f{int(k):04d}.csv.gz"
    if out.exists(): return k, "cached", 0, 0
    why = ""
    for attempt in range(4):
        wait = pause_until - time.time()
        if wait > 0: time.sleep(wait)
        try:
            r = requests.post(f"{API}/dasch/dr7/queryexps", json={"ra_deg": ra, "dec_deg": dec}, headers=UA, timeout=100)
        except requests.RequestException as e:
            why = type(e).__name__; time.sleep(15 * (attempt + 1)); continue
        if r.status_code == 429 or r.status_code >= 500:
            why = f"HTTP {r.status_code}"
            with lock: pause_until = max(pause_until, time.time() + 60 * 2 ** attempt * (1 if r.status_code == 429 else 0.25))
            continue
        if not r.ok: return k, f"HTTP {r.status_code} {r.text[:80]}", 0, 0
        lines = r.json(); rows = list(csv.DictReader(lines))
        if not lines or not lines[0].startswith("series,"): return k, "unexpected reply", 0, 0
        good = [x for x in rows if x["medianColortermApass"] or x["medianColortermAtlas"]]
        buf = io.StringIO(); w = csv.DictWriter(buf, KEEP, extrasaction="ignore", lineterminator="\n"); w.writeheader(); w.writerows(good)
        tmp = out.with_suffix(".tmp"); tmp.write_bytes(gzip.compress(buf.getvalue().encode())); tmp.replace(out)
        return k, "ok", len(rows), len(good)
    return k, f"FAILED {why}", 0, 0


def main():
    EXPS.mkdir(parents=True, exist_ok=True); practice = CACHE / "practice_crab.json"
    if not practice.exists():                                        # the one field the rules were chosen on
        r = requests.post(f"{API}/dasch/dr7/queryexps", json={"ra_deg": 83.6, "dec_deg": 22.0}, headers=UA, timeout=100); r.raise_for_status(); practice.write_text(r.text, encoding="utf-8")
    fields = list(csv.DictReader(open(DERIVED / "fields.csv", encoding="utf-8")))
    if len(sys.argv) > 1: fields = fields[:int(sys.argv[1])]
    t0, bad, done = time.time(), [], 0
    with ThreadPoolExecutor(WORKERS) as ex:
        for k, status, n, good in ex.map(get, fields):
            done += 1
            if status not in ("ok", "cached"): bad.append(k); print("field", k, status, flush=True)
            if done % 50 == 0 or done == len(fields):
                print(f"{done}/{len(fields)} positions, {len(bad)} failed, {(time.time()-t0)/60:.1f} min; last reply {n} rows, {good} with a colour", flush=True)
    print("FINISHED; failed positions:", bad or "none", flush=True)


if __name__ == "__main__":
    main()
