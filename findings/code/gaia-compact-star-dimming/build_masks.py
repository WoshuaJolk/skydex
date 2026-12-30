"""Build reduced quality checks from Gaia DR4 epoch_photometry_ccd exports."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
IDS = {"transit_id": str, "source_id": str}


def array(s):
    return [float(v) if v.strip().lower() not in ("", "nan", "none", "null", "--")
            else np.nan for v in s.strip("()[]").split(",")]


def build(directory, epoch_path):
    epochs = json.loads(epoch_path.read_text(encoding='utf-8'))
    events = pd.read_csv(HERE / "events.csv", dtype=IDS)
    controls = pd.read_csv(HERE / "comparison.csv", dtype=IDS)
    targets = set(events.transit_id)
    wanted = targets.union(controls.transit_id)
    selected, comparison = [], []
    for sid in sorted(events.source_id.unique()):
        data = pd.read_csv(directory / (sid + ".ccd"), dtype=str)

        visits = {str(r['transit_id']): r for r in epochs[sid]}

        def matrix(name):
            return np.array([array(s) for s in data[name]])

        flux, err = matrix("af_flux"), matrix("af_flux_error")
        valid = np.isfinite(flux) & np.isfinite(err) & (err > 0)
        scale = np.nanmedian(np.where(valid, flux, np.nan), axis=0)
        # SM precedes AF1 through AF9 in these two flag arrays.
        proc = np.nan_to_num(matrix("phot_ccd_proc_flags")[:, 1:10]).astype(int)
        acq = np.nan_to_num(matrix("ccd_acq_flags")[:, 1:10]).astype(int)
        for tid, y, ok, p, a in zip(data.transit_id, flux / scale, valid, proc, acq):
            if tid not in wanted:
                continue
            masks = (ok & ((p & 128) == 0), ok & ((p & 192) == 0) & ((a & 31) == 0))
            if tid in targets:
                # Masks encode retained AF slots, least significant bit = AF1.
                bits = [int(m @ (1 << np.arange(9))) for m in masks]
                visit = visits[tid]
                snr = []
                for band in ("bp", "rp"):
                    value, error = visit[band + "_flux"], visit[band + "_flux_error"]
                    snr.append(value / error if value is not None and error and error > 0 else np.nan)
                selected.append([tid, *bits, np.count_nonzero(p & 128),
                                 np.count_nonzero(p & 192), *snr])
            else:
                edges = []
                for m in masks:
                    x = y[m]
                    edges.append(np.median(x[-3:]) - np.median(x[:3]) if len(x) >= 6 else np.nan)
                comparison.append([tid, *edges])
    assert len(selected) == len(events) and len(comparison) == len(controls)
    for rows, cols, name in [
        (selected, "transit_id mask_A mask_B n128 n64_or_128 bp_snr rp_snr", "masks"),
        (comparison, "transit_id edge_A edge_B", "masked_control"),
    ]:
        table = pd.DataFrame(rows, columns=cols.split()).sort_values("transit_id")
        table.to_csv(HERE / (name + ".csv"), index=False, float_format="%.6f", lineterminator="\n")


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]))
