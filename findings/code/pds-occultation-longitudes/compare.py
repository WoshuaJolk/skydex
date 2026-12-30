from survey import *
import zipfile, xml.etree.ElementTree as ET, io, re


def parse(z, name):
    n = next(x for x in z.namelist() if "/" + name + "_" in x and x.endswith(".tab"))
    a = ET.fromstring(z.read(n[:-4] + ".xml"))
    v = []
    for row in a.findall(".//{*}Field_Character"):
        t = {r.tag.split("}")[-1]: r.text for r in row}
        v.append((t["name"], int(t["field_location"]) - 1, int(t["field_length"])))
    df = pd.DataFrame(
        [
            {k: line[i : i + j].decode("latin1").strip() for k, i, j in v}
            for line in z.read(n).splitlines()
            if line.strip()
        ]
    )
    return df
