"""place.py: the X-ray place measured again against Gaia, the stars of Hubble's list round it, and whether the hot star changes.

python3 place.py FOLDER     FOLDER holds srcs.fits.gz (ESA's source list of 0904550101), gaia.tsv (Gaia DR3 within 15 arcminutes, from VizieR I/355)
                            and hst/ (Hubble's own star list and strips cut from its combined pictures, programs 16104 and 17520)
Writes gaia-pairs.csv, stars.csv, hot-stars.csv, steady.csv. The printed text is in place.txt. Needs numpy, astropy.
"""
import glob, os, sys
import numpy as np
from astropy.io import ascii, fits
from astropy.wcs import WCS

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = sys.argv[1]
COS = np.cos(np.radians(-26.143))
STAR = (150.761512, -26.143082)

# Gaia's stars moved to June 2025
lines = [l.rstrip("\n").split("\t") for l in open(f"{DATA}/gaia.tsv") if l.strip() and l[0] != "#"]
G = np.array([[float(v) if v.strip() else np.nan for v in l] for l in lines[3:]])
G = dict(zip(lines[0], G.T))
years = 2025.447 - 2016
gra = G["RA_ICRS"] + np.nan_to_num(G["pmRA"]) * years / 3.6e6 / COS
gde = G["DE_ICRS"] + np.nan_to_num(G["pmDE"]) * years / 3.6e6

s = fits.getdata(f"{DATA}/srcs.fits.gz", 1)
ra, de, err = (np.array(s[k], float) for k in ("RA", "DEC", "RADEC_ERR"))
me = np.hypot((ra - 150.7612) * COS, de + 26.143).argmin()
esa = float(s["RA_CORR"][me]), float(s["DEC_CORR"][me])
good = (s["EP_DET_ML"] > 15) & (err < 1.2) & (np.nan_to_num(s["EP_EXTENT"]) <= 0.01)
good[me] = False

# every pair within 6 arcseconds whose Gaia star has no other within 6; the shift is where most pairs crowd
pairs = []
for i in np.flatnonzero(good):
    e, n = (gra - ra[i]) * COS * 3600, (gde - de[i]) * 3600
    for j in np.flatnonzero((abs(e) < 6) & (abs(n) < 6)):
        if (np.hypot((gra - gra[j]) * COS, gde - gde[j]) * 3600 < 6).sum() == 1:
            pairs.append((e[j], n[j], err[i], G["Gmag"][j]))
p = np.array(pairs)
w = 1 / (0.16 + p[:, 2] ** 2)
crowd = [(w * np.exp(-0.5 * w * ((p[:, 0] - a) ** 2 + (p[:, 1] - b) ** 2))).sum() for a, b in p[:, :2]]
shift = p[np.argmax(crowd), :2]
for _ in range(20):
    near = p[np.hypot(p[:, 0] - shift[0], p[:, 1] - shift[1]) < 2]
    w = 1 / (0.3**2 + near[:, 2] ** 2)                           # 0.3 arcseconds: what single XMM places miss by, as ESA has it
    shift = (near[:, :2] * w[:, None]).sum(0) / w.sum()
X, Y = ra[me] + shift[0] / COS / 3600, de[me] + shift[1] / 3600
e_shift = w.sum() ** -0.5
miss = (((near[:, :2] - shift) ** 2).sum(1) * w).sum()
print(f"{good.sum()} good X-ray sources, {len(near)} with a Gaia star; shift east {shift[0]:.2f}, north {shift[1]:.2f}, error of the shift {e_shift:.2f}, chi square {miss:.1f} for {2 * len(near) - 2}")
print(f"place {X:.5f} {Y:.5f}; error in each direction {np.hypot(e_shift, err[me]):.2f} from the shift and the photons, {np.sqrt(e_shift**2 + err[me]**2 + 0.3**2):.2f} with ESA's 0.3 for a single source")
near = near[near[:, 2].argsort()]
print(f"scatter of the four best pairs: east {near[:4, 0].std(ddof=1):.2f} divided by 2 = {near[:4, 0].std(ddof=1) / 2:.2f}")
with open(f"{HERE}/gaia-pairs.csv", "w") as f:
    f.write("east_arcsec,north_arcsec,error_of_the_xray_place,gaia_magnitude\n" + "".join("%.2f,%.2f,%.2f,%.1f\n" % tuple(q) for q in near))
away = lambda a, b, c, d: np.hypot((a - c) * COS, b - d) * 3600
print(f"ESA's own corrected place {esa[0]:.5f} {esa[1]:.5f}: {away(X, Y, *esa):.2f} from ours, {away(*STAR, *esa):.2f} from the hot star")

T = ascii.read(glob.glob(f"{DATA}/hst/*16104*point-cat.ecsv")[0])
BANDS = ("f225w", "f275w", "f336w", "f475w", "f814w")
sra, sde = np.array(T["RA"], float), np.array(T["DEC"], float)
mag = {b: np.array(np.ma.filled(T[f"MagAP2_{b}"], np.nan), float) for b in BANDS}
for m in mag.values():
    m[(m < 0) | (m > 40)] = np.nan
hot = (mag["f475w"] < 24) & (mag["f275w"] - mag["f814w"] < -0.5)
e, n = (sra - X) * COS * 3600, (sde - Y) * 3600
d = np.hypot(e, n)
print(f"Hubble's list: {len(d)} stars, {hot.sum()} hot and bright ones, {(hot & (d < 15)).sum()} of them within 15 arcseconds")
with open(f"{HERE}/stars.csv", "w") as f:
    f.write("ra,dec,arcsec_from_our_place,arcsec_from_esas_place," + ",".join(BANDS) + ",hot_and_bright\n")
    for i in d.argsort()[: (d < 3).sum()]:
        f.write(f"{sra[i]:.6f},{sde[i]:.6f},{d[i]:.2f},{away(sra[i], sde[i], *esa):.2f}," + ",".join("" if np.isnan(mag[b][i]) else f"{mag[b][i]:.2f}" for b in BANDS) + f",{'yes' if hot[i] else 'no'}\n")
with open(f"{HERE}/hot-stars.csv", "w") as f:
    f.write("east_arcsec,north_arcsec\n" + "".join(f"{e[i]:.3f},{n[i]:.3f}\n" for i in np.flatnonzero(hot & (d < 18))))
rng = np.random.default_rng(8)
q, a = np.sqrt(rng.uniform(9, 225, 200000)), rng.uniform(0, 2 * np.pi, 200000)
gap = np.min([np.hypot(q * np.cos(a) - u, q * np.sin(a) - v) for u, v in zip(e[hot & (d < 18)], n[hot & (d < 18)])], 0)
print("random places 3 to 15 arcseconds away with a hot bright star nearer than ...:", {r: f"{(gap < r).mean():.3f}" for r in (0.2, 0.59, 0.86, 1.0)})

# red and yellow light on the dates when the star doesn't fall on the edge of the detector (4 and 19 November 2024)
i0 = np.hypot((sra - STAR[0]) * COS, sde - STAR[1]).argmin()
like = np.flatnonzero((abs(mag["f814w"] - mag["f814w"][i0]) < 1) & (abs(n - n[i0]) < 9) & (abs(e - e[i0]) < 55) & (np.array(T["CI_f814w"], float) < 1))
like = np.r_[i0, like[like != i0]]


def circle(img, x, y):
    k, i, j = 16, int(round(x)), int(round(y))
    if not (k <= i < img.shape[1] - k and k <= j < img.shape[0] - k):
        return np.nan, np.nan
    c = img[j - k : j + k + 1, i - k : i + k + 1]
    if not np.isfinite(c).all() or (c == 0).mean() > 0.05:
        return np.nan, np.nan
    yy, xx = np.mgrid[-k : k + 1, -k : k + 1]
    cx, cy = x - i, y - j
    for _ in range(4):
        v = np.where(np.hypot(xx - cx, yy - cy) < 2.5, c - np.median(c), 0).clip(0)
        if v.sum() <= 0:
            return np.nan, np.nan
        cx, cy = (v * xx).sum() / v.sum(), (v * yy).sum() / v.sum()
    if np.hypot(cx - x + i, cy - y + j) > 2:
        return np.nan, np.nan
    r = np.hypot(xx - cx, yy - cy)
    v, sky = np.clip(3.5 - r, 0, 1), c[(r > 8) & (r < 14)]
    return (v * (c - np.median(sky))).sum(), 1.4826 * np.median(abs(sky - np.median(sky))) * np.sqrt(v.sum())


out = "filter,date,fainter_than_on_the_first_date,error_from_the_photons,scatter_of_stars_as_bright,stars_as_bright\n"
for band in ("f814w", "f555w"):
    day, light, noise = [], [], []
    for f in sorted(glob.glob(f"{DATA}/hst/*_{band}_*.npz")):
        if "_31_" in f or "_33_" in f:
            continue
        z = np.load(f)
        spot = WCS(fits.Header.fromstring(z["head"].item())).wcs_world2pix(np.c_[sra[like], sde[like]], 0) - [int(z["x0"]), int(z["y0"])]
        v = np.array([circle(z["d"], x, y) for x, y in spot])
        day.append(str(z["date"])[:10]); light.append(v[:, 0]); noise.append(np.hypot(v[:, 1], np.sqrt(v[:, 0].clip(0) / float(z["exp"]))))
    light, noise = np.array(light), np.array(noise)
    ok = (np.isfinite(light) & (light > 0)).all(0)
    m, er = -2.5 * np.log10(light[:, ok]), 1.0857 * noise[:, ok] / light[:, ok]
    m = m - m[0]
    m = m - np.median(m[:, 1:], 1)[:, None]
    for k in range(1, len(day)):
        out += f"{band},{day[k]},{m[k, 0]:.3f},{np.hypot(er[k, 0], er[0, 0]):.3f},{1.4826 * np.median(abs(m[k, 1:])):.3f},{ok.sum() - 1}\n"
    print(band, "first date", day[0])
print(out)
open(f"{HERE}/steady.csv", "w").write(out)
