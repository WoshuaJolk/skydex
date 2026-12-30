"""before.py: photons at the pulsar's place in Swift (2014 to 2022) and ROSAT (1992), and how many June 2025's light would have given.

python3 before.py FOLDER     FOLDER holds srcs.fits.gz (ESA's source list of 0904550101), swift/*xpcw3po_cl.evt.gz, rosat/*_bas.fits,
                             swxpc0to12s6_20010101v013.arf and pspcb_gain2_256.rsp (NASA's calibration files)
Writes swift.csv and rosat.csv. The printed text is in before.txt. Needs numpy, scipy, astropy.
"""
import glob, os, sys
import numpy as np
from astropy.io import fits
from astropy.time import Time
from scipy.stats import chi2

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = sys.argv[1]
PULSAR, NEIGHBOR = (150.7615, -26.1430), (150.82484, -26.12023)
most = lambda n: chi2.ppf(0.95, 2 * n + 2) / 2                 # 95 in 100: no more photons expected than this if n were seen

# the light of June 2025: ESA's five bands of 0904550101, energy per cm2 and s, laid flat inside each band
s = fits.getdata(f"{DATA}/srcs.fits.gz", 1)
row = s[np.hypot((s["RA"] - 150.7612) * 0.898, s["DEC"] + 26.143).argmin()]
BANDS = [(0.2, 0.5), (0.5, 1), (1, 2), (2, 4.5), (4.5, 12)]
light = [float(row[f"EP_{k}_FLUX"]) for k in range(1, 6)]
print("light of June 2025, erg per cm2 and s, five bands:", " ".join(f"{v:.2e}" for v in light), "together", f"{sum(light):.2e}")
print("0.2 to 2.3 keV, eROSITA's band:", f"{sum(light[:3]) + light[3] * 0.3 / 2.5:.2e}")


def photons_in(E):
    out = np.zeros(len(E))
    for (a, b), f in zip(BANDS, light):
        q = (E >= a) & (E < b)
        out[q] = f / (b - a) / 1.602e-9 / E[q]
    return out                                                  # per cm2, s and keV


def spot(h, place, names):
    """pixel of a place, for the small fields here; h: header, names: numbers of the two columns"""
    a, b = names
    c = np.cos(np.radians(h[f"TCRVL{b}"]))
    return h[f"TCRPX{a}"] + (place[0] - h[f"TCRVL{a}"]) * c / h[f"TCDLT{a}"], h[f"TCRPX{b}"] + (place[1] - h[f"TCRVL{b}"]) / h[f"TCDLT{b}"]


# Swift, X-ray telescope, 0.3 to 10 keV, circle of 20 arcseconds
a = fits.getdata(f"{DATA}/swxpc0to12s6_20010101v013.arf")
E, step = (a["ENERG_LO"] + a["ENERG_HI"]) / 2, a["ENERG_HI"] - a["ENERG_LO"]
use = (E >= 0.3) & (E < 10)
rate = (photons_in(E) * a["SPECRESP"] * step)[use].sum()
print(f"Swift: {1000 * rate:.1f} photons in 1,000 s, {1000 * rate * 0.75:.1f} of them within 20 arcseconds")
rows, near, wide, ring = [], 0, 0, 0
for f in glob.glob(f"{DATA}/swift/*.evt.gz"):
    h = fits.open(f)
    H, e = h["EVENTS"].header, h["EVENTS"].data
    e = e[(e["PI"] >= 30) & (e["PI"] < 1000) & (e["GRADE"] <= 12)]
    px = H["TCDLT3"] * 3600
    d, dn = (np.hypot(e["X"] - x, e["Y"] - y) * px for x, y in (spot(H, PULSAR, (2, 3)), spot(H, NEIGHBOR, (2, 3))))
    off = 60 * np.hypot((PULSAR[0] - H["RA_PNT"]) * 0.898, PULSAR[1] - H["DEC_PNT"])
    n = int((d < 20).sum())
    ring += int(((d >= 20) & (d < 47)).sum())
    near, wide = near + int((dn < 20).sum()), wide + int((dn < 47).sum())
    want = rate * 0.75 * (1 - 0.0025 * off**2) * H["EXPOSURE"]
    rows.append((H["DATE-OBS"][:10], H["OBS_ID"], round(H["EXPOSURE"]), round(off, 1), n, int((dn < 20).sum()), round(want, 1), round(most(n) / want, 3)))
rows.sort()
with open(f"{HERE}/swift.csv", "w") as f:
    f.write("date,recording,seconds,arcmin_from_the_middle,photons,photons_of_the_neighbor,expected_at_june_2025_light,at_most_of_june_2025\n")
    f.write("".join(",".join(map(str, r)) + "\n" for r in rows))
n, want = sum(r[4] for r in rows), sum(r[6] for r in rows)
print(f"  {len(rows)} visits, {sum(r[2] for r in rows)} s, photons {n}, expected {want:.0f}, so at most {most(n) / want:.3f} of June 2025's light")
print(f"  sky from the ring of 20 to 47 arcseconds: {ring * 400 / (47**2 - 400):.1f} photons")
print(f"  dates below 30 in 100: {sum(r[7] < 0.3 for r in rows)}, below a third: {sum(r[7] < 1 / 3 for r in rows)}")
print(f"  neighbor eRASSt J1003-2607: {near} photons within 20 arcseconds, {wide} within 47, seen (3 photons or more) on {sum(r[5] >= 3 for r in rows)} dates")

# ROSAT, PSPC B, channels 50 to 200 (about 0.5 to 2 keV), circle of 30 arcseconds
r = fits.getdata(f"{DATA}/pspcb_gain2_256.rsp", 1)
E, step = (r["ENERG_LO"] + r["ENERG_HI"]) / 2, r["ENERG_HI"] - r["ENERG_LO"]
M = np.zeros((len(E), 257))
for i, q in enumerate(r):
    p = 0
    for first, many in zip(np.atleast_1d(q["F_CHAN"])[: q["N_GRP"]], np.atleast_1d(q["N_CHAN"])[: q["N_GRP"]]):
        M[i, first : first + many] = q["MATRIX"][p : p + many]
        p += many
rate = (photons_in(E) * step * M[:, 50:201].sum(1)).sum()
print(f"ROSAT: {1000 * rate:.1f} photons in 1,000 s, {1000 * rate * 0.9:.1f} of them within 30 arcseconds")
for gas in (1e21, 3e21, 1e22):
    cut = np.exp(-gas * 2.2e-22 * E**-2.6)
    print(f"  with {gas:.0e} more hydrogen atoms per cm2 in front: {(photons_in(E) * cut * step * M[:, 50:201].sum(1)).sum() / rate:.2f} of that")
out, seen, hope = [], 0, 0
for f in sorted(glob.glob(f"{DATA}/rosat/*_bas.fits")):
    h = fits.open(f)
    H, e, good, top = h["STDEVT"].header, h["STDEVT"].data, h["STDGTI"].data, h[0].header
    e = e[(e["PI"] >= 50) & (e["PI"] <= 200)]
    x, y = spot(H, PULSAR, (1, 2))
    d = np.hypot(e["X"] - x, e["Y"] - y) / 2
    dn = np.hypot(*(e[c] - v for c, v in zip("XY", spot(H, NEIGHBOR, (1, 2))))) / 2
    beside = np.median([(np.hypot(e["X"] - x - 2 * q * np.cos(w), e["Y"] - y - 2 * q * np.sin(w)) < 60).sum() for q in (65, 95, 125) for w in np.arange(0, 2 * np.pi, np.pi / 6)])
    live = top["LIVETIME"] / top["ONTIME"]
    zero = top["MJDREFI"] + top["MJDREFF"]
    days = {}
    for a, b in zip(good["START"], good["STOP"]):
        k = Time(zero + a / 86400, format="mjd").iso[:10]
        t, n = days.get(k, (0, 0))
        days[k] = (t + (b - a) * live, n + int(((e["TIME"] >= a) & (e["TIME"] <= b) & (d < 30)).sum()))
    n, want = int((d < 30).sum()), rate * 0.9 * top["LIVETIME"]
    seen, hope = seen + n, hope + want
    print(f"  {os.path.basename(f)[:10]}: photons {n}, 36 circles beside it {beside:.0f} (middle value), expected {want:.0f}, at most {most(n) / want:.3f}, neighbor {(dn < 30).sum()}")
    out += [(k, os.path.basename(f)[2:8], round(t), n, round(rate * 0.9 * t, 1), round(most(n) / (rate * 0.9 * t), 3)) for k, (t, n) in days.items()]
print(f"  together: photons {seen}, expected {hope:.0f}, at most {most(seen) / hope:.3f}")
with open(f"{HERE}/rosat.csv", "w") as f:
    f.write("day,recording,seconds,photons,expected_at_june_2025_light,at_most_of_june_2025\n" + "".join(",".join(map(str, r)) + "\n" for r in out))
