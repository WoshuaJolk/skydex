"""Join public occultation archives without any longitude or latitude signs in the keys."""

import numpy as np, pandas as pd, zipfile, xml.etree.ElementTree as ET


def table(z, name):
    with z.open(
        next(k for k in z.namelist() if k.endswith("/" + name + "_2024Mar.psv"))
    ) as f:
        raw = [line.decode("latin1").strip().split("|") for line in f]
    return pd.DataFrame(raw[1:], columns=raw[0])


def asnum(x):
    return pd.to_numeric(x, errors="coerce")


def pds():
    z = zipfile.ZipFile("all.zip")
    a = table(z, "Asteroid")
    b = table(z, "AsteroidTimes")
    b["row"] = b.index + 2
    x = b.merge(a, on="SEQ_NUM", validate="m:1")
    x["obj"] = x.AST_DESIG.str.strip()
    x["date"] = x.OBS_DATE
    x["event"] = asnum(x.SEQ_NUM)
    x["obs"] = asnum(x.OBS_NUM)
    for n, p in [("LONGITUDE", "lon"), ("LATITUDE", "lat")]:
        s = "OBS_" + n + "_"
        degrees = x[s + "DEG"]
        x[p] = (
            asnum(degrees).abs() * 3600 + asnum(x[s + "MIN"]) * 60 + asnum(x[s + "SEC"])
        ) * np.where(degrees.str.strip().str.startswith("-"), -1, 1)
    for k in ["D", "R"]:
        x[k + "t"] = (
            asnum(x[k + "_HR"]) * 3600
            + asnum(x[k + "_MIN"]) * 60
            + asnum(x[k + "_SEC"])
        )
        x[k + "c"] = x[k + "_EVENTCODE"]
    return x


def ang(s):
    x = s.strip()
    if not x:
        return np.nan
    try:
        a, b, c = map(float, x.lstrip("+-").split())
        return (-1 if x.startswith("-") else 1) * (3600 * a + 60 * b + c)
    except ValueError:
        return np.nan


def iota(name="iota.zip"):
    z = zipfile.ZipFile(name)
    a = ET.fromstring(z.read("Asteroid~Observations.xml"))
    out = []
    for j, e in enumerate(a.findall("Event")):
        date = "%04d-%02d-%02d" % tuple(map(int, e.findtext("Date").split("|")[:3]))
        obj = e.findtext("Details/Asteroid").split("|")[0].strip()
        for q in e.findall("Observations/Observer"):
            s = q.findtext("ID").split("|")
            d = (q.findtext("D") or "|").split("|")
            r = (q.findtext("R") or "|").split("|")
            out.append(
                [
                    j,
                    obj,
                    date,
                    ang(s[6]),
                    ang(s[7]),
                    d[1],
                    r[1],
                    ang(d[0]),
                    ang(r[0]),
                    s[0],
                ]
            )
    x = pd.DataFrame(out, columns="j obj date ilon ilat Dc Rc idt irt iobs".split())
    x["ir"] = x.index
    return x


def link(x, y):
    z = x["event obs row date obj lon lat Dc Rc Dt Rt".split()].merge(
        y, on=["obj", "date", "Dc", "Rc"]
    )
    z["arcsec"] = np.maximum(
        abs(abs(z.lon) - abs(z.ilon)), abs(abs(z.lat) - abs(z.ilat))
    )
    z["sec"] = np.maximum(abs(z.Dt - z.idt), abs(z.Rt - z.irt))
    return z


def sample(z, sec=0.05, arc=0.15):
    q = z[(z.sec <= sec + 1e-8) & (z.arcsec <= arc + 1e-8)].copy()
    q = q[~q.row.duplicated(False) & ~q.ir.duplicated(False)].copy()
    q["flip"] = q.lon * q.ilon < 0
    q["sflip"] = q.lat * q.ilat < 0
    return q
