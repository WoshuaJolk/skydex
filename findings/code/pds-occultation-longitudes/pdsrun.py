"""Version-to-version check. No station identifications are used to decide longitude signs."""

from pair import *


def stats(k, a, b):
    z = k[(k.D_EVENTCODE == "D") & (k.R_EVENTCODE == "R")].copy()
    z = z[np.isfinite(z.base)]
    bad = z[z.base < -5]
    print("horizon", len(z), len(bad), bad.SEQ_NUM.nunique(), (bad.west > 10).sum())
    m = a[a.key.isin(z.key)]
    q = m[m.flip]
    j = q.merge(b[["key", "flip"]], on="key", suffixes=["", "2"])
    print(
        "legacy",
        len(m),
        len(q),
        q.SEQ_NUM.nunique(),
        "v2",
        len(j),
        j.flip2.sum(),
        "flips by degree",
        q.lon.min(),
        q.lon.max(),
    )
    print(
        "base / revised",
        sum(m.base < -5),
        sum(np.where(m.flip, m.west, m.base) < -5),
        "changed above",
        sum(q.base > 0),
        "already ok",
        sum(q.base > 10),
    )
    print(
        "old western",
        ((m.lold < 0) & (m.lold > -100)).sum(),
        "nonwest",
        ((m.lold >= 0) | (m.lold <= -100)).sum(),
        "other flips",
        ((m.flip) & ((m.lold >= 0) | (m.lold <= -100))).sum(),
    )
    print(
        "shifts",
        sum(q.west < -5),
        (q.west - q.base).median(),
        sum((m.west < -5) & ~m.flip),
    )


def main():
    k = get()
    a = match(k, 3)
    b = match(k, 2)
    stats(k, a, b)
    s = k[(k.D_EVENTCODE == "D") & (k.R_EVENTCODE == "R")].copy()
    s = s[np.isfinite(s.base)].copy()
    s["row"] = s.index + 2
    s["event"] = s.SEQ_NUM.astype(int)
    s["obs"] = s.OBS_NUM.astype(int)
    for m, x in [(3, a), (2, b)]:
        s["sign%d" % m] = (
            s.key.map(x.set_index("key").flip.map({False: 1, True: -1}))
            .fillna(0)
            .astype(int)
        )
    s[["row", "event", "obs", "base", "west", "sign3", "sign2"]].to_csv(
        "audit.csv", index=False, float_format="%.3f"
    )
    sel = s[(s.sign3 == -1) | (s.base < -5)].copy()
    sel["v3_lon"] = sel.key.map(a.set_index("key").lold)
    sel = sel.rename(
        columns={"OBS_DATE": "date", "AST_DESIG": "asteroid", "lon": "v4_lon"}
    )
    sel[
        [
            "row",
            "event",
            "obs",
            "date",
            "asteroid",
            "v4_lon",
            "v3_lon",
            "base",
            "west",
            "sign3",
            "sign2",
        ]
    ].to_csv("flags.csv", index=False, float_format="%.6f")
    print("tight matches")
    stats(k, match(k, 3, 0.05), b)


if __name__ == "__main__":
    main()
