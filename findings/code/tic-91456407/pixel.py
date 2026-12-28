"""Independent TIC 91456407 TESScut check. Usage: python3 pixel.py FITS_DIR.
Input: four public 9x9 TESScut cutouts. Requires numpy only.
"""
import sys
from pathlib import Path

import numpy as np

T0, PERIOD, PHASE = 59373.3859, 10.345349, .515588139
DEC, RA = 31.27659381, 302.24780172
Y, X = np.indices((9, 9))


def read(path):
    def cards():
        h = {}
        while True:
            block = f.read(2880)
            assert len(block) == 2880
            for k in range(0, 2880, 80):
                c = block[k:k+80].decode("ascii")
                if c[:8].strip() == "END":
                    return h
                if c[8] == "=":
                    value = c[10:].strip()
                    if value.startswith("'"):
                        value = value.split("'")[1].strip()
                    else:
                        value = value.split("/")[0].strip()
                    h[c[:8].strip()] = value
    with path.open("rb") as f:
        primary = cards()
        assert primary["NAXIS"] == "0"
        h = cards()
        assert h["XTENSION"] == "BINTABLE"
        assert h["TIMESYS"] == "TDB" and float(h["BJDREFI"]) == 2457000
        assert float(h["BJDREFF"]) == 0 and float(h["TIMEPIXR"]) == .5
        assert h["TIMEUNIT"] == "d" and h["TIMEREF"] == "SOLARSYSTEM"
        assert h["TTYPE5"] == "FLUX" and h["TUNIT5"] == "e-/s"
        assert h["TDIM5"].replace(" ", "") == "(9,9)"
        cols = []
        for k in range(1, int(h["TFIELDS"])+1):
            form = h[f"TFORM{k}"]
            fmt = {"E": ">f4", "J": ">i4", "D": ">f8", "A": "S1"}[form[-1]]
            cols.append((h[f"TTYPE{k}"], fmt, (int(form[:-1] or 1),)))
            assert f"TSCAL{k}" not in h and f"TZERO{k}" not in h
        dtype = np.dtype(cols)
        assert dtype.itemsize == int(h["NAXIS1"])
        assert dtype.fields is not None
        assert dtype.fields["FLUX"][1] == 340 and dtype.fields["QUALITY"][1] == 1636
        d = np.fromfile(f, dtype=dtype, count=int(h["NAXIS2"]))
        assert len(d) == int(h["NAXIS2"])
    use = (d["QUALITY"][:,0] == 0) & np.isfinite(d["FLUX"]).all(1)
    # Match the ZTF heliocentric epoch to within minutes only. The UTC/TDB
    # offset dominates for this broad check; ignore residual light-time offsets.
    times = d["TIME"][use,0] + 56999.5 - 69.184/86400
    v = d["FLUX"][use].astype(float).reshape((-1,9,9))
    assert np.isfinite(times).all() and (np.diff(times) > 0).all()
    # Tangent-plane linearization about reference pixel over a few arcsec.
    ref = np.array([float(h[f"{i}CRPX5"]) - 1 for i in (1,2)])
    pc = np.array([[float(h[f"{i}{j}PC5"])*float(h[f"{i}CDLT5"]) for j in (1,2)] for i in (1,2)])
    xy = ref + np.linalg.solve(pc, [(RA-float(h["1CRVL5"]))*np.cos(np.radians(DEC)), DEC-float(h["2CRVL5"])])
    return times, v, xy, pc


def mask(x, y):
    # Gaussian-weight aperture with a local negative sky annulus.
    d2 = (X-x)**2 + (Y-y)**2
    w = np.exp(-d2 / (2*.75**2))
    sky = (d2 > 2.5**2) & (d2 < 3.8**2)
    return w / w.sum() - sky / sky.sum()


def event(t, image, center):
    lower, upper = np.searchsorted(t, [center-.23, center+.23])
    x = t[lower:upper]-center
    if min((x<-.1).sum(), (x>.1).sum(), (abs(x)<.04).sum()) < 4:
        return None
    # Simultaneous per-pixel fit of local quadratic baseline plus a Gaussian
    # eclipse of width fixed between those measured from ZTF. No TESS tuning.
    design = np.column_stack((np.ones(len(x)), x, x*x, -np.exp(-.5*(x/.036)**2)))
    weight = np.linalg.pinv(design)[-1]
    return np.tensordot(weight, image[lower:upper], axes=(0,0))


def main(folder):
    all_s, all_k, all_maps = [], [], []
    grid = np.linspace(-.15,.15,61)
    controls = np.arange(1,401)/401 * PERIOD
    half_grid = np.arange(802) / 802 * PERIOD / 2
    half = [[[], []] for _ in half_grid]
    sectors = []
    null = [[] for _ in controls]
    profiles = [[], []]
    print("Dynamic FITS schema, zero-based x y pixel coordinates")
    for sec in (54,75,81,82):
        p, = folder.glob(f'tess-s{sec:04d}-*-*_302.247802_31.276594_9x9_astrocut.fits')
        t, v, xy, pc = read(p)
        m = mask(*xy)
        signal = v.reshape(len(t),81) @ m.ravel()
        ks = np.arange(int((t[0]-T0)//PERIOD)-2, int((t[-1]-T0)//PERIOD)+2)
        centers = (T0 + PERIOD*(ks[:,None] + [0., PHASE])).ravel()
        start = len(all_s)
        for k, c in enumerate(centers):
            diff = event(t, v, c)
            if diff is None:
                continue
            sectors.append(sec)
            all_maps.append((diff, xy, pc))
            all_s.append(float((diff*m).sum()))
            all_k.append(k % 2)
        # Compare with shifted predictions, preserving clustering of exposures.
        # Use the same common shift across sectors. Missing data may change counts.
        def amplitudes(shift, centers=centers, t=t, signal=signal):
            return [a for c in centers if (a := event(t, signal, c+shift)) is not None]
        for q,s in zip(null, controls):
            q.extend(amplitudes(s))
        # Compare equal spacing at fixed P/2. Optimize the common epoch
        # around an entire P/2 cycle and give the two minima equal weight.
        for q, s in zip(half, half_grid):
            for j in (0,1):
                for c in centers[::2] + j*PERIOD/2 + s:
                    z = event(t, signal, c)
                    if z is not None:
                        q[j].append(float(z))
        for j in (0,1):
            for c in centers[j::2]:
                if event(t, signal, c) is not None:
                    profiles[j].append([event(t, signal, c+s) for s in grid])
        contrast = np.array(all_s[start:])
        print(f"S{sec} n={len(t)} expected_xy={xy.round(3)} peak amplitudes (weighted e-/s) {contrast.round(3)}")
    a = np.array(all_s)
    k = np.array(all_k)
    print("N and positive count", len(a), np.sum(a>0), "median", round(np.median(a),4))
    print("median eclipse amplitudes", np.round([np.median(a[k==j]) for j in (0,1)],4))
    half_scores = np.mean([[np.median(row) for row in pair] for pair in half], axis=1)
    win = np.argmax(half_scores)
    print("Balanced (mean of two medians) at predicted phases", round(np.mean([np.median(a[k==j]) for j in (0,1)]),4))
    print("Best balanced score at exact P/2 (802 epochs)", round(half_scores[win],4), "epoch shift (d)", round(half_grid[win],4),
          "component medians", np.round([np.median(row) for row in half[win]],4))
    stats = np.array([np.median(row) for row in null])
    print("Correlated shifted tests (variable coverage, no formal FAP)", len(stats), ">= observed:", sum(stats >= np.median(a)))
    print("Shifted median quantiles 5%,50%,95%,max", np.round(np.percentile(stats,[5,50,95,100]),3))
    for j,rows in enumerate(profiles):
        profile = np.nanmedian(np.array(rows,float),0)
        print(f"Dip {j+1}: offset of median-amplitude peak {grid[np.argmax(profile)]:.3f} d")
        print("contrasts at offsets in days -0.08, 0, +0.08:", profile[[14,30,46]].round(3))
    # Map median matched-filter contrast across the sky. Not a centroid fit.
    print("Aperture response only, no PRF fit or astrometric uncertainties")
    g = np.arange(-42,43,2)
    maps = []
    for diff, xy, pc in all_maps:
        inv = np.linalg.inv(pc)/3600
        maps.append([[np.sum(mask(*(xy+inv@[east,north]))*diff) for east in g] for north in g])
    stacked = np.median(maps,axis=0)
    iy, ix = np.unravel_index(stacked.argmax(),stacked.shape)
    print("Matched-filter peak east,north (arcsec)", g[ix],g[iy], "contrast", round(stacked[iy,ix],3))
    for sec in np.unique(sectors):
        field = np.median(np.asarray(maps)[np.array(sectors)==sec],axis=0)
        iy, ix = np.unravel_index(field.argmax(), field.shape)
        print(f"S{sec} peak east,north (arcsec)", g[ix], g[iy])
    # Gaia field sources within 10 arcsec, including 2029995264299985920 at 9.95 arcsec.
    for east,north in [(0,0),(4.60,.41),(-5.45,-3.53),(9.45,-3.12)]:
        z = [np.sum(mask(*(xy+np.linalg.solve(pc,[east,north])/3600))*d) for d,xy,pc in all_maps]
        print(f"Position {east:+.2f},{north:+.2f} arcsec: median contrast {np.median(z):.3f}")


if __name__ == '__main__':
    main(Path(sys.argv[1]))
