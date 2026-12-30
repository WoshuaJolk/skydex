"""Are every second dips deeper? One depth for each single dip of TOI-3908, all dips of a TESS sector with the same shape. Needs numpy."""
import numpy as np
from fit_dips import table, trapezoid


def run():
    out = []; S = table("stars.csv")[0]; P, T0 = float(S["period_d"]), float(S["dip_time_btjd"]); A = np.array([[float(v) for v in r.values()] for r in table("dips_toi3908.csv")])
    for r in table("dips.csv"):
        q = A[(A[:, 0] == int(r["sectors"])) & (A[:, 5] < 2.5e4)]; L = float(r["length_h"]); x = q[:, 3] - (float(r["dip_time_btjd"]) - int(r["dip_number"]) * P - T0) * 24; dep = ([], [])
        for n in np.unique(q[:, 1]):
            j = (abs(x) < 1.7 * L) & (q[:, 1] == n); m = np.mean(trapezoid(x[j][None] + np.array([-.4, -.2, 0, .2, .4])[:, None] * q[j, 6][None] / 60, 1, L, .35 * L), 0)
            if m.sum() >= 1.2 and (m < .05).sum() >= 2:          # enough of the dip and of the light around it
                dep[int(n) % 2].append(np.linalg.lstsq(np.c_[-m, np.ones(j.sum())], q[j, 4], rcond=None)[0][0] / 1e4)
        a, b = map(np.array, dep); sd = np.sqrt((((a - a.mean()) ** 2).sum() + ((b - b.mean()) ** 2).sum()) / (len(a) + len(b) - 2))
        out.append((int(r["sectors"]), a.mean(), b.mean(), a.mean() - b.mean(), sd * np.sqrt(1 / len(a) + 1 / len(b)), len(a), len(b)))
    return out


if __name__ == "__main__":
    for s, a, b, d, u, n, k in run():
        print(f"sector {s}: even dips {a:.2f} percent ({n}), odd dips {b:.2f} ({k}), difference {d:+.2f} +- {u:.2f}")
