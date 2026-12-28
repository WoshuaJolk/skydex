"""Recreate the input tables for the original reductions using the published sample."""
import json
from pathlib import Path
import numpy as np
import pandas as pd

np.savez("nsc.npz", **json.loads(Path("initial.json").read_text()))
q = pd.read_csv("points.csv", dtype=str, keep_default_na=False)
q.drop(columns=["s"]).to_csv("ztf_plan.csv", index=False)
