"""Recompute the TOI-2758 comparison from local public inputs. Does no networking."""

import bisect
import csv
import hashlib
import math
import re
import sys
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.time import Time

ROOT = Path(__file__).resolve().parent
TIC = 147034452
SOURCE = "2947615168824073984"


def input_rows(p):
    with Path(p).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def compare_models():
    # Gaia DR4 vari_planetary_transit. Convert both endpoints including the unit of the period.
    g0 = 2610.892680020124
    p = 1.4914020670832648
    t = (
        Time(2455197.5, [g0, g0 + 1000 * p], format="jd", scale="tcb").tdb.jd
        - 2457000.0
    )
    period = (t[1] - t[0]) / 1000
    models = {
        "TOI": (2459222.921639 - 2457000, 4.5302876, 2.713 / 24),
        "Gaia": (t[0], period, 0.045483798 * period / p),
    }
    return models, 1.0 - 10 ** (-0.0004 * 23.387428)


def read_sector(folder, row):
    p = folder / row["file"]
    if (
        p.stat().st_size != int(row["bytes"])
        or hashlib.sha256(p.read_bytes()).hexdigest() != row["sha256"]
    ):
        raise ValueError(f"Different input for {p.name}")
    with fits.open(p, memmap=False) as z:
        h = z[1].header
        c = z[1].data
        if z[0].header["SECTOR"] != int(row["sector"]) or z[0].header["TICID"] != TIC:
            raise ValueError("Different sector or target")
        if (
            h["TIMESYS"] != "TDB"
            or h["BJDREFI"] != 2457000
            or h.get("BJDREFF", 0) != 0
            or abs(86400 * h["TIMEDEL"] - 120) > 0.01
        ):
            raise ValueError("Unexpected time basis")
        a = np.column_stack(
            [
                c[k].astype(float)
                for k in (
                    "TIME",
                    "PDCSAP_FLUX",
                    "SAP_FLUX",
                    "PDCSAP_FLUX_ERR",
                    "SAP_FLUX_ERR",
                )
            ]
        )
        x = a[
            (c["QUALITY"] == 0)
            & np.isfinite(a).all(axis=1)
            & (a[:, 1:] > 0).all(axis=1)
        ]
        if len(x) != int(row["kept"]) or np.min(np.diff(x[:, 0])) <= 0:
            raise ValueError("Cadence selection")
        return x, h


def gaia_visits(path, models):
    # The archive export may contain several sources. Only the one exact ID is used.
    rows = [r for r in input_rows(path) if r["source_id"] == SOURCE]
    rows.sort(key=lambda r: float(r["g_obs_time"]))
    if len(rows) != 136 or len(set(q["transit_id"] for q in rows)) != 136:
        raise ValueError("Expected 136 distinct visits")
    out = []
    for i, r in enumerate(rows):
        flag = int(r["transit_proc_flags"])
        det = [int(q) for q in re.findall(r"-?\d+", r["phot_ccd_proc_flags"])]
        if len(det) != 12:
            raise ValueError("CCD flags")
        result = dict(
            visit=i + 1,
            g_points=int(r["g_n_obs"]),
            proc=flag,
            af_flagged=sum(int(k != 0) for k in det[1:10]),
        )
        for band in ["g", "bp", "rp"]:
            tt = r[band + "_obs_time"]
            if (
                tt
                and r[band + "_mag"]
                and np.isfinite(float(tt))
                and np.isfinite(float(r[band + "_mag"]))
            ):
                t = (
                    Time(2455197.5, float(tt), format="jd", scale="tcb").tdb.jd
                    - 2457000
                )
                result[band + "_btjd"] = t
                for name, (a, p, w) in models.items():
                    result[band + "_" + name + "_min"] = 1440 * phase(t, a, p)
            else:
                for key in ("btjd", "TOI_min", "Gaia_min"):
                    result[band + "_" + key] = ""
        out.append(result)
    return out


def phase(t, ep, period):
    return (t - ep + period / 2) % period - period / 2


def masks(t, ep, period, dur, dt):
    x = (t - ep) / dur
    width = min(1.7, period / dur * 0.46)
    mid = np.abs(x) <= 0.30
    left = (x >= -width) & (x <= -0.8)
    right = (x >= 0.8) & (x <= width)
    return (
        x,
        left,
        right,
        mid,
        min(left.sum(), right.sum()) >= 0.60 * (width - 0.80) * dur / dt
        and mid.sum() >= 0.42 * dur / dt,
    )


def profile(s, x, table, models):
    """Separate visualization on one fixed scale for both clocks."""
    a, p, w = models["TOI"]
    t = x[:, 0]
    rows = []
    for r in table:
        if not r["usable"]:
            continue
        u = (t - r["predicted_btjd"]) * 24.0
        m = abs(u) <= 3.55
        if r["clock"] == "Gaia":
            m &= np.abs(phase(t, a, p)) > 0.70 * w
        left = m & (u <= -2.25)
        right = m & (u >= 2.25)
        if min(left.sum(), right.sum()) < 15:
            continue
        B = np.stack([np.ones_like(u), u], axis=1)
        old = left | right
        f = x[:, 1]
        c = np.linalg.lstsq(B[old], f[old], rcond=None)[0]
        y = f - B @ c
        res = y - np.median(y[old])
        mad = 1.4826 * np.median(abs(res[old]))
        keep = old & (abs(res) <= 4.5 * mad)
        if min(sum(left & keep), sum(right & keep)) < 10:
            continue
        c = np.linalg.lstsq(B[keep], f[keep], rcond=None)[0]
        d = 100 * (1 - f / (B @ c))
        for j in range(-8, 9):
            sel = m & (u >= j / 4 - 0.125) & (u < j / 4 + 0.125)
            if sel.sum() < 4:
                continue
            rows.append(
                dict(
                    clock=r["clock"],
                    sector=s,
                    cycle=r["cycle"],
                    minutes=15 * j,
                    cadences=int(sel.sum()),
                    drop_percent=np.mean(d[sel]),
                )
            )
    return rows


def display(rows):
    out = []
    for j in range(-8, 9):
        rec = {"minutes": j * 15}
        for k in ["TOI", "Gaia"]:
            a = [
                q["drop_percent"]
                for q in rows
                if q["clock"] == k and q["minutes"] == j * 15
            ]
            if not a:
                raise ValueError("Empty plot bin")
            rec[k + "_percent"] = round(float(np.median(a)), 4)
            rec[k + "_windows"] = len(a)
        out.append(rec)
    return out


def depth(x, value, L, R, M):
    A = np.column_stack((np.ones(len(x)), x))
    k = L | R
    y = value[k]
    a = A[k, :]
    b = np.linalg.lstsq(a, y, rcond=None)[0]
    dif = y - a @ b
    sig = 1.4826 * np.median(abs(dif - np.median(dif)))
    use = abs(dif - np.median(dif)) <= 4.5 * sig
    if use.sum() >= 5 and L[k][use].sum() >= 2 and R[k][use].sum() >= 2:
        b = np.linalg.lstsq(a[use], y[use], rcond=None)[0]
    detrend = (A[M, :] @ b - value[M]) / b[0]
    err = sig / b[0] * math.sqrt(1 / np.sum(M) + 1 / np.sum(use))
    return float(1e6 * np.mean(detrend)), float(1e6 * err)


def windows(s, x, h, models):
    a, p, w = models["TOI"]
    t = x[:, 0]
    dt = h["TIMEDEL"]
    tab = []
    for b, (ep, period, dur) in models.items():
        for ix in range(
            math.ceil((h["TSTART"] - ep) / period),
            1 + math.floor((h["TSTOP"] - ep) / period),
        ):
            tm = ep + period * ix
            u, L, R, M, ok = masks(t, tm, period, dur, dt)
            overlap = False
            if b == "Gaia":
                allow = np.abs(phase(t, a, p)) > 0.70 * w
                overlap = abs(phase(tm, a, p)) <= 0.70 * w + 0.30 * dur
                L &= allow
                R &= allow
                ok = ok and not overlap and min(L.sum(), R.sum()) >= 0.54 * dur / dt
            v = dict(
                sector=s,
                clock=b,
                cycle=ix,
                predicted_btjd=tm,
                near_toi=int(overlap),
                usable=int(ok),
                left=int(L.sum()),
                right=int(R.sum()),
                center=int(M.sum()),
            )
            for j, k in [(1, "pdc"), (2, "sap")]:
                y, e = depth(u, x[:, j], L, R, M) if ok else ("", "")
                v[k + "_ppm"] = y
                v[k + "_std_ppm"] = e
            tab.append(v)
    return tab


def baseline(t, f):
    assert np.all(np.diff(t) > 0)
    # Exact median using retained points in +/- 5 hours, excluding long gaps.
    a, b = 0, 0
    ref = []
    out = []
    for u in t:
        while b < len(t) and t[b] <= u + 5 / 24:
            bisect.insort(ref, f[b])
            b += 1
        while a < b and t[a] < u - 5 / 24:
            ref.pop(bisect.bisect_left(ref, f[a]))
            a += 1
        n = len(ref)
        out.append((ref[n // 2] + ref[(n - 1) // 2]) * 0.5 if n >= 55 else np.nan)
    return np.array(out)


def scan(t, loss, ep, p, dur, dt):
    # Locate a two-minute or finer mesh of candidate centers in a circular fold.
    m = int(math.ceil(p / dt))
    center = np.arange(m) * (p / m)
    x = (t - ep) % p
    idx = np.argsort(x)
    v = np.tile(loss[idx], 3)
    y = np.concatenate((x[idx] - p, x[idx], x[idx] + p))
    z = np.r_[0.0, np.cumsum(v)]
    left = np.searchsorted(y, center - 0.3 * dur)
    right = np.searchsorted(y, center + 0.3 * dur, "right")
    possible = (t[-1] - t[0]) / p * 0.60 * dur / dt
    enough = right - left >= possible / 3
    assert enough.sum() > 0
    depth0 = (z[right] - z[left]) / np.maximum(1, right - left)
    ix = np.argmax(np.where(enough, depth0, -np.inf))
    return dict(
        offset_min=phase(center[ix], 0, p) * 1440,
        best_ppm=depth0[ix] * 1e6,
        count=int(right[ix] - left[ix]),
        expected=possible,
        phases=m,
        usable=int(np.sum(enough)),
        zero_phase_ppm=depth0[0] * 1e6 if enough[0] else "",
    )


def grids(s, x, h, models, refdepth):
    a, p, w = models["TOI"]
    g, u, d = models["Gaia"]
    out = []
    inj = []
    for k, j in [("pdc", 1), ("sap", 2)]:
        for mask_toi in [False, True]:
            keep = (
                np.abs(phase(x[:, 0], a, p)) > 0.70 * w
                if mask_toi
                else np.ones(len(x), bool)
            )
            t = x[keep, 0]
            f = x[keep, j]
            ref = baseline(t, f)
            valid = np.isfinite(ref)
            t = t[valid]
            loss = 1 - f[valid] / ref[valid]
            dt = h["TIMEDEL"]
            for ix in range(-40, 41) if mask_toi else [0]:
                per = u * (1 + ix * 0.0005) if mask_toi else p
                rec = scan(t, loss, g if mask_toi else a, per, d if mask_toi else w, dt)
                out.append(
                    dict(
                        sector=s,
                        flux=k,
                        clock="Gaia" if mask_toi else "TOI",
                        index=ix,
                        days=per,
                        **rec,
                    )
                )
            if mask_toi:
                for ix in range(12):
                    ep = g + u * ix / 12
                    middle = abs(phase(t, ep, u)) <= 0.5 * d
                    # Remeasure the local baseline with the injected points included.
                    t1 = x[keep, 0]
                    mask = abs(phase(t1, ep, u)) <= 0.5 * d
                    f1 = f * (1.0 - mask * refdepth * 0.5)
                    r1 = baseline(t1, f1)
                    assert np.array_equal(np.isfinite(r1), valid)
                    loss1 = 1.0 - f1[valid] / r1[valid]
                    assert np.array_equal(mask[valid], middle)
                    recovery = scan(t, loss1, ep, u, d, dt)
                    q = scan(t, loss, ep, u, d, dt)
                    inj.append(
                        dict(
                            sector=s,
                            flux=k,
                            phase=ix / 12,
                            injected_ppm=refdepth * 0.5e6,
                            before_ppm=q["zero_phase_ppm"],
                            **recovery,
                        )
                    )
    return out, inj


def rebuild(folder):
    models, refdepth = compare_models()
    win = []
    chart = []
    grid = []
    injections = []
    for r in input_rows(ROOT / "inputs.csv"):
        s = int(r["sector"])
        x, h = read_sector(folder, r)
        lines = windows(s, x, h, models)
        win.extend(lines)
        chart.extend(profile(s, x, lines, models))
        periods, added = grids(s, x, h, models, refdepth)
        grid.extend(periods)
        injections.extend(added)
    visits = gaia_visits(folder / "gaia.csv", models)
    return {
        "visits": visits,
        "windows": win,
        "chart-events": chart,
        "chart": display(chart),
        "grid": grid,
        "injections": injections,
    }


def verify(folder):
    for name, rows in rebuild(folder).items():
        old = input_rows(ROOT / (name + ".csv"))
        if len(rows) != len(old):
            raise ValueError("Row count for " + name)
        for index, (actual, reference) in enumerate(zip(rows, old)):
            if set(actual) != set(reference):
                raise ValueError("Different columns")
            for key, value in actual.items():
                if str(value) == reference[key]:
                    continue
                if not math.isclose(
                    float(value),
                    float(reference[key]),
                    abs_tol=0.00001,
                    rel_tol=1.0e-10,
                ):
                    raise ValueError((name, index, key, value, reference[key]))
        print("Matches", name, len(rows))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(
            "Pass one directory containing the four original TESS files and gaia.csv"
        )
    if not __debug__:
        raise SystemExit("Run with checks enabled")
    verify(Path(sys.argv[1]))
