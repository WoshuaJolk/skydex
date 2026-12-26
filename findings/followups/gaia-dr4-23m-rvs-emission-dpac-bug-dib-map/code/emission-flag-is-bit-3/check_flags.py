"""Which of the finding's 30 strongest emitters carry Gaia's emission flag?

rv_invalid_reason is a bit mask. Gaia's documentation (Tables 6.17 and 6.18) gives
bit 3 = emission_line, bit 23 = outlier_probability, bit 24 = no_rv.
https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu6spe/sec_cu6spe_qa/ssec_cu6spe_postproc.html

A run can take several minutes, because the Gaia archive is often slow to answer.
"""
import pathlib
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
table = root / "findings/code/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/emission_accretors_top30.csv"
ids = ",".join(row["source_id"] for row in csv.DictReader(table.open()))
has = lambda row, bit: int(row["rv_invalid_reason"] or 0) >> bit & 1

rows = gaia("SELECT source_id, external_apparent_grvs, fraction_emission_lines, rv_invalid_reason "
            f"FROM gaiadr4.all_source_rvs WHERE source_id IN ({ids}) ORDER BY external_apparent_grvs")
print("source_id             G_RVS  fraction_em  bit3  bit23  bit24")
for r in rows:
    print(f"{r['source_id']:20s} {float(r['external_apparent_grvs']):6.2f} {float(r['fraction_emission_lines']):9.2f}"
          f" {has(r, 3):6d} {has(r, 23):6d} {has(r, 24):6d}")
print("emission flag (bit 3):", sum(has(r, 3) for r in rows), "of", len(rows))
print("no-velocity flag (bit 24):", sum(has(r, 24) for r in rows), "of", len(rows))

# Control: which bit do stars carry that Gaia itself calls emission-line stars?
stars = gaia("SELECT TOP 2000 rv_invalid_reason FROM gaiadr4.all_source_rvs WHERE fraction_emission_lines > 0.4")
print("control, stars with fraction_emission_lines > 0.4: bit 3 set in", sum(has(r, 3) for r in stars), "of", len(stars))
# Control that separates the bits: stars with bit 24 set and no emission lines measured.
stars = gaia("SELECT TOP 2000 rv_invalid_reason FROM gaiadr4.all_source_rvs "
             "WHERE fraction_emission_lines = 0 AND radial_velocity_single IS NULL AND external_apparent_grvs < 12")
print("control, bright stars with no velocity and no emission: bit 24 in", sum(has(r, 24) for r in stars),
      "| bit 3 in", sum(has(r, 3) for r in stars), "of", len(stars))

# The finding's own null test, turned into an expected count (3 false triggers in 505,381 flipped spectra).
print("false triggers expected in 18,299,738 clean spectra:", round(3 / 505381 * 18299738), "against 159 reported")
