"""Compare the Apophis occultation reference position vectors (km), without fitting a new orbit."""

import json, re, zipfile
from cross import pd, np, table


def vectors(x):
    z = zipfile.ZipFile("all.zip")
    p = table(z, "AsteroidAstrometry").query("permID=='99942'").copy()
    p["date"] = p.obsTime.str[:10]
    assert p.date.is_unique
    assert (p.stn == "275").all() and (p.sys == "ICRF_KM").all()
    main = x[x.obj == "99942"].drop_duplicates("event").set_index("EVENT_DATE")
    assert main.index.is_unique
    lines = json.load(open("apophis2.json"))[0]["OBS80"].splitlines()
    mpc = {}
    for line in lines:
        if line.startswith("99942") and line[14] == "s" and line.endswith("275"):
            date = line[15:25].replace(" ", "-")
            vec = re.findall(r"([+-])\s*(\d+\.\d+)", line[32:])
            assert date not in mpc and len(vec) == 3
            mpc[date] = [float(s + v) for s, v in vec]
    esa = {}
    for line in open("rwo.txt"):
        w = line.split()
        if w[:3] == ["99942", "S", "s"] and w[-1] == "275":
            date = "-".join(w[3:6]).split(".")[0]
            assert date not in esa
            esa[date] = list(map(float, w[-4:-1]))
    out = []
    for r in p.itertuples():
        t = main.loc[r.date]
        row = {"event": int(t.event), "date": r.date}
        for source, vs in [
            ("pds", [r.pos1, r.pos2, r.pos3]),
            ("equ", [t.EQU_X_MAIN, t.EQU_Y_MAIN, t.EQU_Z_MAIN]),
            ("mpc", mpc[r.date]),
            ("esa", esa[r.date]),
        ]:
            for k, v in zip("xyz", vs):
                row[source + "_" + k] = float(v)
        row["plane_km"] = np.hypot(float(t.FPLANE_X_MAIN), float(t.FPLANE_Y_MAIN))
        out.append(row)
    return pd.DataFrame(out)
