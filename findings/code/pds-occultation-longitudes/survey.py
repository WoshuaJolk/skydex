import csv, datetime, numpy as np, pandas as pd


def table(n):
    raw = [r.strip().split("|") for r in open(n, errors="replace")]
    return pd.DataFrame(raw[1:], columns=raw[0])


def build():
    p = table("times")
    e = table("all_events")
    k = p.merge(e, on="SEQ_NUM", validate="m:1")

    def val(name):
        return pd.to_numeric(k[name], errors="coerce")

    def angle(name):
        q = "OBS_" + name + "_"
        return (
            val(q + "DEG").abs() + val(q + "MIN") / 60 + val(q + "SEC") / 3600
        ) * np.where(k[q + "DEG"].str.startswith("-"), -1, 1)

    k["lon"] = angle("LONGITUDE")
    k["lat"] = angle("LATITUDE")
    k["ra"] = val("STAR_RA_APPT") * 15
    k["dec"] = val("STAR_DEC_APPT")
    k["t"] = pd.to_datetime(k.OBS_DATE, errors="coerce") + pd.to_timedelta(
        val("D_HR") * 3600 + val("D_MIN") * 60 + val("D_SEC"), unit="s"
    )
    k["gst"] = (
        280.46061837
        + 360.98564736629
        * ((k.t - pd.Timestamp("2000-01-01 12:00:00")).dt.total_seconds() / 86400)
    ) % 360
    for n, sg, sl in [
        ("base", 1, 1),
        ("west", -1, 1),
        ("south", 1, -1),
        ("both", -1, -1),
    ]:
        l = np.radians(k.lat * sl)
        h = np.radians(k.gst + k.lon * sg - k.ra)
        d = np.radians(k.dec)
        k[n] = np.degrees(
            np.arcsin(np.sin(l) * np.sin(d) + np.cos(l) * np.cos(d) * np.cos(h))
        )
    return k
