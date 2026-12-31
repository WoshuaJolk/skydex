"""Step 6. Read the class line on every flagged plate's envelope, not just the random sample.

  python envelopes.py fetch     list the envelopes, mix in unflagged plates as decoys, download the small photos
  python envelopes.py sheets    find the printed word CLASS on each photo, cut out that line, tile the cuts
  python envelopes.py words STEM [NUMBER ...]   the whole form, for envelopes whose class line carries no colour digit
  python envelopes.py faint STEM [NUMBER ...]   larger and with faint pencil darkened, for envelopes that seemed to say nothing
  python envelopes.py whole STEM [NUMBER ...]   the same envelopes edge to edge, for notes far from the form
  python envelopes.py pack STEM [NUMBER ...]    the other quiet envelopes the same way, with the empty space squeezed out
  python envelopes.py sample STEM               the quiet envelopes of the first blind sample, the same way

The order is shuffled and the sheets show only a running number. derived/envelope_key.csv says which plate
is which and which are decoys. The photos belong to Harvard and stay out of git.
"""
import csv, gzip, random, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from jackets import J, lookup, save, thumb
from plates import *
from rules import *

SEED, DECOY_A, DECOY_C = 20261231, 120, 80
WIDTH = 1504                                   # every photo is brought to this width before searching
# the word CLASS on six generations of printed form: photo, then y1 y2 x1 x2 at its own size
WORDS = [("ac15030", 89, 109, 635, 698), ("x07655", 114, 140, 1050, 1138), ("ir09884", 175, 200, 1006, 1090),
         ("x08383", 100, 118, 619, 666), ("mc39036", 184, 206, 988, 1055), ("ax04697", 162, 184, 979, 1062)]
CELL, COLS, ROWS = (264, 81), 7, 19
FORM, FAINT, WHOLE = (314, 226), (626, 372), (470, 384)


def read_photo(p):
    im = cv2.imread(str(J / f"{p}.jpg"), cv2.IMREAD_GRAYSCALE)
    return cv2.resize(im, (WIDTH, round(im.shape[0] * WIDTH / im.shape[1])), interpolation=cv2.INTER_AREA if im.shape[1] > WIDTH else cv2.INTER_CUBIC)


def templates():
    """The six words at 9 sizes each."""
    out = []
    for p, y1, y2, x1, x2 in WORDS:
        raw = cv2.imread(str(J / f"{p}.jpg"), cv2.IMREAD_GRAYSCALE); k = WIDTH / raw.shape[1]; w = raw[y1:y2, x1:x2]
        for s in np.geomspace(0.72, 1.38, 9): out.append(cv2.resize(w, None, fx=k * s, fy=k * s, interpolation=cv2.INTER_AREA if k * s < 1 else cv2.INTER_CUBIC))
    return out


def find_word(im, T):
    """Best place for the word CLASS: (score, x, y, width, height). Looks at the right half, upper part."""
    H, W = im.shape; x0, y1 = int(W * .42), int(H * .5); area = im[:y1, x0:]; best = (-1, 0, 0, 0, 0)
    for t in T:
        r = cv2.matchTemplate(area, t, cv2.TM_CCOEFF_NORMED); _, v, _, (x, y) = cv2.minMaxLoc(r)
        if v > best[0]: best = (v, x + x0, y, t.shape[1], t.shape[0])
    return best


def cut(args):
    """The class line of one envelope as a small picture, plus how sure the search was."""
    p, T = args; im = read_photo(p); v, x, y, w, h = find_word(im, T)
    a, b, c, d = int(x - .05 * w), int(x + 3.05 * w), int(y - .5 * w), int(y + h + .18 * w)
    part = im[max(c, 0):d, max(a, 0):min(b, WIDTH)]; part = ImageOps.autocontrast(Image.fromarray(part), cutoff=1)
    return p, v, part.resize(CELL, Image.LANCZOS)


def tile_cuts(items, stem):
    """items: (number, plate). Writes STEM_01.jpg ... with COLS x ROWS cuts each."""
    T = templates(); font = ImageFont.truetype("arialbd.ttf", 15); n = 0; low = []
    with ProcessPoolExecutor(8) as ex: cuts = {p: (v, im) for p, v, im in ex.map(cut, [(p, T) for _, p in items], chunksize=16)}
    for s in range(0, len(items), COLS * ROWS):
        S = Image.new("L", (COLS * CELL[0], ROWS * CELL[1]), 255); d = ImageDraw.Draw(S)
        for k, (num_, p) in enumerate(items[s:s + COLS * ROWS]):
            x, y = (k % COLS) * CELL[0], (k // COLS) * CELL[1]; v, im = cuts[p]; S.paste(im, (x, y)); d.rectangle((x, y, x + CELL[0] - 1, y + CELL[1] - 1), outline=0)
            d.rectangle((x + 1, y + 1, x + 10 + 9 * len(str(num_)), y + 18), fill=255); d.text((x + 4, y + 1), str(num_), fill=0, font=font)
            if v < 0.6: low.append((num_, round(float(v), 2)))
        n += 1; S.save(J / f"{stem}_{n:02d}.jpg", quality=88)
    print(n, "sheets;", len(low), "with a weak match for the word CLASS:", low[:40])


def fetch():
    rows = list(csv.DictReader(gzip.open(DERIVED / "plates.csv.gz", "rt", encoding="utf-8")))
    done = {r["plate"] for r in csv.DictReader(open(DERIVED / "jacket_key.csv", encoding="utf-8"))}
    want = {r["plate"]: r["claim"] for r in rows if r["claim"] and r["plate"] not in done}; rng = random.Random(SEED)
    cams = {c: {r["camera"] for r in rows if r["claim"] == c} for c in "AC"}
    for c, n, ok in (("A", DECOY_A, lambda r: r["filed"] == "blue" and r["measured"] == "blue"), ("C", DECOY_C, lambda r: r["filed"] == "yellow" and r["measured"] == "not blue")):
        # decoys come from the same cameras in the same proportions: next to a randomly chosen flagged plate
        near = {}
        for r in rows:
            if ok(r) and r["camera"] in cams[c] and r["plate"] not in done: near.setdefault(r["camera"], []).append((int(r["number"]), r["plate"]))
        pool = sorted(p for p, k in want.items() if k == c); rng.shuffle(pool); got = 0
        for p in pool:
            s, m = split_id(p); q = next((q for _, q in sorted((abs(i - m), q) for i, q in near.get(s, []))[:6] if q not in want), None)
            if q: want[q] = f"decoy {c}"; got += 1
            if got == n: break
    ids = sorted(want); rng.shuffle(ids); have = []
    def batch(b):
        info = lookup(b); out = []
        for p in b:
            u = thumb(info.get(p))
            if u or (J / f"{p}.jpg").exists(): save(p, u); out.append(p)
        return out
    with ThreadPoolExecutor(5) as ex:
        for got in ex.map(batch, [ids[i:i + 20] for i in range(0, len(ids), 20)]): have += got
    with open(DERIVED / "envelope_key.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["number", "plate", "group"]); w.writerows([k + 1, p, want[p]] for k, p in enumerate(have))
    from collections import Counter
    print("asked", len(ids), "with a photo", len(have), Counter(want[p] for p in have))


def sheets():
    tile_cuts([(int(r["number"]), r["plate"]) for r in csv.DictReader(open(DERIVED / "envelope_key.csv", encoding="utf-8"))], "class")


def cut_form(args):
    """The whole printed form with the space left of it and below it, scaled so the word CLASS is always the same size."""
    p, T = args; im = read_photo(p); v, x, y, w, h = find_word(im, T)
    if v < 0.6: part = im[:int(im.shape[0] * .75), :int(WIDTH * .97)]                 # word not found: show the whole envelope
    else: part = im[max(int(y - 2.2 * h), 0):int(y + 17 * h), max(int(x - 7.3 * w), 0):min(int(x + 3.3 * w), WIDTH)]
    part = ImageOps.autocontrast(Image.fromarray(part), cutoff=1); part.thumbnail((FORM[0] - 2, FORM[1] - 2), Image.LANCZOS)
    return p, part


def cut_faint(args):
    """The same cut, larger, with the paper evened out and faint pencil darkened six times."""
    p, T = args; raw = cv2.imread(str(J / f"{p}.jpg"), cv2.IMREAD_GRAYSCALE); im = read_photo(p); k = raw.shape[1] / WIDTH; v, x, y, w, h = find_word(im, T)
    if v < 0.6: part = raw[:int(raw.shape[0] * .75), :int(raw.shape[1] * .97)]
    else: part = raw[int(max(y - 2.2 * h, 0) * k):int((y + 17 * h) * k), int(max(x - 7.3 * w, 0) * k):int(min(x + 3.3 * w, WIDTH) * k)]
    s = min((FAINT[0] - 2) / part.shape[1], (FAINT[1] - 2) / part.shape[0])
    part = cv2.resize(part, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    paper = cv2.medianBlur(part, 41).astype(np.float32); out = 255 - 6 * np.clip(paper - part - 2, 0, 43)
    return p, Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def cut_whole(args, gain=6):
    """The whole envelope without the dark table around it, faint pencil darkened."""
    p, _ = args; raw = cv2.imread(str(J / f"{p}.jpg"), cv2.IMREAD_GRAYSCALE); H, W = raw.shape
    _, m = cv2.threshold(cv2.GaussianBlur(raw, (0, 0), W / 150), 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU); _, _, st, _ = cv2.connectedComponentsWithStats(m)
    x, y, w, h, _ = max(st[1:], key=lambda r: r[4]) if len(st) > 1 else (0, 0, W, H, 0)
    if w * h < .3 * W * H: x, y, w, h = 0, 0, W, H
    part = raw[y:y + h, x:x + w]; k = min((WHOLE[0] - 2) / w, (WHOLE[1] - 2) / h); part = cv2.resize(part, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    paper = cv2.medianBlur(part, 41).astype(np.float32); return p, Image.fromarray(np.clip(255 - gain * np.clip(paper - part - 2, 0, 43), 0, 255).astype(np.uint8))


def quiet():
    """Numbers that said nothing on colour at sheet size, whatever a closer look found later."""
    return [r["number"] for r in csv.DictReader(open(DERIVED / "envelope_words.csv", encoding="utf-8")) if r["first_look"] in ("nothing", "doubtful")]


def silent():
    """Numbers to look at again: every silent envelope of claims A, B and decoy A, and 90 random ones of claim C and its
    decoys. The groups are used for the choice but never shown."""
    key = {r["number"]: r["group"] for r in csv.DictReader(open(DERIVED / "envelope_key.csv", encoding="utf-8"))}
    q = quiet(); c = [n for n in q if key[n] in ("C", "decoy C")]; out = [n for n in q if n not in set(c)] + random.Random(SEED).sample(c, 90)
    return sorted(out, key=int)


def faint(cut=None, cell=None, cols=3, rows=5):
    key = {r["number"]: r["plate"] for r in csv.DictReader(open(DERIVED / "envelope_key.csv", encoding="utf-8"))}; nums = sys.argv[3:] or silent()
    cut, cell = cut or cut_faint, cell or FAINT; T = templates(); font = ImageFont.truetype("arialbd.ttf", 18); n = 0
    with ProcessPoolExecutor(8) as ex: cuts = dict(ex.map(cut, [(key[t], T) for t in nums], chunksize=8))
    for s in range(0, len(nums), cols * rows):
        S = Image.new("L", (cols * cell[0], rows * cell[1]), 255); d = ImageDraw.Draw(S); n += 1
        for k, t in enumerate(nums[s:s + cols * rows]):
            x, y = (k % cols) * cell[0], (k // cols) * cell[1]; S.paste(cuts[key[t]], (x + 1, y + 1)); d.rectangle((x, y, x + cell[0] - 1, y + cell[1] - 1), outline=0)
            d.rectangle((x + 1, y + 1, x + 10 + 11 * len(t), y + 20), fill=255); d.text((x + 3, y), t, fill=0, font=font)
        S.save(J / f"{sys.argv[2]}_{n:02d}.jpg", quality=88)
    print(len(nums), "envelopes on", n, "sheets")


def whole():
    faint(cut_whole, WHOLE, 4, 5)


def cut_ink(args):
    """cut_whole without the colour strip beside the envelope and with the empty rows and columns squeezed out. All ink stays."""
    p, im = cut_whole(args, 11); a = np.array(im); H, W = a.shape; dark = (a < 110).mean(0) > .25
    r = [x for x in range(int(.7 * W), W) if dark[x]]; l = [x for x in range(int(.25 * W)) if dark[x]]; a = a[:, (l[-1] + 3 if l else 0):(r[0] - 2 if r else W)]; H, W = a.shape
    m = (a < 228).astype(np.uint8); e = 5; m[:e] = m[-e:] = 0; m[:, :e] = m[:, -e:] = 0; ink = np.zeros_like(m)
    for x, y, w, h, _ in cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((3, 7), np.uint8)))[2][1:]:
        if m[y:y + h, x:x + w].sum() < 12 or max(w, h) < 9 or (w > .3 * W and h < 8) or (h > .3 * H and w < 8): continue      # specks, and long lines at the edges
        ink[y:y + h, x:x + w] = 1
    if not ink.any(): return p, im
    rows, cols = (np.convolve(ink.any(k), np.ones(2 * g + 1), "same") > 0 for k, g in ((1, 5), (0, 7)))
    return p, Image.fromarray(a[rows][:, cols])


def sample():
    """The quiet envelopes of the first blind sample (jackets.py), the same way. The numbers are its tile numbers."""
    key = {r["tile"]: r["plate"] for r in csv.DictReader(open(DERIVED / "jacket_key.csv", encoding="utf-8"))}
    pack(key, [r["tile"] for r in csv.DictReader(open(DERIVED / "jacket_reading.csv", encoding="utf-8")) if r["says"] == "silent"])


def pack(key=None, nums=None):
    """Shelf packing: tallest first, left to right."""
    if key is None:
        key = {r["number"]: r["plate"] for r in csv.DictReader(open(DERIVED / "envelope_key.csv", encoding="utf-8"))}
        seen = set(silent()); nums = sys.argv[3:] or [n for n in quiet() if n not in seen]
    font = ImageFont.truetype("arialbd.ttf", 15); SW, SH, head = 1880, 1900, 17
    with ProcessPoolExecutor(8) as ex: cuts = dict(ex.map(cut_ink, [(key[t], None) for t in nums], chunksize=8))
    order = sorted(nums, key=lambda t: (-(cuts[key[t]].size[1] // 12), cuts[key[t]].size[0])); sheets, S, x, y, shelf = [], None, 0, 0, 0
    for t in order:
        im = cuts[key[t]]; w, h = im.size[0] + 4, im.size[1] + head + 3
        if S is None or (x + w > SW and y + shelf + h > SH): S = Image.new("L", (SW, SH), 255); sheets.append(S); d = ImageDraw.Draw(S); x = y = shelf = 0
        elif x + w > SW: x, y, shelf = 0, y + shelf, 0
        d.rectangle((x, y, x + w - 1, y + h - 1), outline=120); d.rectangle((x + 1, y + 1, x + w - 2, y + head - 1), fill=215); d.text((x + 3, y), t, fill=0, font=font); S.paste(im, (x + 2, y + head)); x += w; shelf = max(shelf, h)
    for n, S in enumerate(sheets, 1): S.save(J / f"{sys.argv[2]}_{n:02d}.jpg", quality=88)
    print(len(nums), "envelopes on", len(sheets), "sheets")


def words():
    """Every envelope whose class carries no colour digit, to look for colour words elsewhere on it."""
    key = {r["number"]: r["plate"] for r in csv.DictReader(open(DERIVED / "envelope_key.csv", encoding="utf-8"))}
    nums = sys.argv[3:] or [r["number"] for r in csv.DictReader(open(DERIVED / "envelope_reading.csv", encoding="utf-8")) if r["colour_digit"] not in ("1", "2", "3", "4")]
    T = templates(); font = ImageFont.truetype("arialbd.ttf", 15); cols, rows = 6, 9; n = 0
    with ProcessPoolExecutor(8) as ex: cuts = dict(ex.map(cut_form, [(key[t], T) for t in nums], chunksize=16))
    for s in range(0, len(nums), cols * rows):
        S = Image.new("L", (cols * FORM[0], rows * FORM[1]), 255); d = ImageDraw.Draw(S); n += 1
        for k, t in enumerate(nums[s:s + cols * rows]):
            x, y = (k % cols) * FORM[0], (k // cols) * FORM[1]; S.paste(cuts[key[t]], (x + 1, y + 1)); d.rectangle((x, y, x + FORM[0] - 1, y + FORM[1] - 1), outline=0)
            d.rectangle((x + 1, y + 1, x + 8 + 9 * len(t), y + 17), fill=255); d.text((x + 3, y), t, fill=0, font=font)
        S.save(J / f"{sys.argv[2]}_{n:02d}.jpg", quality=88)
    print(len(nums), "envelopes on", n, "sheets")


if __name__ == "__main__":
    {"fetch": fetch, "sheets": sheets, "words": words, "faint": faint, "whole": whole, "pack": pack, "sample": sample}[sys.argv[1]]()
