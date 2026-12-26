"""Use Gaia DR4's own velocity orbits (SB1) to say which conjunction can lens.

The companion passes in front of the star when nu + omega = 90 deg, with omega taken from the
star's velocity orbit. An astrometric orbit alone leaves omega uncertain by 180 deg.
Times are BTJD = BJD - 2457000. Gaia counts periastron from J2017.5 = BTJD 936.875.

A run can take several minutes, because the Gaia archive is often slow to answer.
"""
import datetime, math, pathlib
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
table = root / "findings/code/gaia-dr4-self-lensing-2027-2029-ephemeris-catalog/untouched_32_self_lensing_2027_2029_ephemeris.csv"
targets = list(csv.DictReader(table.open()))
PRIORITY = ["4082508840278345344", "2184414186297010176", "2042771658131836928", "4189770460160908544",
            "6214889493464322816", "2368073069539461632"]
SLB5 = "5213080743808714112"  # known self-lensing star TIC 272090787


day = lambda btjd: str((datetime.datetime(2000, 1, 1, 12) + datetime.timedelta(days=btjd + 5455)).date())


def conjunction(orbit, angle, near):
    """Time (BTJD) closest to `near` when nu + omega equals `angle` degrees."""
    period, ecc = float(orbit["period"]), float(orbit["eccentricity"])
    nu = math.radians(angle - float(orbit["arg_periastron"]))
    anomaly = 2 * math.atan2(math.sqrt(1 - ecc) * math.sin(nu / 2), math.sqrt(1 + ecc) * math.cos(nu / 2))
    time0 = 936.875 + float(orbit["t_periastron"]) + period * (anomaly - ecc * math.sin(anomaly)) / (2 * math.pi)
    return time0 + round((near - time0) / period) * period


ids = ",".join([t["source_id"] for t in targets] + [SLB5])
orbits = gaia("SELECT source_id, solution_type, period, period_error, eccentricity, arg_periastron, arg_periastron_error, "
              f"t_periastron FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({ids}) ORDER BY source_id, solution_type")
find = lambda source, kind: next((o for o in orbits if o["source_id"] == source and o["solution_type"] == kind), None)

print("CONTROL: known self-lensing star SLB5, measured pulse at BTJD 2284.7913 (arXiv:2612.19298)")
for angle in (90, 270):
    print(f"  velocity orbit, {angle} deg: {conjunction(find(SLB5, 'SB1'), angle, 2284.7913) - 2284.7913:+.2f} d from the pulse")

print("CONTROL: DR4 stars with both an astrometric and a velocity orbit")
pairs = gaia("SELECT TOP 4000 a.source_id, a.arg_periastron AS wa, b.arg_periastron AS wb, a.period AS pa, b.period AS pb "
             "FROM gaiadr4.nss_two_body_orbit AS a JOIN gaiadr4.nss_two_body_orbit AS b ON a.source_id = b.source_id "
             "WHERE a.solution_type = 'Orbital' AND b.solution_type = 'SB1' AND a.arg_periastron_error < 8 "
             "AND b.arg_periastron_error < 8 AND a.period BETWEEN 100 AND 2000 "
             "ORDER BY a.source_id")
turn = [(float(p["wa"]) - float(p["wb"])) % 360 for p in pairs if abs(float(p["pa"]) / float(p["pb"]) - 1) < 0.05]
close = lambda angle: sum(min(abs(t - angle), 360 - abs(t - angle)) < 30 for t in turn)
print(f"  omega differs by 0 deg: {close(0)}, 180 deg: {close(180)}, 90 or 270 deg: {close(90) + close(270)} (of {len(turn)})")

print("TARGETS that have an astrometric orbit in the catalogue and a velocity orbit in DR4")
for t in targets:
    astro, velocity = find(t["source_id"], "Orbital"), find(t["source_id"], "SB1")
    if t["solution_type"] != "Orbital" or not velocity:
        continue
    ratio = float(velocity["period"]) / float(astro["period"])
    name = t["source_id"] + (" (priority)" if t["source_id"] in PRIORITY else "")
    if abs(ratio - 1) > 0.3:
        print(f"  {name}: velocity orbit has another period ({float(velocity['period']):.2f} d); no test")
        continue
    listed = float(t["next_window_btjd"])
    diff = (float(astro["arg_periastron"]) - float(velocity["arg_periastron"])) % 360
    error = math.hypot(float(astro["arg_periastron_error"]), float(velocity["arg_periastron_error"]))
    branch = min((90, 270), key=lambda angle: abs(conjunction(astro, angle, listed) - listed))
    front = 270 if 90 < diff < 270 else 90
    period = float(astro["period"])
    ahead = lambda orbit, angle: next(x for x in (conjunction(orbit, angle, listed) + n * float(orbit["period"]) for n in (0, 1, 2)) if x >= 4406.5)
    print(f"  {name}: omega(astrometry) - omega(velocity) = {diff:.0f} +/- {error:.0f} deg")
    print(f"      listed next window {day(listed)} is the {branch} deg conjunction; companion in front at {front} deg")
    print(f"      first time in front from 2027 on: {day(ahead(astro, front))} (astrometric orbit), {day(ahead(velocity, 90))} (velocity orbit);"
          f" periods {period:.0f} and {float(velocity['period']):.0f} d")

print("TIMING: listed next window, error from the period error alone (rough, a guide only)")
drift = []
for t in targets:
    o = find(t["source_id"], t["solution_type"])
    cycles = abs(float(t["next_window_btjd"]) - 936.875 - float(o["t_periastron"])) / float(o["period"])
    drift.append(cycles * float(o["period_error"]))
print(f"  smallest {min(drift):.1f} d, median {sorted(drift)[len(drift) // 2]:.0f} d, largest {max(drift):.0f} d")

print("ECLIPSERS among the 32 targets (gaiadr4.vari_eclipsing_binary)")
for e in gaia(f"SELECT source_id, frequency, classification_score FROM gaiadr4.vari_eclipsing_binary WHERE source_id IN ({ids}) ORDER BY source_id"):
    print(f"  {e['source_id']}: period {1 / float(e['frequency']):.4f} d, class score {float(e['classification_score']):.2f}")
