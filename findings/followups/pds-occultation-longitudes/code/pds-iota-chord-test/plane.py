from cross import np, pd, asnum
from astropy.time import Time
from astropy.utils import iers
import erfa

iers.conf.auto_download = False


def orient(z):
    date = pd.to_datetime(z.date)
    jd0 = date.values.astype("datetime64[D]").astype(float) + 2440587.5
    utc = Time(jd0 + z.mid.to_numpy() / 86400, format="jd", scale="utc")
    # No network access for Earth orientation. Use Astropy bundled historical values.
    tt = utc.tt
    ut1 = utc.ut1
    gst = erfa.gst06a(ut1.jd1, ut1.jd2, tt.jd1, tt.jd2)
    xp, yp = iers.earth_orientation_table.get().pm_xy(utc)
    m = erfa.pom00(xp.to_value("rad"), yp.to_value("rad"), erfa.sp00(tt.jd1, tt.jd2))
    return gst, m


def project(q, gst, m, sg=1):
    x = q.copy()
    ra = np.radians(15 * asnum(x.STAR_RA_APPT))
    de = np.radians(asnum(x.STAR_DEC_APPT))
    lon = np.radians(sg * x.lon / 3600)
    lat = np.radians(x.lat / 3600)
    p = (
        erfa.gd2gc(
            1,
            lon.to_numpy(),
            lat.to_numpy(),
            asnum(x.OBS_ALTITUDE).fillna(0).to_numpy(),
        )
        * 0.001
    )
    # rotate from ITRS to TIRS
    p = np.einsum("nji,nj->ni", m, p)
    h = gst - ra
    a = p[:, 0] * np.cos(h) - p[:, 1] * np.sin(h)
    X = p[:, 0] * np.sin(h) + p[:, 1] * np.cos(h)
    Y = p[:, 2] * np.cos(de) - a * np.sin(de)
    L = p[:, 2] * np.sin(de) + a * np.cos(de)
    t0 = asnum(x.TIME_ZERO)
    t = (x.mid + L / 299792.458) / 3600 - t0
    tr = (
        asnum(x.EVENT_HOUR)
        - t0
        + 24 * (pd.to_datetime(x.EVENT_DATE) - pd.to_datetime(x.date)).dt.days
    )

    def delta(direction):
        m = "AST_" + direction + "_MOTION"
        return (
            sum(
                asnum(x[m + s]) * (t**i - tr**i)
                for i, s in enumerate(["", "_2ND", "_3RD"], 1)
            )
            * 6378.137
        )

    dx = X - delta("EAST") - asnum(x.FPLANE_X_MAIN)
    dy = Y - delta("NORTH") - asnum(x.FPLANE_Y_MAIN)
    return dx, dy, L


def choose(x, p):
    a = x.merge(
        p[["row", "flip", "sflip", "ilon", "ilat", "arcsec", "sec"]],
        on="row",
        validate="1:1",
    )
    a = a[(a.Dc == "D") & (a.Rc == "R")].copy()
    a["dur"] = (a.Rt - a.Dt) % 86400
    a["mid"] = a.Dt + a.dur / 2
    a["axis"] = asnum(a.MAJOR_AXIS)
    a["wt"] = (a.D_WEIGHT != "0") & (a.R_WEIGHT != "0")
    a["obsalt"] = asnum(a.OBS_ALTITUDE)
    return a


def solve(x, p):
    a = choose(x, p)
    gst, m = orient(a)
    for n, sg in [("as_is", 1), ("invert", -1)]:
        dx, dy, l = project(a, gst, m, sg)
        a[n] = np.hypot(dx, dy)
        a[n + "_dx"] = dx
        a[n + "_dy"] = dy
        a[n + "_range"] = l
    return a
