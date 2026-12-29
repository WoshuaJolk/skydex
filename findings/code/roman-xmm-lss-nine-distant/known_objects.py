#!/usr/bin/env python3
"""Ask the Minor Planet Center's MPChecker what is near each object. Needs numpy, pandas and network.

Sends the positions in objects.csv to minorplanetcenter.net. The places it returns are for the
centre of the Earth, so the radius is 45 arcmin: from Roman, a body 2 au away can appear up to
about 20 arcmin off. Prints everything slower than 5 arcsec per hour, next to our own motion.
"""
from pathlib import Path
import html
import re
import urllib.parse
import urllib.request
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
URL = "https://www.minorplanetcenter.net/cgi-bin/mpcheck.cgi"
LINE = re.compile(r"\s+([\d.]+[EW])\s+([\d.]+[NS])\s+(\d+)([+-])\s+(\d+)([+-])")


def sexagesimal(x):
    s = round(abs(x) * 3600, 2)
    return f"{'-' if x < 0 else ''}{int(s // 3600):02d} {int(s % 3600 // 60):02d} {s % 60:05.2f}"


positions = pd.read_csv(HERE / "astrometry.csv")
for r in pd.read_csv(HERE / "objects.csv").itertuples():
    g = positions[positions.object == r.object]
    hours = (g.mjd_utc - g.mjd_utc.mean()) * 24
    east = np.polyfit(hours, g.ra_deg * np.cos(np.radians(r.dec_deg)) * 3600, 1)[0]
    north = np.polyfit(hours, g.dec_deg * 3600, 1)[0]
    t = pd.Timestamp("1858-11-17") + pd.Timedelta(days=r.mjd_utc)
    form = dict(year=t.year, month=f"{t.month:02d}", day=f"{t.day + r.mjd_utc % 1:.3f}", which="pos", ra=sexagesimal(r.ra_deg / 15),
                decl=sexagesimal(r.dec_deg), TextArea="", radius="45", limit="30.0", oc="500", sort="d", mot="h", tmot="s",
                pdes="u", needed="f", ps="n", type="p")
    page = urllib.request.urlopen(URL, urllib.parse.urlencode(form).encode(), timeout=100).read().decode(errors="replace")
    found = [(line[:25].strip(), m) for line in html.unescape(re.sub("<[^>]+>", "", page)).splitlines() if (m := LINE.search(line))]
    print(f"{r.object}: moves {east:+.1f} east, {north:+.1f} north arcsec/h; {len(found)} known bodies within 45 arcmin")
    for name, m in found:
        e, n = int(m[4] + m[3]), int(m[6] + m[5])
        if np.hypot(e, n) < 5:
            print(f"    {name}: {m[1]} {m[2]} arcmin away, moves {e:+d} east, {n:+d} north")
