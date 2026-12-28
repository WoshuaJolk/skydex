"""Small reader for NASA JPL Horizons position tables."""
import json
import urllib.parse
import urllib.request

import numpy as np

URL = "https://ssd.jpl.nasa.gov/api/horizons.api?"


def ask(query):
    base = {"format": "json", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "CSV_FORMAT": "'YES'"}
    with urllib.request.urlopen(URL + urllib.parse.urlencode({**base, **query}), timeout=90) as f:
        text = json.load(f)["result"]
    if "$$SOE" not in text:
        raise SystemExit(text[-600:])
    return [[p.strip() for p in line.split(",")]
            for line in text.split("$$SOE")[1].split("$$EOE")[0].strip().split("\n")]


def positions(body, start, stop, step):
    """Rows of [Julian date TDB, x, y, z] in km from Earth's centre, ICRF axes."""
    rows = ask({"COMMAND": f"'{body}'", "EPHEM_TYPE": "'VECTORS'", "CENTER": "'500@399'",
                "START_TIME": f"'{start}'", "STOP_TIME": f"'{stop}'", "STEP_SIZE": f"'{step}'",
                "REF_PLANE": "'FRAME'", "REF_SYSTEM": "'ICRF'", "OUT_UNITS": "'KM-S'",
                "VEC_TABLE": "'2'", "TIME_TYPE": "'TDB'"})
    return np.array([[float(r[0])] + [float(v) for v in r[2:5]] for r in rows])
