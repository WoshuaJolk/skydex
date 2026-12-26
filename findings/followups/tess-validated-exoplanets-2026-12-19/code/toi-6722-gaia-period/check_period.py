"""Which period does Gaia DR4 list for TOI-6722, and which period do Gaia's brightness data support?"""
import pathlib, statistics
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


SOURCE = "4721402508488386048"
TESS_PERIOD = 3.961455  # days, from the finding

row, = gaia(f"SELECT transit_period, transit_depth, transit_reference_time FROM gaiadr4.vari_planetary_transit WHERE source_id = {SOURCE}")
gaia_period = float(row["transit_period"])
print(f"Gaia table: period {gaia_period:.6f} d, depth {float(row['transit_depth']):.2f} mmag; TESS period {TESS_PERIOD} d")

# Control: does the same Gaia column agree with known planets?
url = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?" + urllib.parse.urlencode(
    dict(query="select pl_name,gaia_dr3_id,pl_orbper from pscomppars where tran_flag=1 and pl_orbper<10 and sy_gaiamag<13", format="csv"))
planets = {}
for p in csv.DictReader(io.StringIO(fetch(url).decode())):
    if p["gaia_dr3_id"]:
        planets.setdefault(p["gaia_dr3_id"].split()[-1], []).append(float(p["pl_orbper"]))
same = other = 0
for g in gaia("SELECT source_id, transit_period FROM gaiadr4.vari_planetary_transit"):
    if len(planets.get(g["source_id"], [])) == 1:
        if abs(float(g["transit_period"]) / planets[g["source_id"]][0] - 1) < 0.001:
            same += 1
        else:
            other += 1
print(f"control, known transiting planets in that table: period agrees for {same}, differs for {other}")

# Gaia's own brightness data, folded on both periods. TESS mid-transit time from the NASA TOI table.
url = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+pl_orbper,pl_tranmid,pl_trandurh+from+toi+where+toi=6722.01&format=csv"
toi, = csv.DictReader(io.StringIO(fetch(url).decode()))
# gaia_g_photometry.csv holds the two needed columns of this public file, downloaded on 25 December 2026:
# https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=4721402508488386048&DATA_STRUCTURE=DATAMODEL_GAIA&RELEASE=Gaia%20DR4&FORMAT=csv
rows = csv.DictReader(pathlib.Path(__file__).with_name("gaia_g_photometry.csv").open())
points = [(float(r["g_obs_time"]) + 2455197.5, float(r["g_mag"])) for r in rows]
middle = statistics.median(m for _, m in points)
for name, period, start in (("TESS", TESS_PERIOD, float(toi["pl_tranmid"])),
                            ("Gaia table", gaia_period, float(row["transit_reference_time"]) + 2455197.5)):
    half = 0.45 * float(toi["pl_trandurh"]) / 24
    inside = [1000 * (m - middle) for t, m in points if abs((t - start + period / 2) % period - period / 2) < half]
    print(f"{name} period: {len(inside)} of {len(points)} points fall in transit, mean dimming {statistics.mean(inside):.1f} mmag;"
          f" each: {' '.join(f'{x:.0f}' for x in inside)}")
