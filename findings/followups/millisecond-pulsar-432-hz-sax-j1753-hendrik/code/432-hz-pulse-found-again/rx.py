"""Shared tools: read RXTE event files, barycenter, blind track search, orbit fit. Own code; nothing taken from other pulsar software."""
import glob, os, re, numpy as np
from astropy.io import fits
import numba as nb
from scipy.stats import chi2, gumbel_r
C = 299792458.0
SRC = {  # position (deg), observations
 'j1808': (272.1147, -36.9790, ['30411-01-03-00','30411-01-04-00','30411-01-05-00','30411-01-07-00']),
 'j1749': (267.38179, -28.13444, ['95085-09-01-00','95085-09-01-01','95085-09-01-02','95085-09-02-00','95085-09-02-01','95085-09-02-02']),
 'blank': (266.8254, -27.3441, ['93064-02-01-00','93064-02-01-01','93064-02-01-02','93064-02-01-03']),   # XTE J1747-274 = IGR J17473-2721
 't432': (268.3829, -23.820794, ['95085-03-01-00','95085-03-01-02','95085-03-01-01','95085-03-02-00','95085-03-02-01']),
 't329': (266.760833, -28.883028, ['93064-01-01-0%d'%i for i in (4,3,5,6,1,0,2)]),
 't329new': (266.760833, -28.883028, ['93064-01-01-07','93064-01-01-08','93064-01-01-10']),
}
# ---------- reading ----------
def groups(desc):
    """Channel ranges of the event words, from the file's own description."""
    g = re.search(r'C\[([^\]]+)\]\{6\}', desc).group(1).split(',')
    return np.array([[int(x) for x in (s.split('~') if '~' in s else (s, s))] for s in g])
def read(path):
    with fits.open(path) as h:
        H = h['XTE_SE'].header; d = h['XTE_SE'].data
        if len(d) == 0: return None
        b = np.asarray(d['Event']); ok = b[:, 0]
        g = groups(H['TEVTB2'])
        pcu = b[:, 1]*4 + b[:, 2]*2 + b[:, 3]
        idx = np.zeros(len(b), int)
        for k in range(4, 10): idx = idx*2 + b[:, k]
        t = np.asarray(d['Time'], float)
        gti = np.array([[r[0], r[1]] for r in h['GTI'].data])
        return dict(t=t[ok], pcu=pcu[ok].astype(np.int8), lo=g[idx[ok], 0], hi=g[idx[ok], 1], tz=float(H['TIMEZERO']), gti=gti, obj=H['OBJECT'])
# ---------- times ----------
_orb = {}
def orbit(raw):
    if raw not in _orb:
        T, X = [], []
        for p in sorted(glob.glob(raw+'/orbit/FPorbit_Day*')):
            with fits.open(p) as h:
                d = h[1].data; T.append(np.array(d['Time'], float)); X.append(np.array([d[k] for k in ('X','Y','Z','Vx','Vy','Vz')], float).T)
        T = np.concatenate(T); X = np.concatenate(X); u = np.unique(T, return_index=True)[1]
        _orb[raw] = (T[u], X[u])
    return _orb[raw]
def scpos(raw, met):
    """Spacecraft position (m, J2000) by cubic Hermite interpolation of the 60-s orbit file."""
    T, X = orbit(raw); i = np.clip(np.searchsorted(T, met)-1, 0, len(T)-2); h = T[i+1]-T[i]
    if h.max() > 61: raise ValueError('hole in the orbit file, %.0f s' % h.max())
    s = ((met-T[i])/h)[:, None]; h = h[:, None]
    return (2*s**3-3*s**2+1)*X[i, :3] + (s**3-2*s**2+s)*h*X[i, 3:] + (3*s**2-2*s**3)*X[i+1, :3] + (s**3-s**2)*h*X[i+1, 3:]
def delays(raw, met, tz, ra, dec):
    """Seconds to add to the spacecraft time: Earth+TDB+Sun part, and spacecraft part."""
    from astropy.time import Time
    import erfa
    r, d = np.radians([ra, dec]); n = np.array([np.cos(d)*np.cos(r), np.cos(d)*np.sin(r), np.sin(d)])
    t = Time(49353.0, (met+tz)/86400+0.000696574074, format='mjd', scale='tt')
    j1, j2 = t.tdb.jd1, t.tdb.jd2
    ph, pb = erfa.epv00(j1, j2); au = 149597870700.0; tk = 86400.0
    tdb_tt = erfa.dtdb(j1, j2, 0., 0., 0., 0.)
    sun = ph['p']; rs = np.linalg.norm(sun, axis=1)
    shap = 2*4.925490947e-6*np.log(1 + sun@n/rs)          # Sun's Shapiro delay, sign as in t_bary = t + ... 
    return tdb_tt + (pb['p']@n)*au/C + shap, scpos(raw, met)@n/C
def load(raw, src, chan=(5, 37), pcus=None, obs=None, k=1.0, cutbursts=True, info=False):
    """Barycentered times (s since T0, whole-second MET of the first event) with dwells. k scales the spacecraft correction."""
    ra, dec, ol = SRC[src]; ol = obs or ol; parts = []; T0 = None; bursts = []
    for o in ol:
        for p in sorted(glob.glob(f'{raw}/{o}/SE*')):
            e = read(p)
            if e is None or len(e['t']) < 100: continue
            t, pc, lo, hi = e['t'], e['pcu'], e['lo'], e['hi']
            keep = (t >= e['gti'][:, 0].min()) & (t <= e['gti'][:, 1].max())
            m = (lo >= chan[0]) & (hi <= chan[1]) & keep
            if cutbursts:                                          # bursts found in the main band, all detectors
                q = (lo >= 5) & (hi <= 37) & keep; s0 = np.floor(t[0]); c = np.bincount((t[q]-s0).astype(int)); c = c.astype(float)
                c5 = np.convolve(c, np.ones(5)/5, 'same'); live = c > 0; med = np.median(c[live])
                loc = np.array([np.median(c[max(0, i-100):i+101][live[max(0, i-100):i+101]]) if live[i] else 1e9 for i in range(len(c))])
                hot = np.where((c5 > 1.5*loc) & (c5 > loc+8*np.sqrt(loc/5)))[0]; last = -1e9
                for x in hot:
                    if x > last+200: bursts.append((o, s0+x, float(c[x]), med)); last = x
                    else: continue
                    m &= ~((t > s0+x-5) & (t < s0+x+200))
            if pcus is not None: m &= np.isin(pc, pcus)
            parts.append((t[m], pc[m], e['tz'], o))
    parts.sort(key=lambda x: x[0][0])
    T0 = np.floor(parts[0][0][0]); tb, sc, pc, raw_t = [], [], [], []
    for t, p, tz, o in parts:
        g = np.arange(np.floor(t[0])-10, t[-1]+20, 10.0); a, s = delays(raw, g, tz, ra, dec)
        S = np.interp(t, g, s); tb.append((t-T0)+tz+np.interp(t, g, a)+k*S); sc.append(S); pc.append(p); raw_t.append(t-T0)
    tb, sc, pc, raw_t = map(np.concatenate, (tb, sc, pc, raw_t))
    dw = np.concatenate([[0], np.cumsum(np.diff(raw_t) > 100)])
    n = np.bincount(dw); span = np.array([np.ptp(raw_t[dw == i]) for i in range(len(n))]); good = np.where(span > 250)[0]
    m = np.isin(dw, good); dw = np.searchsorted(good, dw[m])
    out = dict(t=tb[m]-tb[m][0], raw=raw_t[m], sc=sc[m], pcu=pc[m], dw=dw, T0=T0, tb0=tb[m][0], bursts=bursts, src=src)
    return out
def tdb_mjd(ev, t):
    return 49353.000696574074 + (ev['T0']+ev['tb0']+t)/86400
# ---------- step A: blind search ----------
FD = 6e-5; SEG = 128.0; OS = 2; FMIN, FMAX = 50.0, 2000.0; NB = 2**20
def segpow(t, seg=SEG):
    """Leahy powers of 128-s pieces, sampled every 1/256 Hz up to FMAX."""
    n = int(np.ptp(t)//seg) + (np.ptp(t) % seg > seg/2); n = max(n, 1); out, mid = [], []
    K = int(FMAX*seg*OS)+1
    for j in range(n):
        a = t[0]+j*seg; x = t[(t >= a) & (t < a+seg)]
        if len(x) < 50 or np.ptp(x) < seg/2: continue
        h = np.bincount(((x-a)/seg*NB).astype(np.int64).clip(0, NB-1), minlength=NB)
        f = np.fft.rfft(h.astype(np.float32), NB*OS)[:K]
        out.append((2*np.abs(f)**2/len(x)).astype(np.float32)); mid.append(a+seg/2)
    return np.array(out), np.array(mid)
def tracks(mid):
    """All distinct smooth drifts (bins of 1/256 Hz) that circular orbits with |fdot|<=FD can make within this dwell."""
    H = max((mid[-1]-mid[0])/2, 1.); u = (mid-(mid[0]+mid[-1])/2)/H; bw = 1/(SEG*OS)
    if len(mid) < 3: 
        m = int(np.ceil(FD*H/bw)); return np.array([np.round(a*u) for a in range(-m, m+1)], int)
    V = np.polynomial.legendre.legvander(np.linspace(-1, 1, 41), 3); Vi = np.linalg.pinv(V); s = np.array([1e9, 1.5, 1.5, 1.5]); S = set()
    for P in np.geomspace(2000, 100000, 60):
        for ph in np.arange(0, 2*np.pi, 0.1):
            y = np.cos(2*np.pi*np.linspace(-H, H, 41)/P+ph); c = Vi@y
            K = np.arange(0, FD*P/2/np.pi/bw+1, 0.7)
            q = np.round(np.outer(K, c)/s).astype(int)
            S.update(map(tuple, q[:, 1:]))
    c = np.array(sorted(S))*1.5
    return np.unique(np.round(c@np.polynomial.legendre.legvander(u, 3)[:, 1:].T).astype(int), axis=0)
@nb.njit(parallel=True, fastmath=True)
def stack(P, tr, i0, nw, w):
    """Best summed power, and its track and bin, in blocks of w bins starting at i0."""
    ns = P.shape[0]; best = np.zeros(nw, np.float32); bt = np.zeros(nw, np.int32); bb = np.zeros(nw, np.int32)
    for b in nb.prange(nw):
        a = i0+b*w; S = np.empty(w, np.float32)
        for q in range(tr.shape[0]):
            S[:] = 0
            for j in range(ns):
                o = a+tr[q, j]; r = P[j, o:o+w]
                for i in range(w): S[i] += r[i]
            i = np.argmax(S)
            if S[i] > best[b]: best[b] = S[i]; bt[b] = q; bb[b] = a+i
    return best, bt, bb
def logp(S, n):
    """-log10 of the chance that n summed Leahy powers of noise reach S (exact, no underflow)."""
    from scipy.special import gammaln, logsumexp
    x = np.maximum(np.atleast_1d(np.asarray(S, float))/2, 1e-9); k = np.arange(n)
    return (x-logsumexp(k[None]*np.log(x)[:, None]-gammaln(k+1)[None], axis=1))/np.log(10)
def stepA(ev, verbose=True):
    w = int(0.25*SEG*OS); i0 = int(FMIN*SEG*OS); nw = int((FMAX-FMIN)/0.25)-4; L = []; D = []
    for d in range(ev['dw'].max()+1):
        P, mid = segpow(ev['t'][ev['dw'] == d]); tr = tracks(mid)
        b, bt, bb = stack(P, tr, i0, nw, w)
        l = logp(b.astype(float), len(P)); L.append(l); D.append(dict(nseg=len(P), ntracks=len(tr), f=bb/(SEG*OS), n=int((ev['dw'] == d).sum())))
        if verbose: print(f'  dwell {d}: {len(P)} pieces, {len(tr)} tracks, {D[-1]["n"]} events, best {FMIN+0.25*np.argmax(l):.2f} Hz, score {l.max():.2f}', flush=True)
    L = np.array(L); W2 = np.maximum(L[:, :-1], L[:, 1:]); W = W2.sum(0); fw = FMIN+0.25*np.arange(len(W))+0.25
    return fw, W, L, D
def judge(fw, W, top=None):
    """Chance of the best window from an extreme-value fit to all others."""
    i = np.argmax(W) if top is None else np.argmin(abs(fw-top)); f = fw[i]
    m = np.ones(len(fw), bool)
    for h in (0.5, 1, 2, 3, 4): m &= abs(fw-h*f) > 0.8
    loc, sc = gumbel_r.fit(W[m]); p = gumbel_r.sf(W[i], loc, sc)
    return dict(f=f, W=W[i], next=W[m].max(), med=np.median(W[m]), loc=loc, scale=sc, chance=float(-np.expm1(len(W)*np.log1p(-min(p, 1-1e-12)))), passmark=float(gumbel_r.isf(1e-3/len(W), loc, sc)))
# ---------- step B: orbit fits on 1-s sums ----------
def chunks(ev, fc, dt=1.0, sel=None):
    """Complex sums of exp(-2 pi i fc t) in 1-s bins, per dwell."""
    t, dw = ev['t'], ev['dw']
    if sel is not None: t, dw = t[sel], dw[sel]
    key = np.floor(t/dt).astype(np.int64); u, inv = np.unique(key, return_inverse=True)
    ph = 2*np.pi*np.mod(fc*t, 1.0); re = np.bincount(inv, np.cos(ph)); im = np.bincount(inv, -np.sin(ph)); n = np.bincount(inv); d = np.zeros(len(u), np.int64); d[inv] = dw
    s = np.bincount(inv, ev['sc'] if sel is None else ev['sc'][sel])/n
    return dict(t=(u+0.5)*dt, c=re+1j*im, n=n.astype(float), d=d, sc=s, fc=fc, nd=int(dw.max())+1)
@nb.njit(fastmath=True, cache=False)
def _coh(t, cr, ci, d, N, sc, use, fc, f0, ax, P, tasc, k):
    nd = len(N); R = np.zeros(nd); I = np.zeros(nd); W = 2*np.pi/P
    for i in range(len(t)):
        if not use[d[i]]: continue
        ph = 2*np.pi*((f0-fc)*t[i] - f0*ax*np.sin(W*(t[i]-tasc)) + (k-1)*f0*sc[i])
        c, s = np.cos(ph), np.sin(ph); R[d[i]] += cr[i]*c+ci[i]*s; I[d[i]] += ci[i]*c-cr[i]*s
    out = np.zeros(nd)
    for j in range(nd):
        if use[j] and N[j] > 0: out[j] = 2*(R[j]**2+I[j]**2)/N[j]
    return out, R, I
def power(ch, p, use=None, k=1.0, full=False):
    """Leahy power per dwell for p=(f0, ax, P, tasc)."""
    use = np.ones(ch['nd'], bool) if use is None else use
    N = np.bincount(ch['d'], ch['n'], minlength=ch['nd'])
    o, R, I = _coh(ch['t'], ch['c'].real.copy(), ch['c'].imag.copy(), ch['d'], N, ch['sc'], use, ch['fc'], *map(float, p), float(k))
    return (o, R, I, N) if full else o
@nb.njit(parallel=True, fastmath=True)
def _semi(re, im, tm, cp, seg, N, fc, f0s, xs, Ws, phs, nph):
    """Sum of 128-s powers for every orbit in the bank; returns the best for each orbital frequency."""
    nW = len(Ws); out = np.zeros((nW, 4))
    ns = len(N); nf = re.shape[1]; df = f0s[1]-f0s[0]
    for w in nb.prange(nW):
        b = 0.; 
        for x in range(xs.shape[1]):
            K = xs[w, x]
            for p in range(nph if K > 0 else 1):
                off = np.empty(ns)
                for j in range(ns): off[j] = -K*np.cos(Ws[w]*tm[j]+phs[p])
                sh = np.empty(ns, np.int64)
                for j in range(ns): sh[j] = int(np.round(off[j]/df))
                for f in range(nf//4, 3*nf//4):
                    s = 0.
                    for j in range(ns): s += re[j, f+sh[j]]
                    if s > b: b = s; out[w, 0] = s; out[w, 1] = f0s[f]; out[w, 2] = K; out[w, 3] = phs[p]
    return out
def _phase(t, sc, fc, p, k): return (p[0]-fc)*t - p[0]*p[1]*np.sin(2*np.pi/p[2]*(t-p[3])) + (k-1)*p[0]*sc
def rebase(ch, p0, dt=12.0, k=1.0, use=None):
    """Turn the 1-s sums into 12-s sums that follow the orbit p0; small changes around p0 are then quick to evaluate."""
    t, c, n, d, sc = ch['t'], ch['c'], ch['n'], ch['d'], ch['sc']
    if use is not None: m = use[d]; t, c, n, d, sc = t[m], c[m], n[m], d[m], sc[m]
    z = c*np.exp(-2j*np.pi*_phase(t, sc, ch['fc'], p0, k)); key = d*10**9+np.floor(t/dt).astype(np.int64); u, i = np.unique(key, return_inverse=True)
    w = np.bincount(i, n); tm = np.bincount(i, n*t)/w; N = np.bincount(d, n, minlength=ch['nd'])
    return dict(t=tm, cr=np.bincount(i, z.real), ci=np.bincount(i, z.imag), d=(u//10**9), N=N, sc=np.bincount(i, n*sc)/w, ph0=None, p0=np.array(p0, float), k=k)
@nb.njit(fastmath=True)
def _rp(t, cr, ci, d, N, sc, p, p0, k, k0):
    nd = len(N); R = np.zeros(nd); I = np.zeros(nd); W = 2*np.pi/p[2]; W0 = 2*np.pi/p0[2]
    for i in range(len(t)):
        ph = 2*np.pi*((p[0]-p0[0])*t[i]-p[0]*p[1]*np.sin(W*(t[i]-p[3]))+p0[0]*p0[1]*np.sin(W0*(t[i]-p0[3]))+((k-1)*p[0]-(k0-1)*p0[0])*sc[i])
        c, s = np.cos(ph), np.sin(ph); R[d[i]] += cr[i]*c+ci[i]*s; I[d[i]] += ci[i]*c-cr[i]*s
    S = 0.
    for j in range(nd):
        if N[j] > 0: S += 2*(R[j]**2+I[j]**2)/N[j]
    return S
def rpower(b, p, k=1.0): return _rp(b['t'], b['cr'], b['ci'], b['d'], b['N'], b['sc'], np.asarray(p, float), b['p0'], float(k), float(b['k']))
def semi_search(ch, use=None, half=0.25, Pmin=2000., Pmax=100000., seg=128.0, fd=FD, sector=(0, 1)):
    """Orbit bank on 128-s powers around ch['fc']. Returns, per orbital period, score and (f0, ax, P, tasc)."""
    use = np.ones(ch['nd'], bool) if use is None else use
    df = 1/256; f = np.arange(-2*half, 2*half+df/2, df); Pw, tm = [], []
    for d in np.where(use)[0]:
        m = ch['d'] == d; t = ch['t'][m]; c = ch['c'][m]; n = ch['n'][m]; key = ((t-t[0])//seg).astype(int)
        for j in np.unique(key):
            q = key == j
            if q.sum() < 40: continue
            Pw.append(2*abs(np.exp(-2j*np.pi*np.outer(f, t[q]-t[q][0]))@c[q])**2/n[q].sum()); tm.append(t[q].mean())
    Pw = np.array(Pw); tm = np.array(tm); span = np.ptp(tm); t0 = tm.mean(); tol = 0.25
    kmax = lambda W: min(fd/W, half*0.99)
    W = [2*np.pi/Pmax]
    while W[-1] < 2*np.pi/Pmin: W.append(W[-1]+tol*np.sqrt(12)*df/max(kmax(W[-1]), df)/span*2)
    W = np.array(W); nk = 24; xs = np.array([np.linspace(0, kmax(w), nk) for w in W]); phs = np.arange(48)*2*np.pi/48; phs = phs[48*sector[0]//sector[1]:48*(sector[0]+1)//sector[1]]; nph = len(phs)
    o = _semi(Pw, Pw, tm-t0, 0, seg, np.ones(len(tm)), ch['fc'], f, xs, W, phs, nph)
    P = 2*np.pi/W; f0 = ch['fc']+o[:, 1]; ax = o[:, 2]*P/2/np.pi/f0
    # frequency offset -K cos(W t + ph) <=> delay ax sin(W (t-tasc)), W(t-tasc) = W (t-t0)+ph
    tasc = t0-o[:, 3]/W
    return o[:, 0], np.array([f0, ax, P, tasc]).T, len(tm)
def refine(ch, p0, use=None, k=1.0, P_fixed=None, freek=False, iters=2, stages=(256., 1024., None)):
    """Climb from 128-s to full-dwell coherence by repeated simplex fits. Returns best p, summed power."""
    from scipy.optimize import minimize
    use = np.ones(ch['nd'], bool) if use is None else use; f0, ax, P, ta = p0; tm = ch['t'].mean(); W0 = 2*np.pi/P
    span = np.ptp(ch['t'][use[ch['d']]]) ; L0 = W0*(tm-ta)
    sub = {}
    def split(seg):
        if seg not in sub:
            if seg is None: sub[seg] = (ch, use)
            else:
                d = ch['d']*100000 + ((ch['t']-ch['t'][0])//seg).astype(int); u, inv = np.unique(d, return_inverse=True)
                sub[seg] = (dict(ch, d=inv.astype(np.int64), nd=len(u)), use[u//100000])
        return sub[seg]
    def unpack(q):
        W = W0 if P_fixed else W0+q[3]*0.2/span
        return (f0+q[0]*1e-4, abs(ax)*1.0+q[1]*2e-4*300/f0, 2*np.pi/W, tm-(L0+q[2]*0.02)/W), (1.0+q[-1]*0.1 if freek else k)
    n = 3+(P_fixed is None)+freek; q = np.zeros(n)
    for seg in stages:
        c, us = split(seg); s0 = unpack(q); b = rebase(c, s0[0], k=s0[1], use=us); g = lambda q: -rpower(b, *unpack(q))
        step = 8. if seg == 256. else 3. if seg else 1.
        for _ in range(iters):
            s = np.vstack([q, q+np.eye(n)*step]); r = minimize(g, q, method='Nelder-Mead', options=dict(initial_simplex=s, maxiter=400*n, xatol=5e-3, fatol=5e-3)); q = r.x
    p, kk = unpack(q); S = power(ch, p, use, kk).sum(); return (np.array(p), S, kk) if freek else (np.array(p), S)
def _ref(a): return refine(*a)
def orbit_fit(ch, use=None, ntop=32, sectors=1, **kw):
    """Bank search, then coherent refinement of the best orbital periods (local peaks)."""
    seeds = []
    for i in range(sectors):
        s, p, nseg = semi_search(ch, use, sector=(i, sectors), **kw); pk = [j for j in range(len(s)) if s[j] == s[max(0, j-2):j+3].max()]
        seeds += [p[j] for j in sorted(pk, key=lambda j: -s[j])[:ntop]]
    import multiprocessing as mp
    rpower(rebase(ch, seeds[0]), seeds[0])   # compile before forking
    with mp.get_context('fork').Pool(int(os.environ.get('RX_PROCS', 4))) as pool: r = pool.map(_ref, [(ch, q, use) for q in seeds], 2)
    r.sort(key=lambda x: -x[1])
    return r, (s, p, nseg)

def pick(ev, thin=None, dwells=None, seed=1):
    """Keep a random fraction of the events and/or some dwells (renumbered)."""
    m = np.ones(len(ev['t']), bool)
    if thin: m &= np.random.default_rng(seed).random(len(m)) < thin
    if dwells is not None: m &= np.isin(ev['dw'], dwells)
    for k in ('t', 'raw', 'sc', 'pcu', 'dw'): ev[k] = ev[k][m]
    ev['dw'] = np.unique(ev['dw'], return_inverse=True)[1]; o = ev['t'][0]; ev['t'] = ev['t']-o; ev['tb0'] += o
    return ev

def grid_chunks(ev, freqs, use=None):
    """1-s sums at many whole-number frequencies at once (FFT of 1-s stretches). Column j belongs to freqs[j] Hz."""
    t, d = ev['t'], ev['dw']; sc = ev['sc']
    if use is not None: m = use[d]; t, d, sc = t[m], d[m], sc[m]
    key = np.floor(t).astype(np.int64); u, st = np.unique(key, return_index=True); en = np.r_[st[1:], len(t)]; Z = np.zeros((len(u), len(freqs)), np.complex64); f = np.asarray(freqs, int); n = en-st
    for a in range(0, len(u), 512):
        b = min(a+512, len(u)); s, e = st[a], en[b-1]; row = np.repeat(np.arange(b-a), n[a:b]); h = np.bincount(row*8192+((t[s:e]-key[s:e])*8192).astype(int), minlength=(b-a)*8192).reshape(b-a, 8192)
        Z[a:b] = np.fft.rfft(h.astype(np.float32), axis=1)[:, f]*np.exp(-1j*np.pi*f/8192)
    return dict(t=u+0.5, Z=Z, n=n.astype(float), d=d[st].astype(np.int64), sc=sc[st], nd=int(ev['dw'].max())+1)
