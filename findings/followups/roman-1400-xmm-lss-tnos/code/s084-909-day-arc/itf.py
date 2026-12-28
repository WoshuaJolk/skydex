"""Compare the linked R1400-S084 orbit with public MPC Isolated Tracklet File measurements.
Daily geocentre predictions are interpolated to the original UTC times. This is
a veto for plausible alternatives, not an orbit determination from the ITF.
"""

from lastnight import *
from datetime import date
from functools import lru_cache
from scipy.interpolate import CubicSpline
import gzip, hashlib


@lru_cache(None)
def day(y, m):
    return (date(int(y), int(m), 1) - date(1858, 11, 17)).days - 1


def archive(file):
    rows = []
    total = exclude = malformed = valid = 0
    with gzip.open(file, "rb") as raw:
        for total, x in enumerate(raw, 1):
            if not b"1990" <= x[15:19] <= b"2026" or x[14:15] in (
                b"s",
                b"v",
                b"r",
                b"R",
            ):
                exclude += 1
                continue
            try:
                y, m, d = x[15:32].split()
                t = day(y, m) + float(d)
                if x[44:45] not in (b"+", b"-"):
                    raise ValueError("direction")
                ra = 15 * (int(x[32:34]) + int(x[35:37]) / 60 + float(x[38:44]) / 3600)
                de = (int(x[45:47]) + int(x[48:50]) / 60 + float(x[51:56]) / 3600) * (
                    -1 if x[44:45] == b"-" else 1
                )
                if not (0 <= ra < 360 and abs(de) <= 90 and np.isfinite(t)):
                    raise ValueError("invalid degrees")
                rows.append(
                    [total, x[5:12].strip().decode(), x[77:80].decode(), t, ra, de]
                )
                valid += 1
            except (ValueError, UnicodeDecodeError, OverflowError):
                malformed += 1
            if len(rows) >= 50000:
                yield rows
                rows = []
    if rows:
        yield rows
    print("total, excluded, malformed, evaluated", total, exclude, malformed, valid)


def daily(kernel):
    eph = SPK.open(str(kernel))
    d = np.arange(47891.0, 61408.0)
    t = Time(d, format="mjd", scale="utc").tdb.mjd
    ob = (eph[0, 3].compute(t + 2400000.5) + eph[3, 399].compute(t + 2400000.5)).T / au
    z, B, data = fitall()
    ensemble = np.vstack([z, z + B.T, z - B.T])
    tracks = np.zeros((len(t), len(ensemble), 3))
    for sign in [1, -1]:
        x, v = ensemble[:, :3].copy(), ensemble[:, 3:].copy()
        times = (
            T
            + np.arange(0, (t.max() - T if sign == 1 else T - t.min()) + 12, 4.0) * sign
        )
        planet = table(eph, times)
        for j in range(0, len(times) - 2, 2):
            mask = ((t - times[j]) * sign >= 0) & ((t - times[j]) * sign < 8)
            if mask.any():
                a = known.accel(x, planet[j])
                tracks[mask] = sight(
                    x, v, a, (t[mask] - times[j])[:, None], ob[mask, None, :]
                )
            x, v = advance(x, v, planet[j : j + 3], 8.0 * sign)
    assert np.all(norm(tracks) > 0.999)
    h = tracks[:, 0]
    ra, de = ang(h)
    _, e, n = axes(ra, de)
    delta = 0.5 * (tracks[:, 1:7] - tracks[:, 7:]) * sec
    A = delta @ np.stack([e, n], axis=2)
    cov = np.swapaxes(A, 1, 2) @ A
    return (
        d,
        CubicSpline(d, h),
        CubicSpline(d, cov),
        np.sqrt(np.linalg.eigvalsh(cov)[:, 1]),
    )


def allsky(file, kernel):
    print("ITF SHA256", hashlib.sha256(file.read_bytes()).hexdigest(), flush=True)
    days, pred, cov, width = daily(kernel)
    print("largest formal axis, arcsec", round(max(width), 2), flush=True)
    output = []
    n = 0
    possible = 0
    for rows in archive(file):
        q = pd.DataFrame(rows, columns=["row", "key", "station", "mjd", "ra", "de"])
        t = q.mjd.to_numpy()
        assert min(t) > days.min() and max(t) < days.max()
        m = unit(pred(t))
        s = axes(q.ra.values, q.de.values)[0]
        delta = s - m
        sep = norm(delta) * sec
        # Broad sky guard before computing the ellipse.
        keep = sep < (15 * np.interp(t, days, width) + 500.0)
        if not keep.any():
            continue
        f = q.loc[keep].copy()
        n += len(f)
        ra, de = ang(m[keep])
        _, e, k = axes(ra, de)
        rotation = np.stack([e, k], axis=2)
        ev, V = np.linalg.eigh(cov(t[keep]))
        residual = (delta[keep, None, :] @ rotation @ V)[:, 0] * sec
        err = np.sqrt(np.maximum(ev, 0.0))
        score = norm(residual / np.hypot(2.5 * err, 2.0))
        f["metric"] = score
        f["sep_arcsec"] = sep[keep]
        f["major"] = err[:, 1]
        f["minor"] = err[:, 0]
        f["projected_ra"] = ra
        f["projected_de"] = de
        f["dx"] = residual[:, 1]
        f["dy"] = residual[:, 0]
        possible += (score < 5).sum()
        output.append(f.nsmallest(30, "metric"))
    print("broad sky guard, metric <5", n, possible)
    candidates = pd.concat(output).sort_values("metric")
    print(candidates.head(9).round(4).to_string(index=False))
    candidates.head(max(30, int(possible))).to_csv("itf_nearest.csv", index=False)


if __name__ == "__main__":
    allsky(Path(sys.argv[1]), Path(sys.argv[2]))
