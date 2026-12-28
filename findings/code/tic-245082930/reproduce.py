"""Local period and timing checks for TIC 245082930. Requires NumPy and SciPy.

python3 reproduce.py
python3 reproduce.py --cutouts DIRECTORY

photometry.csv records 686r, 686g, 687r in that order from ZTF DR23
https://irsa.ipac.caltech.edu/data/ZTF/lc/lc_dr23/0/field000686/
ztf_000686_zr_c01_q4_dr23.parquet objectid 686201400057277
ztf_000686_zg_c01_q4_dr23.parquet objectid 686101400015100
https://irsa.ipac.caltech.edu/data/ZTF/lc/lc_dr23/0/field000687/
ztf_000687_zr_c04_q3_dr23.parquet objectid 687204300060424
Retain finite HMJD and mag, catflags == 0, 0 < magerr < 0.22. Subtract
median mag (HMJD < 60000 for 686r, full series for each other curve).
Larger differential magnitude means fainter. The local ZTF fit starts
at the early 686r solution. Survey selection used late r and g data.

tess_events.csv contains aperture deficits (weighted e-/s), coverage counts
and optional times from 9x9 TESScut products. For raw replay, extract each
ZIP into DIRECTORY, e.g. replace 14 below with each sector in SECTORS.
https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=302.41983&dec=29.94412&x=9&y=9&units=px&sector=14
The primary timing prediction was fixed before inspecting these cutouts.
Timing shifts and the exclusion of S41 are retrospective. The local TESS
fit assumes the ZTF cycle counts. Neither fit measures the orbital period
of a confirmed binary. Do not count adjacent fields as independent nights.
"""

import argparse
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
P, EPOCH, WIDTH = 11.070878728, 58329.3450888, 0.0457976
RA, DEC = 302.41983, 29.94412
SECTORS = (14, 41, 54, 55, 75, 81, 82)
Y, X = np.indices((9, 9))


def ztf():
    data = np.genfromtxt(
        HERE / "photometry.csv", delimiter=",", names=True, dtype=None, encoding="utf8"
    )
    names = ("686r", "686g", "687r")
    group_ix = np.array([names.index(key) for key in data["curve"]])
    t, y, e = data["hmjd"], data["dmag"], data["error"]
    p, t0, w = P, EPOCH, WIDTH
    cycle = np.rint((t - t0) / p)
    dt = t - t0 - cycle * p
    pred = 0.0740194 * np.exp(-0.5 * (dt / w) ** 2)
    for j, keep in enumerate((group_ix == 0, group_ix == 1, group_ix == 2)):
        if j == 0:
            keep &= t >= 60000
        gain = np.sum((pred * (2 * y - pred) / e**2)[keep])
        print(
            names[j],
            "(late)" if j == 0 else "(all)",
            "N",
            sum(keep),
            "fixed delta chi-square",
            round(gain, 2),
        )
    half = abs(dt) > P / 2 - 2 * WIDTH
    print(
        "Half-cycle controls",
        sum(half),
        "fainter by >3 errors",
        sum(half & (y > 3 * e)),
    )

    def solve(keep):
        def residual(x):
            q, center, width = x[:3]
            d = dt - (q - p) * cycle - center
            pred = x[3:][group_ix] * np.exp(-0.5 * (d / width) ** 2)
            return ((pred - y) / e)[keep]

        result = least_squares(
            residual,
            [p, 0, w, 0.074, 0.074, 0.074],
            bounds=(
                [p - 0.001, -0.12, 0.008, 0, 0, 0],
                [p + 0.001, 0.12, 0.15, 0.4, 0.4, 0.4],
            ),
            x_scale="jac",
            loss="soft_l1",
            f_scale=2,
        )
        if not result.success:
            raise RuntimeError(result.message)
        return result.x

    best = solve(np.ones(len(t), bool))
    cycles = np.unique(cycle[abs(dt) < 0.24])
    deleted = np.array([solve(cycle != k)[0] for k in cycles])
    print(
        f"Local fit P={best[0]:.9f} HMJD={best[1] + t0:.7f} width={best[2]:.6f}",
        "depths (686r,686g,687r)",
        best[3:].round(5),
    )
    print(
        f"Leave one of {len(cycles)} cycles out, range {deleted.min():.9f} to {deleted.max():.9f} d"
    )
    print(
        "This is a sensitivity range conditional on the cycle count, not a confidence interval."
    )


def read(path):
    def cards():
        h = {}
        while True:
            block = f.read(2880)
            assert len(block) == 2880
            for k in range(0, 2880, 80):
                c = block[k : k + 80].decode("ascii")
                if c[:8].strip() == "END":
                    return h
                if c[8] == "=":
                    value = c[10:].strip()
                    if value.startswith("'"):
                        value = value.split("'")[1].strip()
                    else:
                        value = value.split("/")[0].strip()
                    h[c[:8].strip()] = value

    with path.open("rb") as f:
        primary = cards()
        assert primary["NAXIS"] == "0"
        h = cards()
        assert h["XTENSION"] == "BINTABLE"
        assert h["TIMESYS"] == "TDB" and float(h["BJDREFI"]) == 2457000
        assert float(h["BJDREFF"]) == 0 and float(h["TIMEPIXR"]) == 0.5
        assert h["TIMEUNIT"] == "d" and h["TIMEREF"] == "SOLARSYSTEM"
        assert h["TTYPE5"] == "FLUX" and h["TUNIT5"] == "e-/s"
        assert h["TDIM5"].replace(" ", "") == "(9,9)"
        cols = []
        for k in range(1, int(h["TFIELDS"]) + 1):
            form = h[f"TFORM{k}"]
            fmt = {"E": ">f4", "J": ">i4", "D": ">f8", "A": "S1"}[form[-1]]
            cols.append((h[f"TTYPE{k}"], fmt, (int(form[:-1] or 1),)))
            assert f"TSCAL{k}" not in h and f"TZERO{k}" not in h
        dtype = np.dtype(cols)
        assert dtype.itemsize == int(h["NAXIS1"])
        assert dtype.fields is not None
        assert dtype.fields["FLUX"][1] == 340 and dtype.fields["QUALITY"][1] == 1636
        d = np.fromfile(f, dtype=dtype, count=int(h["NAXIS2"]))
        assert len(d) == int(h["NAXIS2"])
    use = (d["QUALITY"][:, 0] == 0) & np.isfinite(d["FLUX"]).all(1)
    # Match the ZTF heliocentric epoch to within minutes only. The UTC/TDB
    # offset dominates for this broad check; ignore residual light-time offsets.
    times = d["TIME"][use, 0] + 56999.5 - 69.184 / 86400
    v = d["FLUX"][use].astype(float).reshape((-1, 9, 9))
    assert np.isfinite(times).all() and (np.diff(times) > 0).all()
    # Tangent-plane linearization about reference pixel over a few arcsec.
    ref = np.array([float(h[f"{i}CRPX5"]) - 1 for i in (1, 2)])
    pc = np.array(
        [
            [float(h[f"{i}{j}PC5"]) * float(h[f"{i}CDLT5"]) for j in (1, 2)]
            for i in (1, 2)
        ]
    )
    xy = ref + np.linalg.solve(
        pc,
        [(RA - float(h["1CRVL5"])) * np.cos(np.radians(DEC)), DEC - float(h["2CRVL5"])],
    )
    return times, v, xy, pc


def mask(x, y):
    # Gaussian-weight aperture with a local negative sky annulus.
    d2 = (X - x) ** 2 + (Y - y) ** 2
    w = np.exp(-d2 / (2 * 0.75**2))
    sky = (d2 > 2.5**2) & (d2 < 3.8**2)
    return w / w.sum() - sky / sky.sum()


def aperture(path):
    """Use all quality-zero finite frames. Include predicted events in data gaps."""
    t, v, xy, _ = read(path)
    signal = v.reshape(len(t), 81) @ mask(*xy).ravel()
    with path.open("rb") as f:
        header = f.read(28800)
    cards = {
        header[i : i + 8].strip(): header[i + 10 : i + 30]
        for i in range(0, len(header), 80)
    }
    limits = (
        np.array([float(cards[k]) for k in (b"TSTART", b"TSTOP")])
        + 56999.5
        - 69.184 / 86400
    )
    return t, signal, limits, int(cards[b"1CRV5P"])


def measure(t, signal, center, retime):
    idx = abs(t - center) <= 8 * WIDTH
    x = (t[idx] - center) / WIDTH
    n = [int(sum(x <= -3)), int(sum(abs(x) <= 1)), int(sum(x >= 3))]
    if min(n) < 2:
        return [*n, np.nan, np.nan]

    def design(off):
        return np.column_stack(
            (np.ones(len(x)), x, x * x, -np.exp(-0.5 * (x - off / WIDTH) ** 2))
        )

    y = signal[idx]
    amp = np.linalg.pinv(design(0))[-1] @ y
    best = (np.inf, np.nan)
    if retime:
        for off in np.arange(-120, 121) * 0.001:
            pars, resid, _, _ = np.linalg.lstsq(design(off), y, rcond=None)
            if pars[3] > 0 and len(resid):
                best = min(best, (float(resid[0]), off))
    return [*n, amp, best[1]]


def replay(folder):
    rows = []
    shifts = [[] for _ in range(400)]
    for sec in SECTORS:
        (path,) = folder.glob(
            f"tess-s{sec:04d}-*-*_{RA:.6f}_{DEC:.6f}_9x9_astrocut.fits"
        )
        t, sig, limits, col = aperture(path)
        for j, pool in enumerate(shifts):
            phase = j / 400
            start, end = (limits - EPOCH) / P - phase
            for k in range(int(np.ceil(start)), int(np.floor(end)) + 1):
                result = measure(t, sig, EPOCH + P * (k + phase), j == 0 and sec != 41)
                if j in (0, 200):
                    rows.append([sec, col, k, phase, *result])
                if np.isfinite(result[3]):
                    pool.append(result[3])
    med = np.array([np.median(s) if s else np.nan for s in shifts])
    print(
        "Common phase shifts at least as deep",
        sum(med[1:] >= med[0]),
        "of",
        sum(np.isfinite(med[1:])),
    )
    return np.array(rows)


def tess(rows):
    # The original timing test kept all seven sectors. S41 covered only detector
    # columns 19-27, outside the science region. The second comparison omits it.
    _sec, col, k, phase, left, core, right, amp, offset = rows.T
    valid = np.isfinite(amp)
    primary = phase == 0
    if not np.array_equal(valid, np.minimum.reduce([left, core, right]) >= 2):
        raise ValueError("Coverage mismatch")
    print("Predicted", sum(primary), "gaps", sum(primary & ~valid))
    for label, which in [
        ("as tested", primary),
        ("imaging", primary & (col >= 45)),
        ("intermediate", ~primary & (col >= 45)),
    ]:
        a = amp[valid & which]
        print(
            label, sum(a > 0), "/", len(a), "positive, median", round(np.median(a), 5)
        )
    timed = valid & primary & (col >= 45) & np.isfinite(offset)
    dp, shift = np.polyfit(k[timed], offset[timed], 1)
    dt = offset[timed] - shift - dp * k[timed]
    print(
        f"TESS local P={P + dp:.9f} d, median absolute timing residual={np.median(abs(dt)) * 1440:.2f} min"
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cutouts", type=Path)
    args = ap.parse_args()
    ztf()
    saved = np.loadtxt(HERE / "tess_events.csv", delimiter=",", skiprows=1)
    if args.cutouts:
        raw = replay(args.cutouts)
        np.testing.assert_allclose(raw, saved, atol=1e-6, equal_nan=True)
        print("TESScut replay agrees with the event table.")
    tess(saved)
