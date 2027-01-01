# Checks every magnitude in plates.csv against the public DASCH DR7 service (standard library and curl).
# HL Del's readings are often filed under a neighbouring catalogue star, so every catalogue entry within
# 50 arcsec is read, and the brightest reading that lies within 20 arcsec of HL Del on the quoted plate is used.
import csv, json, math, os, subprocess
from concurrent.futures import ThreadPoolExecutor
RA, DEC = 307.3412569, 18.1570854
API = "https://api.starglass.cfa.harvard.edu/public/dasch/dr7/"
def post(name, body):
    r = subprocess.run(["curl", "-s", "-m", "90", "-X", "POST", API + name, "-H", "content-type: application/json", "-d", json.dumps(body)], capture_output=True, text=True).stdout
    return list(csv.DictReader(json.loads(r)))
def read(q):
    return post("lightcurve", dict(refcat="apass", ref_number=int(q["ref_number"]), gsc_bin_index=int(q["gsc_bin_index"]))) if int(q["num_matches"] or 0) else []
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "plates.csv"))))
entries = post("querycat", dict(refcat="apass", ra_deg=RA, dec_deg=DEC, radius_arcsec=50))
best = {}
with ThreadPoolExecutor(4) as pool:
    for lc in pool.map(read, entries):
        for r in lc:
            if not r["magcal_magdep"] or not r["ra_deg"]: continue
            m = float(r["magcal_magdep"])
            d = math.hypot((float(r["ra_deg"]) - RA) * math.cos(math.radians(DEC)), float(r["dec_deg"]) - DEC) * 3600
            k = r["series"] + r["plate_number"].zfill(5)
            if 0 < m < 30 and d < 20 and m < best.get(k, (99, 0))[0]: best[k] = (m, d)
bad = 0
for r in rows:
    if r["magnitude"]:
        m, d = best.get(r["plate"], (float("nan"), 0)); ok = abs(m - float(r["magnitude"])) < 0.06; bad += not ok
        print(r["date"], r["plate"], r["magnitude"], "service %.2f at %.0f arcsec" % (m, d), "ok" if ok else "DIFFERS")
print("rows that differ:", bad)
