"""Independent short integrations from JPL covariance epochs near each encounter. SI distances in km."""

from scout import *
from eclipse import norm


def propagate(z, N=512):
    inp = json.load(open("sol" + str(z) + ".json"))
    o = inp["orbit"]["covariance"]
    name = inp["object"]["fullname"].strip(" ()")
    assert o["labels"] == ["e", "q", "tp", "node", "peri", "i"]
    vs = {r["name"]: float(r["value"]) for r in o["elements"]}
    center = np.array([vs[l] for l in ["e", "q", "tp", "om", "w", "i"]])
    C = np.array(o["data"], float)
    scales = np.sqrt(C.diagonal())
    corr = C / np.outer(scales, scales)
    w, m = np.linalg.eigh(corr)
    assert w.min() > -1e-9
    rng = np.random.default_rng(36311 + z)
    el = np.r_[
        center[None, :],
        center + ((rng.normal(size=(N, 6)) * np.sqrt(np.maximum(w, 0))) @ m.T) * scales,
    ]
    epoch = float(o["epoch"])
    s = base(epoch).copy()
    s.N_active = s.N
    for e, q, tp, node, peri, i in el:
        s.add(
            primary=s.particles[0],
            a=q / (1 - e),
            e=e,
            inc=np.deg2rad(i),
            Omega=np.deg2rad(node),
            omega=np.deg2rad(peri),
            T=tp - epoch,
        )
    t0 = float(events[events.des == name].jd_tdb.iloc[0])
    xyz = np.zeros((s.N, 3))
    vel = xyz.copy()

    def sample(t):
        s.integrate(t0 - epoch + t / 86400)
        s.serialize_particle_data(xyz=xyz, vxvyvz=vel)
        pts = xyz[s.N_active :]
        r = (xyz[3] - pts) * au
        u = (xyz[0] - pts) * au
        r -= vel[3] * au / 86400 * norm(r)[:, None] / 299792.458
        u -= vel[0] * au / 86400 * norm(u)[:, None] / 299792.458
        a = np.arctan2(norm(np.cross(r, u)), (r * u).sum(axis=1))
        rad = np.arcsin(6371 / norm(r))
        sr = np.arcsin(695700 / norm(u))
        return np.array([a + sr - rad, a - sr - rad])

    t = np.arange(-9000, 9001, 20.0)
    a = np.stack([sample(x) for x in t])

    def times(f):
        ok = f < 0
        i = np.argmax(ok, axis=0)
        j = len(t) - 1 - np.argmax(ok[::-1], axis=0)
        sel = ok.any(axis=0) & (i > 0) & (j < len(t) - 1)
        cols = np.arange(N + 1)

        def root(i, j):
            x = f[i, cols]
            y = f[j, cols]
            return np.where(sel, t[i] - x / (y - x) * (t[j] - t[i]), np.nan)

        return root(i - 1, i), root(j, np.minimum(j + 1, len(t) - 1))

    left, right = times(a[:, 0])
    start, end = times(a[:, 1])
    return pd.DataFrame(
        dict(
            des=name,
            draw=np.arange(N + 1),
            total_s=right - left,
            ingress_s=left - start,
            egress_s=end - right,
            left_rel_s=left,
            right_rel_s=right,
        )
    )


if __name__ == "__main__":
    events = pd.read_csv("eclipses.csv")
    arr = []
    for i in range(4):
        p = propagate(i)
        arr.append(p)
        print(
            p.des.iloc[0],
            p.total_s.count(),
            p.iloc[0].values[:5],
            p.total_s.quantile([0.025, 0.975]).to_list(),
            flush=True,
        )
    pd.concat(arr).to_csv("sensitivity.csv", index=False, float_format="%.5f")
