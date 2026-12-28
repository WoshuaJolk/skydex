"""Download simultaneous long-wave frames after extract.py and reconstruct both sky-position tables."""

from extract import *
from dynamics import fitall, observations, contour


def predict(key="S107"):
    a = pd.concat(
        [
            pd.read_csv("ties/" + key + "-" + b + "-registration.csv")
            for b in ("sw", "lw")
        ],
        ignore_index=True,
    )
    z, B, _ = fitall()
    assert len(a) == 72
    cols = []
    for r in a.itertuples(index=False):
        s, d, h, w = loads(r)
        v = np.array([h[k] for k in ("JWST_X", "JWST_Y", "JWST_Z")]) / au
        cols.append([d["mid"], *v])
    t = np.array(cols)
    tm = Time(t[:, 0], format="mjd", scale="utc").tdb.mjd
    f = observations(tm, t[:, 1:], a.pra.values, a.pde.values, 0.02, a.obs_id.values)
    g, delta = contour(z, B, f)
    a["model_ra"] = g.ra
    a["model_de"] = g.de
    a["formal1"] = g.s1
    a["formal2"] = g.s2
    dv = (
        pd.read_csv(base / "horizons.csv")
        .set_index("obs_id")
        .loc[a.obs_id.iloc[:36], ["ox", "oy", "oz"]]
        .values.repeat(1, axis=0)
        - t[:36, 1:]
    ) * au
    dv = np.vstack([dv, dv])
    a["obsdiff_km"] = np.linalg.norm(dv, axis=1)
    a["header_ra"] = g.ra + a.d_e / 3600 / np.cos(np.deg2rad(g.de))
    a["header_de"] = g.de + a.d_n / 3600
    xy = []
    for r in a.itertuples(index=False):
        s, d, h, w = loads(r)
        x, y = w.all_world2pix([[r.header_ra, r.header_de]], 0)[0]
        xy.append([x, y, x - d["x1"], y - d["y1"]])
    a[["x", "y", "sx", "sy"]] = np.array(xy)
    a["dx"] = (a.header_ra - a.pra) * 3600 * np.cos(np.deg2rad(a.pde))
    a["dy"] = (a.header_de - a.pde) * 3600
    a.to_csv("jwchecks/" + key + "-predictions.csv", index=False)
    expected = pd.read_csv(base / "color_positions.csv")
    assert a.obs_id.tolist() == expected.obs_id.tolist()
    for field in ["model_ra", "model_de", "header_ra", "header_de"]:
        np.testing.assert_allclose(a[field], expected[field], rtol=0, atol=1.0e-8)
    print(
        a.groupby(["visit", "detector"])[["dx", "dy", "formal1", "obsdiff_km"]]
        .median()
        .round(5)
        .to_string()
    )


if __name__ == "__main__":
    os.chdir(sys.argv[1] if len(sys.argv) > 1 else "scratch")
    ingest("long")
    astrom(long=True)
    predict()
