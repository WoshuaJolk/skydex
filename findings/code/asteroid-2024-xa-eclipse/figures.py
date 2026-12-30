from design import *
from verify import records
from eclipse import geom, compute, Time
from tempfile import TemporaryDirectory
import json

with TemporaryDirectory() as d:
    p = Path(d) / "example.json"
    p.write_text(json.dumps(dict(result=records()[1409])))
    fn, j, u, n = geom(p)
    x = compute(p)
time = (Time(x["stop"], scale="utc").tdb.jd - j) * 86400
frames = []
for t in np.linspace(0, x["egress_s"], 12):
    a, b, phi = fn(time + t)
    scale = 183 / np.arcsin(695700 / b)
    r = np.arcsin(6371 / a) * scale
    # Rotate each frame with the Earth–Sun axis, with the Sun fixed at centre.
    f = Image.new("RGB", (960, 720), bg)
    g = ImageDraw.Draw(f)
    cx, cy = 480, 360
    g.ellipse((cx - 183, cy - 183, cx + 183, cy + 183), fill="#ffce69")
    h = cx + phi * scale
    g.ellipse((h - r, cy - r, h + r, cy + r), fill="#102d43", outline=mint, width=4)
    g.ellipse((cx - 183, cy - 183, cx + 183, cy + 183), outline="#f4d99f", width=2)
    g.rectangle([0, 0, 960, 136], fill=bg)
    g.rectangle([0, 590, 960, 720], fill=bg)
    g.text((40, 31), "Sunrise from asteroid 2024 XA", font=font(37, True), fill=fg)
    g.text((43, 91), "1 December 2024   /   geometric model", font=font(23), fill=muted)
    g.text((44, 617), f"+{t:.1f} s", font=font(46, True), fill=fg)
    g.text((694, 647), "Earth’s limb", font=font(25), fill=mint)
    frames.append(f)
save(frames[5:] + frames[:5], delay=[250] * 6 + [1550, 1100] + [250] * 4)
q = pd.read_csv("eclipses.csv")
q = q[q.des.isin(["2011 CQ1", "2025 UW107", "2025 TF", "2024 XA"])].sort_values(
    "total_s"
)
f, ax = plt.subplots(figsize=(10.4, 6.6), dpi=110)
f.subplots_adjust(left=0.215, bottom=0.175, top=0.74, right=0.96)
for i, a in enumerate(q.itertuples()):
    v = a.total_s / 60
    ax.barh(i, v, 0.38, color=mint if a.des == "2024 XA" else "#619abc")
    ax.text(v + 2, i, f"{v:.1f}", va="center", color=fg, weight="bold")
ax.set(
    yticks=range(4),
    yticklabels=q.des,
    ylim=(-0.6, 3.6),
    xlim=(0, 130),
    xlabel="Time in Earth’s umbra (minutes)",
)
f.text(0.06, 0.89, "How long did Earth hide the Sun?", weight="bold", size=24)
f.text(
    0.06,
    0.81,
    "Four model reconstructions checked with 512 orbit samples each",
    size=15,
    color=muted,
)
save([canvas(f)], "detail")
