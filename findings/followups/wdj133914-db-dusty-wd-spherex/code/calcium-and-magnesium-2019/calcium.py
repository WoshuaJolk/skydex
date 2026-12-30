"""calcium.py [folder] [compare | cutouts]
Lines in the public X-shooter spectra of WDJ133914.08-331015.79 (ESO program 1103.D-0763, 29 April 2019).

Without a second word it loads four reduced spectra from ESO's archive into the folder (two exposures,
blue and red arm, about 4 MB together), moves them to the Sun's frame and measures
  1. the light missing around each line, in each exposure alone (a plain sum),
  2. the same for three lines with other windows, because the choice of window matters more than the noise,
  3. the speed of sharp lines, in each exposure alone,
  4. calcium K and H with one bell curve fitted to both exposures. The curve cuts off the line's wide
     wings, so it gives too little. It serves only for the comparison with the stars in comparison_stars.csv.
"compare" measures those 18 stars in the same way (34 more files, about 25 MB).
"cutouts" writes cutouts.json, the pieces of spectrum that recount.py works with, and calcium_k_and_h.csv,
the numbers in the picture (8 more files, 8 MB).

Strengths are equivalent widths in milli-Angstrom (mA); positive = light is missing.
The errors hold the noise only. Needs numpy, scipy, astropy.
"""
import csv, json, os, sys, time, urllib.request, warnings
import numpy as np
import astropy.units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.io import fits
from astropy.time import Time
from astropy.utils import iers
from scipy.optimize import least_squares

warnings.filterwarnings("ignore")
iers.conf.auto_download = False
iers.conf.iers_degraded_accuracy = "ignore"

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = sys.argv[1] if len(sys.argv) > 1 else "spectra"
BLUE = ["ADP.2019-05-08T10:17:26.186", "ADP.2019-05-08T10:17:26.422"]
RED = ["ADP.2019-05-08T10:17:26.342", "ADP.2019-05-08T10:17:26.768"]
FEATURELESS = {  # two featureless white dwarfs, same instrument and program: blue files, red files
    "WDJ142254.17-460549.72": (["ADP.2019-05-08T10:12:21.947", "ADP.2019-05-08T10:12:22.028"],
                               ["ADP.2019-05-08T10:12:21.812", "ADP.2019-05-08T10:12:22.376"]),
    "WDJ170430.68-481953.11": (["ADP.2019-09-04T15:46:02.882", "ADP.2019-09-04T15:46:03.253"],
                               ["ADP.2019-09-04T15:46:03.008", "ADP.2019-09-04T15:46:03.044"]),
}
C = 299792.458                      # km/s
K, H = 3933.663, 3968.469           # Angstrom, in air
BLUE_ARM = {"1.0x11": 5453.0, "0.5x11": 9861.0}   # resolving power by slit; some files say 4300 for the first slit
PARANAL = EarthLocation.from_geodetic(-70.4045 * u.deg, -24.6268 * u.deg, 2648 * u.m)

# line, place (Angstrom, in air), arm, window, gap (Angstrom), reach (km/s): see missing_light
LINES = (
    ("calcium II 3934 (K)", K, "blue", 24, 16, 1200),
    ("magnesium II 4481", 4481.2, "blue", 12, 4, 250), ("magnesium I 3838", 3838.29, "blue", 12, 4, 250),
    ("calcium II 8498", 8498.02, "red", 40, 14, 250), ("calcium II 8542", 8542.09, "red", 40, 14, 300),
    ("calcium II 8662", 8662.14, "red", 40, 14, 300), ("hydrogen alpha 6563", 6562.8, "red", 40, 12, 300),
    ("oxygen I 7774", 7774.0, "red", 30, 10, 350), ("helium I 5876", 5875.65, "red", 80, 35, 1785),
    ("no line, 4600", 4600.0, "blue", 12, 4, 250), ("no line, 4700", 4700.0, "blue", 12, 4, 250),
    ("no line, 6440", 6440.0, "red", 40, 12, 300), ("no line, 6720", 6720.0, "red", 40, 12, 300),
    ("no line, 7745", 7745.0, "red", 30, 10, 350), ("no line, 7830", 7830.0, "red", 30, 10, 350),
)
OTHER_WINDOWS = (
    ("calcium II 3934 (K)", K, "blue", ((26, 14, 1000), (28, 18, 1300))),
    ("hydrogen alpha 6563", 6562.8, "red", ((60, 20, 500), (80, 30, 1000), (100, 35, 1200))),
    ("helium I 5876", 5875.65, "red", ((60, 25, 1275), (100, 45, 2300), (120, 60, 3060))),
)
# line, place, arm, window, gap: see speed
SPEEDS = (("calcium II 3934 (K)", K, "blue", 24, 6), ("magnesium II 4481", 4481.2, "blue", 9, 4),
          ("calcium II 8542", 8542.09, "red", 30, 9))


def load(name):
    path = os.path.join(FOLDER, name + ".fits")
    if not os.path.exists(path):
        os.makedirs(FOLDER, exist_ok=True)
        data = urllib.request.urlopen("https://dataportal.eso.org/dataPortal/file/" + name, timeout=60).read()
        open(path, "wb").write(data)
        time.sleep(30)
    return path


def read(name):
    """wavelength (Angstrom, air, Sun's frame), light, resolving power (needed for the blue arm only)"""
    h = fits.open(load(name))
    head, row = h[0].header, h[1].data
    wave = np.asarray(row["WAVE"][0], float) * 10
    light = np.asarray(row["FLUX"][0], float)
    star = SkyCoord(head["RA"], head["DEC"], unit="deg")
    v = star.radial_velocity_correction(obstime=Time(head["MJD-OBS"], format="mjd"), location=PARANAL)
    return wave * (1 + v.to(u.km / u.s).value / C), light, BLUE_ARM.get(head.get("HIERARCH ESO INS OPTI3 NAME"), 0)


def spread(x):
    return 1.4826 * np.median(abs(x))


def noise_factor(z):
    """neighboring pixels share noise; this makes the error honest"""
    return max(1.0, np.sqrt(1 + 2 * np.mean(z[1:] * z[:-1]) / np.var(z)))


def bell(spectra, x0, v=None):
    """one bell curve in all spectra: strength, error, speed"""
    s0, parts = x0 / spectra[0][2] / 2.3548, []
    for wave, light, _ in spectra:
        q = (wave > 3890) & (wave < 3990) & np.isfinite(light)
        w, f = wave[q], light[q]
        side = ((w > 3900) & (w < 3924)) | ((w > 3944) & (w < 3960))
        for _ in range(5):
            line = np.polyval(np.polyfit(w[side], f[side], 1), w)
            r = f - line
            side &= abs(r) < 3 * spread(r[side])
        y = f / line
        near = abs(w - x0) < (14 if x0 < 3950 else 8)
        z = y[side] - 1
        parts.append((w[near], y[near], np.std(z) * noise_factor(z), np.median(np.diff(w))))

    def model(p, w):
        return 1 - p[2] * np.exp(-0.5 * ((w - x0 * (1 + p[0] / C)) / (s0 * p[1])) ** 2)

    def misfit(p):
        return np.concatenate([(y - model(p, w)) / s for w, y, s, d in parts])

    best = None
    for start in [v] if v is not None else np.arange(-180, 181, 40.0):
        for wide in (1.2, 3.0):
            lo, hi = ([v - 1e-3, 1, -0.5], [v + 1e-3, 6, 1.2]) if v is not None else ([-200, 1, -0.5], [200, 6, 1.2])
            fit = least_squares(misfit, [start, wide, 0.05], bounds=(lo, hi))
            best = fit if best is None or fit.cost < best.cost else best
    v, wide, depth = best.x
    errors = [s * np.sqrt(d * 2 * np.sqrt(np.pi) * s0 * wide) * 1e3 for w, y, s, d in parts]
    return depth * s0 * wide * np.sqrt(2 * np.pi) * 1e3, 1 / np.sqrt(sum(1 / e**2 for e in errors)), v


def missing_light(spectrum, x0, v, window, gap, reach):
    """light missing within `reach` km/s of the line; straight smooth light from gap to window Angstrom on both sides"""
    wave, light = spectrum[:2]
    d = wave - x0 * (1 + v / C)
    q = (abs(d) < window) & np.isfinite(light)
    d, f = d[q], light[q]
    side = abs(d) > gap
    for _ in range(5):
        line = np.polyval(np.polyfit(d[side], f[side], 1), d)
        r = f - line
        side &= abs(r) < 3 * spread(r[side])
    y = f / line
    s = spread(y[side] - 1)
    middle = np.array([np.median(y[max(0, i - 5): i + 6]) for i in range(len(y))])
    good = y - middle < 4 * s                      # single bright spikes (cosmic rays) out
    k = abs(d) < x0 * reach / C
    step = np.median(np.diff(d))
    z = y[side] - 1
    return np.mean(1 - y[k & good]) * k.sum() * step * 1e3, s * noise_factor(z) * np.sqrt(k.sum()) * step * 1e3


def speed(spectrum, x0, window, gap):
    """free bell curve on straight smooth light: speed in km/s and its error"""
    wave, light = spectrum[:2]
    d = wave - x0
    q = (abs(d) < window) & np.isfinite(light)
    d, f = d[q], light[q]
    side = abs(d) > gap
    y = f / np.polyval(np.polyfit(d[side], f[side], 1), d)
    s, k = spread(y[side] - 1), abs(d) < gap

    def misfit(p):
        return (y[k] - p[2] + p[1] * np.exp(-0.5 * ((d[k] - x0 * p[0] / C) / p[3]) ** 2)) / s

    fit = least_squares(misfit, [20.0, 0.2, 1.0, 1.0], loss="soft_l1")
    return fit.x[0], np.sqrt(np.linalg.inv(fit.jac.T @ fit.jac)[0, 0])


def compare():
    for r in csv.DictReader(open(os.path.join(HERE, "comparison_stars.csv"))):
        if r["group"] != "this star":
            s = [read(n) for n in r["ESO_files"].split()]
            w, e, v = bell(s, K)
            h, eh, _ = bell(s, H, v)
            print("%-24s K %5.0f +- %2.0f   H %5.0f +- %2.0f mA" % (r["star"], w, e, h, eh), "  in the table:", r["K_mA"], r["H_mA"])


def cutouts(arms):
    """pieces of the spectra around the lines, divided by their median, one piece per line of the file"""
    out = []

    def cut(star, exposure, name, x0, s, half):
        q = (abs(s[0] - x0) < half + 1) & np.isfinite(s[1])
        w, f = s[0][q], s[1][q]
        assert abs(np.diff(w) - np.median(np.diff(w))).max() < 1e-6, "gap in " + name
        out.append(dict(star=star, exposure=exposure, line=name, place=x0, first=round(w[0], 4),
                        step=round((w[-1] - w[0]) / (len(w) - 1), 7), light=[round(float(x), 5) for x in f / np.median(f)]))

    widest = {name: max(o[0] for o in other) for name, _, _, other in OTHER_WINDOWS}
    for i in (0, 1):
        for name, x0, arm, window, _, _ in LINES:
            cut("WDJ133914.08-331015.79", i + 1, name, x0, arms[arm][i], widest.get(name, window))
    for star, (b, r) in FEATURELESS.items():
        for i in (0, 1):
            cut(star, i + 1, LINES[0][0], K, read(b[i]), 28)
            for name, x0, arm, window, _, _ in LINES[3:8]:
                cut(star, i + 1, name, x0, read(r[i]), window)
    with open(os.path.join(HERE, "cutouts.json"), "w") as t:
        t.write("[\n" + ",\n".join(json.dumps(o, separators=(",", ":")) for o in out) + "\n]\n")
    print(len(out), "pieces written to cutouts.json")


def around_calcium(files):
    """3900 to 4000 Angstrom in steps of 0.6, mean of two exposures; 1 = straight smooth light through both ends"""
    grid, y = np.arange(3900, 4000.1, 0.6), []
    for name in files:
        w, f, _ = read(name)
        f = np.array([np.mean(f[abs(w - g) < 0.3]) for g in grid])
        ends = (grid < 3912) | (grid > 3990)
        y.append(f / np.polyval(np.polyfit(grid[ends], f[ends], 1), grid))
    return grid, np.mean(y, axis=0)


def picture():
    """calcium_k_and_h.csv, the numbers in the picture"""
    grid, this = around_calcium(BLUE)
    other = around_calcium(FEATURELESS["WDJ142254.17-460549.72"][0])[1]
    with open(os.path.join(HERE, "calcium_k_and_h.csv"), "w") as t:
        t.write("wavelength_A,light_this_star,light_featureless_star\n")
        for row in zip(grid, this, other):
            t.write("%.1f,%.3f,%.3f\n" % row)


if __name__ == "__main__":
    job = sys.argv[2] if len(sys.argv) > 2 else ""
    if job == "compare":
        sys.exit(compare())
    arms = {"blue": [read(n) for n in BLUE], "red": [read(n) for n in RED]}
    if job == "cutouts":
        picture()
        sys.exit(cutouts(arms))
    w, e, v = bell(arms["blue"], K)
    show = lambda pairs, form: "   ".join(form % p for p in pairs)
    print("light missing: line, exposure 1, exposure 2 (mA)")
    for name, x0, arm, window, gap, reach in LINES:
        print("%-20s" % name, show((missing_light(s, x0, v, window, gap, reach) for s in arms[arm]), "%5.0f +- %3.0f"))
    print("\nthe same with other windows (mA)")
    for name, x0, arm, other in OTHER_WINDOWS:
        for o in other:
            print("%-20s" % name, show((missing_light(s, x0, v, *o) for s in arms[arm]), "%5.0f +- %3.0f"), "  window, gap, reach", *o)
    print("\nspeed, exposure 1, exposure 2 (km/s)")
    for name, x0, arm, window, gap in SPEEDS:
        print("%-20s" % name, show((speed(s, x0, window, gap) for s in arms[arm]), "%+5.1f +- %.1f"))
    print("\nbell curve, for the comparison only: calcium K %.0f +- %.0f mA, calcium H %.0f +- %.0f mA" % (w, e, *bell(arms["blue"], H, v)[:2]))
