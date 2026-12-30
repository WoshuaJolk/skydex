from astropy.table import Table
import pandas as pd
import numpy as np


def read_stars():
    cat = Table.read("hip-main", format="votable").to_pandas()
    assert cat.hip_number.nunique() == len(cat) == 61728
    cat["ra_deg"] = pd.to_numeric(cat.ra_deg, errors="coerce")
    cat["dec_deg"] = pd.to_numeric(cat.dec_deg, errors="coerce")
    s = (
        cat.dropna(subset=["ra_deg", "dec_deg", "pm_ra", "pm_dec", "parallax"])
        .copy()
        .reset_index(drop=True)
    )
    s["proper"] = s.hip_number.map(
        {49669: "Regulus", 37826: "Pollux", 64962: "GammaHya"}
    )
    s["ra"] = s.ra_deg / 15
    s["dec"] = s.dec_deg
    s["id"] = s.hip_number
    s["dist"] = 1000 / np.maximum(0.0001, s.parallax)
    return s.rename(
        columns={
            "hip_number": "hip",
            "hd_id": "hd",
            "pm_ra": "pmra",
            "pm_dec": "pmdec",
            "ccdm_n_entries": "comp",
            "hip_var_type": "var",
            "vmag": "mag",
        }
    )
