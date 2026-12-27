"""Search ZTF DR24 for repeatable eclipses and hold out nights for verification."""

import csv
import json
from math import cos, hypot, radians
import numpy as np
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time
from astropy.timeseries import BoxLeastSquares, LombScargle
from astropy.utils import iers

from fetch import DATA, read

iers.conf.auto_download = False
PALOMAR = EarthLocation.from_geodetic(-116.863, 33.3563, 1706)
REFERENCE = 2458500.0
DURATIONS = np.array([0.013, 0.023, 0.04, 0.07, 0.105])


def ztf_curve(row, band):
    path = DATA / "ztf" / f"{row['source_id']}.json"
    if not path.exists():
        return None
    streams = json.loads(path.read_text(encoding="utf-8"))
    ra, dec = float(row["ra"]), float(row["dec"])
    choices = []
    for oid, item in streams.items():
        meta = item["meta"]
        if meta["filter"] != band:
            continue
        coord = meta["coord"]
        sep = 3600 * hypot((float(coord["ra"]) - ra) * cos(radians(dec)),
                           float(coord["dec"]) - dec)
        points = [point for point in item["lc"]
                  if 0 < point["magerr"] < 0.075 and point.get("catflags", 0) == 0]
        if sep < 1.25 and len(points) >= 70:
            choices.append((-len(points), sep, oid, points, len(item["lc"]),
                            meta.get("ngoodobs")))
    if not choices:
        return None
    _, sep, oid, points, lc_size, archive_good = min(choices, key=lambda item: item[:3])
    if archive_good is not None and not any("catflags" in point for point in points):
        if lc_size != int(archive_good):
            raise ValueError(f"SNAD light curve {oid} lacks per-row flags and the quality count disagrees")
    data = np.array(sorted((p["mjd"], p["mag"], p["magerr"]) for p in points))
    _, indices = np.unique(data[:, 0], return_index=True)
    mjd, mag, err = data[indices].T
    times = Time(mjd, format="mjd", scale="utc", location=PALOMAR)
    sky = SkyCoord(ra, dec, unit="deg")
    correction = times.light_travel_time(sky, kind="barycentric")
    bjd = (times.tdb + correction).jd
    return oid, sep, bjd - REFERENCE, mag, err


def scan(t, mag, err):
    baseline = np.ptp(t)
    relative_error = np.maximum(err, 0.015)
    freq, power = LombScargle(t, mag, relative_error).autopower(
        minimum_frequency=0.1, maximum_frequency=16, samples_per_peak=6, method="fast"
    )
    peaks = []
    local_peaks = np.where((power[1:-1] > power[:-2]) & (power[1:-1] >= power[2:]))[0] + 1
    for index in local_peaks[np.argsort(power[local_peaks])[-80:][::-1]]:
        value = freq[index]
        if all(abs(value - previous) > 2 / baseline for previous in peaks):
            peaks.append(value)
        if len(peaks) == 16:
            break
    seeds = [base * multiple for base in peaks for multiple in (1/4, 1/3, 1/2, 1, 2, 3)]
    steps = np.linspace(-1.5, 1.5, 23) / baseline
    freq_grid = np.unique((np.array(seeds)[:, None] + steps).ravel())
    periods = 1 / freq_grid[(freq_grid >= 0.1) & (freq_grid <= 5)]
    box = BoxLeastSquares(t, -mag, relative_error)
    stats = box.power(periods, DURATIONS, objective="snr", oversample=8)
    valid = (stats.duration / stats.period < 0.25) & (stats.depth > 0.06)
    if not np.any(valid):
        return None
    chosen = np.argmax(np.where(valid, stats.power, -np.inf))
    return (float(stats.period[chosen]), float(stats.transit_time[chosen]),
            float(stats.duration[chosen]), float(stats.power[chosen]))


def assess(t, mag, period, epoch, width, permutations=0):
    phase = (t - epoch + period / 2) % period - period / 2
    inside = abs(phase) < width / 2
    outside = abs(phase) > min(period * 0.35, width * 1.2)
    typical = np.median(mag[outside]) if np.any(outside) else np.nan
    depth = np.median(mag[inside]) - typical if np.any(inside) else np.nan
    nights = len(np.unique(np.floor(t[inside & (mag > typical + 0.04)])))
    result = {"n": int(len(t)), "inside": int(inside.sum()), "outside": int(outside.sum()),
              "nights": int(nights), "depth": float(depth)}
    if permutations and np.isfinite(depth):
        rng = np.random.default_rng(1503)
        exceed = 0
        for _ in range(permutations):
            shuffled = rng.permutation(mag)
            test = np.median(shuffled[inside]) - np.median(shuffled[outside])
            exceed += test >= depth
        result["shuffle_p"] = (1 + exceed) / (1 + permutations)
    return result


def main():
    detections = []
    for group in ("controls", "candidates"):
        coverage = 0
        for row in read(DATA / f"{group}.csv"):
            curve = ztf_curve(row, "zr")
            if not curve:
                continue
            coverage += 1
            oid, sep, t, mag, err = curve
            test = np.floor(t).astype(int) % 4 == 0
            fit = scan(t[~test], mag[~test], err[~test])
            if not fit:
                continue
            period, epoch, width, score = fit
            holdout = assess(t[test], mag[test], period, epoch, width, permutations=399)
            good = (holdout["nights"] >= 4 and holdout["outside"] >= 16
                    and holdout["depth"] >= 0.08 and holdout.get("shuffle_p", 1) <= 0.01)
            if group == "controls" or good:
                expected = 1 / float(row["frequency"]) if group == "controls" else None
                print(group, row["source_id"], oid, round(period, 8), "expected", expected,
                      round(score, 1), holdout, flush=True)
            if good:
                detections.append(dict(group=group, **row, ztf_oid=oid, separation=sep,
                                       period=period, epoch=epoch + REFERENCE, width=width,
                                       train_score=score, **holdout))
        print(f"{group}: {coverage} usable ZTF r light curves", flush=True)
    if detections:
        fields = list(dict.fromkeys(key for row in detections for key in row))
        with (DATA / "screened.csv").open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fields)
            writer.writeheader()
            writer.writerows(detections)


if __name__ == "__main__":
    main()
