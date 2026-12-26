#!/usr/bin/env python3
"""Differential V photometry of the 2011 Cen A eclipse.

Run in a Skydex checkout with Python 3.10+, numpy, pandas and scipy.
Pass --plot to draw the figure (matplotlib). Offline. See archive.py to
rebuild the pixel stamps with Astropy from the public VLT files.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.ndimage import shift
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
PARENT = HERE.parents[3] / 'code' / HERE.parents[1].name
TARGET = 6088716819028539008
NORTH = 6088716823330757632
CLOSE = 6088716853389208576  # a red comparison star about 13 arcsec away
Y, X = np.mgrid[-8:9, -8:9]


def pixels(text, side=17):
    return np.fromstring(text.replace('.', 'nan'), sep=' ').reshape(side, side)


def stamp(row):
    return X+round(row.x)-row.x, Y+round(row.y)-row.y, pixels(row.pixels)


def fit(st, shape=None, move=False, curved=False):
    """Moffat profile and local plane. Keep masked pixels out of the fit."""
    x, y, b = st
    good = np.isfinite(b) & (np.hypot(x, y) < 8)
    x, y, b = x[good], y[good], b[good]

    def resid(params, output=False):
        dx, dy = params[-2:] if move else (0., 0.)
        alpha, beta = shape if shape is not None else params[:2]
        psi = (1+((x-dx)**2+(y-dy)**2)/alpha**2)**-beta
        H = np.c_[psi, np.ones_like(x), x, y]
        if curved:
            H = np.c_[H, x*x, y*y, x*y]
        p = np.linalg.lstsq(H, b, rcond=None)[0]
        residual = b-H@p
        if not output:
            return residual
        factor = np.pi*alpha**2/(beta-1.)
        rms = 1.4826*np.median(abs(residual-np.median(residual)))
        err = rms*np.sqrt(np.linalg.inv(H.T@H)[0, 0])*factor
        return p[0]*factor, err, np.hypot(dx, dy), alpha, beta

    init, lo, hi = [], [], []
    if shape is None:
        init.extend((2., 3.))
        lo.extend((.4, 1.35))
        hi.extend((12., 10.))
    if move:
        init.extend((0., 0.))
        lo.extend((-1.5, -1.5))
        hi.extend((1.5, 1.5))
    if init:
        init = least_squares(resid, init, bounds=(lo, hi)).x
    return resid(init, True)


def aperture(st, scale, radius=1., local=True):
    x, y, b = st
    r = np.hypot(x, y)*scale
    # The stored pixels are relative to the 2.1-3.5 arcsec annular median.
    sky = np.nanmedian(b[(r > 1.25) & (r < 1.60)]) if local else 0.
    weights = np.clip((radius-r)/scale+.5, 0, 1)
    return np.nansum(weights*(b-sky))


def measure(df):
    controls = df.index[~df.index.isin([TARGET, NORTH])]
    stamps = {sid: stamp(row) for sid, row in df.iterrows()}
    params = [fit(stamps[s], move=True)[-2:] for s in controls]
    shape = np.median(params, axis=0)
    rows = []
    for sid, st in stamps.items():
        scale = df.at[sid, 'scale']
        flux, err, *_ = fit(st, shape)
        free, _, offset, *_ = fit(st, shape, move=True)
        rows.append(dict(source=sid, colour=df.at[sid, 'colour'], psf=flux, err=err,
                         free=free, offset=scale*offset, curved=fit(st, shape, curved=True)[0],
                         ap07=aperture(st, scale, .7), ap10=aperture(st, scale),
                         wide07=aperture(st, scale, .7, False),
                         wide10=aperture(st, scale, 1., False)))
    return pd.DataFrame(rows).set_index('source'), shape


def differential(frame, ref, column='psf', degree=1):
    """Fit a colour response on the field stars. Leave each control out
    in turn to obtain its own normalized flux. Keep target and neighbour
    out of the calibration for every calculation.
    """
    colour = frame.colour
    ratio = frame[column] / ref[column]
    controls = frame.index[~frame.index.isin([TARGET, NORTH])]
    coeff = np.polyfit(colour.loc[controls], ratio.loc[controls], degree)
    model = pd.Series(np.polyval(coeff, colour), index=ratio.index)
    for sid in controls:
        subset = controls[controls != sid]
        p = np.polyfit(colour.loc[subset], ratio.loc[subset], degree)
        model.at[sid] = np.polyval(p, colour.at[sid])
    return ratio/model, ref[column]*model


def test_sky(folder, raw, shapes, predicted, stars):
    """Control apertures at the same detector coordinates in the four frames.

    Inject the actual red comparison-star profile at 4% of normal target
    brightness. Scale it using a calibration that excluded the injected
    star. The sky grid excludes Gaia sources but can contain fainter objects.
    """
    sky = pd.read_csv(folder / 'sky.csv')
    shape = np.mean(shapes[2:], axis=0)
    bright = np.mean([p[TARGET] for p in predicted.values()])
    close = np.mean([p[CLOSE] for p in predicted.values()])
    measured = np.mean([frame.at[CLOSE, "psf"] for frame in stars[2:]])
    model = np.zeros((17, 17))
    for frame in range(2, 6):
        st = raw[frame].loc[CLOSE]
        image = pixels(st.pixels)
        assert np.isfinite(image).all()
        dx = (sky.x.iloc[0]-round(sky.x.iloc[0]))-(st.x-round(st.x))
        dy = (sky.y.iloc[0]-round(sky.y.iloc[0]))-(st.y-round(st.y))
        model += shift(image, (dy, dx), order=3, cval=0.)/4
    results = []
    for row in sky.itertuples():
        x, y, b = stamp(row)
        before = fit((x, y, b), shape)[0]/bright
        after = fit((x, y, b+.04*bright/close*model), shape)[0]/bright
        alternate = fit((x, y, b+.04*bright/measured*model), shape)[0]/bright
        results.append((before, after, alternate))
    blank, injected, alternate = np.array(results).T
    observed = np.mean([d.at[TARGET, 'psf'] for d in stars[2:]])/bright
    print('Same-pixel sky positions', len(blank), '>= target', (blank >= observed).sum())
    print('Blank relative to predicted bright flux, p16/50/84',
          np.quantile(blank, [.16, .5, .84]))
    print('Red-star 4% injections, p16/50/84',
          np.quantile(injected, [.16, .5, .84]))
    print('Injection normalized by measured counts instead, p16/50/84',
          np.quantile(alternate, [.16, .5, .84]))


def position_test(raw, stars, controls):
    d = raw[2]
    x = (d.x-d.at[TARGET, 'x'])*.252
    y = (d.y-d.at[TARGET, 'y'])*.252
    c = d.colour-d.at[TARGET, 'colour']
    for label, terms, nearby in [('colour', [c], False),
                                 ('colour + x,y', [c, x, y], False),
                                 ('local colour', [c], True)]:
        subset = controls
        if nearby:
            subset = controls[np.hypot(x.loc[controls], y.loc[controls]) < 100.]
        H = np.column_stack([np.ones(len(d)), *terms])
        select = d.index.isin(subset)
        ratios, scatter = [], []
        for i in range(2, 6):
            for j in (0, 1):
                r = (stars[i].psf / stars[j].psf).reindex(d.index).to_numpy()
                coeff = np.linalg.lstsq(H[select], r[select], rcond=None)[0]
                model = H@coeff
                ratios.append(r[d.index.get_loc(TARGET)]/coeff[0])
                scatter.append(np.std(r[select]/model[select]))
        print(label, len(subset), 'target median', np.median(ratios),
              'median in-sample control rms', np.median(scatter))


def forecast():
    """Parent's pre-existing prediction at the new optical epoch."""
    m = pd.read_csv(PARENT / 'cena_fits.csv').iloc[0]
    q = json.loads((PARENT / 'cena_timing_fit.json').read_text())
    for params, delay in [(m, 0.), (q, q['shift_ecl3_d'])]:
        d = 55778.-params['T0_mjd']-2*m.P_d-delay
        w, tau = np.exp([params['ln_w'], params['ln_tau']])
        extinction = np.exp(params['ln_A0']-d/tau)/(1+np.exp(-d/w))
        floor = params['floor']
        print('Parent optical prediction at MJD 55778', floor+(1-floor)*10**(-.4*extinction))


def run(folder, plot=False):
    allrows = pd.read_csv(folder / 'stars.csv')
    raw = [d.set_index('source') for _, d in allrows.groupby('frame')]
    controls = raw[0].index[~raw[0].index.isin([TARGET, NORTH])]
    print('Controls', len(controls), 'colour range',
          raw[0].loc[controls, 'colour'].agg(['min', 'max']).to_list())
    print('Target colour', raw[0].at[TARGET, 'colour'])
    print('Reference and science matches', [d.matches.iloc[0] for d in raw])
    stars, shapes = zip(*(measure(d) for d in raw))
    for i in range(2, 6):
        target = stars[i].loc[TARGET]
        x, y, b = stamp(raw[i].loc[TARGET])
        print('FORS2', i-1, 'fixed flux +/- formal, nearest masked pixel (arcsec), '
              'fitted offset (arcsec)',
              round(target.psf), round(target.err),
              round(np.hypot(x, y)[~np.isfinite(b)].min()*.252, 3),
              round(target.offset, 3))
    keys = [(i, j) for i in range(2, 6) for j in (0, 1)]
    for column, degree in [(s, 1) for s in ['psf', 'free', 'curved', 'ap07', 'ap10',
                                            'wide07', 'wide10']] + [('psf', 0), ('psf', 2)]:
        pairs = {key: differential(stars[key[0]], stars[key[1]], column, degree)
                 for key in keys}
        ratios = pd.concat([pairs[k][0] for k in keys], axis=1)
        if column == 'psf' and degree == 1:
            main = ratios
            predicted = {k: pairs[k][1] for k in keys}
            print('By reference (2004, 2005) and shot', main.loc[TARGET].to_numpy().reshape(4, 2))
            print('Control median range across stars',
                  main.loc[controls].median(axis=1).agg(['min', 'max']).to_list())
            print('Neighbour median', main.loc[NORTH].median())
        print(f'{column:7} colour degree {degree} target '
              f'{ratios.loc[TARGET].median():.5f}, '
              f'full range {ratios.loc[TARGET].min():.5f} to {ratios.loc[TARGET].max():.5f}')
    check, _ = differential(stars[0], stars[1])
    print('2004 / 2005 reference check', check.at[TARGET])
    position_test(raw, stars, controls)
    test_sky(folder, raw, shapes, predicted, stars)
    forecast()
    if plot:
        from figure import draw
        draw(folder, raw, main, predicted, controls, stars[1].at[TARGET, 'psf'])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--plot', action='store_true')
    ap.add_argument('--stamps', type=Path, default=HERE)
    args = ap.parse_args()
    run(args.stamps, args.plot)
