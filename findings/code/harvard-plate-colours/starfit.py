"""Check 4. Measure a plate's colour again from raw star brightnesses, without DASCH's colour term.

For each star near the plate centre: raw brightness on the plate (SExtractor isophotal magnitude,
uncalibrated) from DASCH's platephot service, and G, BP and RP from Gaia DR3.
A plate of any colour follows  raw = smooth curve of (G + k x (BP - RP)).  Blue plates need a large
k, red ones a negative k. We take the k that gives the least scatter; errors from resampling stars.

  python starfit.py train             practice-field plates of known colour: where do blue and not-blue separate?
  python starfit.py train_wide        the same for the wide-angle cameras
  python starfit.py run IN.csv OUT.csv   measure every plate listed in IN.csv (column "plate")
"""
import csv, gzip, io, json, sys, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import requests
from plates import *
from rules import *

SF = CACHE / "starfit"
MIN_STARS, SURE_STARS = 40, 100
LINE = 0.95                    # halfway between blue (1.38-1.62) and yellow (0.40-0.52) practice plates


def verdict(x):
    """'not blue', 'blue', 'uncertain' or 'too few stars' for a colour_of() result. The plan counts under 100 stars as uncertain."""
    if x["k"] is None: return "too few stars"
    return leans(x) if x["stars"] >= SURE_STARS else "uncertain"


def leans(x):
    if x["k"] + 2 * x["err"] < LINE: return "not blue"
    if x["k"] - 2 * x["err"] > LINE: return "blue"
    return "uncertain"


def boxes(ra, dec, n=3, step=0.36):
    """n x n grid of 20-arcminute boxes around a point."""
    o = (np.arange(n) - (n - 1) / 2) * step
    if abs(dec) <= 75: return [((ra + a / np.cos(np.radians(dec))) % 360, dec + d) for d in o for a in o]
    d0, out = np.radians(dec), []                      # near a pole the steps in RA and Dec bend: lay the grid out on a flat picture of the sky
    for y in np.radians(o):
        for x in np.radians(o):
            q = np.cos(d0) - y * np.sin(d0)
            out.append((float((ra + np.degrees(np.arctan2(x, q))) % 360), float(np.degrees(np.arctan2(np.sin(d0) + y * np.cos(d0), np.hypot(x, q))))))
    return out


def unit(ra, dec):
    """Direction as an x, y, z vector, so that distances also hold across RA 0 and at the poles."""
    a, d = np.radians(ra), np.radians(dec); return np.stack([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)], -1)


def platephot(p, sol, ra, dec):
    f = SF / f"{p}_{sol}_{ra:.3f}_{dec:+.3f}.json.gz"
    if f.exists(): return json.loads(gzip.decompress(f.read_bytes()))
    why = ""
    for attempt in range(4):
        try:
            r = requests.post(f"{API}/dasch/dr7/platephot", headers=UA, timeout=100,
                              json=dict(plate_id=p, solution_number=int(sol), center_ra_deg=ra, center_dec_deg=dec, refcat="atlas"))
        except requests.RequestException as e:
            why = type(e).__name__; time.sleep(10); continue
        if r.ok:
            keep = [[num(x["ra_deg"]), num(x["dec_deg"]), num(x["mag_iso"]), num(x["fwhm_pix"]), num(x["ellipticity"])] for x in csv.DictReader(r.json())]
            f.write_bytes(gzip.compress(json.dumps(keep).encode())); return keep
        why = f"HTTP {r.status_code}"
        if r.status_code in (400, 404, 422): return why
        time.sleep(20 * (attempt + 1))
    return why


TAP = "https://gea.esac.esa.int/tap-server/tap/async"   # ESA's Gaia archive


def gaia(ra, dec, half=0.6, gmax=15.5):
    """Gaia DR3 stars around a point. (The first 185 fields came from the GAVO mirror, which gives the
    same rows but gives up on crowded fields; compared on the 13,407 stars around plate J 1592.)"""
    f = SF / f"gaia_{ra:.3f}_{dec:+.3f}_{half}.json.gz"
    if f.exists(): return np.array(json.loads(gzip.decompress(f.read_bytes())))
    q = (f"SELECT ra, dec, pmra, pmdec, phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag FROM gaiadr3.gaia_source_lite "
         f"WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.5f}, {dec:.5f}, {half * 1.42:.3f})) AND phot_g_mean_mag < {gmax}")
    ask = dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", PHASE="RUN", QUERY=q)
    job = requests.post(TAP, headers=UA, timeout=60, data=ask, allow_redirects=False).headers["Location"]
    try:
        for _ in range(200):
            phase = requests.get(job + "/phase", headers=UA, timeout=60).text.strip()
            if phase in ("COMPLETED", "ERROR", "ABORTED"): break
            time.sleep(3)
        if phase != "COMPLETED": raise RuntimeError(f"Gaia query {phase}")
        text = requests.get(job + "/results/result", headers=UA, timeout=300).text
    finally: requests.delete(job, headers=UA, timeout=60)
    if not text.startswith("ra,"): raise RuntimeError("Gaia query gave no table")
    A = [[num(v) for v in row] for row in list(csv.reader(io.StringIO(text)))[1:]]
    f.write_bytes(gzip.compress(json.dumps(A).encode())); return np.array(A)


def match(rows, G, year, tol=8.0, rival=25.0):
    """Nearest Gaia star within tol arcsec, moved to the plate's date; drops anything with a rival nearby."""
    P = np.array([r for r in rows if r[2] == r[2]])
    if len(P) == 0: return np.empty((0, 3))
    dt = year - 2016.0; c = np.cos(np.radians(G[:, 1])); pm = np.nan_to_num(G[:, 2:4])
    V = unit(G[:, 0] + pm[:, 0] * dt / 3.6e6 / c, G[:, 1] + pm[:, 1] * dt / 3.6e6)
    out = {}
    for ra, dec, m, fw, el in P:
        d = np.degrees(np.linalg.norm(V - unit(ra, dec), axis=1)) * 3600; i = int(np.argmin(d))
        near = (d < rival) & (G[:, 4] < G[i, 4] + 2.0)
        if d[i] < tol and near.sum() == 1: out.setdefault(i, (G[i, 4], G[i, 5] - G[i, 6], m, d[i]))
    return np.array([v[:3] for v in out.values()]).reshape(-1, 3)


def scatter(S, k):
    """Weighted mean distance of the stars from the best smooth (cubic) curve, for one k."""
    g, c, m = S.T; x = g + k * c; x = (x - x.mean()) / x.std(); V = np.stack([x ** 3, x ** 2, x, np.ones_like(x)], 1); w = np.ones(len(x))
    for _ in range(4):
        W = V * (w * w)[:, None]; r = m - V @ np.linalg.solve(W.T @ V, W.T @ m)
        mad = 1.4826 * np.median(np.abs(r - np.median(r))) + 1e-6; w = 1 / np.sqrt(1 + (r / (2 * mad)) ** 2)
    return np.sum(w * np.abs(r)) / np.sum(w)


def best_k(S):
    """Coarse steps of 0.1 first, then 0.02 around the best one."""
    k0 = min(np.arange(-1.5, 2.51, 0.1), key=lambda k: scatter(S, k))
    return float(min(np.arange(k0 - 0.1, k0 + 0.101, 0.02), key=lambda k: scatter(S, k)))


NARROW = "b mf mc i ir a c ma md br j x ee mb na h adh lwla".split()


def colour_of(p, sol, ra, dec, year, seed=1):
    """Fit k for one plate. Wide-angle cameras are shallow and coarse: more boxes, looser matching."""
    wide = split_id(p)[0] not in NARROW
    G = gaia(ra, dec, 0.95, 13.8) if wide else gaia(ra, dec); G = G[(G[:, 5] == G[:, 5]) & (G[:, 6] == G[:, 6])]
    rows, fails = [], []
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(lambda b: platephot(p, sol, *b), boxes(ra, dec, 5 if wide else 3)):
            (fails.append(r) if isinstance(r, str) else rows.extend(r))
    S = match(rows, G, year, *((20.0, 50.0) if wide else ())) if rows else np.empty((0, 3))
    if len(S): S = S[(S[:, 1] > 0.3) & (S[:, 1] < 2.6)]
    if len(S) < MIN_STARS: return dict(plate=p, stars=len(S), k=None, err=None, failed=len(fails))
    rng = np.random.default_rng(seed); bs = [best_k(S[rng.integers(0, len(S), len(S))]) for _ in range(24)]
    return dict(plate=p, stars=len(S), k=round(float(best_k(S)), 2), err=round(float(np.std(bs)), 2), failed=len(fails))


def train(wide=False):
    SF.mkdir(parents=True, exist_ok=True); rec = read_records(); pool = {"blue": [], "yellow": [], "red": []}; seen = set()
    for r in exposure_rows(CACHE / "practice_crab.json"):
        p = row_plate(r); q = rec.get(p)
        if p in seen or not q or (r["series"] in NARROW) == wide or num(r["edgedist"]) < (2 if wide else 0.8) or not (num(r["limMagAtlas"]) > (11.5 if wide else 13)): continue
        f = NAMED.get(r["series"]) or filed_as(q["plate_class"], mjd_day(q["t_min"])); m = measured(r["medianColortermApass"], r["medianColortermAtlas"])
        if (f == "blue" and m == "blue") or (f in ("yellow", "red") and m == "not blue"):
            seen.add(p); pool[f].append((p, r["solnum"], num(mjd_day(q["t_min"])[:4]), num(r["medianColortermAtlas"])))
    print({k: len(v) for k, v in pool.items()})
    rng = np.random.default_rng(20261231); jobs = []
    for f, v in pool.items():
        for i in rng.permutation(len(v))[:10]: jobs.append((f,) + v[i])
    gaia(83.6, 22.0, 0.95, 13.8) if wide else gaia(83.6, 22.0)
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda j: (j, colour_of(j[1], j[2], 83.6, 22.0, j[3])), jobs))
    for j, x in sorted(res, key=lambda t: (t[0][0], t[0][4])): print(f"{j[0]:7s} {j[1]:9s} DASCH ATLAS term {j[4]:6.2f}   stars {x['stars']:4d}  k = {x['k']} +- {x['err']}  failed boxes {x['failed']}")


def run():
    SF.mkdir(parents=True, exist_ok=True)
    want = [r["plate"] for r in csv.DictReader(open(sys.argv[2], encoding="utf-8"))]
    info = {r["plate"]: r for r in csv.DictReader(gzip.open(DERIVED / "plates.csv.gz", "rt", encoding="utf-8")) if r["plate"] in set(want)}
    def one(p):
        r = info[p]
        sol = max(int(r["solution"]), 0)        # -1: this exposure was not solved on its own; the plate's first solution serves
        for wait in (0, 15, 60):                # the archives drop a connection now and then
            time.sleep(wait)
            try: x = colour_of(p, sol, num(r["ra"]), num(r["dec"]), num(r["date"][:4])); break
            except Exception as e: x = dict(plate=p, stars=0, k=None, err=None, failed=f"{type(e).__name__}: {e}"[:80])
        return dict(x, says="download failed, run again" if isinstance(x["failed"], str) else verdict(x), leans="" if x["k"] is None else leans(x))
    with ThreadPoolExecutor(4) as ex, open(sys.argv[3], "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["plate", "stars", "k", "err", "says", "leans", "failed"], lineterminator="\n"); w.writeheader()
        for x in ex.map(one, want): w.writerow(x); f.flush()


if __name__ == "__main__":
    {"train": train, "train_wide": lambda: train(True), "run": run}[sys.argv[1]]()
