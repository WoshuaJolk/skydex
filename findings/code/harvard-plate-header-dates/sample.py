import pandas as pd, numpy as np


def find():
    a = pd.read_csv("matches.csv", low_memory=False, parse_dates=["date", "wfdate"])
    x = a[a.instr_id.isin(["HAR020A", "HAR025A", "HAR030", "HAR041", "HAR061A"])].copy()
    x["num"] = x.dasch_id.str.extract(r"(\d+)$")[0].astype(int)
    g = x.groupby("instr_id")
    x["prev"] = g.h.shift(1)
    x["after"] = g.h.shift(-1)
    x["p"] = x.num - g.num.shift()
    x["n"] = g.num.shift(-1) - x.num
    x["dm"] = x.d - x.exptime / 120
    x["days"] = (x.dm / 1440).round()
    x["res"] = x.dm - x.days * 1440
    x["exp"] = x.dur.abs() <= 60
    x["match"] = (x.sep <= 1.5) & x.exp
    x["plausible"] = x.h.between(x.prev, x.after)
    new = x.h - x.days
    x["fixed"] = new.between(x.prev, x.after)
    x["anti"] = (x.h + x.days).between(x.prev, x.after)
    x["in_seq"] = (x.p == 1) & (x.n == 1)
    x["tight"] = (
        x.match
        & (x.days.abs() >= 100)
        & (x.days % 100 == 0)
        & (x.res.abs() <= 3)
        & (x.exptime >= 60)
    )
    return x


if __name__ == "__main__":
    x = find()
    z = x[x.tight]
    print(len(x), sum(x.match), len(z), z.groupby("days").size().to_dict())
    print(
        z.groupby("instr_id")[["in_seq", "plausible", "fixed", "anti"]]
        .sum()
        .to_string()
    )
    print(
        z.groupby(["days", "instr_id"])
        .dasch_id.agg(["count", "min", "max"])
        .to_string()
    )
    print(
        x[x.dasch_id.isin(["mc27709", "mc10143", "mc32560", "b24378", "mc19979"])][
            ["dasch_id", "sep", "exptime", "dur", "res", "in_seq", "days", "fixed"]
        ]
        .round(2)
        .to_string(index=False)
    )
    print(z.query("fixed and in_seq and not plausible").dasch_id.tolist()[:90])
