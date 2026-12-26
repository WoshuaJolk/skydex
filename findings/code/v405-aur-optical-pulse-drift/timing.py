"""V405 Aur. All reported times use BJD TDB unless explicitly marked HJD UTC."""
from urllib.parse import urlencode
from urllib.request import urlopen
from hashlib import sha256
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import get_body_barycentric, SkyCoord

RA, DEC = 89.497055774578, 53.8958126847576
DAY, YEAR = 86400., 365.25
REF, PERIOD = 2459500.002, 0.0063131474  # arbitrary phase origin, reference spin in days
PULSE = PERIOD * DAY / 2
DIRECTION = SkyCoord(RA, DEC, unit="deg").cartesian.xyz.value
PRODUCTS = {
    "19": ("tess2019331140908-s0019-0000000053180626-0164-s_lc.fits",
           "eb16460585c2cc754517aa4c6f6f9a6dfa8b92f1aa0fc47e7230f4b57a940928"),
    "59": ("tess2022330142927-s0059-0000000053180626-0248-s_lc.fits",
           "177006ade5df0c546d142c749bf762f9321a74311bc05bf6ae456e3fd2c1835d"),
    "73": ("tess2023341045131-s0073-0000000053180626-0268-s_lc.fits",
           "1ba76e584850d9ab2c8fa948e4b0ca49664044e8f0629d547e1272fd5f56c85a"),
    "59fast": ("tess2022330142927-s0059-0000000053180626-0248-a_fast-lc.fits",
               "08eecf295285d1b3f9c8bf3c49e1ff59eeb7d1d21f36d0c49d4108b489e1c8ec"),
}


def retrieve(url, path):
    if not path.exists():
        with urlopen(url, timeout=180) as handle:
            content = handle.read()
        path.write_bytes(content)


def download(cache):
    cache.mkdir(exist_ok=True, parents=True)
    for filename, checksum in PRODUCTS.values():
        path = cache / filename
        sector = filename.split("-")[1]
        url = ("https://stpubdata.s3.amazonaws.com/tess/public/tid/"
               f"{sector}/0000/0000/5318/0626/{filename}")
        retrieve(url, path)
        if sha256(path.read_bytes()).hexdigest() != checksum:
            raise ValueError("Unexpected file contents for " + filename)
    query = urlencode(dict(POS=f"CIRCLE {RA:.7f} {DEC:.7f} 0.001", FORMAT="csv"))
    retrieve("https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?" + query,
             cache / "ztf53180626.csv")


def bjd_minus_hjd(hjd):
    """HJD UTC -> BJD TDB correction, in seconds, using built-in ephemeris.

    Times are already projected to the Sun. The remaining light travel term is
    the position of the Sun relative to the barycenter projected on the source.
    Evaluating it at HJD rather than JD changes this by less than 0.001 s.
    """
    tm = Time(hjd, format="jd", scale="utc")
    sun = get_body_barycentric("sun", tm).xyz.value
    return (tm.tdb.jd - tm.utc.jd) * DAY + 499.0047838 * (DIRECTION @ sun)


def wrap(seconds):
    """Signed offset to nearest maximum of the second spin harmonic."""
    return (seconds + PULSE / 2) % PULSE - PULSE / 2


def curvature(t, oc):
    """Fit a,b,c for O-C in seconds, t in days relative to REF."""
    return np.polyfit(t, oc, 2)


def period_rate(a):
    """Derivative of full-spin equivalent P, s/Julian year at first order."""
    return 4 * PULSE * YEAR * a / DAY


def load_tess(cache, product, column):
    filename, _ = PRODUCTS[product]
    with fits.open(cache / filename) as hdus:
        h = hdus[1]
        assert h.header["TIMESYS"] == "TDB" and h.header["TIMEPIXR"] == 0.5
        assert h.header["TIMEREF"] == "SOLARSYSTEM"
        assert h.header["BJDREFI"] == 2457000 and h.header["BJDREFF"] == 0
        t = h.data["TIME"].astype(float) - (REF - 2457000.)
        y = h.data[column].astype(float)
        good = (h.data["QUALITY"] == 0) & np.isfinite(t + y) & (y > 0)
    t, y = t[good], y[good]
    mid = np.median(y)
    use = np.abs(y - mid) <= 8 * 1.4826 * np.median(np.abs(y - mid))
    return t[use], y[use] / mid


def local_fit(cache, product, column="SAP_FLUX", log_flux=False, step=.05,
              block=1., sidebands=False, harmonics=4, half=0):
    """Eliminate independent offsets/slopes on short segments.

    Fit the spin terms and a first-order amplitude and phase trend at twice
    the spin frequency. Return a sector delay and local period diagnostic.
    Cluster jackknife errors delete contiguous blocks of the given duration.
    """
    t, y = load_tess(cache, product, column)
    if half:
        keep = half * (t - (t[0] + t[-1]) / 2) > 0
        t, y = t[keep], y[keep]
    if log_flux:
        y = np.log(y)
    center = t.mean()
    theta = 2 * np.pi * t / PERIOD
    phase = [theta * n for n in range(1, harmonics + 1)]
    if sidebands:
        orbital = 2 * np.pi * t / .1726255
        phase += [i * orbital for i in range(1, 5)]
        phase += [k * theta + l * orbital
                  for k in range(1, 5) for l in range(-4, 5) if l]
    design = [term for p in phase for term in (np.cos(p), np.sin(p))]
    design += [(t - center) * v for v in design[2:4]]
    z = np.column_stack([*design, y])
    seg = np.floor((t - t[0]) / step + 1e-7).astype(int)
    nseg = int(round(block / step))
    assert np.isclose(nseg * step, block)
    stacks = {}
    for ids in np.split(np.arange(t.size), np.flatnonzero(np.diff(seg)) + 1):
        if len(ids) < 5:
            continue
        group = seg[ids[0]] // nseg
        u = t[ids] - t[ids].mean()
        local = z[ids] - z[ids].mean(axis=0)
        local -= np.outer(u, (u @ local) / (u @ u))
        stacks[group] = stacks.get(group, 0) + local.T @ local
    sums = np.array(list(stacks.values()))
    total = sums.sum(axis=0)

    def estimate(cross):
        coef = np.linalg.solve(cross[:-1, :-1], cross[:-1, -1])
        a, b = coef[2:4]
        c, d = coef[-2:]
        delay = np.arctan2(b, a) * PULSE / (2 * np.pi)
        slope = (a * d - b * c) / (a*a + b*b) * PULSE / (2 * np.pi)
        return np.array([delay, slope, np.hypot(a, b) * 1000])

    best = estimate(total)
    coefficients = np.linalg.solve(total[:-1, :-1], total[:-1, -1])
    # Track both maxima of the reconstructed center-of-sector pulse profile
    # including lower and higher harmonics, labelling them by a fixed origin.
    # For the small measured drifts neither peak crosses the window edge.
    grid = np.linspace(-PULSE/4, PULSE/4, 10001)
    maxima = []
    for peak in (0, 1):
        phi = np.pi * (best[0] + peak*PULSE + grid) / PULSE
        pulse = sum(coefficients[2*k-2]*np.cos(k*phi) +
                    coefficients[2*k-1]*np.sin(k*phi)
                    for k in range(1, harmonics+1))
        maxima.append(best[0] + grid[np.argmax(pulse)])

    jk = np.array([estimate(total - omit) for omit in sums])
    jk[:, 0] = wrap(jk[:, 0] - best[0])
    error = np.std(jk, axis=0) * np.sqrt(len(jk) - 1)
    return dict(product=product, n=t.size, days=t[-1]-t[0],
                bjdt=REF+center, t=center, oc=best[0], e_oc=error[0],
                peak0=maxima[0], peak1=maxima[1],
                slope=best[1], e_slope=error[1],
                p_equiv=2*PULSE/(1-best[1]/DAY),
                e_p=2*PULSE*error[1]/DAY, ppt=best[2], e_ppt=error[2])


def tess_results(cache):
    configs = {"SAP": {}, "PDC": dict(column="PDCSAP_FLUX"),
               "log SAP": dict(log_flux=True), "short": dict(step=.025),
               "long": dict(step=.2), "sidebands": dict(sidebands=True),
               "k=1,2": dict(harmonics=2), "half-day": dict(block=.5),
               "2-day": dict(block=2.), "4-day": dict(block=4.),
               "first": dict(half=-1), "second": dict(half=1)}
    rows = [dict(test=name, **local_fit(cache, prod, **params))
            for name, params in configs.items() for prod in PRODUCTS]
    return pd.DataFrame(rows)


def tess_model(rows):
    """The three sectors interpolate a quadratic. No residual degrees of freedom."""
    primary = rows.loc[(rows.test == "SAP") & (rows["product"] != "59fast")]
    t = primary.t.to_numpy()
    oc = primary.oc.to_numpy()
    model = curvature(t, oc)
    coeff = np.linalg.inv(np.vander(t, 3))
    # Propagation of the three independent jackknife timing errors only.
    variance = (coeff ** 2) @ (primary.e_oc.to_numpy() ** 2)
    print("TESS primary measurements")
    print(rows[rows.test == "SAP"].round(6).to_string(index=False))
    print("Quadratic a,b,c", model, "internal errors", np.sqrt(variance))
    w = (t[1]-t[0]) / (t[2]-t[0])
    print("Chord timing residual and internal error", oc[1]-np.interp(t[1],t[::2],oc[::2]),
          np.linalg.norm(primary.e_oc * np.array([1-w,-1,w])))
    for name in ["peak0", "peak1"]:
        v = primary[name].to_numpy()
        print(name,"chord residual",v[1]-np.interp(t[1],t[::2],v[::2]))
    print("Full-cycle rate ms/yr", 1e3 * period_rate(model[0]),
          "+/-", 1e3 * period_rate(np.sqrt(variance[0])))
    diagnostics = []
    for (test, group) in rows.groupby("test", sort=False):
        for version in ["59", "59fast"]:
            triplet = group.set_index("product").loc[["19", version, "73"]]
            delta = triplet.oc.to_numpy()
            times = triplet.t.to_numpy()
            a,b,c = curvature(times, delta)
            pull = (triplet.slope - (2*a*times+b)) / triplet.e_slope
            diagnostics.append(dict(test=test, middle=version,
                ms_per_year=period_rate(a)*1e3,
                bend_s=delta[1]-np.interp(times[1],times[::2],delta[::2]),
                max_local_slope_pull=np.abs(pull).max()))
    checks = pd.DataFrame(diagnostics)
    print(checks.round(4).to_string(index=False))
    print("Local slopes (s/day) observed and predicted")
    print(np.c_[primary.slope, primary.e_slope, np.polyval(np.polyder(model), t)])
    return model, checks


def cadence_test(cache):
    """Check 120-second aliases directly in the 20-second data.

    Use first differences only across adjacent observations and difference
    the sinusoidal basis as well as the flux. Each frequency gets a separate
    fit. This diagnostic has no influence on the reported pulse times.
    """
    t,y = load_tess(cache,"59fast","SAP_FLUX")
    keep = np.diff(t) * DAY < 25
    dy = np.diff(y)[keep]
    f = 1 / PULSE
    frequencies = sorted(set(abs(k/120. + f) for k in range(-4,5)
                             if abs(k/120. + f) < 1/40.))
    checks = []
    for frequency in frequencies:
        theta = 2*np.pi*frequency*DAY*t
        xy = np.column_stack((np.cos(theta), np.sin(theta)))
        x = np.diff(xy,axis=0)[keep]
        coefficients = np.linalg.lstsq(x,dy,rcond=None)[0]
        checks.append({"period_s":1/frequency,"ppt":1e3*np.linalg.norm(coefficients)})
    print("Candidate period and 120 s aliases in S59 (20 s)")
    print(pd.DataFrame(checks).round(4).to_string(index=False))
    return pd.DataFrame(checks)
