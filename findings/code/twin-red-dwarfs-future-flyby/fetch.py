"""Rebuild visits.csv for the twins from the public Gaia archive. Needs numpy. The archive can take a few minutes per star.

Every row is one visit: the average of up to nine CCD positions along the scan, relative to star A's catalogue place.
"""
import csv
import io
import sys
import urllib.request
import numpy as np

A, B = 6645929245896087296, 6645929250192901760
RA0, DEC0 = 294.5112540541754, -51.62131390926632
SEP, PA = 285.98547, np.radians(135.0512192032291)       # Gaia DR4 nss_resolved_pair: separation (mas) and position angle
URL = ("https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{}&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv"
       "&DATA_STRUCTURE=DATAMODEL_GAIA&RELEASE=Gaia+DR4")
csv.field_size_limit(10**8)


def numbers(s):
    conv = {"NaN": np.nan, "null": np.nan, "": np.nan, "true": 1.0, "false": 0.0}
    return np.array([conv[v.strip()] if v.strip() in conv else float(v) for v in s.strip("()").split(",")])


def table(source_id, folder=None):
    if folder:
        text = open(f"{folder}/ep_EPOCH_ASTROMETRY_{source_id}.csv").read()
    else:
        text = urllib.request.urlopen(URL.format(source_id), timeout=600).read().decode()
    return csv.DictReader(io.StringIO(text))


out = csv.writer(open("visits.csv", "w", newline=""))
out.writerow("star,year,scan_angle_deg,parallax_factor,position_mas,error_mas,star_separation_along_scan_mas,seen_apart".split(","))
cosd = np.cos(np.radians(DEC0))
for star, sid in (("A", A), ("B", B)):
    for q in table(sid, sys.argv[1] if len(sys.argv) > 1 else None):
        y, e, t, p = (numbers(q[c])[1:] for c in ("centroid_pos_al", "centroid_pos_error_al", "obs_time_tcb", "scan_pos_angle"))
        g = np.isfinite(y) & np.isfinite(e) & (e > 0)
        if g.sum() < 4:
            continue
        g &= np.abs(y - np.median(y[g])) < 8
        if g.sum() < 4:
            continue
        a = np.radians(np.median(p[g]))
        shift = (float(q["ra0"]) - RA0) * cosd * 3.6e6 * np.sin(a) + (float(q["dec0"]) - DEC0) * 3.6e6 * np.cos(a)
        out.writerow([star, f"{np.median(t[g])*1e-9/86400/365.25+2010:.5f}", f"{np.degrees(a):.4f}", f"{float(q['parallax_factor_al']):.5f}",
                      f"{np.average(y[g], weights=e[g]**-2)+shift:.4f}", f"{max(np.std(y[g])/np.sqrt(g.sum()), .05):.4f}",
                      f"{SEP*np.cos(a-PA):.2f}", int(q["multipeak"].strip().lower() == "true")])
