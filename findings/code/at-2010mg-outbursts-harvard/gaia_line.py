# Compares the emission lines in Gaia DR4's low-resolution spectra of AT 2010mg with hydrogen-rich cataclysmic variables and helium stars.
# Needs numpy and scipy. Downloads the spectra from ESA (about a minute). Each spectrum is the median of all usable visits, and is fitted with a
# polynomial plus bumps that cannot be negative, for three widths and several polynomials. The spread between these fits shows how much the result depends on the method.
# Red half: hydrogen 656.4 nm against helium 667.8, 706.5, 728.1. Blue half: ionised helium 468.6 nm, beside hydrogen and other helium lines.
import csv, io, time, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from scipy.optimize import nnls
csv.field_size_limit(10**9)
# wavelength (nm) and sample number, every 5 nm, from the DR4 dispersion table in ESA's GaiaXPy
BP = [(400, 35.07), (405, 34.29), (410, 33.54), (415, 32.81), (420, 32.12), (425, 31.45), (430, 30.8), (435, 30.17), (440, 29.57), (445, 28.99), (450, 28.42), (455, 27.88), (460, 27.35), (465, 26.83), (470, 26.34), (475, 25.86), (480, 25.39), (485, 24.93), (490, 24.49), (495, 24.07), (500, 23.65), (505, 23.25), (510, 22.85), (515, 22.47), (520, 22.1), (525, 21.74), (530, 21.38), (535, 21.04), (540, 20.7), (545, 20.38), (550, 20.06), (555, 19.75), (560, 19.45), (565, 19.15), (570, 18.86), (575, 18.58), (580, 18.3), (585, 18.03), (590, 17.77), (595, 17.51), (600, 17.26), (605, 17.01), (610, 16.77), (615, 16.53), (620, 16.3), (625, 16.08)]
RP = [(615, 9.58), (620, 10.38), (625, 11.16), (630, 11.93), (635, 12.69), (640, 13.43), (645, 14.16), (650, 14.87), (655, 15.58), (660, 16.27), (665, 16.95), (670, 17.62), (675, 18.28), (680, 18.92), (685, 19.56), (690, 20.18), (695, 20.8), (700, 21.41), (705, 22.0), (710, 22.59), (715, 23.17), (720, 23.74), (725, 24.3), (730, 24.85), (735, 25.39), (740, 25.93), (745, 26.46), (750, 26.98), (755, 27.5), (760, 28.01), (765, 28.51), (770, 29.0), (775, 29.49), (780, 29.98), (785, 30.45)]
STARS = [("AT 2010mg", 517539710877791488), ("hydrogen-rich", 1809844934461976832), ("hydrogen-rich", 2208124536065383424), ("hydrogen-rich", 2754909740118313344),
         ("hydrogen-rich", 1593140224924964864), ("hydrogen-rich", 1558322303741820928), ("hydrogen-rich", 6916720061963174016),
         ("helium, GP Com", 3938156295111047680), ("helium, SDSS J1208+3550", 4029844634175275136), ("ionised helium, ES Cet", 2462596293177188480)]
place = lambda table, x: np.interp(x, *zip(*table))
numbers = lambda s: np.array([float(v) if v.strip() not in ("", "null") else np.nan for v in s.strip("()").split(",")])
grid = np.arange(2, 60, .5)
def visits(source):
    q = urllib.parse.urlencode({"RETRIEVAL_TYPE": "EPOCH_SPECTRUM_XP", "ID": source, "RELEASE": "Gaia DR4", "DATA_STRUCTURE": "DATAMODEL_GAIA", "FORMAT": "csv", "USE_ZIP_ALWAYS": "true", "VALID_DATA": "false"}).encode()
    for attempt in range(6):
        try: z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen("https://gea.esac.esa.int/data-server/data", q, timeout=60).read())); break
        except Exception:
            if attempt == 5: raise
            time.sleep(5)
    return list(csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode())))
def median(rows, band):
    out = []
    for r in rows:
        if not r[band + "_pseudo_wavelength"]: continue
        u, f = numbers(r[band + "_pseudo_wavelength"]), numbers(r[band + "_flux"]); order = np.argsort(u); u, f = u[order], f[order]; good = np.isfinite(u * f)
        if good.sum() >= 20: f = np.interp(grid, u[good], f[good]); out.append(f / f.mean())
    return np.median(out, 0), np.std(out, 0) * 1.25 / np.sqrt(len(out)), len(out)
def heights(spec, error, table, lines, lo, hi, degrees):
    a, b = sorted((place(table, lo), place(table, hi))); use = (grid >= a) & (grid <= b); x = (grid - (a + b) / 2) / ((b - a) / 2); out = []
    for width in (1.1, 1.35, 1.6):
        for d in degrees:
            powers = [x ** p for p in range(d + 1)]; bumps = [np.exp(-.5 * ((grid - place(table, l)) / width) ** 2) for l in lines]
            M = np.stack(powers + [-p for p in powers] + bumps, 1)[use] / error[use, None]; k, miss = nnls(M, spec[use] / error[use]); out.append(list(k[-len(lines):]) + [miss])
    return np.array(out)
with ThreadPoolExecutor(5) as pool: spectra = list(pool.map(lambda s: visits(s[1]), STARS))
for (name, source), rows in zip(STARS, spectra):
    spec, error, n = median(rows, "rp"); red = heights(spec, error, RP, (656.4, 667.8, 706.5, 728.1), 625, 770, (1, 2, 3))
    share = red[:, 1] / (red[:, 0] + red[:, 1] + 1e-9)
    second = red[:, 2] / (red[:, 0] + red[:, 1] + 1e-9)
    spec, error, _ = median(rows, "bp"); blue = heights(spec, error, BP, (434., 468.6, 486.1, 501.6, 587.6), 415, 610, (2, 3)); best = blue[blue[:, -1].argmin()]
    print("%-24s %3d visits | helium's share of the red line %.2f to %.2f | helium at 706 nm against the red line %.2f to %.2f | ionised helium at 469 nm, height %.2f" % (name, n, share.min(), share.max(), second.min(), second.max(), best[1]))
