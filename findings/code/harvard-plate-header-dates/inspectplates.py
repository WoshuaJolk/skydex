from sample import find
from astropy.io import fits
from pathlib import Path
import pandas as pd, numpy as np, hashlib


def run():
    x = find()
    x = x[x.tight | x.dasch_id.str.match("mf073[4-9][0-9]|mf074[0-1][0-9]")].copy()
    out = []
    for a in x.itertuples():
        n = a.dasch_id
        p = Path(n + ".fits")
        if not p.exists():
            continue
        h = fits.getheader(p, 1)
        t = pd.Timestamp(h["DATE-OBS"])
        m = t - (a.date + pd.Timedelta(seconds=a.t_exptime / 2))
        out.append(
            dict(
                plate=n,
                source=a.wfpdbid,
                series=a.instr_id,
                strict=int(a.tight),
                sep_deg=a.sep,
                dasch_start=a.date,
                sec=a.t_exptime,
                wfp_time=a.wfdate,
                scan_time=t,
                scan_date=h.get("DATE-SCN", "")[:10],
                offset_days=a.days,
                mid_min=a.res,
                header_days=round(m.total_seconds() / 86400),
                header_min=(m.total_seconds() / 60 + 720) % 1440 - 720,
                sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
            )
        )
    t = pd.DataFrame(out)
    t.to_csv("plates.csv", index=False, float_format="%.5f")
    print(
        t.groupby(["strict", "series"]).header_days.agg(
            ["size", lambda z: (z != 0).sum()]
        )
    )
    print(
        t.query('"mf07368"<=plate<="mf07391"')[
            [
                "plate",
                "sep_deg",
                "scan_date",
                "offset_days",
                "header_days",
                "header_min",
            ]
        ]
        .round(2)
        .to_string(index=False)
    )
    print(
        t[(t.strict == 1) & ~t.plate.between("mf07368", "mf07391")][
            ["plate", "offset_days", "header_days"]
        ].to_string(index=False)
    )
    print(set(t.plate) & set(pd.read_csv("priorfix").plate_id))


if __name__ == "__main__":
    run()
