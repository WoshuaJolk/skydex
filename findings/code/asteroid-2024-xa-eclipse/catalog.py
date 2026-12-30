import json, numpy as np, pandas as pd


def get(p):
    j = json.load(open(p))
    return pd.DataFrame(j["data"], columns=j["fields"])


a = get("nea")
b = pd.concat([get(f) for f in ["past", "future"]])
d = b.merge(a, left_on="des", right_on="pdes")
for c in [
    "e",
    "q",
    "i",
    "tp",
    "om",
    "w",
    "epoch",
    "jd",
    "H",
    "v_rel",
    "dist",
    "dist_min",
    "dist_max",
]:
    d[c] = pd.to_numeric(d[c], errors="coerce")
d["dt"] = d.jd - d.epoch
d["des cd jd v_rel dist epoch e q tp om w i H dt".split()].to_csv(
    "screen-input.csv", index=False
)
