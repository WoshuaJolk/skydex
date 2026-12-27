"""Fetch a bounded Gaia-selected sample and public ZTF light curves."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
GAIA = (
    "https://gea.esac.esa.int/tap-server/tap/sync",
    "https://gaia.aip.de/tap/sync",
    "https://gaia.ari.uni-heidelberg.de/tap/sync",
)
ZTF = "https://db.ztf.snad.space/api/v3/data/dr24/circle/full/json"
VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
FOOTPRINT = """
    s.dec BETWEEN 5 AND 65 AND ABS(s.b) > 25
    AND 1=CONTAINS(POINT('ICRS', s.ra, s.dec), CIRCLE('ICRS', 158, 48, 18))
    AND s.phot_g_mean_mag BETWEEN 13 AND 17
    AND s.ipd_frac_multi_peak <= 4 AND s.ruwe < 1.6
"""
CANDIDATES = """
    SELECT TOP 100 s.source_id, s.ra, s.dec, s.phot_g_mean_mag,
           v.num_selected_g_fov, v.iqr_mag_g_fov, v.skewness_mag_g_fov
    FROM gaiadr3.vari_summary AS v JOIN gaiadr3.gaia_source AS s ON v.source_id=s.source_id
    WHERE {footprint} AND v.num_selected_g_fov >= 35
      AND v.iqr_mag_g_fov BETWEEN 0.04 AND 0.20
      AND v.range_mag_g_fov BETWEEN 0.30 AND 2
      AND v.skewness_mag_g_fov BETWEEN 0.7 AND 4
      AND v.in_vari_eclipsing_binary='false' AND v.in_vari_long_period_variable='false'
    ORDER BY v.iqr_mag_g_fov DESC, s.source_id
""".format(footprint=FOOTPRINT)
CONTROLS = """
    SELECT TOP 6 s.source_id, s.ra, s.dec, s.phot_g_mean_mag, eb.frequency
    FROM gaiadr3.vari_eclipsing_binary AS eb JOIN gaiadr3.gaia_source AS s ON eb.source_id=s.source_id
    WHERE {footprint} AND s.ra BETWEEN 135 AND 165 AND s.dec BETWEEN 35 AND 58
      AND eb.frequency BETWEEN 0.15 AND 4 AND eb.global_ranking > 0.7
    ORDER BY eb.global_ranking DESC, s.source_id
""".format(footprint=FOOTPRINT)


def get(url, params):
    with urlopen(f"{url}?{urlencode(params)}", timeout=35) as response:
        return response.read()


def tap(query, endpoints=GAIA):
    errors = []
    for endpoint in endpoints:
        try:
            return get(endpoint, {"REQUEST": "doQuery", "LANG": "ADQL",
                                  "FORMAT": "csv", "QUERY": " ".join(query.split())})
        except OSError as error:
            errors.append(f"{endpoint}: {error}")
    raise RuntimeError(" | ".join(errors))


def read(path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def vizier(params):
    payload = get(VIZIER, params).decode("utf-8-sig")
    lines = [line for line in payload.splitlines() if line and not line.startswith("#")]
    if len(lines) <= 3:
        return []
    return [{key: value.strip() for key, value in row.items()}
            for row in csv.DictReader([lines[0], *lines[3:]], delimiter="\t")]


def mirror_sample(name, path):
    params = {"-source": "I/358/varisum", "-c": "158.0 +48.0", "-c.rm": 1080,
              "-out": "Source,RA_ICRS,DE_ICRS,Gmagmed,NG,iqrGmag,GmagSkew,dGmag,VEB,VLPV",
              "Gmagmed": "13..17", "NG": ">=35", "iqrGmag": "0.04..0.20",
              "GmagSkew": "0.7..4", "dGmag": "0.30..2",
              "VLPV": "0", "VEB": "0" if name == "candidates" else "1",
              "-sort": "-iqrGmag", "-out.max": 100 if name == "candidates" else 6}
    (DATA / f"{name}.vizier.txt").write_text(f"{VIZIER}?{urlencode(params)}\n")
    records = []
    for item in vizier(params):
        row = dict(zip(("source_id", "ra", "dec", "median_epoch_g_mag", "num_selected_g_fov",
                        "iqr_mag_g_fov", "skewness_mag_g_fov"),
                       (item[key] for key in ("Source", "RA_ICRS", "DE_ICRS", "Gmagmed", "NG",
                                              "iqrGmag", "GmagSkew"))))
        if name == "controls":
            period = vizier({"-source": "I/358/veb", "-out": "Source,Freq",
                             "Source": row["source_id"], "-out.max": 2})
            if len(period) != 1:
                continue
            row["frequency"] = period[0]["Freq"]
        records.append(row)
    if not records:
        raise RuntimeError(f"No {name} from the VizieR mirror")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, records[0])
        writer.writeheader()
        writer.writerows(records)


def lightcurve(row):
    source = row["source_id"]
    path = DATA / "ztf" / f"{source}.json"
    if path.exists():
        return "cached"
    params = {"ra": row["ra"], "dec": row["dec"], "radius_arcsec": 2.52}
    try:
        content = get(ZTF, params)
        if not isinstance(json.loads(content), dict):
            raise RuntimeError("Unexpected SNAD response")
        path.write_bytes(content)
        return "downloaded"
    except (OSError, ValueError, RuntimeError) as error:
        print(f"ZTF {source}: {error}", flush=True)
        return "failed"


def main(limit, metadata_only, mirror):
    (DATA / "ztf").mkdir(exist_ok=True, parents=True)
    for name, query in (("candidates", CANDIDATES), ("controls", CONTROLS)):
        path = DATA / f"{name}.csv"
        if not path.exists() and mirror:
            mirror_sample(name, path)
        elif not path.exists():
            result = tap(query)
            if b"source_id" not in result.splitlines()[0].lower():
                raise RuntimeError(result[:250].decode(errors="replace"))
            path.write_bytes(result)
        rows = read(path)
        if not rows or not {"source_id", "ra", "dec"} <= rows[0].keys():
            raise RuntimeError(f"{name}: no archive records")
        if not mirror:
            (DATA / f"{name}.adql").write_text(query.strip() + "\n", encoding="utf-8")
        if name == "candidates" and limit:
            rows = rows[:limit]
        print(f"{name}: {len(rows)} Gaia sources", flush=True)
        if metadata_only:
            continue
        with ThreadPoolExecutor(max_workers=4) as pool:
            states = list(pool.map(lightcurve, rows))
        print(f"{name}: {states.count('downloaded')} downloaded, "
              f"{states.count('cached')} cached, {states.count('failed')} failed", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--metadata-only", action="store_true")
    parser.add_argument("--mirror", action="store_true")
    args = parser.parse_args()
    main(args.limit, args.metadata_only, args.mirror)
