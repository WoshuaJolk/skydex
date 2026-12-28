"""Compare original sky measurements of potentially related MPC bodies.
Reproject R1400-S084 to their observing epochs and geocentre. Earth's radius subtends
about 0.2 arcsecond from this target, negligible for the separations here.
"""

from lastnight import *
import csv, requests, json, hashlib, time


def download():
    names = pd.read_csv(base / "mpc_receipts.csv").name
    rows = []
    receipts = []
    for name in names:
        z = requests.get(
            "https://data.minorplanetcenter.net/api/get-obs",
            json={"desigs": [name], "output_format": ["OBS80"]},
            timeout=75,
        )
        z.raise_for_status()
        obs = z.json()[0]["OBS80"].splitlines()
        rows.extend([[name, x] for x in obs])
        receipts.append([name, len(obs), hashlib.sha256(z.content).hexdigest()])
        time.sleep(1.0)
    pd.DataFrame(rows, columns=["name", "obs80"]).to_csv("mpc_obs.csv", index=False)
    pd.DataFrame(receipts, columns=["name", "n", "sha256"]).to_csv(
        "mpc_receipts.csv", index=False
    )


def unpack(line):
    assert len(line) == 80 and line[14] == "C", line
    y, m, d = line[15:32].split()
    date = pd.Timestamp(int(y), int(m), 1)
    utc = (date - pd.Timestamp(1858, 11, 17)).days + float(d) - 1.0
    h, u, v = map(float, line[32:44].split())
    ra = (h + u / 60 + v / 3600) * 15
    d, u, v = map(float, line[45:56].split())
    de = (d + u / 60 + v / 3600) * (-1 if line[44] == "-" else 1)
    return utc, ra, de, line[77:80]


def compare_records(file, kernel):
    eph = SPK.open(str(kernel))
    d = pd.read_csv(file)
    r = pd.DataFrame([unpack(l) for l in d.obs80], columns=["utc", "ra", "de", "site"])
    r["name"] = d.name
    t = Time(r.utc.values, format="mjd", scale="utc").tdb.mjd
    ob = (eph[0, 3].compute(t + 2400000.5) + eph[3, 399].compute(t + 2400000.5)).T / au
    z, B, data = fitall()
    ensemble = np.vstack([z, z + B.T, z - B.T])
    x, v = ensemble[:, :3].copy(), ensemble[:, 3:].copy()
    times = np.arange(T, t.min() - 10, -4.0)
    planet = table(eph, times)
    tracks = np.zeros((len(t), len(ensemble), 3))
    assert t.max() <= T
    for j in range(0, len(times) - 2, 2):
        mask = (t <= times[j]) & (t > times[j + 2])
        if mask.any():
            a = known.accel(x, planet[j])
            tracks[mask] = sight(
                x, v, a, (t[mask] - times[j])[:, None], ob[mask, None, :]
            )
        x, v = advance(x, v, planet[j : j + 3], -8.0)
    assert np.all(norm(tracks) > 0.999)
    h = tracks[:, 0]
    target = axes(r.ra.values, r.de.values)[0]
    ra, de = ang(h)
    r["model_ra"] = ra
    r["model_de"] = de
    _, e, n = axes(ra, de)
    rot = np.stack([e, n], axis=2)
    delta = 0.5 * (tracks[:, 1:7] - tracks[:, 7:]) * sec
    A = delta @ rot
    cov = np.swapaxes(A, 1, 2) @ A
    dx = ((target - h)[:, None, :] @ rot)[:, 0]
    w, U = np.linalg.eigh(cov)
    err = np.sqrt(np.maximum(w, 0))
    local = (dx[:, None, :] @ U)[:, 0] * sec
    r["major"] = err[:, 1]
    r["minor"] = err[:, 0]
    r["sep_arcsec"] = 2 * np.arcsin(np.minimum(1, norm(target - h) / 2)) * sec
    r["metric"] = norm(local / np.hypot(2.5 * err, 2.0))
    r.loc[(h * target).sum(1) <= 0.0, "metric"] = np.inf
    print(len(r), "MPC positions")
    print(
        r.groupby("name")
        .agg(
            n=("utc", "size"),
            first=("utc", "min"),
            last=("utc", "max"),
            nearest=("sep_arcsec", "min"),
            minimum_metric=("metric", "min"),
        )
        .round(3)
        .to_string()
    )
    r.to_csv("mpc_check.csv", index=False, float_format="%.12g")


if __name__ == "__main__":
    if "--refresh" in sys.argv:
        download()
    else:
        compare_records(base / "mpc_obs.csv", sys.argv[1])
