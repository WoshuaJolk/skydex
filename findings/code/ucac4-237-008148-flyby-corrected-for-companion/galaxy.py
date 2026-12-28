"""Path of a star relative to the Sun through a model of the Milky Way (bulge + disc + dark halo).

encounter(ra, dec, parallax_mas, pm_ra, pm_dec, radial_velocity) -> closest distance [pc], time [Myr], speed [km/s].
Two different models of the Galaxy are built in, to see how much the answer depends on the choice.
"""
import numpy as np

K = 1.0227121650537077            # km/s to kpc/Gyr
R0, Z0 = 8.122, 0.0208            # place of the Sun, kpc
SUN = np.array([12.9, 245.6, 7.78])   # motion of the Sun, km/s
VC = 233.4                        # speed of a circular orbit at the Sun, km/s
TO_GAL = np.array([[-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
                   [0.4941094278755837, -0.4448296299600112, 0.7469822444972189],
                   [-0.8676661490190047, -0.1980763734312015, 0.4559837761750669]])
# shares of the pull at the Sun from bulge, disc and halo; disc length and height; halo radius (kpc)
MODELS = {"A": (0.05, 0.60, 0.35, 3.0 * R0 / 8, 0.28 * R0 / 8, 16.0 * R0 / 8),
          "B": (0.10, 0.45, 0.45, 3.5, 0.30, 20.0)}


def acceleration(x, model):
    fb, fd, fh, a, b, rs = MODELS[model]
    R2, z = x[..., 0]**2 + x[..., 1]**2, x[..., 2]

    def bulge(R2, z):
        q = (R2 + z * z + 0.36)**-1.5
        return q, q

    def disc(R2, z):
        s = np.sqrt(z * z + b * b)
        q = (R2 + (a + s)**2)**-1.5
        return q, q * (a + s) / s

    def halo(R2, z):
        r = np.sqrt(R2 + z * z)
        q = (np.log(1 + r / rs) - r / (r + rs)) / r**3
        return q, q
    out = np.zeros_like(x)
    for share, f in ((fb, bulge), (fd, disc), (fh, halo)):
        n = share * (VC * K)**2 / R0 / (f(R0 * R0, 0.0)[0] * R0)
        u, w = f(R2, z)
        out -= np.stack([n * u * x[..., 0], n * u * x[..., 1], n * w * z], -1)
    return out


def start(ra, dec, plx, pmra, pmdec, rv):
    ra, dec, plx, pmra, pmdec, rv = np.broadcast_arrays(*[np.asarray(v, float) for v in (np.radians(ra), np.radians(dec), plx, pmra, pmdec, rv)])
    ca, sa, cd, sd = np.cos(ra), np.sin(ra), np.cos(dec), np.sin(dec)
    r = np.stack([cd * ca, cd * sa, sd], -1)
    e = np.stack([-sa, ca, 0 * ca], -1)
    n = np.stack([-sd * ca, -sd * sa, cd], -1)
    x = (r / plx[..., None]) @ TO_GAL.T
    v = (r * rv[..., None] + e * (4.74047 * pmra / plx)[..., None] + n * (4.74047 * pmdec / plx)[..., None]) @ TO_GAL.T
    return np.atleast_2d(x), np.atleast_2d(v)


def encounter(ra, dec, plx, pmra, pmdec, rv, model="A", steps=150):
    x, v = start(ra, dec, plx, pmra, pmdec, rv)
    v = v * K
    dt = (1.35 * -(x * v).sum(-1) / (v**2).sum(-1) / steps)[:, None]
    xs = np.broadcast_to(np.array([-R0, 0, Z0]), x.shape).copy()
    vs = np.broadcast_to(SUN * K, x.shape).copy()
    x, v = xs + x, vs + v
    best, when, speed = np.full(len(x), 1e9), np.zeros(len(x)), np.zeros(len(x))
    a, as_ = acceleration(x, model), acceleration(xs, model)
    for i in range(steps):
        dr, dv, h = x - xs, v - vs, dt[:, 0]
        t = np.clip(-(dr * dv).sum(-1) / (dv**2).sum(-1), np.minimum(0, h), np.maximum(0, h))
        d = np.sqrt(((dr + dv * t[:, None])**2).sum(-1))
        g = d < best
        best, when, speed = np.where(g, d, best), np.where(g, i * h + t, when), np.where(g, np.sqrt((dv**2).sum(-1)) / K, speed)
        v, vs = v + a * dt / 2, vs + as_ * dt / 2
        x, xs = x + v * dt, xs + vs * dt
        a, as_ = acceleration(x, model), acceleration(xs, model)
        v, vs = v + a * dt / 2, vs + as_ * dt / 2
    return best * 1000, when * 1000, speed


if __name__ == "__main__":
    for m in MODELS:   # test on Gliese 710: published 0.052 to 0.064 pc, 1.28 to 1.29 million years from now
        d, t, _ = encounter(274.96184, -1.93861, 52.433, -0.414, -0.108, -14.42, m, 600)
        print(f"Gliese 710, model {m}: {d[0]:.3f} pc in {t[0]:.2f} million years")
