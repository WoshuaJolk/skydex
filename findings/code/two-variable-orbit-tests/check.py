"""Two conditional orbit tests. Run offline with NumPy and SciPy."""
import csv
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
G = 4.30091e-6
CONV = 977.79222  # Myr in 1 kpc / (km/s)
SUN = np.array([-8.122, 0., 0.0208])
VSUN = np.array([12.9, 245.6, 7.78])
ROT = np.array([[-0.05487556, -0.87343709, -0.48383502],
                [0.49410943, -0.44482963, 0.74698224],
                [-0.86766615, -0.19807637, 0.45598378]])


def rows(name):
    with (HERE / name).open(encoding="utf-8-sig") as f:
        return [{k: v if k in ("name", "source_id", "obsid", "designation",
                               "class", "subclass", "obsdate") else float(v)
                 for k, v in r.items()} for r in csv.DictReader(f)]


stars = rows("astrometry.csv")
cluster = rows("cluster.csv")[0]
spectra = rows("spectra.csv")


def state(r, distance, pmra, pmdec, rv):
    a, b = np.deg2rad([r["ra"], r["dec"]])
    n = ROT @ [np.cos(a)*np.cos(b), np.sin(a)*np.cos(b), np.sin(b)]
    east = ROT @ [-np.sin(a), np.cos(a), 0.]
    north = np.cross(n, east)
    d, x, y, z = [np.atleast_1d(v)[:, None] for v in (distance, pmra, pmdec, rv)]
    return SUN+d*n, VSUN+z*n+4.74047*d*(east*x+north*y)


def acc(x, disk):
    a, b, c = x.T
    r = np.maximum(np.linalg.norm(x, axis=1), 1.e-7)
    s = np.hypot(c, .28)
    f = -G*6.8e10*disk/(a*a+b*b+(3+s)**2)**1.5
    halo = -G*6.e11*(np.log1p(r/16)-r/(16+r))/r**3
    bulge = -G*5.e9/(r*(r+.5)**2)
    u = x*(f+bulge+halo)[:, None]
    u[:, 2] += f*3*c/s
    return u


def initial(index, count=0, scatter=0., seed=0, xp=False, single=None):
    r = stars[index]
    values = [299792.458*z["z"] for z in spectra if z["source_id"] == r["source_id"]]
    rv = np.median(values) if single is None else values[single]
    ma, mb = r["pmra"], r["pmdec"]
    p = r["parallax"]
    if count:
        rng = np.random.default_rng(seed)
        a, b, c = [r[k+"_corr"] for k in ("parallax_pmra", "parallax_pmdec", "pmra_pmdec")]
        sig = np.array([r[k+"_error"] for k in ("parallax", "pmra", "pmdec")])
        cov = np.outer(sig, sig)*np.array([[1,a,b], [a,1,c], [b,c,1]])
        p, ma, mb = rng.multivariate_normal([p,ma,mb], cov, count).T
        rv = rng.normal(rv, scatter, count)
        assert np.all(p > 0)
    dist = r["distance_gspphot"]/1000 if xp else 1/p
    x, v = state(r, dist, ma, mb, rv)
    if index == 0:
        return x, v
    m = cluster
    d, ra, dec, velocity = [m[k] for k in ("distance", "pmra", "pmdec", "rv")]
    if count:
        d = rng.normal(d, m["distance_error"], count)
        velocity = rng.normal(velocity, m["rv_error"], count)
        sig = np.array([m["pmra_error"], m["pmdec_error"]])
        ra, dec = rng.multivariate_normal([ra,dec], np.outer(sig,sig) *
                                         [[1,m["corr"]],[m["corr"],1]], count).T
    q, w = state(m, d, ra, dec, velocity)
    return np.vstack([x, q]), np.vstack([v, w])


def offset(x, index):
    return x if index == 0 else x[:len(x)//2]-x[len(x)//2:]


def leapfrog(index, disk=1., step=-.05, **kw):
    x, v = initial(index, **kw)
    end = (30,100)[index]
    h = step/CONV
    v += .5*h*acc(x,disk)
    r = offset(x,index).copy()
    best = np.sum(r*r,axis=1)
    time = np.zeros_like(best)
    for k in range(round(end/abs(step))):
        x += h*v
        v += h*acc(x,disk)
        # Closest point along the drift step, including both endpoints.
        nxt = offset(x,index)
        delta = nxt-r
        f = np.clip(-np.sum(r*delta,axis=1)/np.sum(delta**2,axis=1),0,1)
        d2 = np.sum((r+delta*f[:,None])**2,axis=1)
        time = np.where(d2 < best, (k+f)*abs(step), time)
        best = np.minimum(best, d2)
        r = nxt.copy()
    return 1000*np.sqrt(best), time


def adaptive(index, disk=1., times=None, **kw):
    x, v = initial(index, **kw)
    m = x.size
    def rhs(t, y):
        return -np.r_[y[m:],acc(y[:m].reshape(-1,3),disk).ravel()]/CONV
    end = (30,100)[index]
    sol = solve_ivp(rhs,(0,end),np.r_[x.ravel(),v.ravel()],method="DOP853",
                    rtol=1e-10,atol=1e-12,dense_output=True)
    assert sol.success
    def sep(t):
        return np.linalg.norm(offset(sol.sol(t)[:m].reshape(-1,3),index))
    if times is not None:
        return np.array([sep(t) for t in times])*1000
    grid = np.linspace(0,end,10*end+1)
    j = np.argmin([sep(t) for t in grid])
    opt = minimize_scalar(sep, bounds=(grid[max(0,j-1)], grid[min(len(grid)-1,j+1)]),
                          method="bounded")
    return opt.fun*1000, opt.x


def run():
    for index in (0,1):
        print(stars[index]["source_id"], "GC" if index==0 else "M4")
        for disk in (.8,1.,1.2):
            d, t = adaptive(index,disk)
            ld, lt = leapfrog(index,disk)
            print("disk scale %.1f  %.2f pc  %.3f Myr  step check %.2f pc" %
                  (disk,d,t,ld[0]))
            assert abs(ld[0]-d)<1.
        print("GSP distance pc, Myr", adaptive(index,xp=True))
        print("forward pc",leapfrog(index,step=.05)[0][0])
        if index==0:
            for k in range(2):
                print("one spectrum pc, Myr",adaptive(index,single=k))
        for scatter in ((25,50) if index==0 else (30,60)):
            x, _ = leapfrog(index,count=5000,scatter=scatter,seed=37214514+index)
            print("RV width",scatter,"pc quantiles 5/50/95",np.percentile(x,[5,50,95]),
                  "counts <10/50/100 pc",[(x<cut).sum() for cut in (10,50,100)])


if __name__ == "__main__":
    run()
