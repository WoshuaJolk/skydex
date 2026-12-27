"""Builds gaia.csv and tess.csv from the public files (the other scripts need only these two tables).
usage: python make_tables.py GAIA_DIR TESS_DIR
GAIA_DIR: Gaia DR4 EpochPhotometry parquet files that hold the stars; TESS_DIR: unpacked TESSCut files, 21 x 21 pixels, one folder "<name>_<sector>" each."""
import sys, glob, numpy as np, pyarrow.parquet as pq
from astropy.io import fits
from astropy.wcs import WCS
STARS = {'SA114-750': 2654543161934285440, 'SA95-190': 3257495135081851904, 'Feige56': 3918811315733520640}
SKY = {'SA114-750': (340.43621, 1.21001), 'SA95-190': (58.30520, 0.27294),       # star and its comparison star (TESS camera shared)
       'comparison-SA114-750': (340.22380, 1.48864), 'comparison-SA95-190': (58.13244, 0.17692),
       'Feige56': (181.69678, 11.67015), 'comparison-Feige56': (182.03656, 11.73414)}

def gaia(folder):
    cols = ['source_id', 'g_obs_time', 'g_mag', 'bp_mag', 'rp_mag', 'g_flux_over_error', 'bp_flux_over_error', 'rp_flux_over_error']
    with open('gaia.csv', 'w') as out:
        out.write('star,time,G,e_G,BP,e_BP,RP,e_RP\n')
        for name, sid in STARS.items():
            for f in sorted(glob.glob(folder + '/**/*.parquet', recursive=True)):
                t = pq.read_table(f, columns=cols, filters=[('source_id', '=', sid)]).to_pydict()
                done = set()                                                   # one passage of SA 114-750 is listed twice with the same time: kept once
                for i in sorted((i for i, x in enumerate(t['g_obs_time']) if x is not None), key=lambda i: t['g_obs_time'][i]):
                    key = round(t['g_obs_time'][i], 3)
                    if key in done: continue
                    done.add(key)
                    row = [f"{t['g_obs_time'][i]:.6f}"]
                    for b in ('g', 'bp', 'rp'):
                        m, s = t[b + '_mag'][i], t[b + '_flux_over_error'][i]; ok = m is not None and np.isfinite(m) and s
                        row += [f'{m:.5f}', f'{1.0857 / s:.5f}'] if ok else ['', '']
                    out.write(name + ',' + ','.join(row) + '\n')

def tess(folder, r_ap=2.0, bin_days=1 / 12):
    with open('tess.csv', 'w') as out:
        out.write('star,sector,time,mmag,n\n')
        for name, (ra, dec) in SKY.items():
            for d in sorted(glob.glob(f'{folder}/{name}_*'), key=lambda x: int(x.split('_')[-1])):
                with fits.open(glob.glob(d + '/*.fits')[0]) as h:
                    t, q, F = (np.array(h[1].data[c]) for c in ('TIME', 'QUALITY', 'FLUX')); w = WCS(h[2].header)
                x, y = w.all_world2pix(ra, dec, 0); Y, X = np.mgrid[:F.shape[1], :F.shape[2]]; R = np.hypot(X - x, Y - y)
                k = (q == 0) & np.isfinite(t) & (np.nansum(F, (1, 2)) != 0); t, F = t[k].astype(float), F[k].astype(float); M = np.nanmedian(F, 0)
                sky = (R > 4) & (M <= np.nanpercentile(M[R > 4], 40)); B = np.nanmedian(F[:, sky], 1); f = (F[:, R <= r_ap] - B[:, None]).sum(1)
                k = np.isfinite(f) & (B < np.median(B) + 6 * 1.4826 * np.median(abs(B - np.median(B)))); t, f = t[k], f[k] / np.median(f[k])   # leaves out strong stray light
                b = np.floor(t / bin_days).astype(int); u, i = np.unique(b, return_inverse=True); n = np.bincount(i); ok = n >= .5 * np.median(n)
                T = np.bincount(i, t) / n; V = -1085.736 * np.log(np.bincount(i, f) / n)
                for a, c, e in zip(T[ok], V[ok], n[ok]): out.write(f"{name},{d.split('_')[-1]},{a:.5f},{c:.3f},{e}\n")

if __name__ == '__main__': gaia(sys.argv[1]); tess(sys.argv[2])
