from design import *

q = pd.read_csv("flags.csv").query("sign3 == -1")
frames = []
for lab, data in [("Longitudes in v4.0", q.base), ("Signs restored from v3.0", q.west)]:
    f, ax = plt.subplots(figsize=(10, 7), dpi=104)
    f.subplots_adjust(left=0.11, right=0.955, top=0.80, bottom=0.16)
    ax.axhspan(-90, 0, color="#2a2130")
    ax.axhline(0, color=fg, lw=1)
    ax.scatter(
        q.v4_lon, data, s=13, c=np.where(data < -5, amber, mint), alpha=0.64, lw=0
    )
    ax.set(
        xlim=(0, 101),
        ylim=(-90, 90),
        yticks=[-80, -40, 0, 40, 80],
        xlabel="Absolute longitude of station (degrees)",
        ylabel="Altitude of star (degrees)",
    )
    f.text(0.11, 0.905, lab, weight="bold", size=24)
    f.text(
        0.11,
        0.838,
        f"{sum(data< -5):,} of 2,400 records more than 5° below the horizon",
        size=17,
        color=amber if (data < -5).any() else mint,
    )
    frames.append(canvas(f))
save(frames, delay=2200)
a = pd.read_csv("checks.csv")
m = a[a.alt < 0].merge(a[a.sign < 0], on=["event", "obs"])
f, ax = plt.subplots(figsize=(10.3, 6.6), dpi=110)
f.subplots_adjust(left=0.19, right=0.94, top=0.76, bottom=0.18)
for i, r in enumerate(m.itertuples()):
    ax.plot([r.mid_km_y, r.mid_km_x], [i, i], color=line, lw=4)
    for x, col, sg in [(r.mid_km_y, mint, -1), (r.mid_km_x, amber, 1)]:
        ax.scatter(x, i, color=col, s=130)
        ax.text(
            x * 1.3 ** (-sg),
            i + 0.15,
            (f"{x:.2f}" if sg == -1 else f"{x:,.0f}"),
            ha="left" if sg < 0 else "right",
            color=col,
        )
ax.set_xscale("log")
ax.set(
    xlim=(0.18, 23000),
    ylim=(-0.6, 4.8),
    yticks=range(5),
    yticklabels=[f"{x.event} / {x.obs}" for x in m.itertuples()],
    xlabel="Projected separation at mid-event (km, log scale)",
)
f.text(0.06, 0.901, "Five Apophis timings", weight="bold", size=26)
f.text(0.06, 0.821, "Event / site", color=muted)
f.text(0.30, 0.821, "Western longitude", color=mint)
f.text(0.68, 0.821, "Eastern longitude", color=amber)
save([canvas(f)], "detail")
