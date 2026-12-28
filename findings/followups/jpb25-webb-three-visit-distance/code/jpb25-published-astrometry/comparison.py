"""Compare the released tracks and the GO1568 astrometry, then stress-test the linkage."""

import json, itertools
import numpy as np, pandas as pd
from scipy.optimize import brentq, minimize_scalar
from calibrate import solve, extract, collect
from geometry import BASE, read, ephemeris, Arc, frame, norm, chord, sec, mu, elem

pub = pd.read_csv(BASE / "published-tracks.csv")
pairs = pd.read_csv(BASE / "pair-models.csv")
integrations = pd.read_csv(BASE / "published-integrations.csv")


def tracks(name):
    return pub[pub.orbit == name].sort_values("tdb").copy().reset_index(drop=True)


def registration():
    a = tracks("JPB25")
    own = read().reset_index(drop=True)
    dt = (a.tdb - own.tdb) * 86400
    e = 3600000 * (a.ra - own.ra) * np.cos(np.deg2rad(a.de)) - own.ve * dt / 3.6
    n = 3600000 * (a.de - own.de) - own.vn * dt / 3.6
    rr = np.hypot(e - e.mean(), n - n.mean())
    records = []
    for i, l in enumerate("ABC"):
        other = pub[(pub.orbit != "JPB25") & (abs(pub.tdb - a.tdb.iloc[i]) < 0.002)]
        nearest = (
            np.hypot(
                (other.ra - a.ra[i]) * np.cos(np.deg2rad(a.de[i])), other.de - a.de[i]
            ).min()
            * 3600
        )
        records.append(
            dict(
                visit=l,
                id=a.id[i],
                published_tdb=a.tdb[i],
                own_tdb=own.tdb[i],
                offset_seconds=dt[i],
                east_mas=e[i],
                north_mas=n[i],
                residual_mas=rr[i],
                other_same_time=len(other),
                nearest_other_arcsec=nearest,
            )
        )
    return pd.DataFrame(records)


def detectors():
    # Use our own starting directions, fitted corrections and local WCS.
    exposures = json.loads((BASE / "exposures.json").read_text())
    own = read().reset_index(drop=True)
    release = (
        integrations[integrations.orbit == "JPB25"]
        .sort_values("tdb")
        .reset_index(drop=True)
    )
    s = []
    for i, d in enumerate(exposures.values()):
        for j, k in enumerate(d["ints"]):
            z = release.iloc[3 * i + j]
            v = own.iloc[d["visit"]]
            # Within the visit our velocity corrections to the trial trajectory
            # are common to all six integrations.
            v0 = np.mean(
                [
                    h["vel"]
                    for f in exposures.values()
                    if f["visit"] == d["visit"]
                    for h in f["ints"]
                ],
                0,
            )
            du = (
                np.array([v.dx, v.dy])
                + (np.array([v.ve, v.vn]) - v0) * (k["t"] - v.tdb) * 24.0
            )
            xy = (
                np.array([d["u0"], d["v0"]])
                + np.array(k["base"])
                + (du + k["ref"]) @ np.array(k["mat"])
            )
            dp = xy - [z.x, z.y]
            state = z[["Xau", "Yau", "Zau"]].to_numpy(float)
            s.append(
                dict(
                    obs=d["obs"],
                    integration=j,
                    published_id=z.id,
                    published_k=z.k,
                    own_x=xy[0],
                    own_y=xy[1],
                    release_x=z.x,
                    release_y=z.y,
                    dx=dp[0],
                    dy=dp[1],
                    pixel_separation=norm(dp),
                    dt_seconds=(z.tdb - k["t"]) * 86400,
                    webb_difference_km=norm(ephemeris()(z.tdb) - state) * 149597870.7,
                )
            )
    return pd.DataFrame(s)


def stress(a):
    out = []

    def one(label, q, **kwargs):
        (r, s, c), off, dv, state = solve(q, ret=True, **kwargs)
        out.append(
            dict(
                test=label,
                R=r,
                sigma=s,
                chi2=c,
                esc=state[3],
                max_resid_mas=np.max(norm(off, axis=1)) * 1000,
            )
        )

    for x in [0, 3.8, 10, 30, 100]:
        one(f"position_floor_{x}mas", a, floor=x / 1000)
    for x in [0, 0.025, 0.05]:
        one(f"rate_floor_{x}", a, rate=True, rf=x)
    if a.orbit.iloc[0] == "JPB25":
        q = a.copy()
        q.tdb = read().tdb.values
        one("MAST_clock", q)
    for dates, lab in [
        (np.array([1, 1, 1]), "all"),
        (np.array([0, 1, 1]), "BC"),
        (np.array([0, 1, 0]), "B"),
        (np.array([1, 0, 0]), "A"),
        (np.array([0, 0, 1]), "C"),
    ]:
        for sign in [-1, 1]:
            for shift in [10, 60]:
                q = a.copy()
                q.tdb += sign * shift / 86400 * dates
                one(f"time_{lab}_{sign*shift}s", q)
            for coord in ["east", "north"]:
                q = a.copy()
                if coord == "east":
                    q.ra += sign * 0.03 * dates / (3600.0 * np.cos(np.deg2rad(q.de)))
                else:
                    q.de += sign * 0.03 * dates / 3600.0
                one(f"offset_{lab}_{coord}_{sign*30}mas", q)
    return pd.DataFrame(out)


def radial(a, low):
    # Bound barrier is the escape speed in the barycentric point-mass convention.
    arc = Arc(a)

    def energy(v):
        _, _, _, el = solve(a, vr=v, ret=True)
        return el[3] - 1

    def pairlow(v):
        return arc.pair(low, v)[0]

    boundlow = brentq(energy, -0.005, 0.0, xtol=1e-11)
    boundhigh = brentq(energy, 0.0, 0.005, xtol=1e-11)
    l1 = brentq(lambda v: pairlow(v)["vesc"] - 1, -0.005, 0.0, xtol=1.0e-11)
    l2 = brentq(lambda v: pairlow(v)["vesc"] - 1, 0, 0.005, xtol=1.0e-11)
    out = []
    for x in np.linspace(0.0, 1.0, 41):
        v = (1 - x) * boundlow + x * boundhigh
        w = (1 - x) * l1 + x * l2
        (r, s, c), off, dv, el = solve(a, vr=v, ret=True)
        p = pairlow(w)
        out.append(
            dict(
                fraction=x,
                vr=v,
                R=r,
                sigma=s,
                chi2=c,
                vesc=el[3],
                incl=el[0],
                fixed_R=low,
                fixed_vr=w,
                fixed_vesc=p["vesc"],
                miss_B=p["dr"],
            )
        )
    return pd.DataFrame(out)


def endpoints(a):
    rows = []
    arc = Arc(a)
    for r in pairs[pairs.orbit == a.orbit.iloc[0]].itertuples():
        for s in [(0, 1), (0, 2), (1, 2)]:
            row, z = arc.pair(r.dbary, 0, s, "line")
            rows.append(
                dict(
                    level=r.level,
                    R=r.dbary,
                    sel=row["pair"],
                    inc=row["inc"],
                    released_inc=r.inc,
                    emin=row["e"],
                    released_emin=r.emin,
                    amin=row["a"],
                    released_amin=r.amin,
                    vesc=row["vesc"],
                    omitted=row["withheld"],
                    miss_arcsec=row["dr"],
                )
            )
    return pd.DataFrame(rows)


def position_rate(a):
    arc = Arc(a)
    (r, s, c), off, dv, z = solve(a, ret=True)
    sig = np.sqrt(np.diagonal(extract(a), axis1=1, axis2=2))[:, 2:]
    return pd.DataFrame(
        dict(
            id=a.id,
            delta_e_mas=off[:, 0] * 1000,
            delta_n_mas=off[:, 1] * 1000,
            e_rate_pred=a.ve + dv[:, 0],
            n_rate_pred=a.vn + dv[:, 1],
            e_rate_obs=a.ve,
            n_rate_obs=a.vn,
            e_rate_sigma=sig[:, 0],
            n_rate_sigma=sig[:, 1],
            e_pull=dv[:, 0] / sig[:, 0],
            n_pull=dv[:, 1] / sig[:, 1],
        )
    )


def threshold(a, low):
    # Isolate the time shift or spatial correction required at the published lower endpoint.
    def bmiss(t):
        q = a.copy()
        q.loc[1, "tdb"] += t / 86400
        return Arc(q).pair(low)[0]["dr"]

    opt = minimize_scalar(bmiss, bounds=(-12000.0, 12000.0), method="bounded")
    rows = []
    for s in [3.8, 10, 30, 100]:
        (r, _, chi), err, _, _ = solve(a, Rfix=low, floor=s / 1000, ret=True)
        rows.append(
            dict(
                floor_mas=s,
                chi2_at_lower=chi,
                best_B_shift_seconds=opt.x,
                miss_after_clock_shift=bmiss(opt.x),
                miss_before=bmiss(0),
                **{
                    k + "_mas": v * 1000
                    for k, v in zip(["Ae", "An", "Be", "Bn", "Ce", "Cn"], err.ravel())
                },
            )
        )
    return pd.DataFrame(rows)


def evaluate():
    result = {"registration": registration(), "detectors": detectors()}
    print(result["registration"].round(5).to_string(index=False))
    print(
        "Detector separation in pixels",
        result["detectors"].pixel_separation.describe().round(5).to_dict(),
    )
    print(
        "Timing span",
        result["detectors"].dt_seconds.min(),
        result["detectors"].dt_seconds.max(),
        "Webb km",
        result["detectors"].webb_difference_km.max(),
    )
    for name in ["JPB25", "JPB26"]:
        a = tracks(name)
        low = pairs[pairs.orbit == name].dbary.iloc[0]
        for label, fn in [
            ("position_rate", position_rate),
            ("endpoints", endpoints),
            ("stress", stress),
            ("radial", lambda q: radial(q, low)),
            ("threshold", lambda q: threshold(q, low)),
        ]:
            z = fn(a)
            result[name + "-" + label] = z
            print(name, label)
            if label == "stress":
                print(z.iloc[:9].round(5).to_string(index=False))
                for key in ["time", "offset"]:
                    y = z[z.test.str.startswith(key)]
                    print(key, y.R.min(), y.R.max())
            elif label == "radial":
                print(z.agg(["min", "max"]).round(6).to_string())
            else:
                print(z.round(6).to_string(index=False))
    return result


if __name__ == "__main__":
    for k, t in evaluate().items():
        t.to_csv(BASE / (k + ".csv"), index=False)
