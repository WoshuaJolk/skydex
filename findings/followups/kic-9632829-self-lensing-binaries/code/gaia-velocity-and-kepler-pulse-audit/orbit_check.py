"""Optional direct OpenOrbit v2.4 cross-check. Requests byte ranges, not the entire FITS file."""

import csv
import requests
import io
import time
import numpy as np
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor

KEYS = [
    2051797656466491520,
    2053227910631778816,
    2053253616018994304,
    2107435040768890368,
]
URL = "https://caltech.box.com/index.php"
PARAMS = {
    "rm": "box_download_shared_file",
    "shared_name": "m90be6hpsjypknrwswkfvw2npiqfotc3",
    "file_id": "f_2663043674393",
}


def fetch(lo, hi):
    for retry in range(3):
        try:
            with requests.get(
                URL,
                params=PARAMS,
                headers={"Range": f"bytes={lo}-{hi}"},
                stream=True,
                timeout=30,
            ) as r:
                if (
                    r.status_code != 206
                    or r.headers.get("Content-Range") != f"bytes {lo}-{hi}/5214430080"
                ):
                    raise ValueError("Need matching byte ranges on OpenOrbit v2.4")
                b = r.content
                assert len(b) == hi - lo + 1
                return b
        except (requests.RequestException, ValueError):
            if retry == 2:
                raise
            time.sleep(1 + retry)


def cross(row, t0):
    # Edge-on approximation. The two nodes are equally possible without velocities.
    keys = [
        "period_days",
        "eccentricity",
        "phi_peri_rad",
        "A_mas",
        "B_mas",
        "F_mas",
        "G_mas",
    ]
    mean = np.array([float(row[k]) for k in keys])
    sigma = np.array([float(row["sigma_" + k]) for k in keys])
    corr = np.eye(12)
    corr[np.tril_indices(12, -1)] = row["corr_vec"]
    corr = corr + corr.T - np.eye(12)
    cov = corr[-7:, -7:] * np.outer(sigma, sigma)
    assert np.linalg.eigvalsh(cov).min() > 0
    rng = np.random.default_rng(27)
    draws = rng.multivariate_normal(mean, cov, 100000)
    draws = draws[(draws[:, 1] >= 0) & (draws[:, 1] < 0.95)]
    P, e, phi, A, B, F, G = draws.T

    # (A+iB) +/- (G-iF) have phase Omega +/- omega.
    plus = (A + 1j * B) + (G - 1j * F)
    minus = (A + 1j * B) - (G - 1j * F)
    w = np.angle(plus * minus.conj()) / 2
    dt = t0 + 2454833 - 2457936.875

    def when(nu):
        E = np.angle(np.cos(nu) + e + 1j * np.sqrt(1 - e * e) * np.sin(nu))
        phase = (E - e * np.sin(E) + phi) / (2 * np.pi) - dt / P
        return P * (phase - np.rint(phase))

    u, v = when(np.pi / 2 - w), when(-np.pi / 2 - w)
    lag = np.where(abs(u) < abs(v), u, v)
    return np.percentile(lag, [16, 50, 84])


def main():
    stream = io.BytesIO(fetch(0, 65535))
    fits.Header.fromfile(stream)
    h = fits.Header.fromfile(stream)
    offset = stream.tell()
    n = h["NAXIS2"]
    width = h["NAXIS1"]
    assert h["TTYPE1"] == "source_id" and h["TFORM1"] == "K"
    dt = fits.ColDefs(
        [
            fits.Column(name=h[f"TTYPE{i}"], format=h[f"TFORM{i}"])
            for i in range(1, h["TFIELDS"] + 1)
        ]
    ).dtype.newbyteorder(">")
    assert dt.itemsize == width
    chunk = 512
    cache = {}

    def block(idx):
        if idx not in cache:
            start = idx * chunk
            b = fetch(
                offset + start * width, offset + min(n, start + chunk) * width - 1
            )
            cache[idx] = np.frombuffer(b, dtype=dt)
        arr = cache[idx]
        ids = arr["source_id"]
        assert len(ids) > 0
        assert np.all(ids[1:] >= ids[:-1])
        return arr

    # Blocks located by binary search on source ID in the published v2.4 table.
    # Verify actual bracket, sortedness and source ID before extracting a row.
    chunks = [2037, 2042, 2209]
    with ThreadPoolExecutor(3) as pool:
        arrays = list(pool.map(block, chunks))
    fields = [
        "period_days",
        "sigma_period_days",
        "inclination_deg",
        "sigma_inclination_deg",
        "a0_mas",
        "sigma_a0_mas",
    ]
    stars = [
        (2161250, 797.478),
        (4751561, 879.648),
        (5015667, 754.183),
        (9632829, None),
    ]
    with open("openorbit.csv", "w", encoding="utf8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "kic",
                "gaia_dr4",
                "flag",
                *fields,
                "offset_p16_d",
                "offset_median_d",
                "offset_p84_d",
            ]
        )
        for sid, (k, t0) in zip(KEYS, stars):
            (arr,) = [
                a for a in arrays if a["source_id"][0] <= sid <= a["source_id"][-1]
            ]
            matches = arr[arr["source_id"] == sid]
            if t0 is None:
                assert len(matches) == 0
                writer.writerow([k, sid, "absent_in_bracket"] + [""] * 9)
                continue
            (row,) = matches
            lag = cross(row, t0)
            vals = [
                k,
                sid,
                row["flag"].decode().strip(),
                *[float(row[x]) for x in fields],
                *lag,
            ]
            writer.writerow(vals)
            print(k, lag)


if __name__ == "__main__":
    main()
