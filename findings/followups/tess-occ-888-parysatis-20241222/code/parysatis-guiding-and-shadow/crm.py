"""Sector 87, camera 1 CCD 3. Check UTC stamps and inject occultations before CRM.

Run python crm.py --fetch --scene scene.npz --output crm.csv. Requires NumPy
and astropy. The file must contain 2D arrays target and total (unocculted,
electrons per second), and a linear weight map such that sum(weights*target)=1.
Positive depths denote lost light. Uses the paired *mean* response to avoid
counting photon/read noise twice when combined with empirical FFI controls.
"""

from pathlib import Path
import argparse
import hashlib
import subprocess
import csv
import numpy as np
from astropy.io import fits
from astropy.time import Time

ROOT = "https://archive.stsci.edu/missions/tess/"
START, INT, DT, GROUP, FRAMES, KEPT = 3667.283535051978, 1.98, 2.0, 10, 100, 80
READ, GAIN = 10.165599822998047, 5.239999771118164
SEED = 8881054002
CA = "2024-12-22T18:41:17.479917"
DIGEST = {
    "ffi11.bin": "15d84fdf9b44a3929093ccc040ea180797bb17b5d00dda5436c33e0cca9b7b81",
    "ffi33.bin": "d67e34b4582a526155489e5a6427945f369bf8839da9cc1fba4d4dd9d107bdcc",
    "ffi_header.bin": "3b93f7fa0ec3a0886526443e96e142be9cb222923593c6a230cbc60b9bdeb47c",
    "quat-header.bin": "24a1ea26f13308ea52e50f1292a2d7774c1ab7daa3f4835e66bd4c9412043d76",
    "quat-local.bin": "c8fa8a0536a26823787ab1b2dc6b4d9ae83bd29e3b4475fd820cbed36c46c3c3",
}


def packet(path, url, start, length, fetch):
    """Download only the requested byte range of one public file."""
    if fetch and not path.exists():
        path.parent.mkdir(exist_ok=True, parents=True)
        data = subprocess.check_output(
            [
                "curl",
                "-q",
                "-fsSL",
                "--proto",
                "=https",
                "--proto-redir",
                "=https",
                "--max-time",
                "60",
                "--range",
                f"{start}-{start + length - 1}",
                "--max-filesize",
                str(length),
                ROOT + url,
            ]
        )
        if len(data) != length:
            raise RuntimeError(f"Incomplete packet for {path}")
        path.write_bytes(data)
    if path.stat().st_size != length:
        raise RuntimeError(f"Unexpected size for {path}")
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST[path.name]:
        raise RuntimeError(f"Unexpected packet contents for {path}")
    return path


def check_clock(folder, fetch=False, stamp=None):
    starts, midpoints = [], []
    for cam, det, file, nbytes in [
        (1, 1, "ffi11.bin", 28800),
        (1, 3, "ffi_header.bin", 34560),
        (3, 3, "ffi33.bin", 28800),
    ]:
        path = packet(
            folder / file,
            f"ffi/s0087/2024/357/{cam}-{det}/tess2024357183933-s0087-{cam}-{det}-0284-s_ffic.fits",
            0,
            nbytes,
            fetch,
        )
        with path.open("rb") as fp:
            p, h = fits.Header.fromfile(fp), fits.Header.fromfile(fp)
        assert (p["FFIINDEX"], h["CAMERA"], h["CCD"]) == (1054002, cam, det)
        assert p["CRMITEN"] and p["CRBLKSZ"] == GROUP and not p["CRSPOC"]
        assert (h["INT_TIME"], h["FRAMETIM"], h["NUM_FRM"], h["NREADOUT"]) == (
            INT,
            DT,
            FRAMES,
            KEPT,
        )
        assert (h["BJDREFI"], h["BJDREFF"], h["TIMESYS"], h["TIMEPIXR"]) == (
            2457000,
            0.0,
            "TDB",
            0.5,
        )
        off = h[f"TMOFST{cam}{det}"]
        a, b = h["TSTART"], h["TSTOP"]
        ts = Time(
            2457000,
            np.array([a, (a + b) / 2, b]) - h["BARYCORR"],
            format="jd",
            scale="tdb",
            precision=6,
        )
        starts.append(ts[0])
        midpoints.append(ts[1])
        assert abs((ts[0] - starts[0]).sec - off) < 0.0001
        print(f"camera {cam} CCD {det} listed delay {off:.2f} s, UTC start/mid/stop", *ts.utc.isot)
        if (cam, det) == (1, 3):
            assert h["TSTART"] == START and np.isclose(h["DEADC"], INT * KEPT / (DT * FRAMES))
            assert (
                h["READNOID"] == READ
                and h["GAIND"] == GAIN
                and h["SCCSD"] <= 2032 < 2066 <= h["SCCED"]
            )
            print("TIERRELA × 86400", h["TIERRELA"] * 86400, "s, TSTOP−TSTART", (b - a) * 86400)
    if stamp is not None:
        with fits.open(stamp) as f:
            d = f[1].data[1833]
            assert d["QUALITY"] == 0 and "2024357183933-s0087-1-3" in d["FFI_FILE"]
            t = Time(2457000, float(d["TIME"]) - float(d["TIMECORR"]), format="jd", scale="tdb")
            print("TESScut mid vs FFI mid (s)", (t - midpoints[1]).sec)
            assert abs((t - midpoints[1]).sec) < 0.0001
            assert f[1].header["1CRV5P"] == 2032 and d["FLUX"].shape == (35, 35)
    return starts[1]


def overlaps(center, duration):
    if not (
        0.0 <= duration and 0.0 <= center - duration / 2 <= center + duration / 2 <= DT * FRAMES
    ):
        raise ValueError("Both contacts must be inside this FFI.")
    t = np.arange(FRAMES) * DT
    return np.maximum(
        0.0, np.minimum(t + INT, center + duration / 2) - np.maximum(t, center - duration / 2)
    )


def trim(stack):
    """Per-pixel trimmed sum of ten samples (axis -2)."""
    return stack.sum(-2) - stack.min(-2) - stack.max(-2)


def expected_ideal(center, duration):
    loss = overlaps(center, duration).reshape(-1, GROUP, 1)
    return trim(loss).sum() / (INT * KEPT)


def simulate(
    scene,
    center,
    duration,
    draws=12000,
    seed=SEED,
    read=READ,
    gain=GAIN,
    jitter=None,
    batch=500,
    contacts=None,
):
    """Paired simulations with shared surviving photons and read realization.

    jitter may contain two frame-specific electron/s arrays of shape
    (100, height, width), 'target' and 'total'. The reference scene sets
    the fixed estimator weights and no-noise geometric throughput.
    With contacts of shape (draws, 2) in elapsed seconds, return paired
    depth draws instead of a summary, using one noise pair per contact pair.
    """
    source, total, w = (np.asarray(scene[k], dtype=float) for k in ("target", "total", "weights"))
    assert source.ndim == 2 and source.shape == total.shape == w.shape
    assert np.isclose((w * source).sum(), 1)
    mask = w != 0
    wt = w[mask]
    base, star = [np.broadcast_to(v[mask], (FRAMES, len(wt))) for v in (total, source)]
    if jitter is not None:
        base, star = (jitter[k][:, mask] for k in ("total", "target"))
    assert np.all(base >= star) and np.all(star >= 0)
    if contacts is None:
        loss = overlaps(center, duration)[None, :]
    else:
        a, b = np.asarray(contacts, float).T
        assert np.all((a >= 0) & (a <= b) & (b <= DT * FRAMES))
        t = np.arange(FRAMES) * DT
        draws = len(a)
        loss = np.maximum(0.0, np.minimum(t + INT, b[:, None]) - np.maximum(t, a[:, None]))
    groups = np.flatnonzero(loss.max(axis=0).reshape(-1, GROUP).max(1) > 0)
    rng = np.random.default_rng(seed)
    all_paired = np.zeros(draws)
    all_event = np.zeros(draws)
    all_quiet = np.zeros(draws)
    for idx in groups:
        sl = slice(idx * GROUP, (idx + 1) * GROUP)
        for i in range(0, draws, batch):
            subset = slice(i, min(i + batch, draws))
            partial = loss[0, sl] if contacts is None else loss[subset, sl]
            lost = star[sl] * partial[..., None]
            kept = np.maximum(base[sl] * INT - lost, 0.0)
            shape = (subset.stop - i, GROUP, len(wt))
            event = rng.poisson(kept, size=shape) + rng.normal(0, read, size=shape)
            quiet = event + rng.poisson(lost, size=shape)
            if gain:
                event = np.rint(event / gain) * gain
                quiet = np.rint(quiet / gain) * gain
            s0, s1 = trim(quiet) @ wt, trim(event) @ wt
            all_paired[subset] += (s0 - s1) / (INT * KEPT)
            all_event[subset] += s1 / (INT * KEPT)
            all_quiet[subset] += s0 / (INT * KEPT)
    assert np.min(all_paired) >= -1e-10
    if contacts is not None:
        return all_paired
    return dict(
        center_s=center,
        duration_s=duration,
        groups=len(groups),
        draws=draws,
        ideal=expected_ideal(center, duration),
        mean=all_paired.mean(),
        paired_sd=all_paired.std(ddof=1),
        mean_se=all_paired.std(ddof=1) / np.sqrt(draws),
        group_quiet_sd=all_quiet.std(ddof=1),
        group_event_sd=all_event.std(ddof=1),
    )


def write(rows, path):
    with Path(path).open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--folder", type=Path, default=Path("."))
    p.add_argument("--stamp", type=Path)
    p.add_argument("--scene", type=Path, default=Path("scene.npz"))
    p.add_argument("--output", type=Path, default=Path("crm.csv"))
    p.add_argument("--ca", default=CA)
    p.add_argument("--draws", type=int, default=12000)
    args = p.parse_args()
    start = check_clock(args.folder, args.fetch, args.stamp)
    center = (Time(args.ca, format="isot", scale="utc") - start).sec
    scene = np.load(args.scene)
    rows = []
    for i, duration in enumerate(
        [1.0, 2.0, 3.0, 3.5, 3.8, 4.0, 4.05, 4.1, 4.2, 4.4, 4.601065, 4.6287, 4.65, 5.0, 6.0]
    ):
        row = simulate(scene, center, duration, args.draws, seed=SEED + i)
        rows.append(row)
        print(
            f"{duration:8.4f}s ideal {100 * row['ideal']:.4f}% noisy {100 * row['mean']:.4f}% paired SD {100 * row['paired_sd']:.4f}%"
        )
    write(rows, args.output)
