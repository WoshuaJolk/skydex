"""Retrieve only the public, needed raw OmegaCAM detectors, verifying HDU identity.

The ESO endpoint serves compressed Rice FITS binary tables. Use the stored
FITS block offsets. Validate EXTNAME and detector geometry. No approximate
detector offset is ever used to decode a pixel.
"""

from pathlib import Path
import hashlib, json, requests, time, re, io, sys, random, warnings, fcntl, os
import pandas as pd, numpy as np
from astropy.io import fits
from datetime import datetime, timezone

source = Path(__file__).resolve().parent / "omega_data"
target = (source / "target.csv").read_text().strip().splitlines()[-1]
records = pd.read_csv(source / "receipts.csv").set_index("name")
folder = (
    Path(sys.argv[1]).resolve() / "omega" / target
    if len(sys.argv) > 1
    else Path("cache/omega") / target
)
raw = folder / "raw"
raw.mkdir(parents=True, exist_ok=True)
meta = folder / "receipt"
meta.mkdir(exist_ok=True)
DATA = "https://dataportal.eso.org/dataPortal/file/"
rng = random.Random(520)


def stamp():
    return datetime.now(timezone.utc).strftime("%H:%M:%S")


def digest(b):
    return hashlib.sha256(b).hexdigest()


def detector(r):
    return r.dp_id + "-" + str(r.hdu)


def byte_range(key, a, b):
    assert a >= 0 and b > a and b - a < 17000000
    with requests.get(
        DATA + key,
        headers={"Range": f"bytes={a}-{b-1}", "Accept-Encoding": "identity"},
        stream=True,
        timeout=100,
    ) as r:
        if r.status_code != 206:
            r.raise_for_status()
            raise IOError("Range not honored")
        hdr = re.fullmatch(r"bytes (\d+)-(\d+)/(\d+)", r.headers["Content-Range"])
        x, y, L = map(int, hdr.groups())
        assert x == a and y == b - 1
        data = r.content
        assert len(data) == b - a
    time.sleep(rng.uniform(0.4, 1.1))
    return data, L


def verify(r, file):
    name = detector(r)
    with fits.open(io.BytesIO(file), disable_image_compression=True, memmap=False) as a:
        assert len(a) == 2 and a[0].header["ARCFILE"] == r.dp_id + ".fits"
        hd = a[1]
        h = hd.header
        assert (
            h["ZCMPTYPE"] == "RICE_1" and h["ZNAXIS1"] == 2144 and h["ZNAXIS2"] == 4200
        )
        assert h["ESO DET CHIP INDEX"] == 1 + (r.hdu - 1) % 16
        if "CHECKSUM" in h:
            assert hd.verify_checksum() == 1
        if "DATASUM" in h:
            assert hd.verify_datasum() == 1
        return h


def all_rows():
    name = source / "frozen.csv"
    assert (
        digest(name.read_bytes())
        == "62cdf450529f772715e1c78b2b597b87fba923e3a4f19c4fd882fcce8dba533b"
    )
    return (
        pd.read_csv(name)
        .query("target==@target")
        .sort_values(["utc", "hdu"])
        .reset_index(drop=True)
    )
