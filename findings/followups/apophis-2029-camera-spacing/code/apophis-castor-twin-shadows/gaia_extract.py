"""Extract the 61 accepted CCD measurements directly from ESA Gaia DR4."""

import sys, pandas as pd
from pathlib import Path


def extract(path):
    rows = []
    for v in pd.read_parquet(
        path, filters=[("source_id", "=", 892348712091670912)]
    ).itertuples():
        for j in range(1, 10):
            if v.used_by_agis_al[j]:
                rows.append(
                    dict(
                        transit=v.transit_id,
                        ccd=j,
                        epoch=2010
                        + (float(v.obs_time_tcb[j]) + float(v.obs_time_bary_corr))
                        / (365.25 * 86400e9),
                        ra0=v.ra0,
                        dec0=v.dec0,
                        angle=v.scan_pos_angle[j],
                        pf=float(v.parallax_factor_al),
                        along_mas=v.centroid_pos_al[j],
                    )
                )
    return pd.DataFrame(rows).sort_values(["transit", "ccd"])


if __name__ == "__main__":
    extract(sys.argv[1]).to_csv(Path(sys.argv[2]), index=False)
