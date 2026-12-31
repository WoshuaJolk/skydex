"""Checks for the X-ray source at the centre of NGC 1916. Standard Python only, about a second.

1. Is the source real?      counts in each XMM-Newton visit against the background
2. Is it in the centre?     distance from the cluster centre against the position error
3. Is it there by chance?   number of sources that bright, from two counts
4. How bright is it?        luminosity at the distance of the Large Magellanic Cloud

Input: xmm_sources_within_12_arcmin.csv (4XMM-DR13 through VizieR, table IX/69).
The counts are our own measurements in the public event lists (15 arcsec circle, 0.5-10 keV).
"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = (79.656329, -69.407296)       # XMM-Newton position after alignment to three Gaia stars and a quasar
CEN = (79.65669, -69.40710)         # cluster centre, Balakina et al. 2026
SIGMA, R90 = 1.18, 1.79             # position error, arcsec
FLUX, E_FLUX = 1.54e-14, 0.18e-14   # stacked catalogue flux, 0.2-12 keV, erg/cm2/s
KPC = 49.6                          # Pietrzynski et al. 2019
VISITS = [("0204770101", "2004-01-17", 149, 60.7), ("0311591201", "2006-07-18", 106, 62.9),
          ("0701990101", "2013-01-22", 91, 51.3), ("0729560301", "2014-01-22", 14, 8.2)]


def sep(a, b):
    return 3600 * math.hypot((a[0] - b[0]) * math.cos(math.radians(b[1])), a[1] - b[1])


def excess(n, b):
    """Significance in sigma of n counts over an expected background b."""
    return math.copysign(math.sqrt(2 * (n * math.log(n / b) - (n - b))), n - b)


print("1. COUNTS IN EACH VISIT")
for obs, day, n, b in VISITS:
    print(f"   {obs} {day}: {n} counts, {b} expected from the background, net {n-b:5.1f}, "
          f"{excess(n, b):4.1f} sigma, or {(n-b)/math.sqrt(n):3.1f} with the source's own noise")

d = sep(SRC, CEN)
print(f"2. POSITION: {d:.2f} arcsec from the cluster centre, {d/SIGMA:.2f} of the 1-sigma error")

print("3. CHANCE")
rows = [(sep((float(r["ra_deg"]), float(r["dec_deg"])), CEN) / 60, float(r["flux_0.2_12_keV_cgs"]), r["name"])
        for r in csv.DictReader(open(os.path.join(HERE, "xmm_sources_within_12_arcmin.csv")))]
other = [r for r in rows if r[0] * 60 > 15 and r[1] >= FLUX and r[0] <= 12]
area = math.pi * 12 ** 2 / 3600
for label, dens in (("2004 visit (39 sources in 0.122 square degrees)", 39 / 0.1222),
                    (f"catalogue ({len(other)} sources within 12 arcmin)", len(other) / area)):
    p = dens * math.pi * (R90 / 3600) ** 2
    many = ", ".join(f"{100*(1-(1-p)**k):.1f}% for {k}" for k in (15, 50, 200))
    print(f"   {label}: {dens:.0f} per square degree, {p:.1e} for one cluster; {many} clusters")

L = 4 * math.pi * (KPC * 3.0857e21) ** 2
print(f"4. LUMINOSITY: {L*FLUX/1e33:.1f} +/- {L*E_FLUX/1e33:.1f} x 10^33 erg/s, 0.2-12 keV, not corrected for absorption")
