"""Second look at the eight raw pictures, written without the first programs (folder raw/).

It answers one question: is there light of the peak's strength in the pixels that the hit did NOT touch?
It also measures the jump in the start values again, and makes pictures.csv, the small pictures of the figure.

Needs ESO's files, taken apart as in README.md: raw/rN/slope.npy, start.npy, strips.npy and finished.fits
for the exposures N of peaks.csv. numpy, scipy, astropy.   python3 second_look.py FOLDER

The star is taken away like this: the same pixels in another picture of the same star, times the ratio of the
star's two spectra. For the ratio the star's spectrum comes from the OTHER exposure, moved by the difference in
the Earth's speed. So a line that is only in this exposure stays in the picture, spread or not.
"""
import csv, sys
import numpy as np
from astropy.io import fits
from scipy.optimize import minimize

LIGHT = 299792.458                       # km/s
PIXEL = 0.931925                         # km/s per pixel of the finished spectrum
FWHM = 4.61                              # width of a narrow line, in those pixels
PARTNERS = {145: (305, 35), 305: (35, 145), 35: (145, 305), 150: (198, 264), 198: (264, 150), 264: (150, 198), 51: (75,), 75: (51,)}
SKY = [("GJ 581", 51, 50, 1092.3), ("Proxima Centauri", 145, 50, 1092.3), ("Barnard's Star", 264, 50, 1092.2)]
SKY_LINE = 15055.59                      # telescope's own colors, angstrom
MADE_UP = (11978.01, 60)                 # a line of this peak's height, 60 rows above it


class Exposure:
    def __init__(self, folder, n):
        self.slope = np.load(f"{folder}/raw/r{n}/slope.npy", mmap_mode="r")
        self.start = np.load(f"{folder}/raw/r{n}/start.npy", mmap_mode="r")
        self.strips = np.load(f"{folder}/raw/r{n}/strips.npy", mmap_mode="r")
        h = fits.open(f"{folder}/raw/r{n}/finished.fits")
        t = h[1].data
        col = lambda name: np.nan_to_num(np.asarray(t[name][0], float))
        self.speed = h[0].header["ESO QC BERV"]
        self.color = np.log(col("WAVE") / (1 + self.speed / LIGHT))       # telescope's own colors
        self.all, self.star = col("FLUX_EL"), col("FLUX_EL_SKYSUB")       # with and without the night sky
        self.air, self.clean = col("ATM_TRANSM"), col("FLUX_TELL_EL_SKYSUB")

    def cut(self, rows, cols, middle):
        a = np.array(self.slope[rows[0]:rows[-1] + 1, cols[0] - 6:cols[-1] + 7], float)
        u = np.arange(cols[0] - 6, cols[-1] + 7)[None] - middle[:, None]
        dark = np.nanmedian(np.where((abs(u) > 11.5) & (abs(u) < 16), a, np.nan), 1)
        return (a - dark[:, None])[:, 6:-6]


def place(e, strip, row, color):
    """Exact row of a color and step per row: the strip is matched with the finished spectrum.
    The 21 rows around the place itself are left out."""
    r = np.arange(max(20, round(row) - 200), min(4075, round(row) + 201))
    c = np.rint(e.strips[strip][r]).astype(int)
    y = np.array([e.slope[i, k - 7:k + 8].sum() - 15 * np.median(np.r_[e.slope[i, k - 15:k - 12], e.slope[i, k + 13:k + 16]])
                  for i, k in zip(r, c)], float)
    use = abs(r - row) > 10

    def misfit(q):
        z = y / np.interp(color + q[1] * 1e-6 * (r - q[0]), e.color, e.all)
        return np.median(abs(z / np.polyval(np.polyfit((r - row)[use], z[use], 3), r - row) - 1)[use])
    first = min((misfit((row + d, s)), row + d, s) for d in np.arange(-3, 3.01, .25) for s in np.arange(2.4, 4.2, .02))
    return minimize(misfit, first[1:], method="Nelder-Mead", options=dict(xatol=.005, fatol=1e-6)).x


def picture(e, o, strip, row, step, color, star_from):
    """27 columns by 91 rows: light that is left when the star is taken away, and the star itself."""
    r1 = round(row)
    rows = np.arange(r1 - 45, r1 + 46)
    middle = np.asarray(e.strips[strip][rows], float)
    first = round(float(e.strips[strip][r1])) - 13
    cols = np.arange(first, first + 27)
    x = rows - row
    a, b = e.cut(rows, cols, middle), o.cut(rows, cols, middle)
    L = color + step * 1e-6 * x
    if star_from == "other":                                               # star from the other exposure
        s = np.interp(L + np.log((1 + e.speed / LIGHT) / (1 + o.speed / LIGHT)), o.color, o.clean) * np.interp(L, e.color, e.air)
    elif star_from == "finished":                                          # this exposure's own finished spectrum
        s = np.interp(L, e.color, e.all)
    else:                                                                  # the same without the night sky
        s = np.interp(L, e.color, e.star)
    ratio = s / np.interp(L, o.color, o.all)
    far = abs(x) > 8
    shape = np.median(a[far], 0)
    on = shape > .15 * shape.max()                                         # the strip where the star's light lands
    model = b * ratio[:, None]
    lit = shape > .02 * shape.max()                                        # pixels differ: match each lit column
    match = np.nanmedian(a[far][:, lit] / np.where(model[far][:, lit] > 0, model[far][:, lit], np.nan), 0)
    model[:, lit] = model[:, lit] * match[None]
    left = a - model
    level = np.polyfit(x[far], left[:, on].sum(1)[far] / model[:, on].sum(1)[far], 2)
    left = left - model * np.polyval(level, x)[:, None]
    noise = 1.48 * np.median(abs(left[far] - np.median(left[far], 0)), 0)
    return dict(x=x, row=row, cols=cols, left=left, model=model, on=on, noise=noise, star=s, shape=shape / shape.max(),
                width=FWHM * PIXEL / LIGHT / (step * 1e-6))


def height(p, wanted):
    """Height of a narrow line at the place, in units of the star's light, from the wanted pixels only.
    Its error is the scatter of the same measurement at 54 places beside it."""
    w = np.where(wanted, 1 / p["noise"][None] ** 2, 0)
    q = (p["left"] * p["model"] * w).sum(1) / (p["model"] ** 2 * w).sum(1)

    def at(s):
        g = np.exp(-4 * np.log(2) * ((p["x"] - s) / p["width"]) ** 2)
        k = abs(p["x"] - s) <= 5
        return (q * g)[k].sum() / (g * g)[k].sum()
    v = np.array([at(s) for s in range(-38, 39) if abs(s) > 11])
    return at(0), 1.48 * np.median(abs(v - np.median(v)))


def jump(e, o, p, hit):
    """Start value of the hit pixels against the other picture, divided by their extra light per second.
    Steady light gives 0, a jump at one moment gives one value for all pixels."""
    r = np.rint(p["x"] + p["row"]).astype(int)
    d = np.array(e.start[r[0]:r[-1] + 1, p["cols"][0]:p["cols"][-1] + 1], float)
    d = d - np.array(o.start[r[0]:r[-1] + 1, p["cols"][0]:p["cols"][-1] + 1], float)
    d = d - np.median(d, 0)[None]
    d = d - np.array([np.median(v[~h]) for v, h in zip(d, hit)])[:, None]
    noise = 1.48 * np.median(abs(d[abs(p["x"]) > 8]))
    w = p["left"][hit]
    return d[hit].sum() / w.sum(), noise * np.sqrt(hit.sum()) / w.sum()


def main(folder):
    E = {n: Exposure(folder, n) for n in PARTNERS}
    peaks = [p for p in csv.DictReader(open("peaks.csv")) if p["verdict"] == "particle"]
    out = csv.writer(open("pictures.csv", "w"), lineterminator="\n")
    out.writerow("picture row column light error star strip".split())
    rest = csv.writer(open("untouched-second.csv", "w"), lineterminator="\n")
    rest.writerow("peak_A partner row_first row_second bump_in_finished against_finished error against_star error2 start_over_slope_s error3".split())

    def write(name, p, digits=3):
        for i in np.flatnonzero(abs(p["x"]) <= 7):
            for j, c in enumerate(p["cols"]):
                out.writerow((name, round(p["x"][i], 2), c, round(p["left"][i, j], digits), round(p["noise"][j], digits),
                              round(p["model"][i, j], digits), int(p["on"][j])))
    for star, n, strip, row in SKY:
        e, color = E[n], np.log(SKY_LINE)
        r, step = place(e, strip, row, color)
        p = picture(e, E[PARTNERS[n][0]], strip, r, step, color, "no sky")
        print("night-sky line %.2f, %s: height %.3f +- %.3f of the star's light" % ((SKY_LINE, star) + height(p, p["on"][None])))
        write("sky " + star, p)
    for q in peaks:
        n, lam, strip, row = int(q["exposure_number"]), float(q["wavelength_A"]), int(q["strip"]), float(q["row"])
        e, color = E[n], np.log(lam / (1 + E[n].speed / LIGHT))
        r, step = place(e, strip, row, color)
        for partner in PARTNERS[n]:
            a, b = (picture(e, E[partner], strip, r, step, color, k) for k in ("other", "finished"))
            # the hit: pixels more than 4 errors above the level of their own row. They and their 8 neighbors are "touched"
            level = np.nanmedian(np.where(a["on"], a["left"] / np.where(a["model"] > 0, a["model"], np.nan), np.nan), 1)
            hit = (a["left"] - level[:, None] * a["model"] > 4 * a["noise"]) & (abs(a["x"]) <= 7)[:, None]
            touched = np.zeros_like(hit)
            for i, j in zip(*np.nonzero(hit)):
                touched[max(0, i - 1):i + 2, max(0, j - 1):j + 2] = True
            free = a["on"][None] & ~touched
            far = abs(a["x"]) > 8
            bump = b["star"] / a["star"]                                  # this exposure's finished spectrum over the star
            bump = bump / np.polyval(np.polyfit(a["x"][far], bump[far], 2), a["x"]) - 1
            g, k = np.exp(-4 * np.log(2) * (a["x"] / a["width"]) ** 2), abs(a["x"]) <= 5
            res = [(bump * g)[k].sum() / (g * g)[k].sum(), *height(b, free), *height(a, free), *jump(e, E[partner], a, hit)]
            rest.writerow([q["wavelength_A"], partner, round(row, 2), round(r, 2)] + [round(v, 3) for v in res[:5]] + [round(v, 1) for v in res[5:]])
            print("%.2f, partner %d: bump in the finished spectrum %.3f (page %s). Untouched pixels: %+.3f +- %.3f against it, %+.3f +- %.3f against the star alone. Start value over slope %.0f +- %.0f s"
                  % (lam, partner, res[0], q["page_height"], *res[1:]))
            if partner == PARTNERS[n][0]:
                write(q["wavelength_A"], a)
        if lam == MADE_UP[0]:
            r2, c2 = r + MADE_UP[1], color + step * 1e-6 * MADE_UP[1]
            p = picture(e, E[PARTNERS[n][0]], strip, r2, step, c2, "other")
            p["left"] = p["left"] + float(q["page_height"]) * p["model"] * np.exp(-4 * np.log(2) * (p["x"] / p["width"]) ** 2)[:, None]
            write("made-up", p)


if __name__ == "__main__":
    main(sys.argv[1])
