from pathlib import Path

import numpy as np
import pandas as pd

C = 299792.458


def compatible(zcmb, zhd, v):
    # Does the entire range of possible predictions miss the printed redshift interval?
    lo = (1 + zcmb - 0.5e-6) / (1 + (v + 0.5) / C) - 1
    hi = (1 + zcmb + 0.5e-6) / (1 + (v - 0.5) / C) - 1
    return (lo <= zhd + 5e-6) & (hi >= zhd - 5e-6)


def read(file):
    return pd.read_csv(Path(__file__).with_name(file + ".csv"))


def verify():
    a = read("audit")
    err = a.REDSHIFT_CMB - a.zcmb_group.fillna(a.zcmb)
    assert len(a) == a.CID.nunique() == 2287
    assert list(a.CID[abs(err) > 1.001e-6]) == ["1981B"]
    print("CMB exception", a.loc[abs(err) > 1.001e-6].to_string(index=False), sep="\n")
    g = read("groups")
    assert set(g.CID) == set(a.CID[a.in_group == 1]) and len(g) == 132
    w = read("velocities")
    v = C * ((1 + g.zcmb_group) / (1 + g.zHD_group) - 1)
    assert np.allclose(v, g.implied)
    assert np.allclose(w.predicted, g.PV - g.PV_group) and np.allclose(
        w.auxiliary, v - g.PV_group, atol=1e-6
    )
    assert (
        np.allclose(w.release, g.VPEC - g.PV_group)
        and (abs(w.release) <= 0.500001).all()
    )
    for p, n in [("PV", 132), ("PV_group", 66)]:
        ok = compatible(g.zcmb_group, g.zHD_group, g[p])
        print(p, "compatible", sum(ok), "of", len(g))
        assert sum(ok) == n
    u = read("linked")
    assert u.row.is_unique and len(u) == 188 and set(u.source) == set(g.CID)
    assert np.allclose(u.alternative, u.source.map(g.set_index("CID").zHD_group))
    assert (abs(u.VPEC - u.source.map(g.set_index("CID").PV_group)) <= 0.501).all()
    changed = abs(u.zHD - u.alternative) > 1.1e-5
    print("Grouped distance rows differing by >0.000011", sum(changed), "of", len(u))
    assert sum(changed) == 94 and u[changed].source.nunique() == 63
    assert sum(changed & (u.USED_IN_SH0ES_HF == 1)) == 16
    host = read("host")
    assert (
        (abs(host.optical_cz - 0.006011 * C) < 3).all()
        and (host.arcsec < 13).all()
        and (host.next_arcsec > 480).all()
    )
    f = read("lightcurve")
    standardized = -2.5 * f.log10_x0 + 0.148 * f.x1 - 3.09 * f.color
    assert np.allclose(standardized, f.standardized)
    dm = np.diff(standardized)[::2]
    print("Differential magnitude scenarios", dm)
    assert np.isclose(dm[0], 0.016603, atol=1e-6)
    q = read("influence")
    assert len(q) == 354 and abs(q.weight.sum()) < 1e-8

    def h(y):
        return 70 * 10 ** (-0.2 * np.dot(q.weight, y))

    base = h(q.residual)
    shift = h(q.residual + q.delta) - base
    sn = h(q.residual + dm[0] * (q.CID == "1981B")) - base
    test = read("sensitivity").iloc[0]
    assert np.allclose(
        [base, shift, sn], [test.baseline, test.groups, test.refit_scenario], atol=1e-7
    )
    print("Fixed-sample changes in km/s/Mpc", shift, sn)
    print("Checks passed")


if __name__ == "__main__":
    verify()
