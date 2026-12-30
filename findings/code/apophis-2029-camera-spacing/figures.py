from design import *
from network import probability
import json


def map_frame():
    geo = json.load(open("country.json"))
    f = plt.figure(figsize=(10, 7), dpi=102)
    ax = f.add_axes([0, 0, 1, 1])
    for feature in geo["features"]:
        g = feature["geometry"]
        p = g["coordinates"]
        for poly in (p if g["type"] == "MultiPolygon" else [p]):
            ring = np.array(poly[0])
            if not ((ring[:, 0] > 104) & (ring[:, 1] < 0) & (ring[:, 1] > -57)).any():
                continue
            ax.fill(*ring[:, :2].T, fc="#15445b", ec="#4f8295", lw=0.8)
    ax.set(xlim=(105, 182), ylim=(-55, -1.1))
    ax.axis("off")
    ax.text(108, -5.5, "Apophis crosses Gamma Hydrae", fontsize=24, weight="bold")
    ax.text(108, -9.2, "13 April 2029   /   model track", fontsize=16, color=muted)
    ax.text(132, -25, "AUSTRALIA", ha="center", color=muted, size=15)
    ax.text(161, -51.5, "NEW ZEALAND", size=13, color=muted)
    x = (
        pd.read_csv("paths.csv")
        .query("id==64962 & 105<lon<179.9")
        .reset_index(drop=True)
    )
    ax.plot(x.lon, x.lat, lw=1.6, color=amber, ls="--", alpha=0.85)
    return canvas(f), x


im, x = map_frame()
frames = []
for j in np.linspace(0, len(x) - 1, 14).round().astype(int):
    f = im.copy()
    t = ImageDraw.Draw(f)

    def pt(p):
        return ((p.lon - 105) / 77 * f.width, (-1.1 - p.lat) / 53.9 * f.height)

    if j:
        t.line([pt(r) for r in x.iloc[: j + 1].itertuples()], fill=amber, width=4)
    row = x.iloc[j]
    a, b = pt(row)
    t.ellipse((a - 15, b - 15, a + 15, b + 15), outline=amber, width=2)
    t.ellipse((a - 7, b - 7, a + 7, b + 7), fill=fg)
    sec = int(row.t)
    t.text(
        (40, 625), f"{sec//3600:02d}:{sec//60%60:02d} UTC", font=font(35, True), fill=fg
    )
    frames.append(f)
save(frames, delay=[900] + [260] * 12 + [1500])
x = pd.read_csv("refine.csv")
f, ax = plt.subplots(figsize=(10.5, 7), dpi=105)
f.subplots_adjust(left=0.115, bottom=0.16, top=0.75, right=0.945)
for i, label, col in [
    (0, "At least one chord", mint),
    (1, "At least three chords", amber),
]:
    pitches = np.arange(10, 326, 1)
    y = [
        np.median(
            [
                probability(
                    9,
                    pitch,
                    np.sqrt(max(0, 170**2 - (r.speed_kms * 15) ** 2)),
                    r.sigma_m,
                )[i]
                for r in x.itertuples()
            ]
        )
        * 100
        for pitch in pitches
    ]
    ax.plot(pitches, y, color=col, lw=3.6, label=label)
    for p in [85, 240]:
        v = y[list(pitches).index(p)]
        ax.scatter(p, v, s=95, c=col, zorder=5)
        ax.annotate(
            f"{v:.1f}%", (p, v), xytext=(10, 8), textcoords="offset points", color=col
        )
ax.set(
    xlabel="Spacing in the shadow plane (metres)",
    ylabel="Median probability (%)",
    xlim=(0, 325),
    ylim=(-5, 112),
)
ax.grid(color=line, alpha=0.6)
f.text(0.06, 0.902, "How far apart should nine cameras be?", weight="bold", size=23)
f.text(
    0.06,
    0.837,
    "60 stars    /    340 m silhouette    /    30 ms minimum chord",
    color=muted,
    size=16,
)
ax.legend(frameon=False, loc="center right", fontsize=14)
save([canvas(f)], "detail")
