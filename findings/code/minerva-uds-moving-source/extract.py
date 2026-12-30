import numpy as np
def gaussian(s, m):
    u = np.arange(-m, m + 1)
    v = np.exp(-0.5 * (u / s) ** 2)
    return v[:, None] * v[None, :]


def trail(w, r, h):
    s = np.sqrt(h["PIXAR_SR"]) * 206264.806247
    b = np.hypot(0.0155 * r.um / s, 0.42)
    c = np.cos(np.radians(r.s_dec))
    dx, dy = np.linalg.solve(w.pixel_scale_matrix, np.array([r.vr, r.vd]) / 3600) * (
        r.t_exptime / 3600
    )
    # slope fit downweights flux at first and last ramp samples
    M = int(np.ceil(np.hypot(dx, dy) / 2 + 4 * b + 1))
    M = min(M, 50)
    u = np.arange(-M, M + 1)
    p = np.zeros((len(u), len(u)))
    for m in np.linspace(-0.5, 0.5, 19):
        x = np.exp(-0.5 * ((u - m * dx) / b) ** 2)
        y = np.exp(-0.5 * ((u - m * dy) / b) ** 2)
        p += y[:, None] * x[None, :] * (1.0 - 3 * m * m)
    p /= p.sum()
    sig = max(M * 0.6, 2.5)
    bkg = gaussian(sig, M)
    bkg /= bkg.sum()
    k = p - bkg
    k /= np.sum(k * p)
    return p.astype("f4"), k.astype("f4"), float(dx), float(dy), float(b), float(s)
