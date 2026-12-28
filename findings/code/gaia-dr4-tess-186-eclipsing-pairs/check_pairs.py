"""check_pairs.py: measures every pair of the list again from the light curves in this record.

usage:   python check_pairs.py pairs.csv light_curves.csv.gz OUTPUT_FOLDER [no no ...]

For each pair the program
  1. finds the shape of the main and of the second eclipse from all TESS sectors together,
  2. measures depth and time of both eclipses in every sector,
  3. compares the mean depths with those in pairs.csv.
It writes depths_by_sector.csv, eclipse_times.csv, shapes.csv and comparison.csv.
If numbers of pairs are given, only these are measured, and a picture of each is drawn.
Needs Python 3 with numpy, pandas and scipy, and matplotlib for the pictures.

This is a short, separate program. The values in pairs.csv come from a longer one (see README.txt).
"""
import os
import sys

import numpy as np
import pandas as pd
from scipy.optimize import least_squares

MIN_PER_DAY = 1440.0


def picture_lengths(d):
    """Time covered by one row in days, sector by sector: the usual distance between two rows.

    30 minutes up to sector 26, then 10 minutes. From sector 56 on TESS takes a picture every 200 seconds, and
    each row is the mean of three of them.
    """
    return {s: float(np.median(np.diff(np.sort(t.values)))) for s, t in d.groupby("sector").btjd}


def from_middle(t, t0, period, place):
    """Days from the nearest eclipse. place = 0 for the main eclipse, phase_second for the second one."""
    return (((t - t0) / period - place + 0.5) % 1 - 0.5) * period


def eclipse(x, length, edge, exposure):
    """Shape of an eclipse, 0 outside and 1 in the middle: a trapezoid seen in pictures of a given length.

    edge is the share of the half length in which the light falls: 1 is a V, a small number is a box.
    """
    total = 0
    for u in np.linspace(-0.5, 0.5, 7):
        total = total + np.clip((length / 2 - np.abs(x + u * exposure)) / (edge * length / 2), 0, 1)
    return total / 7


def flatten(t, x, y, group, outside):
    """Divide the light around the eclipses by a straight line in time through the light beside them, group by group."""
    z = np.full(len(y), np.nan)
    for g in np.unique(group):
        k = group == g
        o = k & outside
        left, right = (o & (x < 0)).sum(), (o & (x > 0)).sum()
        if min(left, right) < 3:
            continue
        w = np.ones(o.sum(), bool)
        middle = t[k].mean()
        to, yo = t[o] - middle, y[o]
        for _ in range(4):
            b, a = np.polyfit(to[w], yo[w], 1)
            r = yo - a - b * to
            w = np.abs(r) < 4 * (1.4826 * np.median(np.abs(r[w])) + 1e-9)
            if w.sum() < 4:
                break
        line = a + b * (t[k] - middle)
        if np.all(line > 0.2):
            z[k] = y[k] / line
    return z


def fit_shape(x, y, exposure, length0):
    """Length and edge of the eclipse from the folded light of all sectors, averaged in small steps."""
    for steps in (40, 20, 10):
        points = []
        for ex in np.unique(exposure):
            k = exposure == ex
            step = np.round(x[k] / (length0 / steps)).astype(int)
            for s in np.unique(step):
                v = y[k][step == s]
                if len(v) >= 3:
                    points.append((x[k][step == s].mean(), np.median(v), 1 / np.sqrt(len(v)), ex))
        if len(points) >= 15:
            break
    p = np.array(points)
    best = None
    deep = max(1 - np.percentile(p[:, 1], 3), 0.003)
    for edge in (0.4, 0.7, 0.95):
        for f in (0.8, 1.1):
            def misfit(v):
                m = np.empty(len(p))
                for ex in np.unique(p[:, 3]):
                    k = p[:, 3] == ex
                    m[k] = 1 + v[4] - v[1] * eclipse(p[k, 0] - v[0], v[2], v[3], ex)
                return (p[:, 1] - m) / p[:, 2]
            r = least_squares(misfit, [0, deep, f * length0, edge, 0], loss="soft_l1", f_scale=np.median(np.abs(misfit([0, deep, f * length0, edge, 0]))) + 1e-9,
                              bounds=([-0.4 * length0, 0, 0.3 * length0, 0.03, -0.2], [0.4 * length0, 1.05, 2 * length0, 1, 0.2]),
                              x_scale=[0.05 * length0, 0.05, 0.3 * length0, 0.3, 0.01])
            if best is None or r.cost < best.cost:
                best = r
    return best.x                       # place, depth, length, edge, level


def measure(t, x, y, group, model, slope_of_model):
    """Depth and shift (days) of one eclipse in one sector. Every group of eclipses has its own straight line."""
    if len(x) < 10:
        return None
    w = np.ones(len(x), bool)
    shift, answer = 0.0, None
    for _ in range(12):
        s, ds = model(x - shift), slope_of_model(x - shift)
        a = np.column_stack([y, s, ds])
        for g in np.unique(group):
            k = group == g
            line = np.column_stack([np.ones(k.sum()), t[k] - t[k].mean()])
            a[k] -= line @ np.linalg.lstsq(line * w[k, None], a[k] * w[k, None], rcond=None)[0]
        A, v = a[:, 1:], a[:, 0]
        c = np.linalg.lstsq(A[w], v[w], rcond=None)[0]
        r = v - A @ c
        scatter = 1.4826 * np.median(np.abs(r[w])) + 1e-9
        w = np.abs(r) < 5 * scatter
        free = max(w.sum() - 2 - 2 * len(np.unique(group)), 1)
        cov = np.linalg.pinv(A[w].T @ A[w]) * scatter ** 2 * w.sum() / free
        depth = -c[0]
        if depth <= 0 or not np.isfinite(depth):
            return None
        answer = depth, np.sqrt(cov[0, 0]), shift, np.sqrt(cov[1, 1]) / depth
        step = c[1] / depth               # y = -depth * S(x - shift - step) = -depth * S + depth * step * dS
        if abs(step) < 1e-6:
            break
        shift += np.clip(step, -0.02, 0.02)
    return answer


def mean_of_sectors(value, error):
    """Weighted mean. The scatter between the sectors beyond the errors is added to every error."""
    value, error = np.asarray(value, float), np.asarray(error, float)
    if len(value) == 1:
        return value[0], max(error[0], 0.03 * value[0])
    extra = 0.0
    for _ in range(200):
        w = 1 / (error ** 2 + extra ** 2)
        m = (w * value).sum() / w.sum()
        q = (w * (value - m) ** 2).sum() / (len(value) - 1)
        if q <= 1 and extra == 0 or abs(q - 1) < 0.01:
            break
        extra = np.sqrt(max(0, extra ** 2 + 0.7 * (q - 1) * np.median(error ** 2 + extra ** 2)))
    return m, 1 / np.sqrt(w.sum())


def narrow_pair(row, d):
    """Pairs with nearly steady light between the eclipses (type EA). Returns the measurements and the shapes."""
    picture = picture_lengths(d)
    period, t0 = row.period_d, row.main_eclipse_bjd_tdb - 2457000
    lengths = row.eclipse_length_h / 24, row.second_eclipse_length_h / 24
    sectors = np.unique(d.sector)
    late = {(j, s): 0.0 for j in (0, 1) for s in sectors}
    out, shapes = [], []
    for j, place in enumerate((0.0, row.phase_second)):
        if not np.isfinite(place):       # no second eclipse is seen
            continue
        length = lengths[j] if np.isfinite(lengths[j]) else lengths[0]
        length = max(length, 0.03)
        t, y, sector = d.btjd.values, d.light.values, d.sector.values
        exposure = d.sector.map(picture).values
        results = {}
        for turn in range(3):
            delay = np.array([late[j, s] for s in sectors])[np.searchsorted(sectors, sector)]
            x = from_middle(t - delay, t0, period, place)
            event = np.round((t - delay - t0) / period - place).astype(int)
            group = 1000 * sector + (event // max(1, round(1 / period))) % 1000      # one eclipse, or those of one day
            window = min(1.15 * length + 0.03, 0.24 * period)          # only the light just beside the eclipse counts
            k = np.abs(x) < window
            z = flatten(t[k], x[k], y[k], group[k], np.abs(x[k]) > 0.55 * length)
            good = np.isfinite(z)
            tk, xk, zk, sk, ek, gk, xp = (v[k][good] for v in (t, x, np.zeros(len(t)), sector, event, group, exposure))
            zk = z[good]
            if len(xk) < 30:
                break
            c, deep, long_, edge, _ = fit_shape(xk, zk, xp, length)
            results = {}
            for s in sectors:
                q = sk == s
                ex = picture[s]

                def model(u):
                    return eclipse(u - c, long_, edge, ex)

                def slope(u, h=0.01 * long_):
                    return (model(u + h) - model(u - h)) / (2 * h)
                if (np.abs(xk[q] - c) < 0.35 * long_).sum() < 3:
                    continue
                m = measure(tk[q], xk[q], zk[q], gk[q], model, slope)
                if m and abs(m[2]) < 0.4 * long_ and m[3] < 0.3 * long_:
                    results[s] = m[0], m[1], late[j, s] + m[2] + c, m[3], int(np.median(ek[q]))
                    late[j, s] += np.clip(m[2] + c, -0.1 * long_, 0.1 * long_) if m[0] > 5 * m[1] else 0.0
        for s, m in results.items():
            out.append((j, s) + m)
        if results:
            shapes.append((j, deep, long_, edge))
    return out, shapes


def wide_pair(row, d):
    """Pairs whose light changes all the time (types EB and EW).

    Depth: the light in the middle of the eclipse against the light a quarter of the orbit before and after it.
    Time: the average light curve of all sectors, scaled and shifted until it fits the eclipse in one sector.
    """
    picture = picture_lengths(d)
    period, t0 = row.period_d, row.main_eclipse_bjd_tdb - 2457000
    t, y, sector = d.btjd.values, d.light.values.copy(), d.sector.values
    sectors = np.unique(sector)
    late = {s: 0.0 for s in sectors}

    def waves(phase):
        arg = 2 * np.pi * np.outer(phase, np.arange(1, 9))
        return np.column_stack([np.cos(arg), np.sin(arg)])
    for s in sectors:                    # slow changes are taken out: a parabola for each week of the sector
        k = sector == s
        weeks = max(int(round(np.ptp(t[k]) / 7)), 1)
        part = np.minimum(((t[k] - t[k].min()) / (np.ptp(t[k]) + 1e-9) * weeks).astype(int), weeks - 1)
        q = np.full(k.sum(), np.nan)
        for p in np.unique(part):
            i = part == p
            if i.sum() < 60:
                continue
            u = (t[k][i] - t[k][i].mean()) / 7
            A = np.column_stack([np.ones(i.sum()), u, u ** 2, waves((t[k][i] - t0) / period)])
            w = np.ones(i.sum(), bool)
            for _ in range(4):
                c = np.linalg.lstsq(A[w], y[k][i][w], rcond=None)[0]
                r = y[k][i] - A @ c
                w = np.abs(r) < 4 * (1.4826 * np.median(np.abs(r[w])) + 1e-9)
            q[i] = np.where(w, y[k][i] / (A[:, :3] @ c[:3]), np.nan)
        y[k] = q
    ok = np.isfinite(y)
    t, y, sector = t[ok], y[ok], sector[ok]
    length = row.eclipse_length_h / 24 if np.isfinite(row.eclipse_length_h) else 0
    half = max(0.03 * period, 0.15 * length)
    grid = np.arange(-20, 221) / 200
    result = []
    for _ in range(3):
        delay = np.array([late[s] for s in sectors])[np.searchsorted(sectors, sector)]
        phase = ((t - delay - t0) / period) % 1
        step = np.round(phase * 200).astype(int) % 200
        average = np.array([np.median(y[step == i]) if (step == i).any() else np.nan for i in range(200)])
        average = np.where(np.isfinite(average), average, np.nanmedian(average))[np.arange(-20, 221) % 200]
        average = np.convolve(np.pad(average, 1, mode="edge"), [0.25, 0.5, 0.25], "valid")
        steep = np.gradient(average, grid) / period
        result = []
        for s in sectors:
            i = sector == s
            blur = np.sinc(2 * picture[s] / period)
            for j, place in enumerate((0.0, row.phase_second)):
                x = from_middle(t[i] - delay[i], t0, period, place)
                near = np.abs(x) < 2.2 * half
                sides = [y[i][np.abs((x / period - q + 0.5) % 1 - 0.5) < 0.05] for q in (0.25, -0.25)]
                sides = [v for v in sides if len(v) > 5]
                if not sides or (np.abs(x) < half).sum() < 5:
                    continue
                level = np.mean([np.median(v) for v in sides])
                A = np.column_stack([np.ones(near.sum()), x[near], x[near] ** 2])
                w = np.ones(near.sum(), bool)
                for _ in range(4):
                    c = np.linalg.lstsq(A[w], y[i][near][w], rcond=None)[0]
                    r = y[i][near] - A @ c
                    w = np.abs(r) < 4 * (1.4826 * np.median(np.abs(r[w])) + 1e-9)
                e = np.sqrt(np.linalg.pinv(A[w].T @ A[w])[0, 0]) * r[w].std() * 1.3
                around = np.abs(x) < 0.15 * period
                f = x[around] / period + place
                f = np.where(f < -0.1, f + 1, np.where(f > 1.1, f - 1, f))
                B = np.column_stack([np.ones(around.sum()), np.interp(f, grid, average), -np.interp(f, grid, steep)])
                b = np.linalg.lstsq(B, y[i][around], rcond=None)[0]
                res = y[i][around] - B @ b
                et = np.sqrt((np.linalg.pinv(B.T @ B) * res.var())[2, 2]) / abs(b[1])
                result.append((j, s, (1 - c[0] / level) / blur, e / level / blur, late[s] + b[2] / b[1], et,
                               int(np.median(np.round((t[i] - t0) / period - place)))))
        for s in sectors:
            v = [(m[4], m[5]) for m in result if m[1] == s]
            if v:
                late[s] = sum(a / b ** 2 for a, b in v) / sum(1 / b ** 2 for a, b in v)
    return result


def wrong_scale(depths):
    """Marks a sector as off if both eclipses differ there from the middle value of the pair in the same way.

    The limits are 20 % and three errors. The pair must have at least four sectors with both eclipses.
    """
    marks = set()
    for no, d in depths.groupby("no"):
        p = d.pivot(index="tess_sector", columns="eclipse", values=["depth_pct", "error_pct"]).dropna()
        if len(p) < 4 or p.shape[1] < 4:
            continue
        middle = p.depth_pct.median()
        ratio, errors = p.depth_pct / middle, (p.depth_pct - middle) / p.error_pct
        off = ((ratio > 1.2) & (errors > 3)).all(axis=1) | ((ratio < 0.8) & (errors < -3)).all(axis=1)
        marks |= {(no, s) for s in off.index[off]}
    return ["off" if k in marks else "" for k in zip(depths.no, depths.tess_sector)]


def draw(row, d, times, folder):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    period, t0 = row.period_d, row.main_eclipse_bjd_tdb - 2457000
    fig, ax = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
    late = times[times.eclipse == "main"].set_index("tess_sector").late_min
    delay = d.sector.map(late).fillna(late.median() if len(late) else 0) / MIN_PER_DAY
    level = d.groupby("sector").light.transform("median")
    phase = ((d.btjd - delay - t0) / period + 0.25) % 1 - 0.25
    ax[0].plot(phase, 100 * d.light / level, ".", ms=1, color="0.7")
    step = np.round(phase * 200) / 200
    ax[0].plot(100 * 0 + step.groupby(step).mean(), 100 * (d.light / level).groupby(step).median(), "k-", lw=1)
    ax[0].set(xlabel="part of the orbit (0 = main eclipse)", ylabel="light, per cent", title=f"No. {row.no}, period {row.period_d} days")
    low, high = np.percentile(100 * d.light / level, [0.2, 99.8])
    ax[0].set_ylim(low - 0.1 * (high - low), high + 0.1 * (high - low))
    for name, colour in (("main", "k"), ("second", "tab:blue")):
        k = times[times.eclipse == name]
        ax[1].errorbar(k.mid_eclipse_btjd, k.late_min, k.error_min, fmt="o", ms=4, color=colour, label=name + " eclipse")
    ax[1].legend()
    ax[1].set(xlabel="BJD - 2457000", ylabel="late by, minutes")
    fig.savefig(os.path.join(folder, f"pair_{row.no:03d}.png"), dpi=150)
    plt.close(fig)


def main():
    table, curves, folder = sys.argv[1:4]
    wanted = [int(a) for a in sys.argv[4:]]
    os.makedirs(folder, exist_ok=True)
    pairs = pd.read_csv(table, dtype={"gaia_dr4": str, "gaia_dr3": str})
    light = pd.read_csv(curves)
    depths, times, shapes, compare = [], [], [], []
    for no, d in light.groupby("no"):
        if no not in set(pairs.no) or (wanted and no not in wanted):
            continue
        row = pairs[pairs.no == no].iloc[0]
        t0 = row.main_eclipse_bjd_tdb - 2457000
        found, form = narrow_pair(row, d) if row.type == "EA" else (wide_pair(row, d), [])
        found = [m for m in found if m[3] < 0.1]             # an error above 10 % of the light says nothing
        shapes += [(no, ("main", "second")[j], round(100 * deep, 3), round(24 * long_, 4), round(edge, 4)) for j, deep, long_, edge in form]
        for j, s, depth, error, shift, shift_error, cycle in found:
            name, place = ("main", "second")[j], (0.0, row.phase_second)[j]
            depths.append((no, name, s, round(100 * depth, 3), round(100 * error, 3)))
            times.append((no, name, s, cycle, round(t0 + (cycle + place) * row.period_d + shift, 5), round(shift * MIN_PER_DAY, 2), round(shift_error * MIN_PER_DAY, 2)))
        line = [no, row.type]
        for j, name in enumerate(("main", "second")):
            v = [(m[2], m[3]) for m in found if m[0] == j]
            m, e = mean_of_sectors(*zip(*v)) if v else (np.nan, np.nan)
            line += [row["depth_%s_pct" % name], row["depth_%s_error" % name], round(100 * m, 3), round(100 * e, 3), len(v)]
        compare.append(line)
        print("no.", no, "main %.2f (table %.2f), second %.2f (table %.2f)" % (line[4], line[2], line[9], line[7]), flush=True)
        if wanted:
            t = pd.DataFrame([a for a in times if a[0] == no], columns=["no", "eclipse", "tess_sector", "cycle", "mid_eclipse_btjd", "late_min", "error_min"])
            draw(row, d, t, folder)
    depths = pd.DataFrame(depths, columns=["no", "eclipse", "tess_sector", "depth_pct", "error_pct"])
    depths["scale"] = wrong_scale(depths)
    depths.to_csv(os.path.join(folder, "depths_by_sector.csv"), index=False)
    pd.DataFrame(times, columns=["no", "eclipse", "tess_sector", "cycle", "mid_eclipse_btjd", "late_min", "error_min"]).to_csv(os.path.join(folder, "eclipse_times.csv"), index=False)
    pd.DataFrame(shapes, columns=["no", "eclipse", "depth_pct", "length_h", "edge"]).to_csv(os.path.join(folder, "shapes.csv"), index=False)
    pd.DataFrame(compare, columns=["no", "type", "main_table", "main_table_error", "main_here", "main_here_error", "main_sectors",
                                   "second_table", "second_table_error", "second_here", "second_here_error", "second_sectors"]).to_csv(os.path.join(folder, "comparison.csv"), index=False)


if __name__ == "__main__":
    main()
