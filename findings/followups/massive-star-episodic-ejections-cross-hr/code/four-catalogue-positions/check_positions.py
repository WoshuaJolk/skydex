"""Compare the 15 positions in catalog_15.csv with Gaia DR4 positions for the source IDs in the same rows.

The author corrected four rows on 28 December 2026 (commit 89254a7). rows_before_fix.csv keeps those four rows
as first published (commit 830a1e1), so that the script shows both the error and the fix.
"""
import math, pathlib
import csv, io, time, urllib.parse, urllib.request


def fetch(url, form=None):
    """Download a public URL, trying up to five times because the archives time out at busy hours."""
    body = urllib.parse.urlencode(form).encode() if form else None
    for wait in (5, 15, 30, 60, 0):
        try:
            return urllib.request.urlopen(url, body, timeout=60).read()
        except OSError as error:
            last = error
            time.sleep(wait)
    raise SystemExit(f"{url.split('?')[0]} failed: {last}")


def gaia(query):
    """Run one ADQL query on the public Gaia archive. No login needed."""
    form = dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=query)
    return list(csv.DictReader(io.StringIO(fetch("https://gea.esac.esa.int/tap-server/tap/sync", form).decode())))


root = pathlib.Path(__file__).resolve().parents[5]
rows = list(csv.DictReader((root / "findings/code/massive-star-episodic-ejections-cross-hr/catalog_15.csv").open()))
ids = ",".join(r["gaia_dr4_source_id"] for r in rows)
gaia_pos = {g["source_id"]: g for g in gaia(f"SELECT source_id, ra, dec, phot_g_mean_mag FROM gaiadr4.gaia_source WHERE source_id IN ({ids})")}


def separation(ra1, dec1, ra2, dec2):
    a, b, c, d = map(math.radians, (ra1, dec1, ra2, dec2))
    h = math.sin((d - b) / 2) ** 2 + math.cos(b) * math.cos(d) * math.sin((c - a) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(h))) * 3600


def compare(title, table):
    print(title)
    print("name                     offset(arcsec)  Gaia RA      Gaia Dec     G: catalogue / Gaia")
    for r in table:
        g = gaia_pos[r["gaia_dr4_source_id"]]
        ra, dec = float(g["ra"]), float(g["dec"])
        off = separation(float(r["ra_deg"]), float(r["dec_deg"]), ra, dec)
        print(f"{r['name']:24s} {off:12.2f}   {ra:11.6f} {dec:11.6f}   {r['G_mag']} / {float(g['phot_g_mean_mag']):.2f}")


before = pathlib.Path(__file__).with_name("rows_before_fix.csv")
compare("FOUR ROWS AS FIRST PUBLISHED", list(csv.DictReader(before.open())))
compare("ALL 15 ROWS IN THE CURRENT TABLE", rows)
