"""GJ 581 14025.87: the score S' of every exposure at this place, with the page's own functions (techno/core.py, unchanged).

python3 gj581_14025.py FOLDER_WITH_CUTS        (from the top folder of the repository; numpy, scipy, astropy)
FOLDER_WITH_CUTS holds one file 000.fits to 170.fits per line of the page's pins/gj581.txt, each a piece from
13800 to 14075 angstrom from ESO's cutout service (README.md says how). Writes gj581-14025.csv.
"""
import csv, os, sys, warnings
import numpy as np
from astropy.io import fits

warnings.simplefilter("ignore")
np.seterr(all="ignore")
PAGE = "findings/code/nirps-nir-laser-line-search/"
sys.path.insert(0, PAGE + "techno")
import core as C

pins = [s.strip() for s in open(PAGE + "pins/gj581.txt") if s.strip() and not s.startswith("#")]
RB, PLACE, WHICH = C.RB, 120028, 78                                        # pixel of the peak, number of its exposure
lo, hi = PLACE // RB * RB, PLACE // RB * RB + RB
data = {k: [] for k in ("f", "e", "sky", "atm", "qual")}
for i in range(len(pins)):
    t = fits.open("%s/%03d.fits" % (sys.argv[1], i))[1].data
    col = lambda name: np.asarray(t[name][0])
    air = col("ATM_TRANSM")
    data["f"].append((col("FLUX_EL_SKYSUB") / air).astype("f4"))           # as in the page's download.py
    data["e"].append((col("ERR_EL_SKYSUB") / air).astype("f4"))
    data["sky"].append((col("FLUX_EL") - col("FLUX_EL_SKYSUB")).astype("f4"))
    data["atm"].append(air.astype("f2"))
    data["qual"].append((col("QUAL_EL_SKYSUB") != 0).astype("u1"))
    wave = col("WAVE").astype(float)
first = PLACE - int(np.argmin(abs(wave - 14025.86888627706)))              # number of the piece's first pixel
a, b = lo - C.MARGIN, hi + C.MARGIN


def run(extra=0.0):
    """S' of the whole window for all exposures. extra: height of a made-up line put into exposure 78."""
    ch = dict(a=a, b=b, lo=lo, hi=hi, wave=wave[a - first:b - first])
    for k in data:
        ch[k] = np.array(data[k])[:, a - first:b - first].astype(np.uint8 if k == "qual" else np.float32)
    x = np.arange(b - a)
    ch["f"][WHICH] *= 1 + extra * np.exp(-4 * np.log(2) * (x - (PLACE - a)) ** 2 / C.FWHM ** 2)
    out = C.Target._mask(ch["f"], ch["e"], ch["qual"], ch["atm"], ch["wave"])
    ch["rowmed"] = np.array([np.nanmedian(r[~m]) for r, m in zip(ch["f"], out)])   # the page takes it from the whole spectrum
    p = C.prep(ch)
    s = C.mf(p["w"] * p["d"], p["w"])
    return s[:, lo - a:hi - a] / C.robust_scale(s, a, lo, hi, p["w"] > 0), p["w"] > 0, ch


score, usable, ch = run()
near = score[:, PLACE - 5 - lo:PLACE + 6 - lo]
w = csv.writer(open("gj581-14025.csv", "w"), lineterminator="\n")
w.writerow("exposure_number finished_spectrum score_at_the_pixel largest_within_5 lowest_within_5 usable_pixels_in_window air_at_the_pixel".split())
for i, p in enumerate(pins):
    w.writerow((i, p, round(float(score[i, PLACE - lo]), 3), round(float(near[i].max()), 3), round(float(near[i].min()), 3),
                int(usable[i, lo - a:hi - a].sum()), round(float(ch["atm"][i, PLACE - a]), 3)))
print("exposure", WHICH, pins[WHICH])
for off in (-40, 40, -60, 60, -80, 80):
    print("usable pixels for a comparison line at %+d (the page asks for 10): %d" % (off, usable[WHICH, PLACE - a + off - 8:PLACE - a + off + 9].sum()))
for extra in (0, .04, .2, .4):
    print("with a made-up line of %2.0f%% in it: largest S' within 5 pixels %.1f" % (100 * extra, run(extra)[0][WHICH, PLACE - 5 - lo:PLACE + 6 - lo].max()))
