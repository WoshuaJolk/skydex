"""Catalog and independent TESS checks for survivors of the ZTF screen."""

from concurrent.futures import ThreadPoolExecutor
import csv
from io import BytesIO
import json
from zipfile import ZipFile
import numpy as np
from astropy.io import fits

from fetch import DATA, get, read, vizier
from search import REFERENCE, assess, ztf_curve

TESS = "https://mast.stsci.edu/tesscut/api/v0.1"
CATALOGS = ("B/vsx/vsx", "II/366/catv2021", "J/ApJS/249/18/table2",
            "J/ApJS/249/18/table3", "I/355/gaiadr3", "I/358/vclassre")


def nondaily(period):
    return all(abs(period * multiplier - 1) > 0.006 for multiplier in (1, 2, 3, 4, 5))


def overview(row):
    source, ra, dec = (row[field] for field in ("source_id", "ra", "dec"))
    center = f"{ra} {float(dec):+}"
    catalog = {}
    for name in CATALOGS:
        try:
            catalog[name] = vizier({"-source": name, "-c": center,
                                    "-c.rs": 60 if name == "I/355/gaiadr3" else 12,
                                    "-out.max": 60})
        except (OSError, ValueError) as error:
            catalog[name] = {"error": str(error)}
    try:
        sectors = json.loads(get(TESS + "/sector", {"ra": ra, "dec": dec}))["results"]
    except (OSError, ValueError, KeyError) as error:
        sectors = {"error": str(error)}
    (DATA / f"{source}-catalogs.json").write_text(
        json.dumps({"catalogs": catalog, "sectors": sectors}, indent=2), encoding="utf-8"
    )
    brief = {key: [(x.get("Name"), x.get("Type") or x.get("Class"),
                    x.get("Period") or x.get("Per")) for x in value]
             for key, value in catalog.items() if key != "I/355/gaiadr3"
             and isinstance(value, list)}
    print(source, row["period"], "catalogs", brief,
          "TESS", [part["sector"] for part in sectors] if isinstance(sectors, list) else sectors,
          flush=True)


def cutout(row, sector):
    source, ra, dec = (row[key] for key in ("source_id", "ra", "dec"))
    path = DATA / f"{source}-TESS-{sector}.zip"
    if not path.exists():
        data = get(TESS + "/astrocut", {"ra": float(ra), "dec": float(dec), "x": 9, "y": 9,
                                        "units": "px", "sector": int(sector)})
        with ZipFile(BytesIO(data)) as archive:
            if not any(name.endswith(".fits") for name in archive.namelist()):
                raise RuntimeError(f"No FITS in TESSCut for {source} sector {sector}")
        path.write_bytes(data)
    with ZipFile(path) as archive:
        name = next(n for n in archive.namelist() if n.endswith(".fits"))
        with fits.open(BytesIO(archive.read(name))) as hdus:
            table = hdus[1].data
            hdr = hdus[1].header
            t = np.array(table["TIME"]) + hdr["BJDREFI"] + hdr.get("BJDREFF", 0) - REFERENCE
            cube = np.array(table["FLUX"], dtype=float)
            quality = np.array(table["QUALITY"])
    valid = np.isfinite(t) & np.isfinite(cube).all(axis=(1, 2)) & (quality == 0)
    return t[valid], cube[valid]


def tess_test(row, sector):
    t, cube = cutout(row, sector)
    border = np.ones((9, 9), dtype=bool)
    border[1:-1, 1:-1] = False
    sky = np.median(cube[:, border], axis=1)
    stamp = cube - sky[:, None, None]
    raw = stamp[:, 3:6, 3:6].sum(axis=(1, 2))
    # Divide by a running two-day median to remove broad instrumental drifts.
    left = np.searchsorted(t, t - 1)
    right = np.searchsorted(t, t + 1, side="right")
    baseline = np.array([np.median(raw[a:b]) for a, b in zip(left, right)])
    valid = (raw > 0) & (baseline > 0)
    t, stamp = t[valid], stamp[valid]
    mag = -2.5 * np.log10(raw[valid] / baseline[valid])
    p, epoch, w = (float(row[name]) for name in ("period", "epoch", "width"))
    epoch -= REFERENCE
    stats = assess(t, mag, p, epoch, w)
    delta = (t - epoch + p / 2) % p - p / 2
    inner, outer = abs(delta) < w / 2, abs(delta) > min(p * 0.35, w * 1.2)
    events = np.unique(np.round((t[inner] - epoch) / p))
    diff = np.median(stamp[outer], axis=0) - np.median(stamp[inner], axis=0)
    y, x = np.unravel_index(np.argmax(diff), diff.shape)
    print(row["source_id"], "sector", sector, stats, "predicted cycles", len(events),
          "difference peak relative to center", (int(x)-4, int(y)-4), flush=True)
    return t, mag


def main():
    rows = [row for row in read(DATA / "screened.csv")
            if row["group"] == "candidates" and nondaily(float(row["period"]))]
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(overview, rows))
    for row in rows:
        record = json.loads((DATA / f"{row['source_id']}-catalogs.json").read_text())
        if not isinstance(record["sectors"], list):
            continue
        sectors = [entry["sector"] for entry in record["sectors"]]
        if not sectors:
            continue
        for sector in sectors[:2]:
            try:
                t, mag = tess_test(row, sector)
            except (OSError, RuntimeError, ValueError, KeyError) as error:
                print(row["source_id"], "TESS", sector, str(error), flush=True)
                continue
            with (DATA / f"{row['source_id']}-TESS-{sector}.csv").open("w", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(("bjd_tdb", "differential_tess_mag"))
                writer.writerows(zip(t + REFERENCE, mag))


if __name__ == "__main__":
    main()
