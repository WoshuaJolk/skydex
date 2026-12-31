"""Independent CFITSIO and Astropy readback of all 12 magnification fields."""

from argparse import ArgumentParser
from pathlib import Path

import fitsio
import numpy as np
from astropy.io import fits
from catalog import LENS, manifest, obtain, read_table


def other_matches(tab):
    """Check possible duplicate fields among *all* scalar double columns."""
    use = (
        np.isfinite(tab["MU_RAD"]) & np.isfinite(tab["MU_TAN"]) & (tab["MU_RAD"] != tab["MU_TAN"])
    )
    groups = {}
    for col in tab.columns:
        if col.format in ("1D", "D"):
            values = tab[col.name][use].astype(">f8").tobytes()
            groups.setdefault(values, []).append(col.name)
    doubles = sum(len(names) for names in groups.values())
    matches = [
        sorted(names)
        for names in groups.values()
        if len(names) > 1 and set(names).intersection(LENS)
    ]
    return doubles, sorted(matches)


def check(cache):
    total = 0
    for row in manifest():
        file = obtain(cache, row, False)
        raw, _ = read_table(file)
        fields = ["SOURCE"] + LENS
        ref = fitsio.read(str(file), ext=1, columns=fields)
        with fits.open(file, memmap=False) as hdus:
            tab = hdus[1].data
            for col in fields:
                dtype = raw[col].dtype
                expected = raw[col].tobytes()
                for lib, source in (("Astropy", tab), ("CFITSIO", ref)):
                    if source[col].astype(dtype).tobytes() != expected:
                        raise ValueError(f"{lib} disagrees on {col} in {file.name}")
            n, matches = other_matches(tab)
            print(n, "double columns. Matches involving lens fields", matches)
            if matches != [["MU_RAD_50", "MU_TAN_50"], ["MU_RAD_84", "MU_TAN_84"]]:
                raise ValueError(f"Unexpected full-column matches in {file.name}")
        for q in ("50", "84"):
            if ref["MU_RAD_" + q].tobytes() != ref["MU_TAN_" + q].tobytes():
                raise ValueError(f"Pair {q} differs in {file.name}")
        total += len(ref)
        print(row["field"], row["archive"], len(ref), "rows agree")
    print("Rows read including both archives", total)


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, default=Path("canucs-cache"))
    check(p.parse_args().cache)
