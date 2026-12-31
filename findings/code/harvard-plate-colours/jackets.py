"""Step 4 (check 3). Read a random mix of plate jackets without knowing which ones were flagged.

  python jackets.py draw    draw the sample, download small jacket photos, tile them in random order
  python jackets.py score   after derived/jacket_reading.csv is written: open the key and compare

The key (derived/jacket_key.csv) is written by `draw` and must not be opened before the reading is
saved. The photos belong to Harvard and stay out of git; only what they say is committed.
"""
import csv, gzip, random, sys, time
from concurrent.futures import ThreadPoolExecutor
import requests
from PIL import Image, ImageDraw, ImageFont
from plates import *
from rules import *

SEED, N_A, N_B, N_C, PER_SHEET = 20261231, 80, 40, 40, 12
J = HERE / "jackets"


def lookup(ids):
    """Plate records from Starglass, 20 at a time. Returns id -> data (missing = lookup failed)."""
    got = {}
    for i in range(0, len(ids), 20):
        for attempt in range(4):
            r = requests.get(f"{API}/plates", params={"ids": ",".join(ids[i:i + 20])}, headers=UA, timeout=90)
            if r.ok: break
            time.sleep(20 * (attempt + 1))
        else:
            raise SystemExit(f"lookup failed at {ids[i]}: HTTP {r.status_code}")
        for p, v in r.json()["results"].items():
            if v.get("status") == 200: got[p] = v["data"]
    return got


def thumb(d):
    t = [x for x in (d or {}).get("jacket_thumbnail") or [] if x.get("url")]
    return t[0]["url"] if t else None


def save(p, url):
    f = J / f"{p}.jpg"
    if not f.exists():
        b = requests.get(url, headers=UA, timeout=90); b.raise_for_status(); f.write_bytes(b.content)
    return f


def take(pool, n):
    """First n plates of an already shuffled pool that have a jacket photo."""
    out, i = [], 0
    while len(out) < n and i < len(pool):
        batch = pool[i:i + 40]; i += 40; d = lookup(batch)
        out += [(p, thumb(d.get(p))) for p in batch if thumb(d.get(p))]
    return out[:n], i


def tiles(items, stem, per=PER_SHEET, cols=3, w=640):
    font = ImageFont.truetype("arial.ttf", 24); n = 0
    for s in range(0, len(items), per):
        part = items[s:s + per]; ims = []
        for tile, p in part:
            im = Image.open(J / f"{p}.jpg").convert("L"); W, H = im.size
            im = im.crop((0, 0, W, int(H * 0.74)))           # the writing sits in the upper part
            ims.append(im.resize((w, int(im.size[1] * w / im.size[0])), Image.LANCZOS))
        h = max(i.size[1] for i in ims); rows = -(-len(ims) // cols)
        S = Image.new("L", (cols * w, rows * (h + 28)), 255); d = ImageDraw.Draw(S)
        for k, ((tile, p), im) in enumerate(zip(part, ims)):
            x, y = (k % cols) * w, (k // cols) * (h + 28)
            d.text((x + 6, y + 1), f"#{tile}", fill=0, font=font); S.paste(im, (x, y + 28))
        n += 1; S.save(J / f"{stem}_{n:02d}.jpg", quality=86)
    return n


def draw():
    J.mkdir(exist_ok=True); rng = random.Random(SEED)
    rows = list(csv.DictReader(gzip.open(DERIVED / "plates.csv.gz", "rt", encoding="utf-8")))
    rows = [r for r in rows if r["practice"] == "0"]
    pick = {}
    for c, n in (("A", N_A), ("B", N_B), ("C", N_C)):
        pool = sorted(r["plate"] for r in rows if r["claim"] == c); rng.shuffle(pool)
        pick[c], tried = take(pool, n); print("claim", c, "drawn", len(pick[c]), "after trying", min(tried, len(pool)), "of", len(pool))
    # partner: nearest-numbered plate of the same camera that is filed blue and measures blue
    blue = {}
    for r in rows:
        if r["filed"] == "blue" and r["measured"] == "blue": blue.setdefault(r["camera"], []).append((int(r["number"]), r["plate"]))
    cand = {}
    for p, _ in pick["A"]:
        s, n = split_id(p); cand[p] = [q for _, q in sorted((abs(m - n), q) for m, q in blue.get(s, []))[:8]]
    info = lookup(sorted({q for v in cand.values() for q in v})); used, pairs = set(), []
    for p, _ in pick["A"]:
        q = next((q for q in cand[p] if q not in used and thumb(info.get(q))), None)
        if q: used.add(q); pairs.append((q, thumb(info[q]), p))
    print("partners found", len(pairs))
    items = [(p, u, "A", "") for p, u in pick["A"]] + [(q, u, "partner", p) for q, u, p in pairs] + [(p, u, c, "") for c in "BC" for p, u in pick[c]]
    with ThreadPoolExecutor(6) as ex: list(ex.map(lambda x: save(x[0], x[1]), items))
    rng.shuffle(items)
    with open(DERIVED / "jacket_key.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["tile", "plate", "group", "partner_of"]); w.writerows([k + 1, p, g, o] for k, (p, _, g, o) in enumerate(items))
    print("sheets", tiles([(k + 1, x[0]) for k, x in enumerate(items)], "blind"))


def score():
    """Compare the blind reading with the key, using the pass marks fixed in PLAN.md.

    jacket_reading.csv: tile, class_written, colour_words, says
    says = 'not blue' (L1, L2, yellow, red, a colour filter or screen, or an Iso, Ortho, Pan or
    erythrosin-bathed plate; a wire screen does not count), 'silent' (nothing about colour),
    'blue' (says so in words) or 'unreadable'.
    """
    key = {r["tile"]: r for r in csv.DictReader(open(DERIVED / "jacket_key.csv", encoding="utf-8"))}
    read = {r["tile"]: r for r in csv.DictReader(open(DERIVED / "jacket_reading.csv", encoding="utf-8"))}
    assert set(read) == set(key), f"unread tiles: {sorted(set(key) - set(read), key=int)[:10]}"
    from collections import Counter
    tab = {g: Counter(read[t]["says"] for t, k in key.items() if k["group"] == g) for g in ("A", "partner", "B", "C")}
    for g, c in tab.items():
        n = sum(v for k, v in c.items() if k != "unreadable"); print(f"{g:8s} {dict(c)}   says not blue: {c['not blue']}/{n} = {c['not blue'] / max(n, 1):.0%}")
    a = tab["A"]; b = tab["partner"]; fa = a["not blue"] / (sum(a.values()) - a["unreadable"]); fb = b["not blue"] / (sum(b.values()) - b["unreadable"])
    print("PASS" if fa >= 0.60 and fb <= 0.05 else "FAIL", f"(needs flagged >= 60%: {fa:.0%}; partners <= 5%: {fb:.0%})")


if __name__ == "__main__":
    {"draw": draw, "score": score}[sys.argv[1]]()
