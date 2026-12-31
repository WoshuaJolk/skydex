"""Pin public inputs, then read selected CANUCS DR1 FITS cells at their byte offsets."""

import csv
import gzip
import hashlib
import os
import re
import shutil
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

import numpy as np

HERE = Path(__file__).resolve().parent
QUANTITIES = ("MU", "MU_RAD", "MU_TAN")
LENS = [key + q for key in QUANTITIES for q in ("", "_16", "_50", "_84")]
FLAGS = [
    "FLAG_EXCLUDE",
    "FLAG_POINTSRC",
    "FLAG_NIRCAM",
    "FLAG_HIGH_BCGCONTAMI",
    "USE_PHOT",
    "USE_PHOT_APER03",
]
TYPES = {
    "D": ">f8",
    "K": ">i8",
    "J": ">i4",
    "I": ">i2",
    "E": ">f4",
    "A": "S1",
    "B": "u1",
    "L": "S1",
}
FORM = dict(SOURCE="K", RA="D", DEC="D", Z_ML="E", Z_SPEC="D", Z_Q="K")
FORM.update(dict.fromkeys(FLAGS, "L"))
FORM.update(dict.fromkeys(LENS, "D"))


def manifest(file="inputs.csv"):
    with (HERE / file).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check_file(file, row):
    if file.stat().st_size != int(row["bytes"]):
        raise ValueError(f"Length changed for {file.name}")
    with file.open("rb") as f:
        actual = hashlib.file_digest(f, "sha256").hexdigest()
    if actual != row["sha256"]:
        raise ValueError(f"SHA256 changed for {file.name}. Check for a reissue.")


def obtain(cache, row, download):
    """Never replace a cached input when a release changes."""
    url = row["url"]
    if not url.startswith(
        (
            "https://archive.stsci.edu/hlsps/canucs/dr1/",
            "https://cadc-west-01.canfar.net/vault/files/canucs/CANUCS_DR1/",
        )
    ):
        raise ValueError("Unexpected archive")
    dest = cache / url.rsplit("/", 1)[-1]
    if dest.is_file():
        check_file(dest, row)
        return dest
    if not download:
        raise FileNotFoundError(f"Supply {dest} or pass --download")
    cache.mkdir(exist_ok=True, parents=True)
    print("Reading", url, flush=True)
    with NamedTemporaryFile(dir=cache, delete=False) as f:
        part = Path(f.name)
    try:
        with urlopen(url, timeout=180) as inp, part.open("wb") as out:
            shutil.copyfileobj(inp, out, length=2**20)
        check_file(part, row)
        os.replace(part, dest)
    finally:
        part.unlink(missing_ok=True)
    return dest


def header(f):
    # Only numeric or simple string keywords needed for these fixed-width tables.
    result = {}
    while True:
        chunk = f.read(2880)
        if len(chunk) != 2880:
            raise ValueError("Short FITS header")
        for j in range(0, 2880, 80):
            line = chunk[j : j + 80].decode("ascii")
            key = line[:8].strip()
            if key == "END":
                return result
            if line[8:10] == "= ":
                result[key] = line[10:].split("/", 1)[0].strip().strip("'").strip()


def read_table(path):
    """Release-specific reader. Keep the original big-endian doubles, including NaN bits."""
    with (gzip.open if path.suffix == ".gz" else open)(path, "rb") as f:
        prim, h = header(f), header(f)
        if prim["NAXIS"] != "0" or h["XTENSION"] != "BINTABLE" or h["PCOUNT"] != "0":
            raise ValueError("Unexpected HDU layout")
        width, n = int(h["NAXIS1"]), int(h["NAXIS2"])
        offsets = {}
        start = 0
        for i in range(1, int(h["TFIELDS"]) + 1):
            key, form = h[f"TTYPE{i}"], h[f"TFORM{i}"]
            match = re.fullmatch(r"(\d*)([DEKJIABL])", form)
            if not match:
                raise ValueError(f"Unsupported TFORM {form}")
            count, tag = int(match[1] or 1), match[2]
            if key in FORM:
                if (
                    key in offsets
                    or count != 1
                    or tag != FORM[key]
                    or any(p + str(i) in h for p in ("TSCAL", "TZERO", "TNULL"))
                ):
                    raise ValueError(f"Unexpected encoding for {key}")
                offsets[key] = start
            start += count * np.dtype(TYPES[tag]).itemsize
        if start != width or set(offsets) != set(FORM) or len(set(offsets.values())) != len(FORM):
            raise ValueError("Changed binary table layout")
        body = f.read(n * width)
        if len(body) != n * width:
            raise ValueError("Short binary table")
    cols = {}
    for key, start in offsets.items():
        v = np.ndarray(
            n, dtype=TYPES[FORM[key]], buffer=body, offset=start, strides=(width,)
        ).copy()
        if key in FLAGS:
            if not np.isin(v, [b"T", b"F"]).all():
                raise ValueError("Undefined logical field")
            v = v == b"T"
        cols[key] = v
    if len(np.unique(cols["SOURCE"])) != n:
        raise ValueError("Repeated identifier within field")
    return cols, offsets


def field_data(cache, field, download, mast_only=False):
    entries = {row["archive"]: row for row in manifest() if row["field"] == field}
    a, offsets = read_table(obtain(cache, entries["MAST"], download))
    if mast_only:
        return a, None, offsets
    b, _ = read_table(obtain(cache, entries["CANFAR"], download))
    for k in FORM:
        if k not in ("USE_PHOT", "USE_PHOT_APER03") and a[k].tobytes() != b[k].tobytes():
            raise ValueError(f"Archives disagree on {field} {k}")
    return a, b, offsets


def cohorts(a, b):
    finite = np.isfinite([a[k] for k in LENS]).all(axis=0)
    distinct = finite & (a["MU_RAD"] != a["MU_TAN"])
    positive = distinct & np.all([a[k] > 0 for k in LENS], axis=0)
    groups = dict(finite=finite, distinct=distinct, positive=positive)
    if b is not None:
        flags = (
            a["FLAG_NIRCAM"]
            & ~a["FLAG_POINTSRC"]
            & ~a["FLAG_EXCLUDE"]
            & ~a["FLAG_HIGH_BCGCONTAMI"]
            & a["USE_PHOT"]
            & b["USE_PHOT"]
            & a["USE_PHOT_APER03"]
            & b["USE_PHOT_APER03"]
        )
        clean = positive & flags
        spec = clean & (a["Z_SPEC"] > 0)
        quality = spec & (a["Z_Q"] == 3)
        groups.update(clean=clean, spec=spec, high=quality, high_z5=quality & (a["Z_SPEC"] >= 5))
        groups["high_any_sign"] = distinct & flags & (a["Z_SPEC"] > 0) & (a["Z_Q"] == 3)
    return groups


EXAMPLES = (2125450, 3113377, 1202834)


def bounds(d):
    """Bound the median of |T| conditional on common draws of M = |R*T|.

    For linear percentiles of 100 draws at least 68 have R in [r16,r84].
    At least 84 have M >= m16. At least 52 satisfy both inequalities.
    Intersect with M <= m84 separately to obtain the other endpoint.
    """
    a, b = d["MU_RAD_16"], d["MU_RAD_84"]
    low = d["MU_16"] / np.maximum(abs(a), abs(b))
    high = np.full_like(low, np.inf)
    np.divide(d["MU_84"], np.minimum(abs(a), abs(b)), out=high, where=a * b > 0)
    return low, high


def save(folder, file, rows):
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / file).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
