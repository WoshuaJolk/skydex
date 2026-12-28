"""Step 4. Where 2019 CD2 should be on the Sonneberg plates of February 1957. Plate data: Wide-Field Plate Database (VizieR VI/90)."""
import json, urllib.parse, urllib.request
import numpy as np

PLATES = [("SON 6D 205", "1957-Feb-03 01:13", "1957-Feb-03 01:53", "09 02 33", "-00 11 53"),
          ("SON 6D 218", "1957-Feb-04 23:39", "1957-Feb-05 00:29", "09 02 33", "-00 11 53")]
hms = lambda s: sum(float(x) / 60 ** i for i, x in enumerate(s.strip("+-").split())) * (-1 if s[0] == "-" else 1)
for name, a, b, ra0, de0 in PLATES:
    w = {"format": "json", "COMMAND": "'DES=2019 CD2;'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'OBSERVER'",
         "CENTER": "'coord@399'", "COORD_TYPE": "'GEODETIC'", "SITE_COORD": "'11.19,50.38,0.64'", "START_TIME": f"'{a}'", "STOP_TIME": f"'{b}'",
         "STEP_SIZE": "'2'", "QUANTITIES": "'1,4,9,36'", "CSV_FORMAT": "'YES'"}
    t = json.load(urllib.request.urlopen("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(w), timeout=60))["result"]
    print(name, "centre", ra0, de0)
    for row in t.split("$$SOE")[1].split("$$EOE")[0].strip().split("\n"):
        r = [x.strip() for x in row.split(",")]
        ra, de = hms(r[3]) * 15, hms(r[4])
        x, y = (ra - hms(ra0) * 15) * np.cos(np.radians(de)), de - hms(de0)
        print(f"  {r[0]} UT  {r[3]} {r[4]}  {x:+.2f} deg east, {y:+.2f} north of centre  height {float(r[6]):.0f} deg  V {r[7]}  3-sigma {float(r[9]):.0f} x {float(r[10]):.0f} arcsec")
