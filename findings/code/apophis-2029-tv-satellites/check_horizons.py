"""Step 4. Second method: ask Horizons how far Apophis is from a site in the ring itself.

No code is shared with belt.py. Also prints NASA's own error on the 2029 pass."""
import json
import urllib.request

from horizons import ask

with urllib.request.urlopen("https://ssd-api.jpl.nasa.gov/cad.api?des=99942&date-min=2029-01-01"
                            "&date-max=2029-12-31&dist-max=0.05", timeout=60) as f:
    j = json.load(f)
d, au = dict(zip(j["fields"], j["data"][0])), 149597870.7
print("NASA closest approach: %.0f km, 3-sigma range %.0f to %.0f km" % tuple(float(d[k]) * au for k in ("dist", "dist_min", "dist_max")))
for name, lon in (("Eutelsat Konnect", 7.22), ("Eutelsat 9B", 8.99), ("KA-SAT 9A", 9.00), ("Eutelsat 7C", 6.96)):
    rows = ask({"COMMAND": "'DES=2099942;'", "EPHEM_TYPE": "'OBSERVER'", "CENTER": "'coord@399'",
                "COORD_TYPE": "'GEODETIC'", "SITE_COORD": f"'{lon},0,35786.06'",
                "START_TIME": "'2029-Apr-13 20:20'", "STOP_TIME": "'2029-Apr-13 20:55'", "STEP_SIZE": "'2100'",
                "QUANTITIES": "'9,20'", "RANGE_UNITS": "'KM'"})
    km, when = min((float(r[5]), r[0]) for r in rows)
    print(f"  {name:<18}{lon:5.2f} E  {km:6.0f} km at {when} UTC")
