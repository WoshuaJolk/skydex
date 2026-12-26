"""Were the finding's 12 "new" binary Cepheids listed as binaries before December 2026?

A run can take several minutes, because the Gaia archive is often slow to answer.
"""
import csv, io, pathlib, time, urllib.parse, urllib.request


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


# Rows for the 12 stars, cut from VizieR tables downloaded on 25 December 2026. The full tables had 253 stars
# (Kervella et al. 2019) and 100 stars (Shetye et al. 2024); a star missing from a file is not in that table.
# https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/623/A116/ceppma
# https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/690/A284 (tables 1, 2 and 3)
here = pathlib.Path(__file__).resolve().parent
table = lambda name: list(csv.DictReader((here / name).open()))

# DR4 source IDs come from the finding's own catalogue.
root = pathlib.Path(__file__).resolve().parents[5]
catalogue = csv.DictReader((root / "findings/code/gaia-dr4-bright-zp-shoes-cepheid-h0/cepheids_75_dr3_dr4_nss.csv").open())
wanted = "YZ-CAR R-CRU V0636-SCO AP-PUP AP-SGR R-MUS RV-SCO KN-CEN RY-CMA BN-PUP VX-PER T-MON".split()
source = {r["name_r21"]: r["dr4_source_id"] for r in catalogue if r["name_r21"] in wanted}
orbit = {}
for o in gaia("SELECT source_id, period, period_error, solution_type FROM gaiadr4.nss_two_body_orbit "
              f"WHERE solution_type LIKE 'Orbital%' AND source_id IN ({','.join(source.values())}) ORDER BY source_id, solution_type"):
    orbit.setdefault(o["source_id"], []).append(f"{float(o['period']):.1f}+/-{float(o['period_error']):.1f} ({o['solution_type']})")

key = lambda name: name.upper().replace("-", " ").strip()
# Kervella et al. 2019, A&A 623, A116. bintype: B = spectroscopic binary, O = with known orbit (list of Szabados 2003).
# binflag 1 = proper-motion anomaly above 3 sigma; GHGSNR is its significance.
old = {key(r["Name"]): r for r in table("kervella2019_ceppma.csv")}
# Shetye et al. 2024, A&A 690, A284 (VELOCE II): status and orbital periods.
status = {key(r["Cepheid"]): r["Status"] for r in table("shetye2024_table1.csv")}
veloce = {}
for r in table("shetye2024_orbits.csv"):
    veloce.setdefault(key(r["Cepheid"]), []).append(f"{r['Porb']}+/-{r['e_Porb']} ({r['data']})")

print("of the 12 stars,", len(old), "are in the 2019 table and", len(status), "in the 2024 table")
print("name       2019 type  anomaly  2024 status  2024 orbit (d)                          Gaia DR4 orbit (d)")
for name in wanted:
    o = old.get(key(name), {})
    print(f"{name:10s} {o.get('bintype', '?'):9s} {o.get('GHGSNR', '?'):>7s}   {status.get(key(name), '-'):11s} "
          f"{', '.join(veloce.get(key(name), ['-'])):38s}  " + ", ".join(orbit.get(source[name], ["-"])))
