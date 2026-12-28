"""Offline period searches. Run with Python 3, numpy, scipy and astropy."""
from pathlib import Path
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar

here = Path(__file__).resolve().parent
a = np.genfromtxt(here/'photometry.csv', delimiter=',', names=True, dtype=None, encoding='utf-8')
periods = np.array([36.76533, 38.43610, 40.82400])
freq = 1440/periods

def data(star, band):
    if band.startswith('s'):
        t, y = np.loadtxt(here/(band+'.csv'), skiprows=1, delimiter=',', unpack=True)
        return t, y, np.ones_like(t)
    x = a[(a['source']==star) & (a['band']==band)]
    return x['day'], x['bright_mag'], x['error_mag']

def residual(t, y, e, fs):
    basis = [np.ones_like(t)]
    for f in fs:
        basis += [np.cos(2*np.pi*t*f), np.sin(2*np.pi*t*f)]
    X = np.column_stack(basis)
    c = np.linalg.lstsq(X/e[:,None], y/e, rcond=None)[0]
    return y-X@c, c

def peak(t, y, e, upper=100):
    ls = LombScargle(t,y,e)
    step = 0.1/np.ptp(t)
    grid = np.arange(1.,upper,step)
    f = grid[np.argmax(ls.power(grid, method='fast', assume_regular_frequency=True))]
    opt = minimize_scalar(lambda h:-ls.power(f+h), bounds=(-step,step), method='bounded',
                          options={'xatol':1e-12})
    return 1440/(f+opt.x), -opt.fun

if __name__ == '__main__':
    for star, bands in [('A','G zg zr s54 s81'), ('B','G zg zr zi s48 s50 s76')]:
        for band in bands.split():
            t,y,e = data(star,band)
            hi = .4999/np.median(np.diff(t)) if band.startswith('s') else 100.
            p,power = peak(t,y,e,hi)
            print(f'{star} {band:4} N={len(t):5} peak {p:.8f} min  power {power:.5f}')
            if band.startswith('s'):
                if star=='A':
                    f = 1440/p
                    _,c = residual(t,y,e,f*np.arange(1,5))
                    print('  harmonic semi-amplitudes / fundamental',np.linalg.norm(c[1:].reshape(-1,2),axis=1)/np.linalg.norm(c[1:3]))
                continue
            if star=='A':
                _,c = residual(t,y,e,[1440/p])
                print('  sinusoidal full amplitude (mag)', round(2*np.linalg.norm(c[1:]),6))
                print('  halves (min)',[round(peak(t[m],y[m],e[m])[0],7) for m in np.array_split(np.arange(len(t)),2)])
                print('  power at Gaia short-timescale frequency',LombScargle(t,y,e).power(42.00452042))
            else:
                for j,f in enumerate(freq):
                    r,_ = residual(t,y,e,np.delete(freq,j))
                    q,pw = peak(t,r,e)
                    print(f'  omit {periods[j]:.5f}: residual peak {q:.8f} min  power {pw:.6f}')
                # Independent sequential search. Refit all previous sinusoids after each step.
                fs = []
                for _ in range(3):
                    r,_ = residual(t,y,e,fs)
                    q,pw = peak(t,r,e)
                    fs.append(1440/q)
                print('  sequential (min)',np.round(1440/np.array(fs),7))
