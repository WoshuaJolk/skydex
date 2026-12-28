"""Prints the numbers of this follow-up from curves.json and draws its figure (extra_checks.py has the rest). Needs numpy (and matplotlib for the figure). About 2 s.

python audit.py [CURVES.json]           prints the numbers
python audit.py [CURVES.json] FIGURE    also writes the figure
curves.json comes from pipeline.py. Each curve has 20 time blocks and is relative to its own weighted mean; cov is the covariance from the scatter between stars.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ARGS = sys.argv[1:]
DATA = json.loads((Path(ARGS.pop(0)) if ARGS and ARGS[0].endswith(".json") else HERE / "curves.json").read_text())
C = {k: {a: np.array(b) if isinstance(b, list) else b for a, b in v.items()} for k, v in DATA["curves"].items()}
EDGE = np.array(DATA["time_block_edges_jyear"])
T = (EDGE[1:] + EDGE[:-1]) / 2
SLOPE = DATA["slope"]  # change of nu_eff per mag of G in these RR Lyrae stars (median), 1/um/mag


def inverse(v):
    return np.linalg.pinv(v, rcond=1e-8, hermitian=True)


def rms(d, cov=None):
    """rms, with the part that the errors alone would give taken off"""
    return np.sqrt(max((d**2).mean() - (0 if cov is None else np.trace(cov) / len(d)), 0))


def scale(y, x, cov):
    """Best multiple of x that fits y, its error, and chi-square for 0, 1 and the best multiple"""
    w = inverse(cov)
    q = x @ w @ y / (x @ w @ x)
    return q, (x @ w @ x) ** -0.5, *(float((y - k * x) @ w @ (y - k * x)) for k in (0, 1, q))


def numbers():
    for v, field in ((1, "preceding"), (2, "following")):
        print(f"\n{field} field of view")
        r, r0, e, b = (C[f"{k}_{v}"] for k in ("rrl_new", "rrl_new_colour_only", "entry", "brightness"))
        d, d0, de = r["measured"] - r["column"], r0["measured"] - r0["column"], e["measured"] - e["column"]
        q = scale(r["measured"], r["column"], r["cov"])
        print(f"  new RR Lyrae stars ({r['n']}): mismatch rms {rms(d, r['cov']):.2f} mas um (colour only: {rms(d0, r0['cov']):.2f}), entry {rms(de):.2f}")
        print(f"    correlation of the mismatch with the entry's {np.corrcoef(d0, de)[0, 1]:.2f} (with the brightness term {np.corrcoef(d, de)[0, 1]:.2f})")
        print(f"    chi2 column {q[3]:.0f}, best multiple {q[0]:.2f} +- {q[1]:.2f} leaves {q[4]:.0f} (18 degrees of freedom); column explains {1 - (d**2).sum() / (r['measured'] ** 2).sum():.0%} of the variance")
        print(f"  brightness term from {b['n']} contact binaries with the RR Lyrae stars: rms {1e3 * rms(b['measured'], b['cov']):.0f} uas/mag; needed if brightness alone made the mismatch: {1e3 * abs(SLOPE) * rms(d0, r0['cov']):.0f}")
        for hue in ("blue", "red"):
            if not {f"constant_{hue}_wrong_{v}", f"constant_{hue}_right_{v}"} <= C.keys():
                continue
            w, k = C[f"constant_{hue}_wrong_{v}"], C[f"constant_{hue}_right_{v}"]
            dw, s = w["measured"] - w["column"], scale(w["measured"], w["column"], w["cov"])
            t = scale(dw, d, w["cov"] + r["cov"])
            print(f"  constant {hue} stars: wrong colour ({w['n']}) mismatch rms {rms(dw, w['cov']):.2f}, column x {s[0]:.2f} +- {s[1]:.2f}, chi2 column {s[3]:.0f}, best multiple {s[4]:.0f} | right colour ({k['n']}) drift rms {rms(k['measured'], k['cov']):.2f}, chi2 {k['measured'] @ inverse(k['cov']) @ k['measured']:.0f}/19")
            print(f"    against the RR Lyrae mismatch: correlation {np.corrcoef(dw, d)[0, 1]:.2f}, chi2 for none {t[2]:.0f}, for the same {t[3]:.0f}")


def by_colour():
    print("\nbest multiple of the column for RR Lyrae stars by mean nu_eff (preceding, following)")
    for n, nu, *q in DATA["by_colour"]:
        print(f"  {nu:.3f} ({n} stars): {q[0]:.2f} +- {q[1]:.2f}, {q[2]:.2f} +- {q[3]:.2f}")


def figure(path):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ink, soft, blue, orange, green = "#1f1f1e", "#6b6a65", "#257de0", "#f47230", "#00b894"
    plt.rcParams.update({"font.size": 10, "axes.edgecolor": "#b9b8b2", "axes.linewidth": 0.8, "text.color": ink, "axes.labelcolor": ink, "xtick.color": soft, "ytick.color": soft,
                         "axes.spines.top": False, "axes.spines.right": False, "font.family": "DejaVu Sans"})  # fmt: skip
    f, ax = plt.subplots(3, 2, figsize=(10, 10.4), sharex=True, sharey="row", constrained_layout=True)
    err = lambda k: np.sqrt(np.diag(k["cov"]))  # noqa: E731
    for v, field in ((1, "Preceding field of view"), (2, "Following field of view")):
        a = ax[:, v - 1]
        r0, e, b, r = (C[f"{k}_{v}"] for k in ("rrl_new_colour_only", "entry", "brightness", "rrl_new"))
        d0 = r0["measured"] - r0["column"]
        a[0].errorbar(T, d0, err(r0), color=blue, lw=2, marker="o", ms=5, label=f"New RR Lyrae stars ({r0['n']:,})")
        a[0].errorbar(T, e["measured"] - e["column"], e["sd"], color=ink, ls="", marker="s", ms=5, mfc="white", mew=1.4, label=f"The entry ({e['n']:,})")
        a[1].plot(T, 1e3 * SLOPE * d0, color=soft, lw=2, ls="--", label="Needed if brightness were the cause")
        a[1].errorbar(T, 1e3 * b["measured"], 1e3 * err(b), color=green, lw=2, marker="o", ms=5, label="Measured, with contact binaries")
        w, k = C[f"constant_blue_wrong_{v}"], C[f"constant_blue_right_{v}"]
        a[2].plot(T, r["measured"] - r["column"], color=blue, lw=2, alpha=0.9, label="RR Lyrae stars")
        a[2].errorbar(T, w["measured"] - w["column"], err(w), color=orange, lw=2, marker="o", ms=5, label=f"Constant stars, wrong colour ({w['n']})")
        a[2].errorbar(T, k["measured"], err(k), color=soft, ls="", marker="D", ms=4, mfc="white", mew=1.2, label=f"Constant stars, right colour ({k['n']})")
        a[0].set_title(field, fontsize=11, loc="left", color=ink)
        a[2].set_xlabel("Year")
        for x in a:
            x.axhline(0, color="#b9b8b2", lw=0.8, zorder=0)
            x.grid(axis="y", color="#ecebe6", lw=0.8)
            x.set_axisbelow(True)
    for x, t in zip(ax[:, 0], ("Measured $-$ column (mas µm)", "Brightness term (µas per mag)", "Measured $-$ column (mas µm)"), strict=True):
        x.set_ylabel(t)
    for x, s in zip(ax[:, 0], ("a  The mismatch repeats in new stars", "b  Brightness is not the main cause", "c  Blue constant stars: also a mismatch, but a different one"), strict=True):
        x.annotate(s, (0, 1), (0, 26 if x is ax[0, 0] else 8), xycoords="axes fraction", textcoords="offset points", fontsize=11.5, fontweight="bold", annotation_clip=False).set_in_layout(False)
    for x, n in zip(ax[:, 1], (2, 1, 1), strict=True):
        x.legend(frameon=False, fontsize=9, loc="lower right" if n == 2 else "best", labelcolor=ink)
    ax[2, 0].set_ylim(-0.9, 1.15)
    f.get_layout_engine().set(rect=(0, 0, 1, 0.965), hspace=0.09, wspace=0.04)
    f.savefig(path, dpi=110)


if __name__ == "__main__":
    numbers()
    by_colour()
    if ARGS:
        figure(ARGS[0])
