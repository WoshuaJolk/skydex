"""Check the supplied derived measurements. This does not reprocess raw observations."""
import csv
from pathlib import Path
with Path(__file__).with_name("measurements.csv").open() as f:
    rows = list(csv.DictReader(f))
from math import cos,radians,hypot
a,b=rows
print("minutes apart",round((float(b["mjd_mid"])-float(a["mjd_mid"]))*1440,2))
dx=(float(b["ra"])-float(a["ra"]))*cos(radians(float(a["dec"])))
dy=float(b["dec"])-float(a["dec"])
print("separation between centroids in arcsec",round(3600*hypot(dx,dy),2))
