"""Secondary eclipse and odd-even test for selected TOIs in all public TESS SPOC 2-minute sectors (up to the 14 most recent).
Each orbit is measured separately against a straight line through its own surroundings; no other detrending.
Errors come from the orbit-to-orbit scatter. The claimed secondary depth is also injected and recovered. Raw data stay in memory."""
import csv, io, json, sys, urllib.parse, urllib.request
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from astropy.io import fits
# TOI: TIC, period (d), window (d), published secondary depth (ppm), published secondary and odd-even significance
S = {"4230.01": (128127712, 1.940274, .09, 1760., 5.65, .89), "4162.01": (420114036, 4.374552, .20, 0., 4.14, .10),
     "3072.01": (451084885, 2.982769, .17, 1661.1, 3.82, 1.01), "4387.01": (33350443, 3.562011, .22, 255., 3.65, .72), "4271.01": (146842334, 4.501734, .20, 392., 3.2, 3.85),
     "4289.01": (278540265, 2.975727, .19, 2238., 18.11, 3.46), "3068.01": (458995583, 1.595919, .08, 4077.5, 7.77, .72)}
get = lambda u: urllib.request.urlopen(u, timeout=60).read()
def lightcurve(tic):
    q = dict(service="Mast.Caom.Filtered", format="json", params=dict(columns="*", filters=[dict(paramName="target_name", values=[str(tic)]), dict(paramName="provenance_name", values=["SPOC"]), dict(paramName="dataproduct_type", values=["timeseries"])]))
    U = {o["sequence_number"]: o["dataURL"] for o in json.loads(get("https://mast.stsci.edu/api/v0/invoke?request=" + urllib.parse.quote(json.dumps(q))))["data"] if (o["dataURL"] or "").endswith("s_lc.fits")}
    T, F, used = [], [], sorted(U)[-14:]
    for s in used:
        d = fits.open(io.BytesIO(get("https://mast.stsci.edu/api/v0.1/Download/file?uri=" + U[s])))[1].data
        x, y = np.array(d["TIME"], float), np.array(d["PDCSAP_FLUX"], float); m = np.isfinite(x) & np.isfinite(y) & ((d["QUALITY"] & 175) == 0)
        T.append(x[m]); F.append(y[m] / np.median(y[m]))
    t, f = np.concatenate(T), np.concatenate(F); u, i = np.unique(np.floor(t * 288), return_inverse=True); n = np.bincount(i)
    t, f = np.bincount(i, t) / n, np.bincount(i, f) / n; k = abs(f - 1) < .1          # 5-minute bins
    return t[k], f[k], used
def epoch(t, f, p, d):
    h = np.histogram(((t - t[0]) / p) % 1, 300, (0, 1), weights=1 - f)[0] / np.maximum(np.histogram(((t - t[0]) / p) % 1, 300, (0, 1))[0], 1)
    w = max(1, int(.7 * d / p * 300)); return t[0] + (np.argmax(np.convolve(np.r_[h, h[:w]], np.ones(w) / w, "valid")[:300]) + w / 2) / 300 * p
def orbits(t, f, p, t0, d):
    R = []
    for n in range(int(np.ceil((t[0] - t0) / p)), int((t[-1] - t0) / p) + 1):
        i, j = np.searchsorted(t, (t0 + n * p - 2.2 * d, t0 + n * p + 2.2 * d)); x, y = t[i:j] - t0 - n * p, f[i:j]
        a, l, r = abs(x) < .3 * d, x < -.75 * d, x > .75 * d
        if a.sum() < .42 * d * 288 or min(l.sum(), r.sum()) < 10: continue
        R.append((n, 1e6 * (np.polyval(np.polyfit(x[l | r], y[l | r], 1), x[a]) - y[a]).mean()))
    return np.array(R).reshape(-1, 2)
def mean(v):                                                                          # 10% trimmed mean and its error
    v = np.sort(v); c = int(.1 * len(v)); w = v[c:len(v) - c]; return w.mean(), 1.25 * w.std(ddof=1) / np.sqrt(len(v))
def run(k):
    tic, p, d, dep, ssig, oe = S[k]; t, f, used = lightcurve(tic); t0 = epoch(t, f, p, d)
    A, B = orbits(t, f, p, t0, d), orbits(t, f, p, t0 + p / 2, d); o, e, s = mean(A[A[:, 0] % 2 != 0, 1]), mean(A[A[:, 0] % 2 == 0, 1]), mean(B[:, 1])
    inj = dep or 300.; g = f - 1e-6 * inj * (abs((t - t0) % p - p / 2) < .4 * d); rec = mean(orbits(t, g, p, t0 + p / 2, d)[:, 1])[0] - s[0]
    return ["TOI " + k, len(used), len(B), dep, ssig, *map(round, s), round(s[0] / s[1], 1), oe, *map(round, o), *map(round, e), round(abs(o[0] - e[0]) / np.hypot(o[1], e[1]), 1), round(inj), round(rec)]
if __name__ == "__main__":
    H = "toi,sectors,orbits,published_secondary_ppm,published_secondary_sigma,secondary_ppm,secondary_err,secondary_sigma,published_odd_even_sigma,odd_ppm,odd_err,even_ppm,even_err,odd_even_sigma,injected_ppm,recovered_ppm".split(",")
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(run, S))
    csv.writer(open("results.csv", "w")).writerows([H] + R); print(*H); [print(*r) for r in R]
