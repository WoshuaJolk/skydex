"""Optional prior-art check against published plotted positions.

Provide arXiv:2205.11949v2 as the sole argument. Requires qpdf, numpy, scipy,
pandas and astropy. Add a directory containing VizieR TSVs as second argument
for the membership checks below. See NOTES.md for their names and queries.
"""

import re
import subprocess
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from astropy.coordinates import SkyCoord
import astropy.units as u


def catalog(path):
    rows = (
        pd.read_csv(path, sep="\t", comment="#", skipinitialspace=True, dtype=str)
        .iloc[2:]
        .copy()
    )
    rows["GaiaDR3"] = rows.GaiaDR3.str.strip()
    return rows


def markers(path, num):
    # Only the six-operand identity+translation cm operations immediately
    # followed by M2 (blue sky sample) in the Fig. 3/4 matplotlib form.
    blob = subprocess.check_output(
        [
            "qpdf",
            "--show-object=" + str(num),
            "--filtered-stream-data",
            str(path.resolve()),
        ]
    )
    values = re.findall(rb"1 0 0 1 ([-.0-9]+) ([-.0-9]+) cm /M2 Do", blob)
    return np.cumsum(np.array(values, float), axis=0)


def sky(path, fig):
    # Form coordinates in pt. 5.5625 and 3.578125 shift from text origin
    # to tick centre. The axis signs and different x/y scales matter.
    xy = markers(path, 113 if fig == 3 else 465)
    assert len(xy) == (640 if fig == 3 else 999), "Unexpected version or marker count"
    if fig == 3:
        x0, y0 = 159.4498094980, 394.9314163152
        ra0, dec0 = 30.0, 30.0
        sx = sy = (204.1666848196 - x0) / 10.0
    else:
        x0, y0 = 168.4030353897, 452.8104977671
        ra0, dec0 = 50.0, 25.0
        sx = (x0 - 59.6374931995 - 2.78125) / 100.0
        sy = (505.6898657915 - y0) / 50.0
    return np.column_stack(
        [
            (ra0 - (xy[:, 0] - x0 - 5.5625) / sx) % 360,
            dec0 + (xy[:, 1] - y0 - 3.578125) / sy,
        ]
    )


def main():
    targets = pd.read_csv(
        Path(__file__).with_name("targets.csv"), dtype={"source_id": str}
    )
    for fig in [3, 4]:
        xy = sky(Path(sys.argv[1]), fig)
        print("Figure", fig, "blue point count", len(xy))
        if len(sys.argv) > 2:
            d = catalog(Path(sys.argv[2]) / "686_NGC_752.tsv")
            dist, _ = cKDTree(xy).query(d[["RA_ICRS", "DE_ICRS"]].to_numpy(float))
            print(
                "Hunt & Reffert matches within 1e−5 degrees in RA/Dec plane",
                sum(dist < 1e-5),
            )
        src = SkyCoord(xy[:, 0] * u.deg, xy[:, 1] * u.deg)
        for row in targets[targets.parent_cluster == "NGC_752"].itertuples():
            sep = src.separation(SkyCoord(row.ra_dr3 * u.deg, row.dec_dr3 * u.deg))
            print(row.source_id, "nearest", xy[sep.argmin()], sep.min().degree, "deg")
    if len(sys.argv) > 2:
        for f in [
            "686_NGC_752",
            "686_Melotte_25",
            "691_NGC_752",
            "691_Melotte_25",
            "694_Melotte_25",
        ]:
            d = catalog(Path(sys.argv[2]) / (f + ".tsv"))
            use = [
                "GaiaDR3",
                "FleadingTail",
                "FCorrSamp",
                "Method",
                "Prob",
                "pbint",
                "pbbin",
            ]
            print(
                f,
                len(d),
                d.loc[
                    d.GaiaDR3.isin(targets.source_id), [c for c in use if c in d]
                ].to_string(index=False),
            )


if __name__ == "__main__":
    main()
