"""Independent clock checks in the public ZTF light curves."""
from pathlib import Path
from scipy.optimize import minimize, minimize_scalar
import numpy as np
import pandas as pd
from timing import (bjd_minus_hjd, REF, PULSE, DAY, YEAR, PERIOD, wrap,
                    period_rate, curvature)

TAU = 2 * np.pi
HERE = Path(__file__).resolve().parent


def ztf_input(cache):
    cat = pd.read_csv(cache / "ztf53180626.csv")
    ids = pd.read_csv(HERE / "exposures.csv")
    # Pin public exposure and object IDs so later archive additions do not change the test.
    source = ids.merge(cat, on=["oid", "expid"], validate="one_to_one")
    assert len(source) == len(ids) == 1414
    assert source.expid.nunique() == len(source)
    assert (source.catflags == 0).all() and (source.exptime == 30).all()
    source["t"] = (source.hjd - REF) + bjd_minus_hjd(source.hjd.values) / DAY
    source["night"] = np.floor(source.mjd).astype(int)
    source["season"] = np.floor(2019.5 + (source.hjd - 2458484.5) / YEAR).astype(int)
    source["group"] = source.oid.astype(str) + "_" + source.season.astype(str)
    return source


class Ground:
    """OLS, free zero points per object and season, shared sinusoid.

    Profiling out the group means of both data and design allows direct
    searches of (A,B) in the delay A x^2 + B x, where x is in Julian years.
    A trial 2-vector of sine/cosine coefficients gives a free amplitude
    and phase (constant offset) for each tested timing law.
    """
    def __init__(self, source):
        d = source.sort_values(["group", "t"]).copy()
        self.t = np.asarray(d.t)
        self.hjd = np.asarray(d.hjd)
        self.x = self.t / YEAR
        self.n = len(d)
        _, ix = np.unique(d.group, return_index=True)
        self.ix = np.sort(ix)
        self.counts = np.diff(np.r_[self.ix, len(d)])
        self.y = -np.asarray(d.mag)
        self.y -= np.repeat(np.add.reduceat(self.y, self.ix) / self.counts,
                            self.counts)
        self.phase = np.exp(1j * TAU * (self.t * DAY / PULSE))
        self.sst = self.y @ self.y
        self.nights = np.unique(d.night.values, return_inverse=True)[1]

    def score(self, phasors, coefficients=False):
        """Improvement in residual sum of squares over group means alone."""
        sums = np.add.reduceat(phasors, self.ix, axis=-1)
        trace = self.n - np.sum(abs(sums)**2 / self.counts, axis=-1)
        cross = (np.sum(phasors**2, axis=-1) -
                 np.sum(sums**2 / self.counts, axis=-1))
        xx, yy, xy = (trace + cross.real) / 2, (trace - cross.real) / 2, cross.imag / 2
        rhs = phasors @ self.y
        det = xx * yy - xy * xy
        u = (rhs.real * yy - rhs.imag * xy) / det
        v = (rhs.imag * xx - rhs.real * xy) / det
        gain = u * rhs.real + v * rhs.imag
        if coefficients:
            return gain, u + 1j * v
        return gain

    def test(self, delay):
        z = self.phase * np.exp(-1j * TAU * delay / PULSE)
        gain, coef = self.score(z, True)
        return dict(gain_pct=100 * gain / self.sst,
                    lag=np.angle(coef)*PULSE/TAU, mmag=1000*abs(coef))

    def refit(self, a, b):
        def loss(p):
            z = self.phase * np.exp(-1j*TAU/PULSE * (p[0]*self.x**2+p[1]*self.x))
            return -self.score(z)
        fit = minimize(loss, [a,b], method="Nelder-Mead",
                       options={"initial_simplex": [[a,b], [a+1,b], [a,b+3]]})
        if not fit.success:
            raise RuntimeError("Quadratic search did not converge")
        return fit.x

    def search(self, stop=lambda: None):
        """Search the local pulse band for the best linear and quadratic clocks.

        A spans +/-100 s/yr^2, B spans +/-5000 s/yr. Step sizes cause
        <0.08 cycle phase error at either edge of the data after rounding
        each parameter to the nearest grid value.
        """
        b = np.arange(-5000., 5001., 5.)
        a = np.arange(-100., 100.01, 1.25)
        # Factor the two-dimensional grid into two banks of complex exponentials.
        bank = self.phase * np.exp(-1j*TAU/PULSE * np.outer(b,self.x))
        all_scores = []
        for aa in a:
            stop()
            phase = np.exp(-1j*TAU/PULSE * aa*self.x**2)
            all_scores.append(self.score(bank*phase))
        grid = np.array(all_scores)
        i,j = np.unravel_index(grid.argmax(), grid.shape)
        aa,bb = self.refit(a[i], b[j])
        linear = grid[a == 0][0]
        p = b[linear.argmax()]
        b0 = minimize_scalar(lambda k: -self.test(k*self.x)["gain_pct"],
                             bounds=(p-5,p+5), method="bounded").x
        return aa,bb,b0

    def uncertainty(self, aa, bb, delay, n_rep=1000, stop=lambda: None):
        """Poisson bootstrap of nights, refit nuisance means and local phase law.

        The quadratic refits stay in the selected solution basin. This
        estimates within-basin scatter. It is not a global false-alarm test.
        """
        gen = np.random.default_rng(145)
        u = self.x
        out = []
        for k in range(n_rep):
            if k % 20 == 0:
                stop()
            w = gen.poisson(1., self.nights.max()+1)[self.nights]
            den = np.maximum(np.add.reduceat(w,self.ix), 1)

            def subtract(arr):
                m = np.add.reduceat(w*arr,self.ix) / den
                return arr - np.repeat(m,self.counts)

            weighted_y = w * subtract(self.y)
            def score(dt):
                v = subtract(self.phase * np.exp(-1j*TAU/PULSE*dt))
                x, y = v.real, v.imag
                wx, wy = w*x, w*y
                xx, yy, xy = wx@x, wy@y, wx@y
                rhs = v @ weighted_y
                det = xx * yy - xy * xy
                coef = complex(rhs.real*yy - rhs.imag*xy,
                               rhs.imag*xx - rhs.real*xy)/det
                return (coef * rhs.conjugate()).real, coef

            def loss(par):
                return -score(par[0]*u**2 + par[1]*u)[0]

            fit = minimize(loss,[aa,bb],method="Nelder-Mead",
                           options={"xatol":.0005, "initial_simplex":
                                    [[aa,bb], [aa+1,bb], [aa,bb+3]]})
            if not fit.success:
                raise RuntimeError("Bootstrap refit failed")
            a,b = fit.x
            _, z = score(delay)
            out.append([period_rate(a/YEAR**2)*1000, b,
                        np.angle(z)*PULSE/TAU, abs(z)*1000])
        return np.array(out)


def historical(g):
    """Breus et al. arXiv:1306.4665, eqs. 6-8. Assume published HJD UTC.

    Use the historical predictions directly as phases of the observed data.
    Convert them to delays modulo the pulse relative to the BJD reference.
    A common lag is fitted for each model, removing any fixed epoch shift.
    """
    gt = g.hjd
    x = (gt - 2452867.07807) / PERIOD
    het = gt - 2449681.46389
    ret = {
        "Breus 6": (gt - 2452867.07807
                    - ((.006313147426 - PERIOD)*x - 659e-18*x**2)),
        "Breus 7": (gt - 2452867.07807
                    - ((.006313147760 - PERIOD)*x - 502e-18*x**2 - 239e-23*x**3)),
        "Breus 8": (het - PERIOD * (-.00049 + .0000002*(gt - 2452881)
                         + .0315*np.cos(TAU*(gt - 2452389)/2268))),
    }
    return {name: wrap((g.t - val)*DAY) for name,val in ret.items()}


def ground_results(cache, rows, model, stop=lambda: None):
    d = ztf_input(cache)
    g = Ground(d)
    print("ZTF",len(d),"exposures in",d.night.nunique(),"nights")
    print(d.groupby(["oid","filtercode"]).agg({"hjd":["min","max","size"]}))
    a, b, linear = g.search(stop)
    delay = np.polyval(model, g.t)
    score = g.test(delay)
    candidates = {
        "TESS interpolation": delay,
        "fixed 545.45593536 s": np.zeros_like(g.t),
        "fixed 545.480 s": g.t * DAY * (1 - 2*PULSE/545.480),
        "ZTF best constant P": linear*g.x,
        "ZTF best quadratic": a*g.x**2 + b*g.x,
        **historical(g)}
    summary = [dict(method=k, n=g.n, **g.test(dt))
               for k,dt in candidates.items()]
    print("ZTF grid then refinement, A,B",a,b,"best linear B",linear)
    print("ZTF best equivalent spin period at reference epoch (s)",
          2*PULSE/(1-b/(YEAR*DAY)))
    print("ZTF rate (ms/yr)",1000*period_rate(a/YEAR**2))
    print("Best constant period (s)",2*PULSE/(1-linear/(YEAR*DAY)))

    short = d.copy()
    short["group"] = (short.oid.astype(str)+"_"+
                      np.floor(short.t/30).astype(int).astype(str))
    for name,piece in [("g",d.loc[d.filtercode=="zg"]),
                       ("r",d.loc[d.filtercode=="zr"]),
                       ("before S19",d[d.hjd < 2458810]),
                       ("after S73",d[d.hjd > 2460320]),
                       ("30-day groups",short),
                       ("clipped",d[np.abs(d.mag - d.groupby("group").mag.transform("median")) < .4])]:
        h = Ground(piece)
        # Do not infer a secular derivative from the short edge subsets.
        dt = np.polyval(model,h.t)
        local = h.test(dt)
        errors = []
        for omit in piece.night.unique():
            jk = Ground(piece[piece.night != omit])
            errors.append(jk.test(np.polyval(model,jk.t))["lag"]-local["lag"])
        jk_err = np.std(wrap(np.array(errors)))*np.sqrt(len(errors)-1)
        rate = np.nan
        if name not in ("before S19", "after S73"):
            aa,bb = h.refit(a,b)
            rate = 1000*period_rate(aa/YEAR**2)
        summary.append(dict(method=name, n=h.n, **local, lag_jk=jk_err,
                            ztf_ms_year=rate))
    fits = pd.DataFrame(summary)
    print(fits.round(4).to_string(index=False))

    # Relative pulse counts across the two gaps. A filled cycle adds +PULSE
    # to the corresponding timing residual and all subsequent ones.
    main = rows[(rows.test == "SAP") & (rows["product"] != "59fast")]
    alias = []
    for j in range(-12,13):
        for k in range(-12,13):
            q = curvature(main.t.to_numpy(),
                          main.oc.to_numpy()+PULSE*np.array([0,j,j+k]))
            pred = np.polyval(np.polyder(q),main.t)
            alias.append(dict(j=j,k=k,**g.test(np.polyval(q,g.t)),
                         slope_cost=np.sum(((main.slope-pred)/main.e_slope)**2)))
    paths = pd.DataFrame(alias).sort_values("gain_pct",ascending=False)
    print("Top paths",paths.head().round(4).to_string(index=False))
    print("Best TESS local slope paths",
          paths.nsmallest(3,"slope_cost").round(4).to_string(index=False))
    boot = g.uncertainty(a,b,delay,stop=stop)
    print("Within-basin bootstrap rate [ms/yr], B, fixed-model lag [s] and amplitude [mmag]")
    print(np.percentile(boot,[2.5,16,50,84,97.5],axis=0))
    print("Fixed-model ZTF lag",score["lag"],"sd",boot[:,2].std(ddof=1))
    return d, fits, paths, boot, (a,b,linear)
