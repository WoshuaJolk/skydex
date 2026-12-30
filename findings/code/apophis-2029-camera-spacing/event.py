import numpy as np
from pathlib import Path
import requests, json
from urllib.parse import urlencode


def getseries(key, t, site):
    p = Path("histobs") / key
    p.parent.mkdir(exist_ok=True)
    params = dict(
        format="json",
        COMMAND="'99942;'",
        OBJ_DATA="'NO'",
        MAKE_EPHEM="'YES'",
        EPHEM_TYPE="'OBSERVER'",
        CENTER="'coord@399'",
        COORD_TYPE="'GEODETIC'",
        SITE_COORD="'%.8f,%.8f,%.4f'" % site,
        TLIST='"'
        + ",".join(
            "%.11f" % (2440587.5 + (t.timestamp() + x) / 86400) for x in (-0.5, 0, 0.5)
        )
        + '"',
        QUANTITIES="'1,4,9,20,36,37'",
        TIME_DIGITS="'FRACSEC'",
        CSV_FORMAT="'YES'",
        ANG_FORMAT="'DEG'",
        EXTRA_PREC="'YES'",
    )
    u = "https://ssd.jpl.nasa.gov/api/horizons.api?" + urlencode(params)
    if not p.exists():
        r = requests.get(u, timeout=30)
        r.raise_for_status()
        if "$$SOE" not in r.json()["result"]:
            raise ValueError(r.json()["result"][:160])
        p.write_bytes(r.content)
        with open("historyqueries", "a") as f:
            print(key, u, file=f)
    s = json.loads(p.read_bytes())["result"].split("$$SOE")[1].split("$$EOE")[0].strip()
    return np.array(
        [[float(x.split(",")[q]) for q in (3, 4, 6, 9)] for x in s.splitlines()]
    )
