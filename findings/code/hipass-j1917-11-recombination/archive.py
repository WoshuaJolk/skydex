"""Fetch the public Parkes spectra and comparison tables. No registration required."""
from html.parser import HTMLParser
from io import StringIO
from math import cos, radians
from pathlib import Path
from time import sleep
from urllib.parse import urljoin, urlsplit, urlencode
from urllib.request import Request, urlopen

import pandas as pd

VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
ATNF = "https://www.atnf.csiro.au/cgi-bin/multi/release/plotspectrum.cgi"
ALVES = ("https://www.jb.man.ac.uk/research/parkes_rrl_survey/"
         "RRL_data/RRL_H166-167-168a_HIPASS+ZOA_lbv.fits")
WISE = "https://astro.phys.wvu.edu/wise/catalog/WISE_HII_V3.0.csv"
CATALOGS = {
    "hipn": "VIII/89", "hip": "VIII/73", "sigg": "J/ApJS/240/14",
    "glostar": "J/A+A/689/A81", "noir": "J/MNRAS/399/2264",
    "ezoa": "J/MNRAS/489/2907", "alfazoa": "J/AJ/158/234", "hzn": "J/AJ/129/220",
}


def pointings():
    yield 0, 0, "hipspec"
    for k in (1, 2):
        for i in range(-k, k + 1):
            for j in range(-k, k + 1):
                if max(abs(i), abs(j)) == k:
                    yield i * 8, j * 8, f"field_{i}_{j}"
    for x, y in ((32, 0), (-32, 0), (0, 32), (0, -32),
                 (24, 24), (-24, 24), (24, -24), (-24, -24),
                 (48, 0), (-48, 0), (0, 48), (0, -48)):
        yield x, y, f"fieldfar_{x}_{y}"


def coords(east, north):
    if east == north == 0:
        return "19:17:24.0", "+11:53:13"

    def hms(t):
        return f"{int(t//3600):02}:{int(t%3600//60):02}:{t%60:06.3f}"

    ra = 19*3600 + 17*60 + 24 + east*4/cos(radians(11 + 53/60 + 13/3600))
    dec = 11*3600 + 53*60 + 13 + north*60
    return hms(ra), "+" + hms(dec)


def query(url, **params):
    return url + chr(63) + urlencode(params)


def fetch(url, limit=8000000):
    request = Request(url, headers={"User-Agent": "HIPASS-science-audit/1.0"})
    with urlopen(request, timeout=180) as response:
        payload = response.read(limit + 1)
    if not 0 < len(payload) <= limit:
        raise ValueError("Unexpected response size")
    return payload


class FitsLink(HTMLParser):
    url = None

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        href = dict(attrs).get("href", "")
        link = urljoin(ATNF, href)
        parts = urlsplit(link)
        if (parts.scheme == "https" and parts.netloc == urlsplit(ATNF).netloc and
                parts.path == "/cgi-bin/multi/release/download.cgi" and
                "fits" in href.lower()):
            self.url = link


def spectrum(east, north):
    ra, dec = coords(east, north)
    response = fetch(query(ATNF, ra=ra, dec=dec, datasource="hipass", xaxis="freq",
                           lo="1362.6", hi="1426.5", plotstyle="curve", smooth="off"))
    link = FitsLink()
    link.feed(response.decode("latin-1"))
    if link.url is None:
        raise ValueError("No FITS link returned by the ATNF HIPASS plotting service")
    raw = fetch(link.url)
    if not raw.startswith(b"SIMPLE"):
        raise ValueError("Expected a FITS spectrum")
    sleep(1)
    return raw


def downloads(cache, offline=False, stack=True):
    cache.mkdir(parents=True, exist_ok=True)
    def obtain(name, loader):
        f = cache / name
        if f.is_file():
            return
        if offline:
            raise FileNotFoundError(name)
        print("Fetching", name, flush=True)
        for n in range(3):
            try:
                blob = loader()
                break
            except Exception as exc:
                if n == 2:
                    raise RuntimeError(name + " download failed (" + type(exc).__name__ + ")") from None
                sleep(4 * (n + 1))
        f.write_bytes(blob)

    for key, code in CATALOGS.items():
        obtain(key + ".tsv", lambda: fetch(query(VIZIER, **{
            "-source": code, "-out.max": "50000", "-out.all": "1"})))
    obtain("wise.csv", lambda: fetch(WISE))
    for x, y, label in pointings():
        obtain(label + ".fits", lambda: spectrum(x, y))
    if stack:
        obtain("lbv.fits", lambda: fetch(ALVES, 220_000_000))


def first_table(cache, name):
    body = (cache / (name + ".tsv")).read_text(encoding="utf-8")
    rows = [line for line in body.split("#Table")[1].splitlines()
            if line and not line.startswith("#")][1:]
    if not rows[0].startswith("recno") or "truncation" in body.lower():
        raise ValueError("Check VizieR download of " + name)
    df = pd.read_csv(StringIO("\n".join([rows[0]] + rows[3:])), sep="\t", skipinitialspace=True)
    for col in df.select_dtypes(include=["object", "string"]):
        df[col] = df[col].str.strip()
    return df
