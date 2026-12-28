"""A normal star with one hot patch, turning, and the blinking it would show.

usage: python hot_patch.py DATA_DIR OUT_DIR
hot_patch.json: best hot-patch fit for a 1.4-Sun, 12 km star at 1.81 kiloparsecs, its light at 2 to 5 keV over one turn, and how gravity bends the light
"""
import io, json, sys
import numpy as np
from PIL import Image
from style import mpl, fig_to_image, BG, INK, DIM, RULE, BLUE, ORANGE

data, out = sys.argv[1], sys.argv[2]; H = json.load(open(f'{data}/hot_patch.json')); plt = mpl(); rad = np.radians
L = np.array(H['light']); n = len(L); L = L / L.mean(); ph = np.arange(n) / n; i, t, rho = rad(H['tilt_of_view_deg']), rad(H['patch_from_axis_deg']), rad(H['patch_radius_deg'])
N = 460; y, x = np.mgrid[1:-1:N * 1j, -1:1:N * 1j]; b = np.hypot(x, y); on = b < 1; psi = rad(np.interp(np.minimum(b, 1), H['impact'], H['angle_deg']))
sx, sy, sz = np.sin(psi) * x / np.maximum(b, 1e-9), np.sin(psi) * y / np.maximum(b, 1e-9), np.cos(psi)              # points on the star; z towards us
ax = np.array([0, np.sin(i), np.cos(i)]); e1 = np.array([0, -np.cos(i), np.sin(i)]); e2 = np.array([1., 0, 0])       # spin axis, tipped towards us
col = lambda h: np.array([int(h[k:k + 2], 16) for k in (1, 3, 5)], float); edge = np.clip((1 - b) * N / 2.5, 0, 1)[..., None]


def star(p):
    q = ax * np.cos(t) + np.sin(t) * (e1 * np.cos(2 * np.pi * p) + e2 * np.sin(2 * np.pi * p)); d = np.arccos(np.clip(sx * q[0] + sy * q[1] + sz * q[2], -1, 1)); hot = np.clip((rho - d) / 0.03 + 0.5, 0, 1)[..., None]
    lat = np.degrees(np.arcsin(np.clip(sx * ax[0] + sy * ax[1] + sz * ax[2], -1, 1))); lon = np.degrees(np.arctan2(sx * e2[0], sy * e1[1] + sz * e1[2])) - 360 * p
    g = np.minimum(np.abs((lat + 15) % 30 - 15), np.abs((lon + 15) % 30 - 15) * np.cos(np.radians(lat))) < 0.8; shade = (0.55 + 0.45 * np.sqrt(np.clip(1 - b ** 2, 0, 1)))[..., None]
    c = (col('#2a4a78') * (1 - hot) + col('#ffd9a0') * hot) * shade; c = np.where(g[..., None], c * 0.78, c); return np.clip(c * edge + col(BG) * (1 - edge), 0, 255).astype(np.uint8)


def draw(k):
    fig = plt.figure(figsize=(9, 5.6), dpi=100)
    fig.text(0.04, 0.935, 'A hot spot should have given itself away', fontsize=19, fontweight=600, color=INK, va='center')
    fig.text(0.04, 0.880, 'Closer than 2 kiloparsecs a normal star needs a hot spot to fit. As the star turns, the spot blinks', fontsize=12.5, color=DIM, va='center')
    a = fig.add_axes([0.04, 0.115, 0.36, 0.36 * 9 / 5.6]); a.imshow(star(k / n), interpolation='lanczos'); a.axis('off')
    fig.text(0.22, 0.055, 'gravity lets us see part of the far side', fontsize=11.5, color=DIM, ha='center')
    c = fig.add_axes([0.515, 0.175, 0.445, 0.59]); xx = np.r_[ph, 1 + ph, 2]; yy = np.r_[L, L, L[0]]; s = np.linspace(0, 2, 200)
    c.fill_between(s, 1 - H['limit'], 1 + H['limit'], color=BLUE, alpha=0.40, lw=0); c.plot(xx, yy, color=ORANGE, lw=2.4); c.scatter([k / n, 1 + k / n], [L[k]] * 2, s=80, color=ORANGE, edgecolor=BG, lw=1.8, zorder=5)
    c.text(0.02, 2.40, 'expected from the hot spot', fontsize=12.5, color=ORANGE, fontweight=600); c.text(0.02, 2.22, 'most that XMM-Newton and Chandra allow', fontsize=12.5, color=BLUE, fontweight=600)
    c.set(xlim=(0, 2), ylim=(0, 2.6), xlabel='turns of the star'); c.set_title('X-ray light at 2 to 5 keV (average = 1)', loc='left', fontsize=13, color=INK, pad=8); c.set_xticks([0, 0.5, 1, 1.5, 2]); c.set_yticks([0, 0.5, 1, 1.5, 2]); c.grid(True, axis='y'); c.tick_params(length=0)
    im = fig_to_image(fig); plt.close(fig); return im


F = [draw(k) for k in range(n)]
for q in (80, 70, 60, 50, 40, 30):
    b_ = io.BytesIO(); F[0].save(b_, 'WEBP', save_all=True, append_images=F[1:], duration=110, loop=0, quality=q, method=4, minimize_size=True)
    if b_.tell() < 148_000: break
open(f'{out}/hot-patch.webp', 'wb').write(b_.getvalue()); print('hot-patch.webp', F[0].size, n, 'frames q', q, b_.tell() // 1000, 'kB')
