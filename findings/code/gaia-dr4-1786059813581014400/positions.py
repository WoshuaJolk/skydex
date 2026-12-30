"""Does the star's position shift as a lens would shift it? Straight least squares on Gaia's per-CCD positions: python positions.py
One extra number, the size of the lens on the sky (Einstein radius, mas), is fitted beside position, parallax and motion. Its pattern in time and direction comes from the light curve fitted to Gaia alone."""
from lensfit import *
p, _ = fit(lens, "lens", 5, use=False); q0, h = fluxes(lens(p)[:N]); f = h / q0; R = rows("positions.csv")
t, th, w, e, pf = num(R, "day"), np.radians(num(R, "scan_angle_deg")), num(R, "along_scan_mas"), num(R, "error_mas"), num(R, "parallax_factor"); y = (t - 2737) / 365.25
A5 = [np.sin(th), np.cos(th), pf, y * np.sin(th), y * np.cos(th)]
def solve(cols):
    X = np.column_stack(cols) / e[:, None]; V = np.linalg.inv(X.T @ X); c = V @ (X.T @ (w / e)); return c, V, ((w / e - X @ c) ** 2).sum()
c, V, chi = solve(A5); k = chi / (len(t) - 5); print(f"{len(t)} positions, chi2 per degree {k:.2f}, parallax {c[2]:.2f} +- {(V[2, 2] * k) ** .5:.2f} mas")
sn, se = sun(t); x = (t - p[0]) / np.exp(p[2]) + p[3] * sn + p[4] * se; b = p[1] + p[4] * sn - p[3] * se; u2 = x * x + b * b; A = (u2 + 2) / np.sqrt(u2 * (u2 + 4)); a = np.hypot(p[3], p[4])
n, o = (x * p[3] + b * p[4]) / a, (x * p[4] - b * p[3]) / a      # lens minus star, north and east
K = rows("positions_control.csv")
for lab, q, k1, k2 in (("lens dark", 0, "shift_dark_lens_mas", "error_mas"), ("red star is the lens", 1, "shift_red_star_is_lens_mas", "error_mas_2")):
    g = (-f * A / (u2 + 2) + q * (1 - f)) / (f * A + 1 - f); c, V, _ = solve(A5 + [g * (np.sin(th) * o + np.cos(th) * n)]); s = c[5] / (V[5, 5] * k) ** .5; z = abs(num(K, k1) / num(K, k2))
    print(f"{lab}: {c[5]:.2f} +- {(V[5, 5] * k) ** .5:.2f} mas = {s:.1f} sigma; comparison stars at least as large: {(z >= s).sum()} of {len(z)}, next largest {np.sort(z)[-2]:.1f}")
