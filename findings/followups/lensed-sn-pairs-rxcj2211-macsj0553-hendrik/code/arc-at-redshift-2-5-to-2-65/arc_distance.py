"""How far is the arc with points A and B in MACS J0553.4-3342?

1. Light of the two end knots in ten Webb filters of 29 December 2025 (program 6882), all blurred to the sharpness
   of F444W, opening 0.12 arcsec in radius, sky ring 0.25 to 0.40 arcsec.
2. Comparison with 11,846 real Webb spectra of galaxies with known redshift (spectra_colors_1.csv and _2.csv), no line model.
   Tested on 132 of these spectra with a strong line (spectra_test.csv).
3. Two checks with light that step 2 didn't use: Webb F150W2 and F322W2 of 31 October 2024 (program 5594), and
   Hubble F435W/F606W (RELICS) against galaxies of the Hubble Ultra Deep Field with MUSE redshifts (udf_colors.csv).
Reads small pieces of public pictures by byte ranges (about 80 MB). Needs curl, numpy, scipy, astropy, matplotlib.
usage:  python3 arc_distance.py          writes knots.csv, spectra_test.csv and arc_distance.webp
        python3 arc_distance.py known    the same comparison for eleven images of four sources whose redshifts were
                                         measured from spectra; reads about 700 MB; writes known_sources.csv
Files are written, and the downloaded pieces kept (folder "pieces"), where the program is started.
"""
import csv, math, os, subprocess, sys, time, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, gaussian_filter1d
warnings.filterwarnings('ignore')
KEEP, HERE = 'pieces', os.path.dirname(os.path.abspath(__file__))
S3 = 'https://stpubdata.s3.amazonaws.com/jwst/public/'
RELICS = 'https://archive.stsci.edu/hlsps/relics/macs0553m33/images/30mas-resolution/hlsp_relics_hst_acs-30mas_macs0553m33_%s_v1_drc.fits'
CENTER = (88.36948, -33.70505)
CD = math.cos(math.radians(CENTER[1]))
KNOTS = {'north': (88.3692959, -33.7043710), 'south': (88.3696681, -33.7057263)}     # images 14.1.1 and 14.1.2 of SLICE, arXiv 2503.17498
# sharpness (arcsec) and shift against F200W (arcsec west, north; from compact sources of the whole field)
W25 = {'f090w': (.033, .0071, -.0003), 'f115w': (.040, -.0131, -.0001), 'f150w': (.050, -.0035, .0032), 'f200w': (.066, 0, 0), 'f210m': (.071, -.0183, -.0016),
       'f277w': (.092, -.0095, .0156), 'f300m': (.100, .0006, .0147), 'f356w': (.116, -.0065, .0068), 'f410m': (.137, .0243, .0110), 'f444w': (.145, .0069, -.0005)}
W24 = {'f150w2': (.056, -.0441, -.0104), 'f322w2': (.105, -.0329, -.0048)}
HUBBLE = {'f435w': 4.1, 'f606w': 2.8, 'f814w': 1.75}                                  # dust of the Milky Way per E(B-V), here 0.035
HUBBLE_SHIFT = (-.070, .292)                                                          # RELICS frame minus Webb frame, arcsec west, north
WAVE = np.array([.90, 1.154, 1.50, 1.99, 2.095, 2.76, 2.99, 3.57, 4.08, 4.40])


def get(url, a, b):
    """bytes a to b of a public file, with curl (the archive doesn't answer Python's own reader)"""
    for _ in range(4):
        r = subprocess.run(['curl', '-sSL', '-m', '300', '-r', f'{a}-{b - 1}', '-w', '%{stderr}%{http_code}', url], capture_output=True)
        code = r.stderr.decode()[-3:]
        if code == '206':
            return r.stdout
        if code in ('403', '429'):
            break
        time.sleep(4)
    raise SystemExit(f'no answer from the archive ({code})')


def header(url, start):
    d = b''
    while True:
        d += get(url, start + len(d), start + len(d) + 57600)
        for j in range(0, len(d) - 79, 80):
            if d[j:j + 80].startswith(b'END     '):
                n = (j // 2880 + 1) * 2880
                if len(d) >= n:
                    return fits.Header.fromstring(d[:n].decode('latin1')), start + n


def piece(name, url, webb, half=3.6, center=CENTER):
    """the picture around the arc in nJy per pixel, with its coordinates"""
    p = os.path.join(KEEP, name)
    if not os.path.exists(p + '.npy'):
        h, o = header(url, 0)
        if webb:
            h, o = header(url, o)
        w = WCS(h); nx = h['NAXIS1']; s = abs(w.proj_plane_pixel_scales()[1].to('arcsec').value)
        x, y = (float(v) for v in w.all_world2pix(*center, 0)); n = int(half / s); i, j = round(x), round(y)
        d = np.frombuffer(get(url, o + (j - n) * nx * 4, o + (j + n + 1) * nx * 4), '>f4').reshape(2 * n + 1, nx)[:, i - n:i + n + 1].astype(float)
        d = d * (h['PIXAR_SR'] * 1e15 if webb else h['PHOTFLAM'] * h['PHOTPLAM'] ** 2 / 2.99792458e18 * 1e32)
        h['CRPIX1'] -= i - n; h['CRPIX2'] -= j - n
        os.makedirs(KEEP, exist_ok=True); np.save(p + '.npy', d); h.totextfile(p + '.hdr', overwrite=True); time.sleep(1)
    w = WCS(fits.Header.fromtextfile(p + '.hdr'))
    return np.nan_to_num(np.load(p + '.npy')), w, abs(w.proj_plane_pixel_scales()[1].to('arcsec').value)


def opening(P, ra, dec, fwhm=None):
    d, w, s = P; x, y = (float(v) for v in w.all_world2pix(ra, dec, 0)); n = math.ceil(.7 / s); i, j = round(x), round(y)
    if not (n <= i < d.shape[1] - n and n <= j < d.shape[0] - n):
        return np.nan
    c = d[j - n:j + n + 1, i - n:i + n + 1]
    if fwhm:
        c = gaussian_filter(c, math.sqrt(max(W25['f444w'][0] ** 2 - fwhm ** 2, 0)) / 2.355 / s)
    x, y, k, N = x - i + n, y - j + n, 5, 2 * n + 1
    yy, xx = (np.mgrid[0:N * k, 0:N * k] - (k - 1) / 2) / k
    inside = (np.hypot(xx - x, yy - y) * s < .12).reshape(N, k, N, k).mean((1, 3))
    r = np.hypot(np.arange(N)[None] - x, np.arange(N)[:, None] - y) * s
    return (c * inside).sum() - np.median(c[(r > .25) & (r < .40)]) * inside.sum()


def brightest(P, ra, dec, r, sm=1.):
    d, w, s = P; x, y = (float(v) for v in w.all_world2pix(ra, dec, 0)); g = gaussian_filter(d, sm)
    yy, xx = np.mgrid[0:d.shape[0], 0:d.shape[1]]; j, i = np.unravel_index(np.argmax(np.where(np.hypot(xx - x, yy - y) * s < r, g, -1e9)), d.shape)
    return tuple(float(v) for v in w.all_pix2world(i, j, 0))


def light(P, ra, dec, fwhm, west=0, north=0):
    ra, dec = ra - west / 3600 / CD, dec + north / 3600
    o = np.array([opening(P, ra + 1.6 * math.cos(t) / 3600 / CD, dec + 1.6 * math.sin(t) / 3600, fwhm) for t in np.arange(0, 2 * math.pi, .4)])
    return opening(P, ra, dec, fwhm), 1.4826 * np.nanmedian(abs(o - np.nanmedian(o)))


T = np.concatenate([np.genfromtxt(os.path.join(HERE, f'spectra_colors_{i}.csv'), delimiter=',', names=True) for i in (1, 2)])
BANDS = list(W25); Z = T['z']; M = np.array([T[b] for b in BANDS]).T
EDGE = np.arange(.5, 7.025, .05); BIN = np.clip(((Z - .5) / .05).astype(int), 0, len(EDGE) - 1)
HOW_MANY = np.maximum(gaussian_filter1d(np.bincount(BIN, minlength=len(EDGE)).astype(float), 1.5), 2.)


def compare(F, E, skip=None):
    """each spectrum may be scaled and tilted; weight exp(-chi2/2), shared out over the redshift bins; range = 95% of the weight, with every island"""
    best = np.full(len(Z), 1e9); like = np.zeros((len(Z), 2)); two = np.array([T['f150w2'], T['f322w2']]).T
    for p in (-1, -.5, 0, .5, 1):
        m = M * (WAVE / 2) ** p; k = (m * F / E ** 2).sum(1) / (m * m / E ** 2).sum(1); c = ((F - k[:, None] * m) ** 2 / E ** 2).sum(1); up = c < best
        best[up] = c[up]; like[up] = (k[:, None] * two * (np.array([1.67, 3.23]) / 2) ** p)[up]
    if skip is not None:
        best[skip] = 1e9
    q = np.bincount(BIN, weights=np.exp(-(best - best.min()) / 2), minlength=len(EDGE)) / HOW_MANY; q /= q.sum()
    o = np.argsort(-q); keep = np.sort(o[:np.searchsorted(np.cumsum(q[o]), .95) + 1]); isl = []
    for i in keep:
        if isl and i == isl[-1][1] + 1:
            isl[-1][1] = i
        else:
            isl.append([i, i])
    return EDGE[np.argmax(gaussian_filter1d(q, 1.))] + .025, [(round(float(EDGE[a]), 2), round(float(EDGE[b]) + .05, 2)) for a, b in isl], best, like


def main():
    P = {b: piece(b + '_2025', f'{S3}jw06882/L3/t/o023/jw06882-o023_t023_nircam_clear-{b}_i2d.fits', True) for b in W25}
    P.update({b: piece(b + '_2024', f'{S3}jw05594/L3/t/o055/jw05594-o055_t057_nircam_clear-{b}_i2d.fits', True) for b in W24})
    H = {b: piece(b, RELICS % b, False) for b in HUBBLE}
    # test on real spectra with a line as strong as the knots'
    rng = np.random.default_rng(3); I = np.nonzero((M[:, 3] / M[:, 4] > 1.8) & (Z > 1.5) & (Z < 4.5))[0]; ok = ins = 0; test = []
    for i in I:
        F = M[i] * (1 + .1 * rng.normal(size=len(BANDS))); z, isl, _, _ = compare(F, np.hypot(.1 * F, .08 * F), skip=i)
        ok += abs(z - Z[i]) < .1 * (1 + Z[i]); inside = any(a - .02 <= Z[i] <= b + .02 for a, b in isl); ins += inside
        test.append((Z[i], round(M[i, 3] / M[i, 4], 2), round(float(z), 3), ' '.join(f'{a:.2f}-{b:.2f}' for a, b in isl), 'yes' if inside else 'no'))
    print(f'test on {len(I)} real spectra with F200W/F210M above 1.8: within 10% {ok / len(I):.3f}, true redshift inside the range {ins / len(I):.3f}')
    with open('spectra_test.csv', 'w', newline='') as f:
        c = csv.writer(f); c.writerow(['true_redshift', 'F200W_over_F210M', 'redshift_from_filters', 'ranges_95_percent', 'true_inside']); c.writerows(test)
    U = np.genfromtxt(os.path.join(HERE, 'udf_colors.csv'), delimiter=',', names=True); rows = []; keep = {}
    for n, (ra, dec) in KNOTS.items():
        a = brightest(P['f200w'], ra, dec, .12); q = {b: light(P[b], *a, *W25[b]) for b in W25}
        F = np.array([v[0] for v in q.values()]); E = np.hypot([v[1] for v in q.values()], .1 * abs(F)); z, isl, chi, like = compare(F, E)
        old = {b: light(P[b], *a, *W24[b]) for b in W24}
        print(f'\n{n} knot: redshift {z:.2f}, range {isl}, chi2 {chi.min():.1f}\n  nJy 2025:', ' '.join(f'{b} {v:.1f}' for b, v in zip(BANDS, F)))
        for lo, hi in ((2.5, 2.65), (2.65, 2.8), (2.8, 3.0), (3.0, 3.52)):
            i = np.argmin(np.where((Z >= lo) & (Z < hi), chi, 1e9))
            print(f'  best spectrum at {lo:.2f}-{hi:.2f}: chi2 {chi[i]:5.1f}; it predicts F150W2 {like[i, 0]:.0f} (measured in 2024: {old["f150w2"][0]:.0f}), F322W2 {like[i, 1]:.0f} ({old["f322w2"][0]:.0f})')
        G = (H['f606w'][0] + H['f814w'][0],) + H['f606w'][1:]; h = brightest(G, a[0] - HUBBLE_SHIFT[0] / 3600 / CD, a[1] + HUBBLE_SHIFT[1] / 3600, .13, 1.5)
        hq = {b: tuple(v * 10 ** (.4 * HUBBLE[b] * .035) for v in light(H[b], *h, None)) for b in HUBBLE}
        r = hq['f435w'][0] / hq['f606w'][0]; er = r * math.hypot(hq['f435w'][1] / hq['f435w'][0], hq['f606w'][1] / hq['f606w'][0])
        print('  Hubble nJy:', ' '.join(f'{b} {v[0]:.0f}+-{v[1]:.0f}' for b, v in hq.items()), f'| F435W/F606W {r:.2f} +- {er:.2f}')
        keep[n] = (F, E, chi, r, er)
        rows += [(n, '2025', b, round(f, 2), round(e, 2)) for b, f, e in zip(BANDS, F, E)] + [(n, '2024', b, round(v[0], 2), round(math.hypot(v[1], .1 * v[0]), 2)) for b, v in old.items()] + [(n, 'Hubble', b, round(v[0], 2), round(v[1], 2)) for b, v in hq.items()]
    print('\ngalaxies with measured redshift and flat light (F606W/F775W above 0.85), F435W/F606W:')
    for lo, hi in ((2.5, 2.65), (2.8, 3.0), (3.0, 3.2), (3.2, 3.5)):
        g = (U['z'] >= lo) & (U['z'] < hi); v = U['f435w_f606w'][g]; print(f'  redshift {lo:.2f}-{hi:.2f}: {g.sum()} galaxies, middle {np.median(v):.2f}, two thirds between {np.percentile(v, 16):.2f} and {np.percentile(v, 84):.2f}; at least 0.64: {(v >= .64).sum()}')
    with open('knots.csv', 'w', newline='') as f:
        c = csv.writer(f); c.writerow(['knot', 'pictures', 'filter', 'nJy', 'error_nJy']); c.writerows(rows)
    draw(keep, U)


# images of sources with a redshift from spectra: SLICE's table 8 (1: Ebeling and others 2017; 5, 10, 13: MUSE)
KNOWN = {'1.1': (1.14, 88.3658619, -33.7044559), '1.2': (1.14, 88.3661029, -33.7085889), '1.3': (1.14, 88.3652219, -33.7121889),
         '5.1': (3.32, 88.3340669, -33.7085559), '5.2': (3.32, 88.3330039, -33.7149389), '5.3': (3.32, 88.3344089, -33.6995059),
         '10.1': (3.76, 88.3404779, -33.7158719), '10.2': (3.76, 88.3424669, -33.6990669), '10.3': (3.76, 88.3410299, -33.7092889),
         '13.1': (3.35, 88.3421014, -33.7123960), '13.2': (3.35, 88.3423039, -33.7115470)}


def known():
    rows = []
    for n, (true, ra, dec) in KNOWN.items():
        P = {b: piece(f'{n}_{b}', f'{S3}jw06882/L3/t/o023/jw06882-o023_t023_nircam_clear-{b}_i2d.fits', True, 3., (ra, dec)) for b in W25}
        a = brightest(P['f200w'], ra, dec, .12); q = [light(P[b], *a, *W25[b]) for b in W25]
        F = np.array([v[0] for v in q]); E = np.hypot([v[1] for v in q], .1 * abs(F)); z, isl, chi, _ = compare(F, E)
        rows.append((n, true, f'{z:.2f}', ' '.join(f'{a:.2f}-{b:.2f}' for a, b in isl), f'{chi.min():.1f}', f'{F[3] / F[4]:.2f}', 'yes' if any(a - .02 <= true <= b + .02 for a, b in isl) and abs(z - true) < .1 * (1 + true) else 'no')); print(*rows[-1], flush=True)
    with open('known_sources.csv', 'w', newline='') as f:
        c = csv.writer(f); c.writerow(['image', 'measured_redshift', 'redshift_from_filters', 'ranges_95_percent', 'chi2', 'F200W_over_F210M', 'right']); c.writerows(rows)


def draw(keep, U):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    ink, blue, orange, gray = '#1f2430', '#2a78d6', '#eb6834', '#8a8f98'; plt.rcParams.update({'font.size': 14, 'text.color': ink, 'axes.labelcolor': ink, 'xtick.color': ink, 'ytick.color': ink, 'axes.edgecolor': '#c9ccd1'})
    fig, ax = plt.subplots(1, 2, figsize=(13.4, 6.2), gridspec_kw=dict(width_ratios=(1.25, 1)))
    F, E, chi, _, _ = keep['south']
    for lo, hi, col, lab in ((2.5, 2.65, blue, 'best real spectrum at 2.50 to 2.65'), (3.0, 3.52, orange, 'best real spectrum at 3.00 to 3.52')):
        i = np.argmin(np.where((Z >= lo) & (Z < hi), chi, 1e9)); m = min((M[i] * (WAVE / 2) ** p for p in (-1, -.5, 0, .5, 1)), key=lambda m: ((F - m * (m * F / E ** 2).sum() / (m * m / E ** 2).sum()) ** 2 / E ** 2).sum()); m = m * (m * F / E ** 2).sum() / (m * m / E ** 2).sum()
        ax[0].plot(WAVE, m, '-', color=col, lw=2, marker='s', ms=6, label=lab, zorder=2)
    ax[0].errorbar(WAVE, F, E, fmt='o', color=ink, ms=8, capsize=0, lw=2, label='southern end knot, 2025', zorder=3)
    for b, x, v, dy in zip(BANDS, WAVE, F, (-34, 20, 24, 0, -28, -28, -44, 20, 20, -30)):
        ax[0].annotate(b.upper(), (x, v), xytext=({'f210m': 20, 'f200w': -14}.get(b, 0), dy), textcoords='offset points', ha='right' if b == 'f200w' else 'center', fontsize=11, color=ink)
    ax[0].set(xlabel='wavelength, micrometers', ylabel='light, nanojansky', ylim=(0, 430), title='Southern end knot in ten Webb filters'); ax[0].legend(frameon=False, fontsize=13, loc='upper right')
    g = (U['z'] > 2) & (U['z'] < 3.9); ax[1].plot(U['z'][g], U['f435w_f606w'][g], 'o', color=gray, ms=5, alpha=.75, mec='white', mew=.5); ax[1].text(2.04, .04, 'gray: galaxies with\nmeasured redshift', fontsize=13)
    r = np.mean([k[3] for k in keep.values()]); ax[1].fill_between((2, 3.9), r - .035, r + .035, color=blue, alpha=.25, lw=0); ax[1].text(3.88, r + .05, 'both end knots', color=ink, ha='right', fontsize=13)
    for x, t, ha in ((2.575, '2.50 to 2.65', 'center'), (3.27, '3.25', 'left')):
        ax[1].text(x, 1.27, t, ha=ha, fontsize=13)
    ax[1].axvline(3.25, color=orange, lw=2, zorder=0); ax[1].axvspan(2.5, 2.65, color=blue, alpha=.18, lw=0, zorder=0); ax[1].set(xlim=(2, 3.9), ylim=(0, 1.35), xlabel='redshift', ylabel='F435W / F606W (Hubble)', title='Blue light against redshift')
    for a in ax:
        a.spines[['top', 'right']].set_visible(False); a.title.set_size(16)
    fig.tight_layout(); fig.savefig('arc_distance.webp', dpi=115, pil_kwargs={'quality': 88})


if __name__ == '__main__':
    known() if sys.argv[1:] == ['known'] else main()
