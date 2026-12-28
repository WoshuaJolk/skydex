"""Independent UT fit for POSS-II SF02803 from trail shape, with no FITS timing fields."""

import csv
from pathlib import Path
import warnings
from astropy.io import fits
from astropy.io.fits.verify import VerifyWarning
from astropy.wcs import WCS, FITSFixedWarning
from scipy.interpolate import CubicSpline
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares
from scipy.special import ndtr
import numpy as np

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "cache"
PLATE = "SF02803"
DATE = "1989-Oct-02"
OBJECTS = [
    596,
    3610,
    4353,
    4892,
    5309,
    5896,
    12836,
    16886,
    19315,
    21509,
    23643,
    27816,
    37369,
    37641,
    65834,
]


def ephemeris(path):
    rows = path.read_text().split("$$SOE")[1].split("$$EOE")[0].splitlines()
    for row in rows:
        if not row.strip().startswith(DATE):
            continue
        fields = row.strip().rstrip(",").split(",")
        hr, minute = fields[0].split()[-1].split(":")
        ra, dec, mag, err = [float(fields[i]) for i in (-7, -6, -3, -1)]
        yield int(hr) * 60 + int(minute), ra, dec, mag, err


class Track:
    def __init__(self, path):
        self.number = path.stem.split("-")[1]
        f = INPUT / "dss" / f"{PLATE}-{self.number}-0-eso.fits"
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", FITSFixedWarning)
            warnings.simplefilter("ignore", VerifyWarning)
            data, hdr = fits.getdata(f, header=True)
            assert hdr["PLTLABEL"].strip() == PLATE
            for key in ("DATE-OBS", "EXPOSURE", "UT", "EPOCH"):
                hdr.pop(key, None)
            wcs = WCS(hdr)
        self.image = data.astype(float)
        raw = np.array(list(ephemeris(path)))
        assert len(raw) == 144 and np.all(np.diff(raw[:, 0]) == 10)
        minute, ra, dec, mag, err = raw.T
        self.mag, self.err = mag[60], err[60]
        predicted = wcs.all_world2pix(np.column_stack((ra, dec)), 0)
        self.pos = CubicSpline(minute, predicted)
        self.speed = np.linalg.norm(self.pos(600, 1)) * 60
        self.sky = np.median(data)
        self.noise = 1.4826 * np.median(np.abs(data - self.sky))

    def strip(self, t, z):
        vel = self.pos(t, 1)
        normal = (
            np.column_stack((-vel[:, 1], vel[:, 0]))
            / np.linalg.norm(vel, axis=1)[:, None]
        )
        xy = self.pos(t)[:, None, :] + normal[:, None, :] * z[None, :, None]
        return map_coordinates(self.image, xy.T[::-1], order=1, cval=np.nan).T


def tracks():
    data = [Track(INPUT / "horizons" / f"{PLATE}-{num}.txt") for num in OBJECTS]
    return sorted(data, key=lambda e: -e.speed)


def rough(data, shift=0):
    t = np.arange(90, 850, 2)
    z = np.arange(-8, 9)
    scores = []
    for tr in data:
        band = tr.strip(t, z + shift)
        side = np.median(band[:, np.abs(z) >= 5], axis=1)
        scores.append(
            np.mean(band[:, np.abs(z) <= 1], axis=1) / tr.noise - side / tr.noise
        )
    assert np.isfinite(scores).sum(axis=0).min() > len(data) // 2
    score = np.nanmedian(scores, axis=0)
    start, end = np.triu_indices(len(t), 1)
    cumsum = np.r_[0, np.nancumsum(np.clip(score, -2.0, 3.0))]
    s = (cumsum[end] - cumsum[start]) / np.sqrt(end - start)
    idx = np.argmax(s)
    return (int(t[start[idx]] - 1), int(t[end[idx]] - 1)), float(s[idx])


def fit(tr, guess, linescale=1.0, loss="cauchy"):
    a, b = guess
    p, q = tr.pos([a, b])
    e = (q - p) / np.linalg.norm(q - p)
    norm = np.array([-e[1], e[0]])
    y, x = np.indices(tr.image.shape)
    u = (x - p[0]) * e[0] + (y - p[1]) * e[1]
    v = (x - p[0]) * norm[0] + (y - p[1]) * norm[1]
    region = (u >= -14) & (u <= np.linalg.norm(q - p) + 14) & (np.abs(v) <= 7)
    u, v = u[region], v[region]
    flux = (tr.image[region] - tr.sky) / tr.noise

    def residual(params):
        t0, t1, offset, width, amplitude, sky = params
        l, r = (tr.pos([t0, t1]) - p) @ e
        core = np.exp(-0.5 * ((v - offset) / width) ** 2)
        factor = width * linescale
        spread = ndtr((u - l) / factor) - ndtr((u - r) / factor)
        return flux - (sky + amplitude * core * spread)

    central = (u >= 0) & (u <= np.linalg.norm(q - p)) & (np.abs(v) < 1.2)
    amp = np.clip(np.median(flux[central]) * 1.1, 0.5, 50.0)
    x0 = [a, b, 0.0, 1.4, amp, 0.0]
    bounds = ([a - 30, b - 30, -3, 0.5, 0, -4], [a + 30, b + 30, 3, 5, 80, 4])
    result = least_squares(
        residual, x0, bounds=bounds, loss=loss, f_scale=2.0, x_scale="jac"
    )
    if not result.success:
        raise RuntimeError(result.message)
    return result.x


def frame(data, guess):
    delta = np.array([tr.pos(guess[1]) - tr.pos(guess[0]) for tr in data])
    e = delta / np.linalg.norm(delta, axis=1)[:, None]
    return e, np.column_stack((-e[:, 1], e[:, 0]))


def pointing(data, guess, params):
    e, n = frame(data, guess)
    shift = least_squares(
        lambda x: n @ x - params[:, 2], [0, 0], loss="soft_l1", f_scale=0.2
    ).x
    velocity = np.array([tr.pos(params[i, :2], 1) @ e[i] for i, tr in enumerate(data)])
    corrected = params[:, :2] - (e @ shift)[:, None] / velocity
    return shift, corrected


def summary(values):
    return np.median(
        np.column_stack((values[:, :2], values[:, 1] - values[:, 0])), axis=0
    )


def output(data, raw, corrected):
    cols = (
        "number speed_px_hour_1000UT mag_1000UT pos_3sigma_arcsec_1000UT "
        "start_raw_min stop_raw_min cross_px width_px amplitude_noise sky_noise "
        "start_shifted_min stop_shifted_min duration_min"
    )
    with (ROOT / "paths.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(cols.split())
        for tr, row, times in zip(data, raw, corrected):
            writer.writerow(
                [
                    tr.number,
                    *np.round(
                        [tr.speed, tr.mag, tr.err, *row, *times, times[1] - times[0]], 4
                    ),
                ]
            )


def run():
    data = tracks()
    guess, signal = rough(data)
    assert guess[1] - guess[0] > 60
    print(f"Candidate span in UT minutes {guess} with score {signal:.2f}")
    controls = [rough(data, x)[1] for x in range(-100, 101, 5) if abs(x) >= 10]
    print(f"{len(controls)} cross-track controls. Highest score {max(controls):.2f}")
    raw = np.array([fit(tr, guess) for tr in data])
    shift, corrected = pointing(data, guess, raw)
    output(data, raw, corrected)
    print("Translation in detector pixels", np.round(shift, 2))
    print("Each row reports median start, stop and duration in UT minutes")
    print("Unshifted", np.round(summary(raw), 2))
    print("Shifted", np.round(summary(corrected), 2))
    for n in [9, 12]:
        delta, fast = pointing(data[:n], guess, raw[:n])
        print(f"Fastest {n}", np.round(summary(fast), 2), "shift", np.round(delta, 2))
    for width, loss in [(0.75, "cauchy"), (1.25, "cauchy"), (1.0, "soft_l1")]:
        varied = np.array([fit(tr, guess, width, loss) for tr in data])
        _, times = pointing(data, guess, varied)
        print(f"End blur x{width} {loss}", np.round(summary(times), 2))
    loo = []
    for i in range(len(data)):
        reduced = data[:i] + data[i + 1 :]
        reduced_guess, _ = rough(reduced)
        pars = np.array([fit(tr, reduced_guess) for tr in reduced])
        _, times = pointing(reduced, reduced_guess, pars)
        loo.append(summary(times))
    print(
        "Leave-one-out range", np.round([np.min(loo, axis=0), np.max(loo, axis=0)], 2)
    )
    rng = np.random.default_rng(3939)
    boot = []
    for ids in rng.integers(0, len(data), size=(1000, len(data))):
        _, times = pointing([data[i] for i in ids], guess, raw[ids])
        boot.append(summary(times))
    print("Resampled 2.5, 50 and 97.5 percentiles")
    print(np.round(np.percentile(boot, [2.5, 50, 97.5], axis=0), 2))


if __name__ == "__main__":
    run()
