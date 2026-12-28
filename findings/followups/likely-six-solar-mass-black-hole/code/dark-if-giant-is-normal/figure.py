#!/usr/bin/env python3
"""Figure for the page (needs matplotlib and Pillow). Run after nature.py. Writes figure.webp in the assets folder, or here."""
import io
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
from common import *
orb = json.load(open(path("orbit.json")))["best_orbit"]; S = json.load(open(path("speeds.json"))); N = json.load(open(path("nature.json"))); cv = np.load(path("curves.npz"))["c51_3"]
plt.rcParams.update({"font.size": 8, "axes.titlesize": 9, "axes.labelsize": 9, "legend.fontsize": 8, "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False, "axes.titlelocation": "left"})
fig, ax = plt.subplots(1, 3, figsize=(10.8, 4.1), layout="constrained", gridspec_kw=dict(width_ratios=[1.15, 1, 1])); BLUE, ORANGE, GREY = "#1F5FA8", "#C2571A", "#6B6B6B"

t = table("spectra_times.csv")["days_from_20175"]; good = np.setdiff1d(np.arange(41), DAMAGED); K = S["swing_on_positions_orbit"]["c51, 3 background terms"]; gam = swing(cv[good], speed_shape(t[good], orb["P"], orb["e"], np.radians(orb["w"]), orb["tp"]))[3]
sh = speed_shape(t, orb["P"], orb["e"], np.radians(orb["w"]), orb["tp"]); ph = ((t - orb["tp"]) / orb["P"]) % 1; v = np.arange(-250., 251., 1.); pts = []
for a, b in ((0, .15), (.15, .29), (.29, .35), (.35, .42), (.42, .46), (.46, .58), (.58, .70), (.70, .785), (.785, .9)):
    i = good[(ph[good] >= a) & (ph[good] < b)]; c = at_speed(cv[i], v[:, None] + K["K"] * (sh[i] - sh[i].mean())); m = c.argmin(); lo, hi = v[:m + 1][c[:m + 1] > c[m] + 1], v[m:][c[m:] > c[m] + 1]
    other = c[abs(v - v[m]) > 90].min() - c[m]; pts.append((ph[i].mean(), v[m], v[m] - lo[-1], hi[0] - v[m], other > 4, len(i)))
pts = np.array(pts, float); x = np.linspace(0, 1, 400); a = ax[0]
a.axvspan(.947, 1, color="#E4E4E4", lw=0); a.axvspan(0, .027, color="#E4E4E4", lw=0); a.axhline(gam, color=GREY, ls=":", lw=1)
a.plot(x, gam + K["K"] * speed_shape(orb["tp"] + x * orb["P"], orb["P"], orb["e"], np.radians(orb["w"]), orb["tp"]), color=BLUE, lw=2, label=f"Orbit from positions, swing {K['K']:.0f} km/s")
for ok_, fc, lab in ((1, "k", f"Speed, {int(pts[:, 5].min())} to {int(pts[:, 5].max())} spectra each"), (0, "w", "Same, a second speed fits as well")):
    p = pts[pts[:, 4] == ok_]
    if len(p): a.errorbar(p[:, 0], p[:, 1], yerr=1.25 * p[:, 2:4].T, fmt="o", ms=5, mfc=fc, mec="k", ecolor="k", elinewidth=1, capsize=2, label=lab)
a.set(xlim=(0, 1), ylim=(-140, 175), xlabel="Position along the orbit (0, 1 = closest approach)", ylabel="Star's speed (km/s)", title="a  The light follows the orbit"); a.legend(loc="upper center", ncols=1)

a = ax[1]; D = N["dark_companion"]; m1 = [k for k in D if "+" not in k]
for k in m1: q = D[k]["mass"]; a.plot([float(k)] * 2, [q[1], q[5]], color=BLUE, lw=1.3); a.plot([float(k)] * 2, [q[2], q[4]], color=BLUE, lw=6, solid_capstyle="butt"); a.plot(float(k), q[3], "o", ms=4.5, mfc="w", mec=BLUE)
a.axhspan(0, 2.3, color="#F0D9CC", lw=0); a.axhline(3, color=ORANGE, ls="--", lw=1);
a.text(1.9, 1.15, "neutron stars, up to about 2.3 Suns", color="#8A3C10", ha="center", va="center"); a.set(xlim=(.2, 3.5), ylim=(0, 11.5), xlabel="Weight of the giant (Suns)", ylabel="Weight of a dark companion (Suns)", title="b  A lighter giant means a lighter companion")
a.text(.02, .98, "thick 68%, thin 95%, dashed 3 Suns", transform=a.transAxes, va="top", color=GREY)

a = ax[2]; O = N["ordinary_stars_cost_in_chi2"]; off = {"1 star": -.09, "2 stars": 0, "3 stars": .09}
for (k, o), col, mk in zip(off.items(), (GREY, ORANGE, BLUE), ("s", "^", "o")):
    lo, hi = np.array([O[m][k] for m in m1]).T; xx = np.array([float(m) for m in m1]) + o; a.vlines(xx, lo, hi, color=col, lw=4); a.plot(xx, (lo + hi) / 2, mk, color=col, ms=5, mec="w", mew=.6, label={"1 star": "one star", "2 stars": "two stars", "3 stars": "three stars"}[k])
a.axhspan(0, 9, color="#DCE9DC", lw=0); a.text(3.45, 4.2, "still possible", ha="right", va="center", color="#2F5D34"); a.set(xlim=(.2, 3.5), ylim=(0, 132), xlabel="Weight of the giant (Suns)", ylabel="Misfit of the positions (chi2, 0 = free orbit)", title="c  Ordinary stars as the companion"); a.legend(loc="upper left")
buf = io.BytesIO(); fig.savefig(buf, dpi=170, format="png"); target = os.path.join(HERE, "..", "..", "assets", os.path.basename(HERE)); target = target if os.path.isdir(target) else HERE
Image.open(buf).convert("RGB").save(os.path.join(target, "figure.webp"), quality=88, method=6); print("wrote figure.webp", os.path.getsize(os.path.join(target, "figure.webp")))
