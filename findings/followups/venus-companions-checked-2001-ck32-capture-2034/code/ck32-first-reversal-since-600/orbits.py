"""Planets (JPL DE421), orbital elements and averaged orbits."""

import numpy as np
import os
import skyfield_data
from jplephem.spk import SPK

JD = 2461200.5
spkf = SPK.open(os.path.join(skyfield_data.get_skyfield_data_path(), "de421.bsp"))
AU = 149597870.7
GMS = 0.00029591220828559115
INV = {
    1: 6023682.0,
    2: 408523.72,
    3: 328900.56,
    4: 3098703.6,
    5: 1047.348625,
    6: 3497.9018,
    7: 22902.98,
    8: 19412.26,
}
ob = np.deg2rad(84381.448 / 3600)
RE = np.array([[1, 0, 0], [0, np.cos(ob), np.sin(ob)], [0, -np.sin(ob), np.cos(ob)]])


def kepstate(e, a, inc, Om, w, M, mu=GMS):
    E = M + e * np.sin(M)
    for _ in range(12):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    n = np.sqrt(mu / a**3)
    r = a * (1 - e * np.cos(E))
    b = np.sqrt(1 - e * e)
    x = a * (np.cos(E) - e)
    y = a * b * np.sin(E)
    vx = -a * a * n * np.sin(E) / r
    vy = a * a * n * b * np.cos(E) / r
    cO, sO, cw, sw, ci, si = (
        np.cos(Om),
        np.sin(Om),
        np.cos(w),
        np.sin(w),
        np.cos(inc),
        np.sin(inc),
    )
    P = np.stack([cO * cw - sO * sw * ci, sO * cw + cO * sw * ci, sw * si], -1)
    Q = np.stack([-cO * sw - sO * cw * ci, -sO * sw + cO * cw * ci, cw * si], -1)
    return x[:, None] * P + y[:, None] * Q, vx[:, None] * P + vy[:, None] * Q
