"""Is there light along the computed trails on other scans of the photographs, made by another institute (Digitized Sky Survey)? python3 pixels.py 3000 600 draws that many sightings at random: 3,000 on photographs of
Siding Spring and the second Palomar survey (DSS2, pictures from the CDS in Strasbourg) and 600 of the first Palomar survey (DSS1, from NASA's SkyView); there is no such scan of the photographs of ESO. Only trails within
2.2 degrees of the centre in both directions are drawn: nearer to the edge the pictures often come from the neighbouring photograph. Needs the files of fetch.py, search.py and tables.py. Writes pixels.csv: signal =
brightness along the trail above that of the lines beside it, in units of their scatter; signal_beside = the same for a line 14 arcsec beside; same_photograph = has the plate that the Space Telescope Science
Institute lists for the field the same number as the one in the archive?; trail_from, trail_to = beginning and end of the trail as measured in the picture, in minutes from the middle of the exposure (only
trails of 20 to 75 arcsec of asteroids brighter than V = 17.7 that stand out clearly). late.csv: the photographs whose listed middle is
more than 10 minutes off. There the light of all trails together (up to 40, those of the brightest asteroids) is added up, minute by minute along their computed paths: light_from, light_to = when it begins and
ends, in minutes from our middle. python3 pixels.py without numbers writes late.csv only."""
import csv, re, sys
from concurrent.futures import ThreadPoolExecutor
from scipy.ndimage import map_coordinates
from tables import *
HIPS = {1: "blue", 6: "blue", 2: "red", 7: "red", 3: "NIR", 8: "NIR"}; REGION = {1: ("S",), 2: ("XS", "ER"), 3: ("IS",), 6: ("XJ",), 7: ("XP",), 8: ("XI",)}; PIX, SIZE = .7, 180; OFF = np.arange(-24, 25.)


def picture(survey, ra, de):
    if survey in FIRST_PALOMAR: u = "https://skyview.gsfc.nasa.gov/current/cgi/runquery.pl?" + urllib.parse.urlencode(dict(Survey="DSS1 Red", Position="%.6f,%.6f" % (ra, de), Coordinates="J2000", Return="FITS", Size="%.6f" % (SIZE * PIX / 3600), Pixels=SIZE, Projection="Tan", Sampler="LI"))
    else: u = "https://alasky.cds.unistra.fr/hips-image-services/hips2fits?" + urllib.parse.urlencode(dict(hips="CDS/P/DSS2/" + HIPS[survey], width=SIZE, height=SIZE, fov=SIZE * PIX / 3600, projection="TAN", coordsys="icrs", ra="%.6f" % ra, dec="%.6f" % de, format="fits"))
    for k in range(6):
        try:
            b = urllib.request.urlopen(u, timeout=90).read(); h = b[:57600].decode("latin1"); e = h.index("END" + " " * 77); break
        except (OSError, ValueError): time.sleep(3 * (k + 1))
    c = {h[i:i + 8].strip(): h[i + 10:i + 30].strip() for i in range(0, e, 80)}; w, d, bits = int(c["NAXIS1"]), int(c["NAXIS2"]), int(c["BITPIX"])
    return np.frombuffer(b[(e // 2880 + 1) * 2880:][:w * d * abs(bits) // 8], {-32: ">f4", -64: ">f8", 16: ">i2", 32: ">i4"}[bits]).reshape(d, w).astype(float)


def ends(on, beside, s, clear=12):
    """beginning and end of the trail: the stretch of the path that stands out most from the rest of it. None if it isn't clear"""
    P = on - beside; n = len(s); c = np.concatenate([[0], np.cumsum(P)]); i, j = np.triu_indices(n + 1, 8); w = j - i; keep = n - w >= 8; i, j, w = i[keep], j[keep], w[keep]; a = (c[j] - c[i]) / w; r = (c[-1] - c[j] + c[i]) / (n - w); g = (a - r) * np.sqrt(w * (n - w) / n); b = g.argmax()
    k = np.arange(n); scatter = np.where((k >= i[b]) & (k < j[b]), P - a[b], P - r[b]).std(); h = (s[1] - s[0]) / 2; return (s[i[b]] - h, s[j[b] - 1] + h) if g[b] > clear * scatter else None


def look(j, p, A, M):
    """mean brightness along the computed trail and along lines beside it, 1 arcsec apart; beginning and end of a bright trail, minutes from the middle of the exposure"""
    q = A["plate"][j]; t, mx, my = M[q, 0] / 60, A["mx"][j], A["my"][j]; de = A["de"][j] + my * t / 3600; im = picture(p.survey[q], (A["ra"][j] + mx * t / 3600 / np.cos(np.radians(A["de"][j]))) % 360, de)
    if not np.isfinite(im).all(): return None
    im = np.clip(im, *np.percentile(im, [1, 99])); v = np.hypot(mx, my); x, y, c = mx / v, my / v, (SIZE - 1) / 2; L = v * p.exp[q] / 120; at = lambda s, o: map_coordinates(im, [c + (s * y + o * x) / PIX, c - (s * x - o * y) / PIX], order=1, mode="nearest"); s = np.arange(-L, L + .1, .7); F = [at(s, o).mean() for o in OFF]
    if A["V"][j] > 17.7 or not 10 < L < 37.5: return F, None
    s = np.arange(-min(L + 25, 61), min(L + 25, 61), .7); e = ends(np.mean([at(s, o) for o in (-1, 0, 1)], 0), np.mean([at(s, o) for o in (-9, -8, -7, 7, 8, 9)], 0), s); return F, e and (e[0] / v * 60, e[1] / v * 60)


def together(z, J, p, A, M):
    """light of all trails J of photograph z, minute by minute from 100 minutes before our middle to 100 minutes after it: median over the trails, each in units of the scatter beside it"""
    s = np.arange(-100, 101.)
    def one(j):
        t, mx, my = M[z, 0] / 60, A["mx"][j], A["my"][j]; de = A["de"][j] + my * t / 3600; im = picture(p.survey[z], (A["ra"][j] + mx * t / 3600 / np.cos(np.radians(A["de"][j]))) % 360, de); im = np.clip(im, *np.percentile(im, [1, 98])); v = np.hypot(mx, my); x, y, c = mx / v, my / v, (SIZE - 1) / 2
        at = lambda o: map_coordinates(im, [c + (s * v / 60 * y + o * x) / PIX, c - (s * v / 60 * x - o * y) / PIX], order=1, mode="constant", cval=np.nan); b = np.array([at(o) for o in (-12, -10, -8, -6, 6, 8, 10, 12)]); m = np.nanmedian(b, 0); return (np.mean([at(o) for o in (-1, 0, 1)], 0) - m) / (1.4826 * np.nanmedian(abs(b - m)) + 1e-9)
    with ThreadPoolExecutor(6) as ex: return s, np.nan_to_num(np.nanmedian(np.clip(list(ex.map(one, J)), -5, 20), 0))


def signal(F, at=0.): side = F[:, (abs(OFF - at) >= 6) & ((at == 0) | (abs(OFF) >= 5))]; m = np.median(side, 1); return (F[:, abs(OFF - at) <= 1].mean(1) - m) / (1.4826 * np.median(abs(side - m[:, None]), 1) + 1e-9)


def scanned(p):
    """is the photograph itself among those of the Digitized Sky Survey? By the numbers of the plates: yes, no, or ? if its list has none"""
    digits = lambda s: re.sub(r"\D", "", str(s)).lstrip("0"); lab = collections.defaultdict(set)
    for r in csv.DictReader(open(path("SurveyPlateListLatest.csv"), encoding="latin1")):
        if m := re.match(r"(S|XS|ER|IS|XJ|XP|XI)(\d+)$", r["Region"]): lab[m.group(1), int(m.group(2))].add(digits(r["plateLabel"]))
        if r["Survey"] == "POSSI-E": lab["E", digits(r["plateLabel"])].add(digits(r["plateLabel"]))
    out = []
    for i in range(len(p.id)): s = lab["E", digits(p.number[i])] if p.survey[i] in FIRST_PALOMAR else set().union(*(lab[g, int(p.field[i])] for g in REGION.get(p.survey[i], ()))); out.append("no" if int(p.id[i]) in BLUE else "?" if not s else "yes" if digits(p.number[i]) in s else "no")
    return out


def draw(p, o, A, M, scan, numbers):
    """the random test: pixels.csv"""
    k = np.load(wpath("sure.npz"))["k"]; q = A["plate"][k]; x, y = tangent(A["ra"][k], A["de"][k], p.ra[q], p.de[q]); mid = (abs(x) < 7920) & (abs(y) < 7920); rng = np.random.default_rng(3); k = np.concatenate([np.sort(rng.choice(k[mid & np.isin(p.survey[q], s)], int(n), replace=False)) for s, n in zip((list(HIPS), FIRST_PALOMAR), numbers)])
    with ThreadPoolExecutor(6) as ex: F = list(ex.map(lambda j: look(j, p, A, M), k))
    k = k[[f is not None for f in F]]; E = [f[1] for f in F if f]; F = np.array([f[0] for f in F if f]); q = A["plate"][k]; same = [scan[i] for i in q]; row = o.row(A["ast"][k])
    write("pixels.csv", [dict(scan="DSS1" if p.survey[q[i]] in FIRST_PALOMAR else "DSS2", asteroid=int(A["ast"][k[i]]), plate_id=int(p.id[q[i]]), V="%.1f" % A["V"][k[i]], same_photograph=same[i], signal="%.1f" % a, signal_beside="%.1f" % b, trail_from="%+.1f" % E[i][0] if E[i] else "", trail_to="%+.1f" % E[i][1] if E[i] else "") for i, (a, b) in enumerate(zip(signal(F), signal(F, 14.)))])
    first = np.isin(p.survey[q], FIRST_PALOMAR); D = np.array([sum(e) / 2 for e in E if e]); print(len(D), "bright trails measured in the picture: their middle lies %.1f minutes (half of them), %.1f minutes (9 of 10) from the middle of the exposure" % tuple(np.percentile(abs(D), [50, 90])))
    for d, s in ((d, s) for d in (0, 1) for s in ("yes", "no", "?")): u = (np.array(same) == s) & (first == d); print("DSS1," if d else "DSS2,", "same photograph:", s, u.sum(), "trails, light along", (signal(F)[u] > 3).sum(), "of them, and beside", [int((signal(F, c)[u] > 3).sum()) for c in (-18., -14., -10., 10., 14., 18.)])


def late(p, A, M, scan):
    """photographs whose listed middle is more than 10 minutes off: late.csv"""
    z0 = np.load(wpath("sure.npz")); k, q = z0["k"], A["plate"][z0["k"]]; fast = np.hypot(A["mx"][k], A["my"][k]) > 12; after = (p.mjd - p.listed) * 1440 + M[:, 0]; W = []
    for z in np.where(z0["wrong"])[0]:
        J = sorted(k[fast & (q == z)], key=lambda j: A["V"][j])[:40] if scan[z] == "yes" else []; s, m = together(z, J, p, A, M) if len(J) > 1 else (0, None); e = m is not None and ends(m, 0, s, 7)
        W.append(dict(plate_id=int(p.id[z]), survey=NAME[p.survey[z]], plate=p.number[z], middle_UT=iso(p.mjd[z] + 2400000.5 + M[z, 0] / 1440), middle_error_min="%.1f" % M[z, 3], minutes_after_list="%+.1f" % after[z], exposure_min=p.exp[z], trails=len(J), light_from="%+.0f" % e[0] if e else "", light_to="%+.0f" % e[1] if e else ""))
    write("late.csv", W)


if __name__ == "__main__":
    p, o, A, H, M, U = load(); scan = scanned(p); late(p, A, M, scan)
    if sys.argv[1:]: draw(p, o, A, M, scan, sys.argv[1:])
