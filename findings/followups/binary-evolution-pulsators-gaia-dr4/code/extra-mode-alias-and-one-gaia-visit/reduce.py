"""Pulse shifts of V0739 Pup in eight TESS QLP sectors, by six methods, with and without the extra pulsation mode.

    python reduce.py FOLDER    # downloads 8 light curves (3 MB) from MAST into FOLDER; writes windows.csv

A seventh method (direct) fits the delay to the light curve without cutting it into windows; its result is printed.
"""
import csv
import sys
import urllib.request
from pathlib import Path

import numpy as np
from astropy.io import fits

HERE = Path(__file__).resolve().parent
SECTORS = (7, 8, 34, 35, 61, 62, 88, 89)
TIC = "0000000131251909"


def fetch(folder):
    out = []
    for s in SECTORS:
        p = Path(folder) / f"qlp_s{s:04d}.fits"
        if not p.exists():
            p.parent.mkdir(parents=True, exist_ok=True)
            d = "/".join(TIC[i : i + 4] for i in (0, 4, 8, 12))
            name = f"hlsp_qlp_tess_ffi_s{s:04d}-{TIC}_tess_v01_llc.fits"
            urllib.request.urlretrieve(f"https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/qlp/s{s:04d}/{d}/{name}", p)
        out.append((p, s))
    return out


def wls(A,y,w):
    """weighted least squares with a very small ridge"""
    AtW=(A*w[:,None]).T; M=AtW@A; M[np.diag_indices_from(M)]*=1+1e-9; M[np.diag_indices_from(M)]+=1e-9
    return np.linalg.solve(M,AtW@y)
def load(files):
    o=[]
    for f,sec in files:
        with fits.open(f) as h:
            a=h[1].data; n=a.columns.names; fl=np.array(a['SAP_FLUX'] if 'SAP_FLUX' in n else a['KSPSAP_FLUX'],float); t=np.array(a['TIME'],float); q=np.array(a['QUALITY'])
        g=(q==0)&np.isfinite(fl)&np.isfinite(t)&(fl>0); t,fl=t[g],fl[g]
        if len(t)<300: continue
        dt=np.median(np.diff(t))
        if dt<590/86400: # bin to 10 min
            b=np.floor((t-t[0])/(600/86400)).astype(int); c=np.bincount(b); k=c>0; t=(np.bincount(b,t)[k]/c[k]); fl=(np.bincount(b,fl)[k]/c[k])
        o.append((sec,t,fl/np.median(fl)))
    return sorted(o,key=lambda x:x[0])
def group(o):
    G=[]
    for s,t,f in o:
        if G and s==G[-1][-1][0]+1 and len(G[-1])<4: G[-1].append((s,t,f))
        else: G.append([(s,t,f)])
    return G
def cyc(t,f,P,K,nc):
    x=t-t[0]; dt=np.median(np.diff(t)); ph=x/P
    A=np.array([np.ones(len(ph))]+[fn(2*np.pi*k*ph) for k in range(1,K+1) for fn in(np.cos,np.sin)]).T
    trend=np.zeros(len(t))
    for it in range(4):
        y=f/(1+trend); c=wls(A,y,np.ones(len(y))); r=y-A@c; s=1.48*np.median(abs(r))+1e-9; w=(abs(r)<5*s)*1.; c=wls(A,y,w+1e-6); r=y-A@c
        b=np.floor(x).astype(int); med=np.array([np.median(r[b==i]) if (b==i).sum()>5 else np.nan for i in range(b.max()+1)]); g=np.isfinite(med); trend=trend+np.interp(x,np.flatnonzero(g)+.5,med[g])
    D=np.zeros(len(t))
    for k in range(1,K+1): D+=2*np.pi*k*(-c[2*k-1]*np.sin(2*np.pi*k*ph)+c[2*k]*np.cos(2*np.pi*k*ph))
    M0=A@c-c[0]; out=[]; m=np.floor(x/(nc*P)).astype(int)
    for i in range(m.max()+1):
        g=m==i
        if g.sum()<.6*nc*P/dt: continue
        Q=np.c_[np.ones(g.sum()),M0[g],D[g]]; q=wls(Q,r[g],np.ones(g.sum())); s=np.std(r[g]-Q@q); C=np.linalg.inv(Q.T@Q)
        out.append((t[g].mean(),q[2]*P*86400,s*np.sqrt(C[2,2])*P*86400,q[1],s*np.sqrt(C[1,1])))
    return np.array(out).reshape(-1,5)


P1, PORB, DAY = 0.33571210277, 20.235, 86400.0
F1 = 1 / P1
PAIR = {8: 7, 35: 34, 62: 61, 89: 88}
COMBOS = ((0, 1), (1, 1), (1, -1), (2, 1), (2, -1), (3, -1), (3, 1))
rng = np.random.default_rng(3)
trig = lambda x: [np.cos(x), np.sin(x)]


def poly(t, knot=2.5, deg=3):
    """a cubic in every piece of about 2.5 d"""
    n = max(1, round(np.ptp(t) / knot))
    j = np.minimum(((t - t[0]) / (np.ptp(t) * (1 + 1e-9)) * n).astype(int), n - 1)
    B = []
    for i in range(n):
        k = j == i
        if k.sum() > 20:
            u = np.where(k, (t - t[k].mean()) / knot, 0)
            B += [k * u**d for d in range(deg + 1)]
    return np.array(B).T


def modes(t, fx, orb=True):
    """harmonics of f1 with orbital side peaks, and the extra mode with its combinations"""
    H = [q for k in range(1, 9) for q in trig(2 * np.pi * k * F1 * t)]
    if orb:
        H += [q for k in range(1, 5) for s in (-1, 1) for q in trig(2 * np.pi * (k * F1 + s / PORB) * t)]
    X = [q for a, b in COMBOS for q in trig(2 * np.pi * (a * F1 + b * fx) * t)]
    return np.array(H).T, np.array(X).T


def robust(A, y, n=3, cut=4.5):
    ok = np.ones(len(y), bool)
    for _ in range(n):
        c = np.linalg.lstsq(A[ok], y[ok], rcond=None)[0]
        r = y - A @ c
        ok = abs(r) < cut * 1.4826 * np.median(abs(r[ok]))
    return c, r, ok


def extra(t, f):
    """frequency and shape of the extra mode in one sector"""
    B = poly(t)
    x = t - t.mean()
    best = (np.inf, 0)
    for fx in np.arange(0.672, 0.694, 0.0006) * F1:
        H, X = modes(x, fx)
        A = np.c_[B, H, X]
        c = np.linalg.lstsq(A, f, rcond=None)[0]
        best = min(best, (((f - A @ c) ** 2).sum(), fx))
    H, X = modes(x, best[1])
    c, r, ok = robust(np.c_[B, H, X], f)
    n = X.shape[1]
    return best[1], X @ c[-n:], c[-n:], r[ok].std()


def template(L, nc, joint=True):
    """shift of an eight-harmonic template in windows of nc cycles, one template per pair of sectors or per sector"""
    R = []
    for g in group(L) if joint else [[x] for x in L]:
        t = np.concatenate([x[1] for x in g])
        f = np.concatenate([x[2] for x in g])
        s = np.concatenate([np.full(len(x[1]), x[0]) for x in g])
        R += [(o[0], s[np.argmin(abs(t - o[0]))], -o[1], o[2]) for o in cyc(t, f, P1, 8, nc)]
    return np.array(R)


def first(L, width, nh=5):
    """phase of the first harmonic in pieces of `width` days, with five free harmonics and a parabola"""
    R = []
    for s, t, f in L:
        dt = np.median(np.diff(t))
        for i in range(int(np.ptp(t) / width) + 1):
            k = (t >= t[0] + i * width) & (t < t[0] + (i + 1) * width)
            if k.sum() < 0.6 * width / dt:
                continue
            u = t[k] - t[k].mean()
            A = np.array([u**d for d in range(3)] + [q for h in range(1, nh + 1) for q in trig(2 * np.pi * h * F1 * t[k])]).T
            c, r, ok = robust(A, f[k])
            C = np.linalg.inv(A[ok].T @ A[ok]) * r[ok].var()
            w = P1 * DAY / 2 / np.pi
            R.append((t[k].mean(), s, np.arctan2(c[4], c[3]) * w, np.sqrt(C[3, 3]) / np.hypot(c[3], c[4]) * w))
    R = np.array(R)
    W = P1 * DAY
    for s in np.unique(R[:, 1]):
        k = R[:, 1] == s
        z = np.angle(np.exp(2j * np.pi * R[k, 2] / W).mean()) * W / 2 / np.pi
        R[k, 2] = (R[k, 2] - z + W / 2) % W - W / 2
    return R


def direct(L, fx=None, boot=0):
    """no windows: one light-curve model with a common sinusoidal delay; fx (one per sector) adds the extra mode"""
    S = []
    for i, (_, t, f) in enumerate(L):
        x = t - t.mean()
        H, X = modes(x, fx[i] if fx else 0.68 * F1, orb=False)
        N = np.c_[poly(t), H, X] if fx else np.c_[poly(t), H]
        c, r, ok = robust(N, f)
        n0 = N.shape[1] - (X.shape[1] if fx else 0) - H.shape[1]
        h = c[n0 : n0 + H.shape[1]]
        D = np.zeros(len(t))
        for k in range(1, 9):
            w = 2 * np.pi * k * F1
            D += w * (-h[2 * k - 2] * np.sin(w * x) + h[2 * k - 1] * np.cos(w * x))
        D /= -DAY  # change of flux for a delay of 1 s
        Z = np.c_[D * np.cos(2 * np.pi * t / PORB), D * np.sin(2 * np.pi * t / PORB)]
        N = np.c_[N, D * x]  # free pulsation period in this sector
        Q, _ = np.linalg.qr(N[ok])
        y = f[ok] - Q @ (Q.T @ f[ok])
        Z = Z[ok] - Q @ (Q.T @ Z[ok])
        w = 1 / y.var()
        seg = ((t[ok] - t[0]) / 2.0).astype(int)
        S += [(w * Z[seg == j].T @ Z[seg == j], w * Z[seg == j].T @ y[seg == j]) for j in np.unique(seg)]
    M = np.array([a for a, _ in S])
    V = np.array([b for _, b in S])
    A = np.linalg.solve(M.sum(0), V.sum(0))
    err = None
    if boot:
        B = [np.linalg.solve(M[j].sum(0), V[j].sum(0)) for j in rng.integers(0, len(S), (boot, len(S)))]
        err = float(np.std([b @ A / np.hypot(*A) for b in B]))
    return [float(np.hypot(*A)), err, float(np.arctan2(A[1], A[0]) / 2 / np.pi % 1)]


METHODS = {
    "template_4cyc_pair": lambda L: template(L, 4),
    "template_4cyc": lambda L: template(L, 4),
    "template_3cyc": lambda L: template(L, 3, False),
    "first_1d": lambda L: first(L, 1.0),
    "first_4cyc": lambda L: first(L, 4 * P1),
    "first_1.5d": lambda L: first(L, 1.5),
}

if __name__ == "__main__":
    L = load(fetch(sys.argv[1]))
    E = [extra(t, f) for _, t, f in L]
    clean = [(s, t, f - e[1]) for (s, t, f), e in zip(L, E)]
    print("extra mode / main frequency:", [round(float(e[0] / F1), 4) for e in E])
    with open(HERE / "windows.csv", "w", newline="") as h:
        w = csv.writer(h)
        w.writerow(["method", "extra_mode", "sector", "btjd", "shift_s", "err_s"])
        for tag, x in (("kept", L), ("removed", clean)):
            for n, m in METHODS.items():
                if n != "template_4cyc":  # same shifts as template_4cyc_pair, fitted with one line per sector
                    w.writerows([n, tag, int(r[1]), f"{r[0]:.5f}", f"{r[2]:.3f}", f"{r[3]:.3f}"] for r in m(x))
    print("no windows, extra mode in the model: %.1f +- %.1f s" % tuple(direct(L, [e[0] for e in E], 2000)[:2]))
