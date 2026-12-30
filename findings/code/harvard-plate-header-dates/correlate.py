import pandas as pd, numpy as np


def merge():
    x = pd.read_csv("har", low_memory=False)
    y = pd.read_csv("dcat", low_memory=False)
    mp = {
        "HAR061A": "a",
        "HAR020A": "b",
        "HAR025A": "mf",
        "HAR025B": "mf",
        "HAR030": "ma",
        "HAR041": "mc",
        "HAR081": "adh",
        "HAR008C": "rb",
    }
    x["dasch_id"] = x.instr_id.map(mp) + x.wfpdbid.str[7:13].str.strip().str.lstrip(
        "0"
    ).str.zfill(5)
    x = x[~x.dasch_id.duplicated(False)]
    w = x.merge(y[~y.dasch_id.duplicated(False)], on="dasch_id")
    w["h"] = 51544.5 + (w.epoch - 2000) * 365.25
    w["d"] = (w.h - w.t_min) * 1440
    w["dur"] = w.exptime - w.t_exptime
    w["sep"] = np.degrees(
        np.arccos(
            np.clip(
                np.cos(np.radians(w.s_ra - w.raj2000))
                * np.cos(np.radians(w.s_dec))
                * np.cos(np.radians(w.dej2000))
                + np.sin(np.radians(w.s_dec)) * np.sin(np.radians(w.dej2000)),
                -1,
                1,
            )
        )
    )
    w["date"] = pd.to_datetime(w.t_min + 2400000.5, origin="julian", unit="D").dt.round(
        "s"
    )
    w["wfdate"] = pd.to_datetime(w.h + 2400000.5, origin="julian", unit="D").dt.round(
        "s"
    )
    return w.sort_values("dasch_id")


if __name__ == "__main__":
    w = merge()
    w.to_csv("matches.csv", index=False)
    for k, g in w.groupby("instr_id"):
        x = g[g.sep < 1.5]
        print(
            k,
            len(g),
            len(x),
            x.d.round().value_counts().head(6).to_dict(),
            (x.d.abs() > 1300).sum(),
            (x.d.abs() > 20000).sum(),
        )
    print(
        w[w.sep < 1.5]
        .nlargest(8, "d")[["wfpdbid", "dasch_id", "date", "wfdate", "d", "sep"]]
        .round(1)
        .to_string(index=False)
    )
