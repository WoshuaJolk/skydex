"""Public inputs for geometry.py and kernel_check.py. Run from this directory."""

from pathlib import Path
from time import sleep

import requests

ROOT = Path("geo_data")
SC = "TESS_EPH_DEF_2025002_21.bsp"
SRC = 3351221766842135168
SITE = "500@-95"
SSB = "500@0"
HTTP = requests.Session()
HTTP.trust_env = False


def horizons(file, body, center=SSB, correction="NONE"):
    out = ROOT / (file + ".txt")
    if out.exists():
        return
    params = dict(
        COMMAND=body,
        CENTER=center,
        MAKE_EPHEM="YES",
        START_TIME="2024-12-22 18:20:00",
        STOP_TIME="2024-12-22 19:00:00",
        STEP_SIZE="1 m",
        CSV_FORMAT="YES",
    )
    if file == "angles":
        params.update(
            EPHEM_TYPE="OBSERVER",
            QUANTITIES="1,3,20,36,37,38,39",
            EXTRA_PREC="YES",
            ANG_FORMAT="DEG",
            TIME_DIGITS="FRACSEC",
        )
    else:
        params.update(
            EPHEM_TYPE="VECTORS", VEC_TABLE="2", OUT_UNITS="KM-S", REF_PLANE="FRAME", VEC_CORR=correction
        )
    resp = HTTP.get(
        "https://ssd.jpl.nasa.gov/api/horizons.api",
        params={"format": "json", **{k: f"'{v}'" for k, v in params.items()}},
        timeout=60,
    )
    resp.raise_for_status()
    txt = resp.json()["result"]
    if "$$EOE" not in txt:
        raise ValueError(file)
    if body == "888;" and "JPL#76" not in txt:
        print("Warning: new orbit solution. Expect changed predictions.")
    out.write_text(txt)


def gaia(rel, table="gaia_source"):
    out = ROOT / (f"gaia{rel}.csv" if table == "gaia_source" else f"{table}.csv")
    if out.exists():
        return
    adql = f"SELECT * FROM gaiadr{rel}.{table} WHERE source_id={SRC}"
    base = "https://gea.esac.esa.int/tap-server/tap/async"
    job = HTTP.post(
        base,
        data=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=adql, PHASE="RUN"),
        timeout=90,
        allow_redirects=False,
    )
    url = job.headers.get("Location", "")
    if not url.startswith(base + "/"):
        raise ValueError("Gaia TAP submission failed")
    for _ in range(60):
        sleep(3)
        phase = HTTP.get(url + "/phase", timeout=90).text.strip()
        if phase == "COMPLETED":
            data = HTTP.get(url + "/results/result", timeout=120)
            if data.ok and str(SRC) in data.text:
                out.write_bytes(data.content)
                return
            break
        if phase in ("ERROR", "ABORTED"):
            break
        if phase == "PENDING":
            HTTP.post(url + "/phase", data={"PHASE": "RUN"}, timeout=60)
    raise ValueError("Gaia TAP job failed. Retry later.")


def get(file, url):
    out = ROOT / file
    if out.exists():
        return
    resp = HTTP.get(url, timeout=90)
    resp.raise_for_status()
    if file == SC and not resp.content.startswith(b"DAF/SPK"):
        raise ValueError(file)
    if resp.content.lstrip().startswith(b"<"):
        raise ValueError(file)
    out.write_bytes(resp.content)


if __name__ == "__main__":
    ROOT.mkdir(exist_ok=True)
    for name, body in [("tess", "-95"), ("earth", "399"), ("sun", "10"), ("parysatis", "888;")]:
        horizons(name, body)
    horizons("te_rel", "-95", "500@399")
    horizons("sun_tess", "10", SITE)
    horizons("tessgeom", "888;", SITE)
    horizons("testess", "888;", SITE, "LT")
    horizons("angles", "888;", SITE)
    get(SC, "https://archive.stsci.edu/missions/tess/models/" + SC)
    for k, n in [(5820, 62120), (5821, 62127)]:
        base = "https://damit.cuni.cz/projects/damit/"
        get(f"{k}_shape.txt", base + f"stored_files/open/{n}/shape.txt")
        get(f"{k}_spin.txt", base + f"generated_files/open/AsteroidModel/{k}/spin.txt")
    for rel in (3, 4):
        gaia(rel)
    gaia(4, "ap_xp")
