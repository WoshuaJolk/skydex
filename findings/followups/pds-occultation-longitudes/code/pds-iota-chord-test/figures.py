"""Generate an animation of real occultation chords and the multi-site test."""

from design import root, plt, pd, np, save, canvas, fg, mint, amber, muted, line
from check import data
from peers import peers
from matplotlib.patches import Circle
from matplotlib.collections import LineCollection


def frame(label, title):
    d = pd.read_csv(root / "pallas.csv")
    fig = plt.figure(figsize=(10, 10), dpi=128)
    fig.text(0.05, 0.94, "PALLAS", size=24, weight="bold")
    fig.text(0.25, 0.945, "29 MAY 1983", color=muted, size=15)
    fig.text(0.95, 0.94, title, size=20, weight="bold", ha="right", color=amber)
    a = fig.add_axes([0.055, 0.243, 0.89, 0.675])
    a.set_aspect("equal")
    a.set_xlim(-365, 365)
    a.set_ylim(-365, 365)
    a.axis("off")
    a.add_patch(
        Circle((0, 0), 350, fill=False, ls=(0, (3, 4)), lw=1.25, color="#42627d")
    )
    a.plot([-14, 14], [0, 0], lw=1.1, c=muted)
    a.plot([0, 0], [-14, 14], lw=1.1, c=muted)
    w = fig.add_axes([0.045, 0.016, 0.91, 0.213], facecolor="#0c2035")
    w.set_aspect("equal", adjustable="box")
    w.set_xlim(-720, 10300)
    w.set_ylim(-500, 2500)
    w.set_xticks([])
    w.set_yticks([])
    for s in w.spines.values():
        s.set_visible(True)
        s.set_color(line)
    w.add_patch(Circle((0, 0), 350, fill=False, lw=1, color=muted))
    w.text(500, 1870, "Full field", color=muted, size=13)
    w.plot([7050, 9050], [140, 140], color=fg, lw=2)
    w.text(8050, 315, "2,000 km", size=12, ha="center", color=fg)
    b = np.array(
        [
            d[[label + "_" + k + "_x", label + "_" + k + "_y"]].to_numpy()
            for k in ["D", "R"]
        ]
    ).transpose(1, 0, 2)
    n = np.sum(np.linalg.norm(b.mean(axis=1), axis=1) <= 350)
    for flip, c in [(1, amber), (0, mint)]:
        seg = b[d.flip == flip]
        a.add_collection(LineCollection(seg, colors=c, linewidths=1.4, alpha=0.68))
        w.add_collection(LineCollection(seg, colors=c, linewidths=1.0, alpha=0.67))
        pts = seg.reshape(-1, 2)
        a.scatter(*pts.T, s=10, edgecolors="none", color=c, zorder=5)
    fig.text(0.05, 0.851, f"{n} / 125", size=24, weight="bold")
    fig.text(0.05, 0.821, "inside circle", size=13, color=muted)
    a.plot([-350, -250], [-313, -313], lw=2, c=fg)
    a.text(-300, -292, "100 km", ha="center", size=12)
    fig.text(0.95, 0.315, "Unchanged", ha="right", size=13, color=mint)
    fig.text(0.95, 0.286, "Sign conflict", ha="right", size=13, color=amber)
    return canvas(fig)


def detail():
    z = peers(data())
    fig = plt.figure(figsize=(12, 8), dpi=125)
    fig.text(
        0.06, 0.92, "Which sign agrees with the other sites?", size=25, weight="bold"
    )
    fig.text(
        0.06,
        0.864,
        "Separation from the median of comparison sites, one point per occultation",
        size=15,
        color=muted,
    )
    for i, (flip, c, title) in enumerate(
        [(True, amber, "Longitude conflicts"), (False, mint, "Control sites")]
    ):
        t = z[z.flip == flip].groupby("event")[["peer_as_is", "peer_invert"]].median()
        ax = fig.add_axes([0.095 + i * 0.455, 0.22, 0.36, 0.543])
        ax.set_title(title, size=18, weight="bold", pad=15, color=c)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlim(0.008, 18000)
        ax.set_ylim(0.008, 18000)
        ax.plot([0.008, 18000], [0.008, 18000], ls="--", lw=1.4, c=muted)
        ticks = [0.1, 1, 10, 100, 1000, 10000]
        for axis in [ax.xaxis, ax.yaxis]:
            axis.set_ticks(ticks)
            axis.set_ticklabels(["0.1", "1", "10", "100", "1k", "10k"], fontsize=12)
        ax.grid(visible=True, which="major", lw=0.6, color=line)
        ax.scatter(
            t.peer_as_is,
            t.peer_invert,
            color=c,
            s=20 if flip else 11,
            alpha=0.74 if flip else 0.48,
            edgecolor="none",
            zorder=5,
        )
        ax.set_xlabel("Printed longitude  (km)", labelpad=10, size=13)
        if not i:
            ax.set_ylabel("Reversed longitude  (km)", labelpad=12, size=13)
        n = (t.peer_invert < t.peer_as_is).sum()
        fig.text(
            0.275 + i * 0.455,
            0.055,
            f"{n:,} of {len(t):,} closer after reversal",
            ha="center",
            size=15,
            color=c,
            weight="bold",
        )
        print("Points outside panel", sum(((t < 0.008) | (t > 18000)).any(axis=1)))
    return canvas(fig)


if __name__ == "__main__":
    save([frame("iota", "IOTA signs"), frame("pds", "PDS v4")], "main", 2200)
    save([detail()], "detail")
