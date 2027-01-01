import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import warnings
warnings.filterwarnings("ignore")
import sys, json, csv
sys.path.insert(0, "code/muse_kepcrosstalk")
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
import xtlib

ID = "roman-1087-kepler-crosstalk-coefficient"
OUT = "skydex/muse_kepcrosstalk/" + ID


def save_webp(fig, name, dpi=130):
    png = name + ".png"
    fig.savefig(png, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    im = Image.open(png).convert("RGB")
    if im.width > 1400:
        im = im.resize((1400, int(im.height * 1400 / im.width)))
    im.save(name, "WEBP", quality=82)
    os.remove(png)
    print(name, os.path.getsize(name), flush=True)


def main():
    os.makedirs(OUT, exist_ok=True)
    H = json.load(open("work/muse_kepcrosstalk/headline.json"))
    # Fig1 pooled forest
    fig, ax = plt.subplots(figsize=(9, 4.6))
    labels = []; Cs = []; sc = []; ctrls_all = []
    y = 0
    for kind, pool in (("intra", H["intra_pooled"]), ("inter", H["inter_pooled"])):
        for fam, r in pool.items():
            labels.append("%s %s" % (kind, fam)); Cs.append(r["C"] * 1e6); sc.append(r["sigma_cons"] * 1e6)
            ctrls_all.append([c * 1e6 for c in r["ctrls"]])
    yy = np.arange(len(labels))[::-1]
    for i in range(len(labels)):
        ax.errorbar(Cs[i], yy[i], xerr=sc[i], fmt="o", color="#1a5276", capsize=3, ms=5)
        for c in ctrls_all[i]:
            ax.plot(c, yy[i] + 0.22, marker="x", color="#999999", ms=5)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_yticks(yy); ax.set_yticklabels(labels, fontsize=8)
    ax.set_xlabel("coefficient C (10$^{-6}$, per unit recorded saturated excess)")
    ax.set_title("Pooled crosstalk coefficients: real (points, +/- sigma_cons) vs shifted controls (grey x)")
    ax.grid(axis="x", alpha=0.3)
    save_webp(fig, OUT + "/pooled_coefficients.webp")
    # Fig2 inter heatmaps C/sigma_cons
    rows = list(csv.DictReader(open("work/muse_kepcrosstalk/inter_detector_pairs.csv")))
    fig, axes = plt.subplots(2, 2, figsize=(9, 7), sharex=True, sharey=True)
    for ax, fam in zip(axes.ravel(), xtlib.FAMS_INTER):
        M = np.full((18, 18), np.nan)
        for r in rows:
            if r["fam"] == fam:
                M[int(r["Da"]) - 1, int(r["Dv"]) - 1] = float(r["C"]) / float(r["sigma_cons"]) if float(r["sigma_cons"]) > 0 else np.nan
        im = ax.imshow(M, vmin=-4, vmax=4, cmap="RdBu_r")
        ax.set_title(fam + "  C/sigma_cons", fontsize=10)
        ax.set_xlabel("victim detector Dv"); ax.set_ylabel("aggressor detector Da")
        ax.set_xticks(range(18)); ax.set_xticklabels(range(1, 19), fontsize=7)
        ax.set_yticks(range(18)); ax.set_yticklabels(range(1, 19), fontsize=7)
    fig.colorbar(im, ax=axes.ravel().tolist(), shrink=0.8, label="C / sigma_cons (clipped at +/-4)")
    fig.suptitle("Inter-detector coefficients per ordered pair (rows Da, cols Dv)")
    save_webp(fig, OUT + "/inter_pair_heatmap.webp")
    # Fig3 planted
    prows = list(csv.DictReader(open("work/muse_kepcrosstalk/planted.csv")))
    sel = [r for r in prows if r["ctrl"] == "0" and ((r["kind"] == "intra" and r["fam"] == "ALT-A") or
                                                     (r["kind"] == "inter_SAMEPOS_planted" and r["fam"] == "SAMEPOS"))]
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    for r in sel:
        ct = float(r["C_true"]); cr = float(r["C_rec"]); sg = float(r["sigma"])
        x = ct
        ax.errorbar(x, cr, yerr=sg, fmt="o", capsize=3, label="%s Ctrue=%g" % (r["kind"][:5], ct))
    xs = np.array([0.0, 3.4e-3])
    ax.plot(xs, xs, "k--", lw=1, label="identity")
    ax.set_xlim(-2e-4, 3.4e-3); ax.set_ylim(-2e-4, 3.4e-3)
    ax.set_xlabel("planted coefficient")
    ax.set_ylabel("recovered coefficient"); ax.set_title("Planted ghost recovery (same measurement code)")
    ax.grid(alpha=0.3); ax.legend(fontsize=7)
    save_webp(fig, OUT + "/planted_recovery.webp")
    print("FIGS DONE", flush=True)


if __name__ == "__main__":
    main()
