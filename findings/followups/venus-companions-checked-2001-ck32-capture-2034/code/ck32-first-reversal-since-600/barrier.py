import numpy as np
import orbits as ap
from scipy.ndimage import gaussian_filter1d


def source(tag):
    def read(name):
        rows = (
            open(name + ".txt")
            .read()
            .split("$$SOE")[1]
            .split("$$EOE")[0]
            .strip()
            .splitlines()
        )
        jd, e, I, O, w, M, a = np.array(
            [[float(r.split(",")[k]) for k in (0, 2, 4, 5, 6, 9, 11)] for r in rows]
        ).T
        return np.column_stack([jd, a, e, np.radians([I, O, w, O + w + M]).T])

    v, c = read("ven"), read("ck")
    assert np.all(v[:, 0] == c[:, 0])
    return np.column_stack([v, c[:, 1:]])


def mean(tag, width):
    b = source(tag)
    t = 2000 + (b[:, 0] - 2451545) / 365.25
    b[:, 12] = np.unwrap(b[:, 12] - b[:, 6])
    b[:, 12] -= 2 * np.pi * np.round(b[np.argmin(abs(t - 2026)), 12] / (2 * np.pi))
    for j in [4, 5, 10, 11]:
        b[:, j] = np.unwrap(b[:, j])
    h = t[1] - t[0]
    z = gaussian_filter1d(b, width / h, axis=0)
    return t, z, np.gradient(z[:, 12], h) / 365.25


def calc(tag, width, N=256):
    t, z, rate = mean(tag, width)
    years = np.r_[
        np.arange(1650, 1990), np.arange(1990, 2061, 0.25), np.arange(2061, 2401)
    ]
    b = np.array([np.interp(years, t, l) for l in z.T])
    a = b[1]
    r = np.interp(years, t, rate)
    scale = (ap.AU * 1000 / 86400) ** 2
    L = np.arange(N) * 2 * np.pi / N

    def setup(base):
        e, I, O, w = b[base + 1 : base + 5, :, None]
        c, s = np.cos, np.sin
        P = np.stack(
            [
                c(O) * c(w) - s(O) * s(w) * c(I),
                s(O) * c(w) + c(O) * s(w) * c(I),
                s(w) * s(I),
            ],
            -1,
        )
        Q = np.stack(
            [
                -c(O) * s(w) - s(O) * c(w) * c(I),
                -s(O) * s(w) + c(O) * c(w) * c(I),
                c(w) * s(I),
            ],
            -1,
        )

        def pos(sig):
            M = L + sig - O - w
            E = M + e * s(M)
            for _ in range(5):
                E -= (E - e * s(E) - M) / (1 - e * c(E))
            return (c(E) - e)[:, :, None] * P + (np.sqrt(1 - e * e) * s(E))[
                :, :, None
            ] * Q

        return pos

    v = setup(1)(0)
    ck = setup(7)
    f = v / np.linalg.norm(v, axis=-1)[:, :, None] ** 3

    def R(q, dist=False):
        u = ck(q[:, None])
        d = np.linalg.norm(u - v, axis=2)
        if dist:
            return d.min(1) * a
        return (
            scale
            * ap.GMS
            / ap.INV[2]
            / a
            * np.mean(1 / d - np.sum(u * f, axis=2), axis=1)
        )

    def peak(mid):
        q = np.full_like(a, np.radians(mid))
        for h in np.radians([1, 0.5, 0.1, 0.02, 0.005, 0.001]):
            l, m, u = R(q - h), R(q), R(q + h)
            q += np.clip(0.5 * h * (l - u) / (l + u - 2 * m), -0.05, 0.05)
        h = 0.0001
        val = R(q)
        curv = (R(q + h) + R(q - h) - 2 * val) / h**2
        assert max(curv) < 0, (mid, max(curv), years[curv.argmax()])
        return [
            np.degrees(q),
            val,
            np.sqrt(-3 * curv / scale / a**2) * 365.25,
            R(q, True),
        ]

    pot = R(b[12])
    K = scale * a * a * r * r / 6
    Ka = scale * 1.5 * ap.GMS * (np.sqrt(b[7]) - np.sqrt(a)) ** 2 / a**2
    arr = [years, np.degrees(b[12]), b[7], a, pot, K, pot + K, pot + Ka]
    for mid in [-44, 44, 180]:
        arr += peak(mid)
    header = "year theta a_ck a_v R K E E_a " + " ".join(
        k + n
        for n in ("neg", "pos", "opp")
        for k in ("angle_", "height_", "rate_", "minDist_")
    )
    np.savetxt(
        "%s_%s_%d.csv" % (tag, width, N),
        np.array(arr).T,
        delimiter=",",
        header=header.replace(" ", ","),
        comments="",
    )


# Recreate the companion energy table in the current working directory.
if __name__ == "__main__":
    import urllib.parse
    import urllib.request
    import json
    from pathlib import Path

    for n, code in [("ven", "299"), ("ck", "322756;")]:
        path = Path(n + ".txt")
        if not path.exists():
            p = dict(
                COMMAND=code,
                EPHEM_TYPE="ELEMENTS",
                CENTER="500@10",
                START_TIME="1645-01-01",
                STOP_TIME="2406-01-01",
                STEP_SIZE="15 d",
                CSV_FORMAT="YES",
                OBJ_DATA="NO",
                OUT_UNITS="AU-D",
            )
            u = (
                "https://ssd.jpl.nasa.gov/api/horizons.api?format=json&"
                + urllib.parse.urlencode({k: "'" + v + "'" for k, v in p.items()})
            )
            with urllib.request.urlopen(u, timeout=120) as response:
                result = json.load(response)["result"]
            assert "$$SOE" in result
            path.write_text(result)
        if n == "ck" and "JPL#64" not in path.read_text():
            print("Warning: orbit solution differs from the original run.")
    calc("jpl", 1.0, 256)
    a = np.loadtxt("jpl_1.0_256.csv", delimiter=",", skiprows=1)
    np.savetxt(
        "barrier.csv",
        a[:, [0, 1, 6, 7, 8, 9]],
        delimiter=",",
        fmt="%.5f",
        header="year,theta_deg,E,E_a,saddle_deg,height",
        comments="",
    )
    for h in (0, 5, 10):
        x, y = [a[abs(a[:, 0] - t) <= h].mean(0) for t in (1660, 2080)]
        print(
            "Half-window in years, changes in E, E_a, height (J/kg):",
            h,
            (y - x)[[6, 7, 9]],
        )
