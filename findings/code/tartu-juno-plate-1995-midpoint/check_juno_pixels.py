"""Check the public scan pixels along Juno's track and displaced controls."""

import argparse
import csv
import math
import struct
import zlib
from collections import defaultdict
from datetime import timedelta
from pathlib import Path
from statistics import median
from urllib.request import Request, urlopen

from audit_plate_dates import DATA, julian_date, read_rows
from check_juno_plate import ephemeris


SCAN = "https://www.plate-archive.org/files/DR4/scans/Tartu/plaat1995.fits"
OFFSETS = (-100, -90, -80, -70, -60, -50, -40, -30,
           30, 40, 50, 60, 70, 80, 90, 100)
APERTURE = [(x, y) for x in range(-3, 4) for y in range(-3, 4) if x*x + y*y <= 9]
ANNULUS = [(x, y) for x in range(-11, 12) for y in range(-11, 12)
           if 49 <= x*x + y*y <= 121]


def fetch_range(first, last):
    request = Request(SCAN, headers={"Range": f"bytes={first}-{last}"})
    with urlopen(request, timeout=40) as response:
        if response.status != 206:
            raise RuntimeError("Scan server did not return the requested byte range")
        data = response.read()
    if len(data) != last - first + 1:
        raise RuntimeError("Incomplete scan byte range")
    return data


def cards_to_map(cards):
    return {card[:8].strip(): card[10:].split("/", 1)[0].strip().strip("'")
            for card in cards if card[8:10] == "= "}


def world_to_pixel(wcs, ra, dec):
    ra0, dec0 = (math.radians(float(wcs[key])) for key in ("CRVAL1", "CRVAL2"))
    ra, dec = map(math.radians, (ra, dec))
    difference = ra - ra0
    dot = math.sin(dec0) * math.sin(dec) + math.cos(dec0) * math.cos(dec) * math.cos(difference)
    xi = math.degrees(math.cos(dec) * math.sin(difference) / dot)
    eta = math.degrees(
        (math.cos(dec0) * math.sin(dec) - math.sin(dec0) * math.cos(dec)
         * math.cos(difference)) / dot
    )

    def polynomial(axis, u, v):
        terms = (1, u, v, math.hypot(u, v), u*u, u*v, v*v,
                 u**3, u*u*v, u*v*v, v**3)
        return sum(float(wcs.get(f"PV{axis}_{index}", int(index == 1))) * term
                   for index, term in enumerate(terms))

    u, v = xi, eta
    for _ in range(8):
        u, v = u + xi - polynomial(1, u, v), v + eta - polynomial(2, v, u)

    a, b, c, d = (float(wcs[key]) for key in ("CD1_1", "CD1_2", "CD2_1", "CD2_2"))
    determinant = a*d - b*c
    return (float(wcs["CRPIX1"]) + (d*u - b*v) / determinant,
            float(wcs["CRPIX2"]) + (-c*u + a*v) / determinant)


def pixel_tracks(wcs):
    for when, ra, dec, dra, ddec, elevation, sun in ephemeris():
        if elevation <= 10 or sun >= -6:
            continue
        speed = math.hypot(dra, ddec)
        for shift in (0, *OFFSETS):
            shifted_ra = ra - shift*ddec / (speed * 3600 * math.cos(math.radians(dec)))
            shifted_dec = dec + shift*dra / (speed * 3600)
            yield when, shift, world_to_pixel(wcs, shifted_ra, shifted_dec)


def gaia_distances(when):
    epoch = 2000 + (julian_date(when) - 2451545.0) / 365.25
    _, target_ra, target_dec, *_ = min(ephemeris(), key=lambda row: abs(row[0] - when))
    cos_dec = math.cos(math.radians(target_dec))
    distances = []
    for star in read_rows("juno_gaia"):
        ra, dec = (float(star[axis]) for axis in ("ra", "dec"))
        east = (ra - target_ra) * 3600 * cos_dec + float(star["pmra"] or 0) * (epoch - 2016) / 1000
        north = (dec - target_dec) * 3600 + float(star["pmdec"] or 0) * (epoch - 2016) / 1000
        magnitude = float(star["phot_g_mean_mag"]) if star["phot_g_mean_mag"] else math.inf
        distances.append((math.hypot(east, north), magnitude))
    return min(distances), min(pair for pair in distances if pair[1] < 15)


def aperture(image, width, first_row, x, y):
    def value(dx, dy):
        offset = 2 * ((y + dy - first_row) * width + x + dx)
        return struct.unpack_from(">h", image, offset)[0]

    nearby = [value(dx, dy) for dx, dy in ANNULUS]
    background = median(nearby)
    scatter = 1.4826 * median(abs(pixel - background) for pixel in nearby)
    pixels = [(dx, dy, value(dx, dy) - background) for dx, dy in APERTURE]
    return pixels, max(1, scatter)


def write_cutout(path, wcs, sky_position, image, width, first_row):
    """Reproject a 96 arcsec field north-up, east-left and scale to 512 pixels."""
    ra, dec = sky_position
    scale = math.cos(math.radians(dec))
    side = 32
    step = 96 / (3600 * side)
    samples = []
    for row in range(side):
        for col in range(side):
            x, y = world_to_pixel(wcs, ra + (side/2 - col - 0.5)*step/scale,
                                  dec + (side/2 - row - 0.5)*step)
            offset = 2 * ((round(y) - 1 - first_row) * width + round(x) - 1)
            samples.append(struct.unpack_from(">h", image, offset)[0])
    measured = sorted(samples)
    low, high = measured[len(measured)//200], measured[len(measured)*9//10]
    levels = [max(0, min(255, round(255*(high - value)/max(1, high - low)))) for value in samples]
    factor = 512 // side
    raw = bytearray()
    for row in range(side):
        scanline = b"\0" + bytes(value for value in levels[row*side:(row+1)*side]
                                 for _ in range(factor))
        raw.extend(scanline * factor)

    def chunk(kind, body):
        return (struct.pack(">I", len(body)) + kind + body
                + struct.pack(">I", zlib.crc32(kind + body)))

    path.write_bytes(
        b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 512, 512, 8, 0, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    )


def main(fetch, evidence_dir=None, score_file=None):
    header_cache = DATA / "juno_primary_header.bin"
    if fetch:
        header = fetch_range(0, 28799)
        header_cache.write_bytes(header)
    else:
        header = header_cache.read_bytes()
    cards = [header[index:index+80].decode("ascii", errors="replace")
             for index in range(0, len(header), 80)]
    end = next(index for index, card in enumerate(cards) if card[:8].strip() == "END")
    data_start = ((end + 36) // 36) * 2880
    primary = cards_to_map(cards[:end])
    if primary.get("SIMPLE") != "T" or primary.get("BITPIX") != "16":
        raise RuntimeError("Unexpected Juno scan format")
    width, height = (int(primary[key]) for key in ("NAXIS1", "NAXIS2"))
    tracks = {}
    solutions = {}
    anchors = defaultdict(list)
    for row in read_rows("juno_wcs"):
        solution = row["solution_num"]
        wcs = cards_to_map(row["header_wcs"].split("\\n"))
        solutions[solution] = wcs
        tracks[solution] = list(pixel_tracks(wcs))
        for source in read_rows("juno_sources"):
            if source["solution_num"] == solution and source["gaiaedr3_id"]:
                xy = world_to_pixel(wcs, float(source["ra_icrs"]), float(source["dec_icrs"]))
                anchors[solution].append((source["source_id"], xy))
    cutouts = {}
    if evidence_dir:
        moments = {"1": "18:10", "2": "19:00"}
        for when, ra, dec, *_ in ephemeris():
            if str(when.date()) == "1980-03-08":
                for solution in solutions:
                    if when.strftime("%H:%M") == moments[solution]:
                        cutouts[solution] = (ra, dec)
    margin = 13
    points = [xy for track in tracks.values() for _, _, xy in track]
    points += [xy for candidates in anchors.values() for _, xy in candidates]
    for solution, (ra, dec) in cutouts.items():
        wcs = solutions[solution]
        points += [world_to_pixel(wcs, ra, dec - 48/3600),
                   world_to_pixel(wcs, ra, dec + 48/3600)]
    first_row = max(0, min(round(y) - 1 for _, y in points) - margin)
    last_row = min(height - 1, max(round(y) - 1 for _, y in points) + margin)
    pixel_cache = DATA / "juno_scan_rows.bin"
    if fetch:
        pixel_cache.write_bytes(fetch_range(data_start + 2 * width * first_row,
                                            data_start + 2 * width * (last_row + 1) - 1))
    image = pixel_cache.read_bytes()
    if len(image) != 2 * width * (last_row - first_row + 1):
        raise RuntimeError("Cached scan rows do not match the geometry")
    for solution, sky_position in cutouts.items():
        write_cutout(evidence_dir / f"exposure-{solution}.png", solutions[solution],
                     sky_position, image, width, first_row)

    def measure(xy, polarity=1):
        x, y = (round(value) - 1 for value in xy)
        if not (margin <= x < width - margin and margin <= y < height - margin):
            return None, None
        pixels, scatter = aperture(image, width, first_row, x, y)
        weights = [(dx, dy, max(0, polarity * signal - 2 * scatter))
                   for dx, dy, signal in pixels]
        total = sum(weight for _, _, weight in weights)
        center = None
        if total:
            center = (x + 1 + sum(dx * weight for dx, _, weight in weights) / total,
                      y + 1 + sum(dy * weight for _, dy, weight in weights) / total)
        score = sum(polarity * signal for _, _, signal in pixels) / (len(pixels) * scatter)
        return score, center

    measured_track = []
    for solution, track in tracks.items():
        anchor_scores = [measure(xy)[0] for _, xy in anchors[solution]]
        anchor_scores = [value for value in anchor_scores if value is not None]
        if not anchor_scores:
            raise RuntimeError(f"No Gaia anchors in scan rows for solution {solution}")
        polarity = -1 if median(anchor_scores) < 0 else 1
        print(f"Solution {solution}: Gaia star aperture scores "
              f"{[round(value, 2) for value in anchor_scores]}; "
              f"stars are {'dark' if polarity < 0 else 'bright'} in the scan")
        residuals = []
        for _, xy in anchors[solution]:
            _, center = measure(xy, polarity=polarity)
            if center:
                residuals.append(math.dist(xy, center))
        print(f"  local Gaia aperture centroid residuals (pixels): "
              f"{[round(value, 2) for value in residuals]}")
        by_night_and_offset = defaultdict(list)
        for when, shift, xy in track:
            value, _ = measure(xy, polarity=polarity)
            if value is not None:
                if shift == 0 and when.strftime("%Y-%m-%d") == "1980-03-08":
                    measured_track.append((solution, when.isoformat(), f"{value:.3f}"))
                evening = (when - timedelta(hours=9)).date()
                by_night_and_offset[evening, shift].append((value, when, xy))
                if shift == 0 and when.strftime("%Y-%m-%d %H:%M") in (
                    "1980-03-08 18:10", "1980-03-08 19:05"
                ):
                    print(f"  {when:%Y-%m-%d %H:%M}: score {value:.2f}")
        for (day, shift), values in sorted(by_night_and_offset.items()):
            if shift != 0:
                continue
            best, when, xy = max(values)
            controls = [max(results)[0] for (night, offset), results in by_night_and_offset.items()
                        if night == day and offset]
            print(f"  {day}: top pixel score {best:.2f} at {when:%H:%M} UT; "
                  f"{sum(value >= best for value in controls)}/{len(controls)} "
                  "displaced tracks scored at least as high")
            _, center = measure(xy, polarity=polarity)
            if center and best > 4:
                nearby = sorted((epoch, point) for epoch, offset, point in track
                                if offset == 0 and abs(epoch - when) <= timedelta(minutes=10))
                (earlier, before), (later, after) = nearby[0], nearby[-1]
                span = (later - earlier).total_seconds() / 60
                dx, dy = ((after[index] - before[index]) / span for index in range(2))
                offset_x, offset_y = (center[index] - xy[index] for index in range(2))
                speed = math.hypot(dx, dy)
                delay = (offset_x * dx + offset_y * dy) / speed**2
                cross_track = abs(offset_x * dy - offset_y * dx) / speed
                print(f"    centroid estimate {(when + timedelta(minutes=delay)):%H:%M:%S} UT; "
                      f"{cross_track:.2f} px cross-track, {1/speed:.1f} min per pixel")
                nearest, bright = gaia_distances(when + timedelta(minutes=delay))
                print(f"    nearest epoch-propagated Gaia star: {nearest[0]:.1f} arcsec "
                      f"(G={nearest[1]:.1f}); nearest G<15 star: {bright[0]:.1f} arcsec")
    if score_file:
        with score_file.open("w", newline="", encoding="utf-8") as stream:
            csv.writer(stream).writerows([("solution", "utc", "aperture_score"), *measured_track])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="fetch the required scan byte ranges")
    parser.add_argument("--cutouts", type=Path, help="directory for the two centered PNG cutouts")
    parser.add_argument("--scores", type=Path, help="CSV path for the measured evening track scores")
    args = parser.parse_args()
    main(args.fetch, args.cutouts, args.scores)
