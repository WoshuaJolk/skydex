"""Screen catalogued small bodies for quasi-satellites of a planet.
usage: qs_screen.py planet table.json out.json [part nparts]
A body is flagged when its mean longitude relative to the planet is, right now, swinging
through zero: the last and next turning points lie on opposite sides of the planet."""
import sys, json, collections, numpy as np, rebound, naif_de440
from jplephem.spk import SPK
AU = 149597870.7; k = 0.01720209895
K = SPK.open(naif_de440.de440)
eps = np.radians(84381.448/3600)
Rx = np.array([[1,0,0],[0,np.cos(eps),np.sin(eps)],[0,-np.sin(eps),np.cos(eps)]])
IM = [6023600, 408523.71, 328900.56, 3098708, 1047.3486, 3497.898, 22902.98, 19412.24]
NAMES = ['mercury','venus','earth','mars','jupiter','saturn','uranus','neptune']
# years each way, step (days), sampling (years), smoothing (years)
CFG = dict(venus=(300,1.5,.25,1), earth=(300,2,.25,1), mars=(2500,3,1,4), jupiter=(1500,20,1,24),
           saturn=(4000,25,2,60), uranus=(20000,40,10,130), neptune=(40000,40,20,240))

def state(b, t):
    r, v = K[0, b].compute_and_differentiate(t); return Rx@r/AU, Rx@v/AU

def make_sim(pl, ep):
    """Sun and planets at ep; giants-only runs fold the inner planets into the Sun."""
    s = rebound.Simulation(); s.G = k*k
    inner = 0 if NAMES.index(pl) < 4 else 4
    r, v = state(10, ep); s.add(m=1+sum(1/m for m in IM[:inner]), x=r[0],y=r[1],z=r[2],vx=v[0],vy=v[1],vz=v[2])
    for b in range(inner, 8):
        r, v = state(b+1, ep); s.add(m=1/IM[b], x=r[0],y=r[1],z=r[2],vx=v[0],vy=v[1],vz=v[2])
    s.N_active = s.N
    return s, NAMES.index(pl)-inner+1

def meanlon(P, V):
    """mean longitude (deg) and semi-major axis from heliocentric state arrays"""
    mu = k*k; r = np.linalg.norm(P,axis=1); v2 = (V**2).sum(1); a = 1/(2/r-v2/mu)
    h = np.cross(P,V); hn = np.linalg.norm(h,axis=1)
    ev = np.cross(V,h)/mu - P/r[:,None]; e = np.linalg.norm(ev,axis=1)
    inc = np.arccos(h[:,2]/hn); Om = np.arctan2(h[:,0],-h[:,1])
    n = np.c_[np.cos(Om),np.sin(Om),0*Om]; m = np.cross(h/hn[:,None],n)
    w = np.arctan2((ev*m).sum(1),(ev*n).sum(1)); th = np.arctan2((P*m).sum(1),(P*n).sum(1)); f = th-w
    with np.errstate(all='ignore'):
        E = 2*np.arctan2(np.sqrt(1-e)*np.sin(f/2),np.sqrt(1+e)*np.cos(f/2)); M = E-e*np.sin(E)
    return np.degrees(Om+w+M), a

def add(s, a, e, i, Om, w, M):
    # the elements are for the Sun alone, so use its mass here even when the model Sun also holds the inner planets
    sun = s.particles[0].copy(); sun.m = 1.
    s.add(primary=sun, m=0, a=a, e=e, inc=i, Omega=Om, omega=w, M=M)

def track(pl, ep, els, yrs, dt, samp, integrator='whfast'):
    """relative mean longitude (unwrapped, deg), shape (n, times); times run -yrs..yrs"""
    half = {}
    for sg in (1,-1):
        s, ip = make_sim(pl, ep); na = s.N
        for el in els: add(s, *el)
        s.move_to_com(); s.testparticle_type = 0
        if integrator == 'whfast':
            s.integrator = 'whfast'; s.integrator.coordinates = 'democraticheliocentric'
        else: s.integrator = 'ias15'
        s.dt = sg*dt; T = np.arange(0, yrs+1e-6, samp)*365.25*sg
        X = np.empty((len(els), len(T)), np.float32); P = np.empty((s.N,3)); V = np.empty((s.N,3))
        for q, t in enumerate(T):
            s.integrate(t, exact_finish_time=int(integrator!='whfast'))
            s.serialize_particle_data(xyz=P, vxvyvz=V)
            l, a = meanlon(P[1:]-P[0], V[1:]-V[0]); X[:,q] = (l[na-1:]-l[ip-1]) % 360
        half[sg] = X
    u = np.concatenate([half[-1][:,:0:-1], half[1]], 1).astype(float)
    c = half[1].shape[1]-1
    return u, c

def smooth(row, c, w):
    row = np.where(np.isfinite(row), row, 0)
    u = np.degrees(np.unwrap(np.radians(row)))
    if w > 1:
        p = np.pad(u, (w//2, w-1-w//2), 'edge'); u = np.convolve(p, np.ones(w)/w, 'valid')
    return u - 360*np.round(u[c]/360)

def turning(u, th=5.):
    """zigzag turning points with at least th degrees between them"""
    out = []; hi = lo = 0; d = 0
    for j in range(1, len(u)):
        if u[j] > u[hi]: hi = j
        if u[j] < u[lo]: lo = j
        if d >= 0 and u[hi]-u[j] > th: out.append(hi); d = -1; lo = j; hi = j
        elif d <= 0 and u[j]-u[lo] > th: out.append(lo); d = 1; hi = j; lo = j
    return out

def classify(u, c, samp):
    """returns None, or a dict describing the quasi-satellite spell that includes now"""
    tp = turning(u); prev = [j for j in tp if j <= c]; nxt = [j for j in tp if j > c]
    if np.abs(u).max() < 25: return dict(back=c*samp, ahead=(len(u)-1-c)*samp, lo=u.min(), hi=u.max(), swings=len(tp))
    if not prev or not nxt: return None
    # the unbroken run of turning points around now that never reaches the far side of the Sun
    i, j = len(prev)-1, len(prev)
    if max(abs(u[tp[i]]), abs(u[tp[j]])) > 178: return None
    while i > 0 and abs(u[tp[i-1]]) < 178: i -= 1
    while j < len(tp)-1 and abs(u[tp[j+1]]) < 178: j += 1
    # swings that pass through the planet's own longitude, at or before now and at or after now
    # (a slow second rhythm can keep a true quasi-satellite, such as Zoozve, on one side for a while)
    x = [n for n in range(i, j) if u[tp[n]]*u[tp[n+1]] < 0]; mid = len(prev)-1
    before = [n for n in x if n <= mid]; after = [n for n in x if n >= mid]
    if not before or not after: return None
    lo, hi = before[-1], after[0]
    while lo > i and lo-1 in x: lo -= 1
    while hi+1 < j and hi+1 in x: hi += 1
    seg = u[tp[lo]:tp[hi+1]+1]
    return dict(back=(c-tp[lo])*samp, ahead=(tp[hi+1]-c)*samp, lo=seg.min(), hi=seg.max(), swings=hi+1-lo,
                oneside=after[0]-before[-1])

def elements(r):
    e,a,i,om,w,ma = float(r[4]),float(r[5]),*[float(x) for x in (r[7],r[8],r[9],r[10])]
    if a <= 0 or e >= 1: return None
    return (a,e,*np.radians([i,om,w,ma]))

if __name__ == '__main__':
    pl, tab, out = sys.argv[1:4]; part, n = (int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,1)
    yrs, dt, samp, sm = CFG[pl]; G = collections.defaultdict(list)
    rows = [r for r in json.load(open(tab))['data'] if elements(r)]
    rows.sort(key=lambda r: r[3])
    for r in rows[part::n]: G[float(r[3])].append(r)
    res = []
    for ep, L in G.items():
        u, c = track(pl, ep, [elements(r) for r in L], yrs, dt, samp)
        for r, x in zip(L, u):
            y = smooth(x, c, max(1,int(sm/samp))); q = classify(y, c, samp)
            if q: res.append(dict(row=r, now=float(y[c]), **{a:float(b) for a,b in q.items()}))
    json.dump(res, open(out,'w')); print(pl, part, 'screened', len(rows[part::n]), 'flagged', len(res), flush=True)
