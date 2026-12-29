"""Do the image files served by the archive carry the times of the list? Reads the headers of the images kept by trail_times.py and quick_v_images.py,
and fetches one tiny image for each corrected photograph that isn't among them. Run last."""
import csv, glob, math, os, time, urllib.parse, urllib.request
from plates import *

VERSION = {"Pal-QV": "quickv", "SERC-J": "phase2_gsc1", "SERC-EJ": "phase2_gsc1", "SERC-QV": "phase2_gsc1", "SERC-I": "poss2ukstu_ir", "SERC-ER": "poss2ukstu_red", "AAO-SES": "poss2ukstu_red", "AAO-GR": "poss2ukstu_red", "SERC-SR": "poss2ukstu_red", "POSSII-N": "poss2ukstu_ir"}
KEPT = os.path.join(DATA, "headers"); os.makedirs(KEPT, exist_ok=True); files = {}
for d in ("trails", "quick_v"):
    for f in glob.glob(os.path.join(DATA, d, "*.fits")):
        if os.path.getsize(f): files.setdefault(os.path.basename(f).split("_")[0], []).append(f)


def card(b, plate):
    c = {b[i:i + 8].decode("ascii", "replace").strip(): b[i + 10:i + 80].decode("ascii", "replace").split(" /")[0].strip().strip("'").strip() for i in range(0, min(len(b), 28800), 80)}
    return c.get("DATE-OBS", "") if c.get("PLATEID") == plate else ""


def fetch(r):
    f = os.path.join(KEPT, r["plateID"] + ".txt")
    if os.path.exists(f): return open(f).read()
    got = ""
    for dx, dy in ((0, 0), (1.5, 0), (-1.5, 0), (0, 1.5), (0, -1.5)):  # neighbouring photographs overlap: try five places for the right one
        q = dict(v=VERSION[r["Survey"]], r=f"{r['ra'] + dx / math.cos(math.radians(r['dec'])):.5f}", d=f"{r['dec'] + dy:.5f}", e="J2000", h=1, w=1, f="fits")
        for k in range(5):
            try:
                with urllib.request.urlopen("https://archive.stsci.edu/cgi-bin/dss_search?" + urllib.parse.urlencode(q), timeout=90) as h: b = h.read(); break
            except OSError: time.sleep(5 * (k + 1))
        else: raise SystemExit("no answer from the image server, try again later")
        time.sleep(0.5); got = card(b, r["plateID"]) if b.startswith(b"SIMPLE") else ""
        if got: break
    open(f, "w").write(got); return got


corrected = {(c["survey"], c["plate_label"]) for c in csv.DictReader(open(os.path.join(HERE, "corrections.csv"), newline=""))}; out = []
for r in stsci():
    k = (r["Survey"], r["plateLabel"])
    if k[0] not in VERSION: continue
    got = next((g for f in files.get(r["plateID"], []) for g in [card(open(f, "rb").read(28800), r["plateID"])] if g), "")
    if not got and k in corrected: got = fetch(r)
    if got or k in corrected: out.append(dict(survey=k[0], plate_label=k[1], plate_id=r["plateID"], corrected_here="yes" if k in corrected else "no", listed_UT=r["listed"][:16], image_header=got, read_on="2026-12-28"))
with open(os.path.join(HERE, "image_headers.csv"), "w", newline="") as f: w = csv.DictWriter(f, out[0].keys()); w.writeheader(); w.writerows(out)
for c in ("yes", "no"): x = [o for o in out if o["corrected_here"] == c and o["image_header"]]; print("corrected here:", c, "| headers read:", len(x), "| same time as in the list:", sum(o["image_header"][:16] == o["listed_UT"] for o in x))
for o in out:
    if o["image_header"] and o["image_header"][:16] != o["listed_UT"]: print(o)
