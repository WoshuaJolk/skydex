"""Distances of published positions from Gaia's own paths.  residuals.py OUT.npz [FIRST N asteroids of list.txt]
Path: Gaia DR4 h_state_vector (from the Sun, equator of the ICRF, time scale TCB) -> TDB -> moved with DE440 and 14 heavy asteroids -> seen from the station."""
import json, os, subprocess, sys
import numpy as np, erfa
R = os.environ["BEAMS"].rstrip("/") + "/"  # folder with beam.py, move.c and DE440
sys.path.insert(0, R)
from beam import body, earth, EPH, AU, C, DAY
LB = 1.550519768e-8; MAS = 180 / np.pi * 3.6e6
obs = json.load(open(R + "data/obscodes.json"))
def place(c):
    o = obs.get(c); 
    try: return float(o["longitude"]), float(o["rhocosphi"]), float(o["rhosinphi"])
    except Exception: return None
_m = {}
def jd0(y, m):
    if (y, m) not in _m: _m[y, m] = sum(erfa.cal2jd(y, m, 1))
    return _m[y, m]
def parse(l):
    if len(l) < 80 or l[14] in "SsVvRrXxOo" or l[71] not in "UVWX": return None
    if l[15:19] < "2014": return None
    try:
        t = l[15:32].rstrip(); jd = jd0(int(t[:4]), int(t[5:7])); f = float(t[8:]) - 1; r = l[32:44].split(); d = l[44:56].split(); g = -1 if l[44] == "-" else 1
        if len(r) < 3 or len(d) < 3: return None
        m = l[65:70].strip(); q = place(l[77:80])
        if q is None: return None
        return jd, f, np.radians((int(r[0]) + int(r[1]) / 60 + float(r[2]) / 3600) * 15), np.radians(g * (abs(int(d[0])) + int(d[1]) / 60 + float(d[2]) / 3600)), float(m) if m else np.nan, l[77:80], l[13], l[71], len(t.split(".")[1])
    except (ValueError, IndexError): return None
def site(jd, f, lon, rc, rs):
    """barycentric place of the station in km and TDB; arrays"""
    y, m, d, _ = erfa.jd2cal(2400000.5, np.floor(jd + f - 2400000.5)); tt = f + (32.184 + erfa.dat(y, m, d, 0.0)) / DAY
    M = erfa.pnm06a(jd, tt); th = erfa.gst06(jd, f, jd, tt, M) + np.radians(lon); v = np.stack([rc * np.cos(th), rc * np.sin(th), rs], 1) * 6378.137
    return earth(jd + tt)[0] + np.einsum("ni,nij->nj", v, M), jd + tt
def look(P, r, v, sun):
    """direction of the asteroid as seen from P (light time), r v: states at the moment of the picture"""
    d = np.zeros(len(P)); h = r - sun; acc = -132712440041.279 * h / (np.linalg.norm(h, axis=1) ** 3)[:, None]
    for _ in range(4): a = r - v * d[:, None] + 0.5 * acc * (d * d)[:, None]; w = a - P; D = np.linalg.norm(w, axis=1); d = D / C
    return w / D[:, None], D
def main(out, first):
    z = np.load("orbits.npz"); res = []; codes, progs, cats = [], [], []
    lines, keep = [], []
    for i, n in enumerate(z["number"][:first]):
        f = f"raw/{n}.txt"
        if not os.path.exists(f): continue
        p = [x for x in map(parse, open(f, errors="replace").read().split("\n")) if x]
        if not p: continue
        a = np.array([x[:5] for x in p]); q = np.array([place(x[5]) for x in p]); o = np.argsort(a[:, 0] + a[:, 1], kind="stable"); a, q = a[o], q[o]; p = [p[k] for k in o]
        P, t = site(a[:, 0], a[:, 1], *q.T); P2, t2 = site(a[:, 0], a[:, 1] + 60 / DAY, *q.T)
        e = 2455197.5 + z["epoch"][i]; e = e - (LB * (e - 2443144.5003725) * DAY - 6.55e-5) / DAY; s = z["state"][i]; sp, sv = body(9, e)
        x = s[:3] * AU * (1 - LB) + sp; w = s[3:] * AU / DAY + sv
        txt = " ".join([str(n), repr(float(e)), *(f"{k:.6f}" for k in x), *(f"{k:.12f}" for k in w), "0", "0", str(len(t)), *(f"{k:.9f}" for k in t)]) + "\n"
        r = subprocess.run([R + "move", EPH, "with", R + "data/big.bin"], input=txt, capture_output=True, text=True, check=True).stdout
        m = np.array([[float(k) for k in l.split()[1:]] for l in r.splitlines()]); m = m[np.argsort(m[:, 0], kind="stable")]; assert len(m) == len(t) and np.abs(m[:, 0] - t).max() < 1e-6
        sun = body(9, t)[0]; u, D = look(P, m[:, 1:4], m[:, 4:], sun); h = m[:, 1:4] - sun; acc = -132712440041.279 * h / (np.linalg.norm(h, axis=1) ** 3)[:, None]
        u2, _ = look(P2, m[:, 1:4] + m[:, 4:] * 60 + 1800 * acc, m[:, 4:] + acc * 60, sun)
        ra, de = a[:, 2], a[:, 3]; o3 = np.stack([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)], 1)
        E = np.stack([-np.sin(ra), np.cos(ra), 0 * ra], 1); N = np.stack([-np.sin(de) * np.cos(ra), -np.sin(de) * np.sin(ra), np.cos(de)], 1); j = lambda A, B: np.einsum("ni,ni->n", A, B) * MAS
        res.append(np.stack([np.full(len(t), n), a[:, 0] + a[:, 1], j(o3 - u, E), j(o3 - u, N), j(u2 - u, E) / 60, j(u2 - u, N) / 60, a[:, 4], D / AU, [x[8] for x in p], ra, de], 1))
        codes += [x[5] for x in p]; progs += [x[6] for x in p]; cats += [x[7] for x in p]
    A = np.concatenate(res); np.savez(out, number=A[:, 0].astype(int), jd=A[:, 1], dra=A[:, 2], dde=A[:, 3], vra=A[:, 4], vde=A[:, 5], mag=A[:, 6], dist=A[:, 7], digits=A[:, 8].astype("i1"), ra=A[:, 9], dec=A[:, 10], code=np.array(codes, "S3"), prog=np.array(progs, "S1"), cat=np.array(cats, "S1")); print(len(res), "asteroids", len(A), "positions")
if __name__ == "__main__": main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)
