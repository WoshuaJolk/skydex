"""Fetch the public metadata used in the APPLAUSE DR4 plate audit."""

import csv
import json
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree


TAP = "https://www.plate-archive.org/tap/sync"
CLOCKS = (
    "https://raw.githubusercontent.com/damianfye/applause-plate-clocks/main/results/"
)
from audit_plate_dates import DATA
NS = {"v": "http://www.ivoa.net/xml/VOTable/v1.3"}
QUERIES = {
    "tartu_exposures": """
        SELECT p.plate_id, p.plate_num, p.wfpdb_id, p.numexp, p.method_code,
               p.date_orig, p.site_longitude, p.site_latitude, p.notes,
               ex.exposure_id, ex.exposure_num, ex.object_name,
               ex.object_type_code, ex.ra_icrs, ex.dec_icrs, ex.flag_time,
               ex.date_orig_start, ex.time_orig_start, ex.ut_start, ex.jd_start,
               ex.ut_mid, ex.jd_mid, ex.ut_end, ex.jd_end, ex.exptime, ex.num_sub
        FROM applause_dr4.plate AS p JOIN applause_dr4.exposure AS ex
            ON p.plate_id = ex.plate_id
        WHERE p.archive_id = 301 AND ex.archive_id = 301
        ORDER BY ex.exposure_id
    """,
    "tartu_counts": """
        SELECT COUNT(DISTINCT p.plate_id) AS plates,
               COUNT(ex.exposure_id) AS exposures
        FROM applause_dr4.plate AS p LEFT JOIN applause_dr4.exposure AS ex
            ON p.plate_id = ex.plate_id
        WHERE p.archive_id = 301
    """,
    "tartu_logpages": """
        SELECT rel.plate_id, lp.logpage_id, lp.logpage_type, lp.page_num
        FROM applause_dr4.plate_logpage AS rel JOIN applause_dr4.logpage AS lp
            ON rel.logpage_id = lp.logpage_id
        WHERE lp.archive_id = 301
        ORDER BY rel.plate_id, lp.logpage_id
    """,
    "tartu_solutions": """
        SELECT plate_id, solution_id, solution_num, scan_id, ra_icrs, dec_icrs,
               fov1, fov2, pixel_scale, num_gaia_edr3
        FROM applause_dr4.solution
        WHERE archive_id = 301
        ORDER BY plate_id, solution_id
    """,
    "three_exposure_records": """
        SELECT plate_id, exposure_id, exposure_num, date_orig_start, date_orig_end,
               time_orig_start, time_orig_end, ut_start, ut_mid, ut_end, exptime
        FROM applause_dr4.exposure
        WHERE plate_id IN (48984,49658,50534)
        ORDER BY plate_id, exposure_num
    """,
    "juno_sources": """
        SELECT sc.source_id, sc.solution_num, sc.ra_icrs, sc.dec_icrs,
               sc.ra_error, sc.dec_error, sc.gaiaedr3_id, sc.gaiaedr3_dist,
               sc.sextractor_flags, sc.natmag, sc.dist_edge
        FROM applause_dr4.source_calib AS sc
        WHERE sc.plate_id = 50534 AND sc.scan_id = 44309
            AND sc.ra_icrs BETWEEN 107.13 AND 107.44
            AND sc.dec_icrs BETWEEN 10.36 AND 10.69
        ORDER BY sc.source_id
    """,
    "juno_wcs": """
        SELECT plate_id, solution_num, stc_polygon, header_wcs
        FROM applause_dr4.solution WHERE plate_id = 50534
        ORDER BY solution_num
    """,
}


def tap_rows(query):
    params = urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "MAXREC": 20000, "QUERY": " ".join(query.split())}
    )
    with urlopen(f"{TAP}?{params}", timeout=45) as response:
        root = ElementTree.parse(response).getroot()
    statuses = root.findall(".//v:INFO[@name='QUERY_STATUS']", NS)
    if not statuses or any(status.get("value") != "OK" for status in statuses):
        raise RuntimeError(f"TAP query failed: {[status.text for status in statuses]}")
    table = root.find("./v:RESOURCE/v:TABLE", NS)
    if table is None:
        raise RuntimeError("Successful TAP response had no result table")
    header = [field.attrib["name"] for field in table.findall("v:FIELD", NS)]
    rows = [
        [cell.text or "" for cell in row.findall("v:TD", NS)]
        for row in table.findall("v:DATA/v:TABLEDATA/v:TR", NS)
    ]
    if any(len(row) != len(header) for row in rows):
        raise RuntimeError("TAP response row width does not match its schema")
    return header, rows


def main():
    DATA.mkdir(exist_ok=True)
    for name, query in QUERIES.items():
        header, rows = tap_rows(query)
        with (DATA / f"{name}.csv").open("w", newline="", encoding="utf-8") as stream:
            csv.writer(stream).writerows([header, *rows])
        print(f"{name}: {len(rows)} rows")
    for name in ("tautenburg_401_plate_clocks.csv", "clocks_applause.csv", "dr4_logged_times.csv"):
        with urlopen(CLOCKS + name, timeout=45) as response:
            (DATA / name).write_bytes(response.read())
    horizons = {
        "COMMAND": "3;", "EPHEM_TYPE": "OBSERVER", "CENTER": "075@399",
        "START_TIME": "1980-03-07 17:00", "STOP_TIME": "1980-03-10 06:00",
        "STEP_SIZE": "5 m", "QUANTITIES": "1,3,4,9", "ANG_FORMAT": "DEG",
        "EXTRA_PREC": "YES", "CSV_FORMAT": "YES",
    }
    params = urlencode({"format": "text", **{key: f"'{value}'" for key, value in horizons.items()}})
    with urlopen(f"https://ssd.jpl.nasa.gov/api/horizons.api?{params}", timeout=45) as response:
        ephemeris = response.read().decode()
    if "$$SOE" not in ephemeris or "Center-site name: Tartu" not in ephemeris:
        raise RuntimeError("Horizons response had no Tartu ephemeris")
    (DATA / "juno_horizons.txt").write_text(ephemeris, encoding="utf-8")

    gaia_query = """
        SELECT source_id, ra, dec, pmra, pmdec, phot_g_mean_mag
        FROM gaiadr3.gaia_source
        WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', 107.255, 10.489, 0.075))
    """
    params = urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
                        "QUERY": " ".join(gaia_query.split())})
    gaia_endpoints = (
        "https://gea.esac.esa.int/tap-server/tap/sync",
        "https://gaia.ari.uni-heidelberg.de/tap/sync",
    )
    for endpoint in gaia_endpoints:
        try:
            with urlopen(f"{endpoint}?{params}", timeout=45) as response:
                gaia = response.read()
        except HTTPError as error:
            if error.code < 500 or endpoint == gaia_endpoints[-1]:
                raise
            print(f"Gaia archive returned HTTP {error.code}; trying the ARI mirror")
        else:
            break
    gaia_rows = csv.reader(gaia.decode("utf-8-sig").splitlines())
    columns = next(gaia_rows, [])
    if columns != ["source_id", "ra", "dec", "pmra", "pmdec", "phot_g_mean_mag"]:
        raise RuntimeError("Gaia service did not return the expected CSV")
    (DATA / "juno_gaia.csv").write_bytes(gaia)
    print(f"Gaia field: {len(gaia.splitlines()) - 1} stars")

    mpc = Request(
        "https://data.minorplanetcenter.net/api/get-obs",
        data=json.dumps({"desigs": ["Juno"], "output_format": ["ADES_DF"]}).encode(),
        headers={"Content-Type": "application/json"},
        method="GET",
    )
    with urlopen(mpc, timeout=45) as response:
        observations = json.load(response)[0]["ADES_DF"]
    if not isinstance(observations, list):
        raise RuntimeError("Unexpected MPC observation record format")
    tartu = [row for row in observations if str(row.get("stn")).zfill(3) == "075"]
    march = [row for row in tartu if str(row.get("obstime", "")).startswith("1980-03")]
    (DATA / "juno_mpc_tartu.json").write_text(json.dumps(tartu, indent=2), encoding="utf-8")
    print(f"MPC: {len(observations)} Juno observations, {len(tartu)} from Tartu, "
          f"{len(march)} in March 1980")


if __name__ == "__main__":
    main()
