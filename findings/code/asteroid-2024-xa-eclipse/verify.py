import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
from eclipse import compute, load
from tempfile import TemporaryDirectory
import json, numpy as np, pandas as pd


def records():
    return {
        int(k): s
        for file in sorted(Path(".").glob("vectors?.json"))
        for k, s in json.loads(file.read_text()).items()
    }


def run():
    q = records()
    rows = pd.read_csv("eclipses.csv")
    assert len(pd.read_csv("scan.csv")) == 2124
    assert len(q) == 43 and set(load().idx) == set(q) == set(rows.idx)
    with TemporaryDirectory() as d:
        p = Path(d) / "input.json"
        for r in rows.itertuples():
            p.write_text(json.dumps(dict(result=q[r.idx])))
            a = compute(p)
            assert r.target == a["target"]
            for key in [
                "total_s",
                "margin",
                "penumbra_s",
                "polar_s",
                "plus50_s",
                "ingress_s",
                "egress_s",
            ]:
                np.testing.assert_allclose(
                    a[key], getattr(r, key), atol=0.01, equal_nan=True
                )
    assert rows.total_s.count() == 32
    e = rows.set_index("des").loc["2024 XA"]
    assert abs(e.total_s - 1372.79) < 0.01 and abs(e.egress_s - 5.61) < 0.01
    o = pd.read_csv("observations.csv")
    t = pd.to_datetime(o.time[o.des == "2024 XA"], format="mixed")
    gap = (pd.Timestamp(e.start) - t.max()).total_seconds()
    print("Optical records within one day", len(t), "last before totality", gap)
    assert len(t) == 23 and 229 < gap < 231
    v = pd.read_csv("sensitivity.csv").query("draw>0")
    assert len(v) == 2048 and (v.total_s > 0).all() and v.des.nunique() == 4
    print(v.groupby("des").total_s.quantile([0.025, 0.975]))
    print("Verified 43 Horizons trajectories and 32 nominal totalities.")


if __name__ == "__main__":
    run()
