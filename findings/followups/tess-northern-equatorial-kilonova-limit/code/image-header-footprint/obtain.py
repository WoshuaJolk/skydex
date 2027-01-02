"""Retrieve the catalogue once and only the first 31,680 bytes of each FFI."""

import csv
from pathlib import Path
import requests
import time
from urllib.parse import urlencode
import hashlib

here = Path(__file__).resolve().parent
url = "https://vizier.idia.ac.za/viz-bin/asu-tsv?" + urlencode(
    {
        "-source": "VII/291/gladep",
        "dL": "3..150",
        "DEJ2000": ">=-20",
        "-out": "GLADE+,RAJ2000,DEJ2000,dL,Type,f_zcmb,e_dL,Bmag",
        "-out.max": "unlimited",
    }
)


def fetch():
    if not Path("all.tsv").exists():
        r = requests.get(url, timeout=300)
        r.raise_for_status()
        assert b"GLADE+\tRAJ2000" in r.content and b"#ERROR" not in r.content
        Path("all.tsv").write_bytes(r.content)
    Path("tessh").mkdir(exist_ok=True)
    with (here / "images.csv").open() as f:
        for row in csv.DictReader(f):
            name = row["name"]
            out = Path("tessh") / name
            y, day, s, c, d = name[4:8], name[8:11], name[18:23], name[24], name[26]
            uri = f"https://stpubdata.s3.amazonaws.com/tess/public/ffi/{s}/{y}/{day}/{c}-{d}/{name}"
            if not out.exists():
                time.sleep(1.1)
                with requests.get(
                    uri, headers={"Range": "bytes=0-31679"}, stream=True, timeout=60
                ) as r:
                    if r.status_code != 206:
                        raise RuntimeError((r.status_code, name))
                    b = r.content
                assert hashlib.sha256(b).hexdigest() == row["sha256"]
                out.write_bytes(b)


if __name__ == "__main__":
    fetch()
