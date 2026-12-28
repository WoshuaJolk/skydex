#!/usr/bin/env python3
"""
Measure the light along eight straight, one-sided shapes in Euclid DR1 pictures,
and along the known trail RBH-1 (arXiv 2302.04888), all in the same way.

  1. Read catalog.csv: the sky positions of each galaxy and of the shape beside it.
  2. Cut 22 x 22 arcsec out of the public Euclid DR1 VIS mosaic (0.1 arcsec pixels).
  3. Find the centre of the galaxy in the picture and lay a line from it through the shape.
  4. Add up the light within 0.3 arcsec of that line, in steps of 0.2 arcsec.
     The noise of one step comes from the same boxes moved 3 to 6 arcsec sideways.
  5. Find the far end, compare the outer half of the line with the equally long inner half,
     and compare the light with that on the opposite side of the galaxy.
RBH-1 is not in the area of Euclid DR1. Its two Hubble pictures are blurred to the
sharpness of Euclid and laid on an empty piece of real Euclid sky, then measured likewise.

Writes line_measurements.csv and line_profiles.csv beside this file.
Needs Python 3.8 or later with numpy, and the internet (about 200 MB, nothing is kept).
Run: python3 measure_lines.py
"""
import csv
import os
import re
import time
import urllib.request

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EUCLID = "https://s3.us-east-1.amazonaws.com/nasa-irsa-euclid-dr1/"
HUBBLE = "https://stpubdata.s3.amazonaws.com/hst/public/jety/"
STEP = 0.2        # arcsec along the line
HALF_WIDTH = 0.3  # arcsec to each side of the line
START = 1.2       # arcsec from the galaxy's centre; closer in, the galaxy itself dominates


# ---------- reading parts of public files ----------

def read(url, first=None, last=None):
    for attempt in range(5):
        try:
            request = urllib.request.Request(url)
            if first is not None:
                request.add_header("Range", f"bytes={first}-{last}")
            with urllib.request.urlopen(request, timeout=120) as answer:
                return answer.read()
        except OSError as error:
            problem = error
            time.sleep(2 ** attempt)
    raise problem


def picture_header(url, extension=None):
    """Header of the first picture (or of the named extension) and where its pixels start."""
    position = 0
    while True:
        raw, end = b"", None
        while end is None:
            raw += read(url, position + len(raw), position + len(raw) + 28799)
            cards = [raw[i:i + 80] for i in range(0, len(raw) - 79, 80)]
            end = next((i for i, c in enumerate(cards) if c.rstrip() == b"END"), None)
        header = {}
        for card in cards[:end]:
            text = card.decode("ascii", "replace")
            if text[8:10] != "= ":
                continue
            value = text[10:].strip()
            if value.startswith("'"):
                value = value[1:].split("'")[0].strip()
            else:
                value = value.split("/")[0].strip()
                try:
                    value = float(value) if re.search(r"[.EeDd]", value) else int(value)
                except ValueError:
                    pass
            header[text[:8].strip()] = value
        pixels = position + ((end * 80) // 2880 + 1) * 2880
        axes = [header[f"NAXIS{i + 1}"] for i in range(header.get("NAXIS", 0))]
        if len(axes) == 2 and extension in (None, header.get("EXTNAME")):
            return header, pixels
        size = abs(header["BITPIX"]) // 8 * int(np.prod(axes)) if axes else 0
        position = pixels + -(-size // 2880) * 2880


def to_pixel(header, ra, dec):
    """Sky position to pixel, counted from 0 (tangent-plane projection)."""
    a, d, a0, d0 = np.radians([ra, dec, header["CRVAL1"], header["CRVAL2"]])
    below = np.sin(d) * np.sin(d0) + np.cos(d) * np.cos(d0) * np.cos(a - a0)
    east = np.degrees(np.cos(d) * np.sin(a - a0) / below)
    north = np.degrees((np.sin(d) * np.cos(d0) - np.cos(d) * np.sin(d0) * np.cos(a - a0)) / below)
    matrix = [[header["CD1_1"], header["CD1_2"]], [header["CD2_1"], header["CD2_2"]]]
    x, y = np.linalg.solve(matrix, [east, north])
    return x + header["CRPIX1"] - 1, y + header["CRPIX2"] - 1


def cut(url, header, pixels, x0, y0, size):
    """A square of the picture. Outside the picture it is filled with NaN."""
    width, height = header["NAXIS1"], header["NAXIS2"]
    ya, yb, xa, xb = max(y0, 0), min(y0 + size, height), max(x0, 0), min(x0 + size, width)
    raw = read(url, pixels + ya * width * 4, pixels + yb * width * 4 - 1)
    out = np.full((size, size), np.nan)
    out[ya - y0:yb - y0, xa - x0:xb - x0] = np.frombuffer(raw, ">f4").reshape(yb - ya, width)[:, xa:xb]
    return out


def euclid_mosaic(tile):
    listing = read(f"{EUCLID}?list-type=2&prefix=dr1/MER/{tile}/VIS/&max-keys=1000").decode()
    names = [n for n in re.findall(r"<Key>([^<]+)</Key>", listing)
             if "BGSUB-MOSAIC-VIS_TILE" in n and n.endswith(".fits")]
    return EUCLID + sorted(names)[-1]


# ---------- measuring ----------

def blur(a, sigma):
    reach = int(4 * sigma + 0.5)
    kernel = np.exp(-np.arange(-reach, reach + 1) ** 2 / (2 * sigma ** 2))
    kernel /= kernel.sum()
    a = np.pad(a, reach, mode="symmetric")
    a = np.apply_along_axis(np.convolve, 0, a, kernel, "valid")
    return np.apply_along_axis(np.convolve, 1, a, kernel, "valid")


def centre(a, x, y, radius=5):
    yy, xx = np.indices(a.shape)
    for _ in range(6):
        w = np.clip(a, 0, None) * ((xx - x) ** 2 + (yy - y) ** 2 < radius ** 2)
        x, y = (w * xx).sum() / w.sum(), (w * yy).sum() / w.sum()
    return x, y


def spread(v):
    return 1.4826 * np.median(np.abs(v - np.median(v)))


def measure(a, good, along, across):
    """a: microjansky per 0.1 arcsec pixel; along, across: arcsec from the galaxy's centre."""
    def box(t, q):
        m = (along >= t) & (along < t + STEP) & (np.abs(across - q) < HALF_WIDTH) & good
        return a[m].mean() * STEP * 2 * HALF_WIDTH * 100 if m.any() else np.nan
    t = np.arange(-4, 9 - 1e-9, STEP)
    light = np.array([box(s, 0) for s in t])
    aside = np.array([box(s, q) for q in (-6, -5, -4, -3, 3, 4, 5, 6) for s in np.arange(1, 6, STEP)])
    noise = spread(aside[np.isfinite(aside)])
    middle = t + STEP / 2

    # far end: the last step where the mean of three steps stands 2.5 sigma above zero (gaps of up to 3 steps allowed)
    out = middle > START
    on = np.convolve(light[out], np.ones(3) / 3, "same") > 2.5 * noise / np.sqrt(3)
    last = gap = 0
    for i, lit in enumerate(on):
        if lit:
            last, gap = i, 0
        else:
            gap += 1
            if gap > 3:
                break
    end = middle[out][last] + STEP / 2
    steps = (middle > START) & (middle <= end)
    line = light[steps]

    # two halves of equal length; a step across the middle is shared between them
    half = (START + end) / 2
    share = np.clip((half - (middle[steps] - STEP / 2)) / STEP, 0, 1)
    inner, outer = (line * share).sum(), (line * (1 - share)).sum()
    v_inner, v_outer, v_both = (share ** 2).sum(), ((1 - share) ** 2).sum(), (share * (1 - share)).sum()
    ratio = outer / inner
    ratio_error = ratio * noise * np.sqrt(v_inner / inner ** 2 + v_outer / outer ** 2 - 2 * v_both / (inner * outer))

    # the same stretch on both sides of the galaxy, from 2 arcsec out to 4 arcsec or the far end
    reach = min(end, 4.0)
    here = light[(middle > 2) & (middle < reach)]
    there = light[(middle < -2) & (middle > -reach)]
    return dict(far_end_arcsec=end, light_uJy=line.sum(), light_error=noise * np.sqrt(len(line)),
                outer_over_inner=ratio, outer_over_inner_error=ratio_error,
                this_side_uJy=here.sum(), opposite_side_uJy=there.sum(), side_error=noise * np.sqrt(len(there)),
                noise_per_step=noise), middle, light


def euclid_shape(row):
    url = euclid_mosaic(row["tile"])
    header, pixels = picture_header(url)
    gx, gy = to_pixel(header, float(row["ra_galaxy"]), float(row["dec_galaxy"]))
    lx, ly = to_pixel(header, float(row["ra_line"]), float(row["dec_line"]))
    x0, y0 = int(round(gx)) - 110, int(round(gy)) - 110
    a = cut(url, header, pixels, x0, y0, 221)
    good = np.isfinite(a) & (a != 0)
    a = np.where(good, a - np.median(a[good]), 0) * 10 ** (-0.4 * (header["MAGZERO"] - 23.9))
    x, y = centre(blur(a, 1.0), gx - x0, gy - y0)
    ux, uy = np.array([lx - gx, ly - gy]) / np.hypot(lx - gx, ly - gy)
    yy, xx = np.indices(a.shape)
    along = ((xx - x) * ux + (yy - y) * uy) * 0.1
    across = ((yy - y) * ux - (xx - x) * uy) * 0.1
    return measure(a, good, along, across)


def known_trail():
    galaxy, tip = (40.439319, -8.348734), (40.440469, -8.350546)
    mix = 0
    for name, share in (("jety02010", 0.45), ("jety02020", 0.55)):   # F606W and F814W; VIS covers both
        url = f"{HUBBLE}{name}/{name}_drc.fits"
        header, pixels = picture_header(url, "SCI")
        gx, gy = to_pixel(header, *galaxy)
        tx, ty = to_pixel(header, *tip)
        x0, y0 = int(round(gx)) - 400, int(round(gy)) - 400
        a = np.nan_to_num(cut(url, header, pixels, x0, y0, 801))
        zero = -2.5 * np.log10(header["PHOTFLAM"]) - 5 * np.log10(header["PHOTPLAM"]) - 2.408
        mix = mix + share * (a - np.median(a)) * 10 ** (-0.4 * (zero - 23.9))   # microjansky per 0.05 arcsec pixel
    mix = blur(mix, 0.145 / 0.05 / 2.355)
    ux, uy = np.array([tx - gx, ty - gy]) / np.hypot(tx - gx, ty - gy)

    url = euclid_mosaic(102042926)                                   # an empty piece of Euclid sky, 15 x 15 arcsec
    header, pixels = picture_header(url)
    sky = cut(url, header, pixels, 17312, 15874, 150)
    sky = (sky - np.median(sky)) * 10 ** (-0.4 * (header["MAGZERO"] - 23.9))
    yy, xx = np.indices(sky.shape)
    turn = np.radians(17.0)
    along = ((xx - 45) * np.cos(turn) + (yy - 60) * np.sin(turn)) / 10
    across = (-(xx - 45) * np.sin(turn) + (yy - 60) * np.cos(turn)) / 10
    trail = 0
    for i in (-0.25, 0.25):                                          # four samples for each Euclid pixel
        for j in (-0.25, 0.25):
            t, q = 2 * (along * 10 + i), 2 * (across * 10 + j)
            x, y = gx - x0 + t * ux - q * uy, gy - y0 + t * uy + q * ux
            ix, iy = np.floor(x).astype(int), np.floor(y).astype(int)
            fx, fy = x - ix, y - iy
            trail = trail + ((1 - fy) * ((1 - fx) * mix[iy, ix] + fx * mix[iy, ix + 1])
                             + fy * ((1 - fx) * mix[iy + 1, ix] + fx * mix[iy + 1, ix + 1]))
    trail = trail * np.clip((3.2 - np.abs(across)) / 0.4, 0, 1)      # leave out Hubble's other sources
    return measure(sky + trail, np.ones(sky.shape, bool), along, across)


if __name__ == "__main__":
    with open(os.path.join(HERE, "catalog.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    results, profiles = [], []
    for name, job in [("RBH-1", known_trail)] + [(r["name"], lambda r=r: euclid_shape(r)) for r in rows]:
        found, middle, light = job()
        reference = results[0]["light_uJy"] if results else found["light_uJy"]
        found = dict(name=name, light_vs_rbh1=found["light_uJy"] / reference, **found)
        results.append(found)
        profiles += [(name, f"{t:.1f}", f"{v:.4f}", f"{found['noise_per_step']:.4f}") for t, v in zip(middle, light)]
        print(f"{name:7s} light {found['light_vs_rbh1']:.2f}  outer/inner {found['outer_over_inner']:.2f}"
              f" +- {found['outer_over_inner_error']:.2f}  far end {found['far_end_arcsec']:.1f} arcsec"
              f"  2 to 4 arcsec: {found['this_side_uJy']:.3f} here, {found['opposite_side_uJy']:+.3f} opposite,"
              f" +- {found['side_error']:.3f} uJy", flush=True)
    with open(os.path.join(HERE, "line_measurements.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(results[0].keys())
        w.writerows([[v if isinstance(v, str) else f"{v:.4f}" for v in r.values()] for r in results])
    with open(os.path.join(HERE, "line_profiles.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["name", "arcsec_from_galaxy", "light_uJy_per_step", "noise_uJy_per_step"])
        w.writerows(profiles)
