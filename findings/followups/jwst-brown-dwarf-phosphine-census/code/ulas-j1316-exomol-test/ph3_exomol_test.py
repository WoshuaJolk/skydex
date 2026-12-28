"""Phosphine follow-up of ULAS J1316+0755 with ExoMol opacities (numpy only).
Downloads public JWST GO 4668/2124/4084/4539/5814 x1d spectra (MAST) and small
byte-range slices of ExoMolOP cross-sections, then writes results.csv.
Run: python3 ph3_exomol_test.py [work_dir]"""
import csv, os, re, struct, sys, urllib.parse, urllib.request
import numpy as np

WORK = sys.argv[1] if len(sys.argv) > 1 else "ph3_work"
OUT = os.path.join(WORK, "results.csv")
os.makedirs(WORK, exist_ok=True)
S = "-s000000001_nirspec_f290lp-g395h-"
A = "s200a1-s200a2-allslits_x1d.fits"
# name: (file, Teff K, velocity km/s). J1316 and Wolf 1130C velocities: arXiv:2609.28746.
# Others: cross-correlation at 4.40-4.54 um, tied to those two objects.
OBJ = {
    "J1316+0755": ("jw04668-o109_t039" + S + A, 765, 24.8),
    "Wolf 1130C": ("jw04668-o052_t022" + S + A, 621, -37.8),
    "J0415-0935": ("jw02124-o059_t059" + S + "s200a1-subs200a1_x1d.fits", 677, 28.5),
    "J0049+2151": ("jw04084-o004_t004" + S + "s200a2-allslits_x1d.fits", 675, -1.5),
    "J0325+0831": ("jw04084-o002_t002" + S + "s200a2-allslits_x1d.fits", 880, -31.5),
    "J2255-3118": ("jw04539-o002_t001" + S + "s200a1_x1d.fits", 750, -51.5),
    "J1237+6526": ("jw05814-o003_t002" + S + "s200a1_x1d.fits", 940, -31.5),
    "J1019+6529": ("jw05814-o004_t003" + S + "s200a1_x1d.fits", 1000, -1.5),
    "J1711+3500": ("jw02124-o007_t007" + S + "s200a1-subs200a1_x1d.fits", 750, -71.5),
    "J1553+6933": ("jw04668-o032_t015" + S + A, 960, -201.5),
    "HD 126053B": ("jw04668-o112_t042" + S + A, 815, -51.5),
    "GJ 576B": ("jw04668-o040_t018" + S + A, 1050, -101.5),
    "J1416+1348B": ("jw04668-o043_t019" + S + A, 880, -71.5),
    "J0836-1859": ("jw04668-o106_t040" + S + A, 750, 8.5),
    "J0414-5854": ("jw04668-o072_t043" + S + A, 1000, 128.5),
}
EXPOSURES = ["03102_00001", "03102_00002", "03104_00001", "03104_00002"]
DB = "https://www.exomol.com/db/"
END = "R15000_0.3-50mu.xsec.TauREx.h5"
XSEC = {
    "PH3": "PH3/31P-1H3/SAlTY/31P-1H3__SAlTY." + END,
    "CO2": "CO2/12C-16O2/UCL-4000/12C-16O2__UCL-4000." + END,
    "CO": "CO/12C-16O/Li2015/12C-16O__Li2015." + END,
    "CH4": "CH4/12C-1H4/YT34to10/12C-1H4__YT34to10." + END,
    "H2O": "H2O/1H2-16O/POKAZATEL/1H2-16O__POKAZATEL__" + END,
    "NH3": "NH3/14N-1H3/CoYuTe/14N-1H3__CoYuTe." + END,
}
REF = dict(PH3=1e-7, CO2=1e-8, CO=1e-6, CH4=1e-3, H2O=1e-3, NH3=1e-5)
NCOL = 3e6 / (2.3 * 1.6726e-24 * 1e5)  # 3 bar, mu 2.3, log g 5
C = 299792.458


def spectrum(name):
    path = os.path.join(WORK, name)
    if not os.path.exists(path):
        url = "https://mast.stsci.edu/api/v0.1/Download/file?" + urllib.parse.urlencode({"uri": "mast:JWST/product/" + name})
        data = urllib.request.urlopen(url, timeout=120).read()
        with open(path, "wb") as fh:
            fh.write(data)
    b, o, best = open(path, "rb").read(), 0, None
    types = {"D": ">f8", "E": ">f4", "J": ">i4", "I": ">i2", "K": ">i8", "B": "u1", "L": "S1"}
    while o < len(b):
        h, end = {}, False
        while not end:
            blk = b[o:o + 2880].decode("latin1"); o += 2880
            for i in range(0, 2880, 80):
                c = blk[i:i + 80]
                if c[:8].strip() == "END":
                    end = True; break
                if c[8] == "=":
                    v = c[10:]
                    h[c[:8].strip()] = v.split("'")[1].strip() if v.lstrip().startswith("'") else v.split("/")[0].strip()
        size = 0
        if int(h["NAXIS"]):
            size = abs(int(h["BITPIX"])) // 8
            for k in range(int(h["NAXIS"])):
                size *= int(h["NAXIS%d" % (k + 1)])
            size += int(h.get("PCOUNT", 0))
        if h.get("EXTNAME") == "EXTRACT1D":
            dt = []
            for k in range(1, int(h["TFIELDS"]) + 1):
                r, c = re.match(r"(\d*)([A-Z])", h["TFORM%d" % k]).groups(); r = int(r or 1)
                n = h["TTYPE%d" % k]
                dt.append((n, "S%d" % r) if c == "A" else ((n, types[c]) if r == 1 else (n, types[c], (r,))))
            d = np.frombuffer(b, np.dtype(dt), int(h["NAXIS2"]), o)
            w, f, s = [d[c].astype(float) for c in ("WAVELENGTH", "FLUX", "FLUX_ERROR")]
            m = (w >= 4.10) & (w <= 4.40) & np.isfinite(f) & np.isfinite(s) & (s > 0)
            sn = np.median(f[m] / s[m]) if m.sum() > 50 else -1
            m &= f > 0
            if best is None or sn > best[0]:
                i = np.argsort(w[m]); best = (sn, w[m][i], f[m][i], s[m][i])
        o += (size + 2879) // 2880 * 2880
    return best[1:]


def part(url, a, n):
    q = urllib.request.Request(url, headers={"Range": "bytes=%d-%d" % (a, a + n - 1)})
    r = urllib.request.urlopen(q, timeout=60)
    if r.status != 206:
        raise RuntimeError("server ignored the byte range")
    return r.read()


def load(mol):
    u, loc = DB + XSEC[mol], {}
    hd = part(u, 0, 9500)
    for i in range(len(hd) - 18):
        if hd[i] == 3 and hd[i + 1] == 1:
            ad, sz = struct.unpack("<QQ", hd[i + 2:i + 18])
            if sz in (176, 216, 613952, 364687488):
                loc[sz] = ad
    p, t, wn = [np.frombuffer(part(u, loc[z], z), "<f8") for z in (176, 216, 613952)]
    i0, i1 = np.searchsorted(wn, [1e4 / 4.62, 1e4 / 3.85]); ip = np.searchsorted(p, 3.0) - 1
    it = np.where((t >= 500) & (t <= 1600))[0]
    x = np.array([[np.frombuffer(part(u, loc[364687488] + 8 * ((a * 27 + j) * 76744 + i0), 8 * (i1 - i0)), "<f8") for j in it] for a in (ip, ip + 1)])
    f = np.log(3 / p[ip]) / np.log(p[ip + 1] / p[ip]); x = np.log(np.maximum(x, 1e-60))
    return t[it], wn[i0:i1], (1 - f) * x[0] + f * x[1]


def tau(mol, temp):
    t, wn, x = XS[mol]
    j = np.clip(np.searchsorted(t, temp) - 1, 0, len(t) - 2); f = (temp - t[j]) / (t[j + 1] - t[j])
    return 1e4 / wn[::-1], REF[mol] * NCOL * np.exp((1 - f) * x[j] + f * x[j + 1])[::-1]


def conv(lf, y, lo, shift=0.0):
    sg = 2.2 * np.gradient(lo) / 2.3548
    w = np.exp(-0.5 * (((lo - shift)[:, None] - lf) / sg[:, None]) ** 2) * np.gradient(lf)
    return (w * y).sum(1) / w.sum(1)


class Model:
    def __init__(self, spec, teff, vel, order, flexible=False):
        self.l, self.f, self.s = spec; self.z = 1 + vel / C
        temp = float(np.clip(1.2 * teff, 500, 1500))
        self.fine = tau("PH3", temp); self.ph3 = self.at()
        x = 2 * (self.l - 4.1) / 0.3 - 1
        cols = [np.polynomial.legendre.legval(x, np.eye(order + 1)[k]) for k in range(order + 1)]
        for mol in ("CO2", "CO", "CH4", "H2O", "NH3"):
            for tt in ((600.0, 900.0, 1300.0) if flexible else (temp,)):
                lf, y = tau(mol, tt); cols.append(-conv(lf * self.z, y, self.l))
        self.base = np.stack(cols, 1)

    def at(self, shift=0.0, dv=0.0):
        return conv(self.fine[0] * self.z * (1 + dv / C), self.fine[1], self.l, shift)

    def fit(self, ph3=None, split=False):
        t = self.ph3 if ph3 is None else ph3
        q = (self.l > 4.290 * self.z) & (self.l < 4.315 * self.z)
        last = [np.where(q, t, 0), np.where(q, 0, t)] if split else [t]
        a = np.hstack([self.base] + [-v[:, None] for v in last]); y = np.log(self.f); w = self.f / self.s
        ok = np.ones(len(y), bool)
        for _ in range(3):
            sc = np.abs(a[ok] * w[ok, None]).max(0)
            co = np.linalg.lstsq(a[ok] * w[ok, None] / sc, y[ok] * w[ok], rcond=None)[0] / sc
            r = (y - a @ co) * w; ok = abs(r) < 5 * r[ok].std()
        g = a[ok] * w[ok, None] / sc; chi = (r[ok] ** 2).sum() / (ok.sum() - a.shape[1])
        e = np.sqrt(np.diag(np.linalg.pinv(g.T @ g)) * max(1, chi)) / sc
        self.r = r
        return co[-len(last):], e[-len(last):], chi

    def null(self):
        d = np.arange(0.06, 0.2001, 0.02)
        a = np.array([self.fit(self.at(shift=v))[0][0] for v in np.r_[-d, d]])
        return np.median(a), 1.4826 * np.median(abs(a - np.median(a)))

    def best_velocity(self):
        v = np.arange(-400, 401, 10.0); c = []
        for x in v:
            self.fit(self.at(dv=x)); c.append((np.clip(abs(self.r), 0, 8) ** 2).sum())
        return v[int(np.argmin(c))]


def row(label, spec, teff, vel, order, flexible=False, full=False):
    m = Model(spec, teff, vel, order, flexible); a, e, chi = m.fit(); sa, se, _ = m.fit(split=True)
    r = dict(object=label, teff_K=teff, poly_order=order, model="flexible" if flexible else "simple",
             a_ph3=round(a[0], 3), err=round(e[0], 3), chi2nu=round(chi, 1), main=round(sa[0], 3), main_err=round(se[0], 3),
             rest=round(sa[1], 3), rest_err=round(se[1], 3), z_shift="", vel_offset_kms="")
    if full:
        md, mad = m.null(); r["z_shift"] = round((a[0] - md) / mad, 2); r["vel_offset_kms"] = m.best_velocity()
    return r


XS = {m: load(m) for m in XSEC}
rows = []
spec = {k: spectrum(v[0]) for k, v in OBJ.items()}
j, w = spec["J1316+0755"], spec["Wolf 1130C"]
rows.append(row("J1316+0755 (survey settings)", j, 940, 0, 4, full=True))
rows.append(row("Wolf 1130C (survey settings)", w, 621, 0, 4, full=True))
for flexible in (False, True):
    for order in (4, 8, 12):
        for teff in (606, 765, 940):
            rows.append(row("J1316+0755", j, teff, 24.8, order, flexible, True))
        rows.append(row("Wolf 1130C", w, 621, -37.8, order, flexible, True))
for e in EXPOSURES:
    n, x = e.split("_")
    rows.append(row("J1316+0755 exposure " + e, spectrum("jw04668109001_%s_%s_nrs2_x1d.fits" % (n, x)), 765, 24.8, 4))
for k, (_, teff, vel) in OBJ.items():
    if k not in ("J1316+0755", "Wolf 1130C"):
        for flexible in (False, True):
            rows.append(row(k, spec[k], teff, vel, 4, flexible))
with open(OUT, "w", newline="") as fh:
    c = csv.DictWriter(fh, rows[0].keys(), lineterminator="\n"); c.writeheader(); c.writerows(rows)
print(open(OUT).read())
