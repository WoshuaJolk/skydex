"""Where is the light lost? Compares the center of the K2 eclipse image with the center of the star image.
Run after measure.py. Writes locations.csv. Pixels are 3.98 arcsec wide; the brightest stars saturate, which adds error."""
import csv
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from measure import HERE, k2_images


def center(image):
    y, x = np.mgrid[:image.shape[0], :image.shape[1]]; j = np.unravel_index(image.argmax(), image.shape)
    m = np.clip(image, 0, None) * (np.hypot(x - j[1], y - j[0]) < 2.6); return np.array([(m * x).sum(), (m * y).sum()]) / m.sum()


def star(a):
    P, T, w = float(a["period_d"]), float(a["main_eclipse_bjd_tdb"]), float(a["w"]) / 24; q2 = float(a["second_eclipse_phase"])
    t, F = k2_images(a["epic"], a["k2_part"]); image = np.median(F, 0); D = []
    out = np.all([np.abs((t - T - q * P + P / 2) % P - P / 2) > w / 2 + .06 for q in (0, q2)], 0)
    for n in np.arange(np.ceil((t[0] - T) / P), np.floor((t[-1] - T) / P) + 1):
        i = np.abs(t - T - n * P) < max(.3 * w, .0125); o = out & (np.abs(t - T - n * P) < 1)
        if i.sum() and o.sum() > 14:
            A = np.c_[np.ones(len(t)), t - T - n * P]; D.append((A[i] @ np.linalg.lstsq(A[o], F[o].reshape(o.sum(), -1), rcond=None)[0] - F[i].reshape(i.sum(), -1)).mean(0).reshape(image.shape))
    d = np.mean(D, 0); s = image - np.percentile(image, 10); k = image > .02 * image.max()
    return a["epic"], len(D), f"{3.98 * np.hypot(*(center(d) - center(s))):.1f}", f"{np.corrcoef(d[k], image[k])[0, 1]:.2f}"


if __name__ == "__main__":
    w = {r["epic"]: r["width_guess_h"] for r in csv.DictReader(open(HERE / "targets.csv"))}
    with ProcessPoolExecutor(4) as pool: R = list(pool.map(star, [dict(r, w=w[r["epic"]]) for r in csv.DictReader(open(HERE / "catalog.csv"))]))
    with open(HERE / "locations.csv", "w") as f: f.write("epic,k2_eclipses_used,offset_arcsec,similarity_to_star_image\n" + "\n".join(",".join(map(str, r)) for r in R) + "\n")
    for r in R: print(*r)
