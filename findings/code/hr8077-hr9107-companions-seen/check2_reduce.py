"""check2_reduce.py RAW_DIR OUT_DIR: second reduction of the raw Gemini speckle files, written from scratch on 2026-12-26.
For every frame: subtract the frame's own edge level, soft round window on the star, FFT -> power.
Saved: power sums in 10 time blocks of 100 frames, power sums in 4 sharpness classes, the peak-aligned mean image (all frames and sharpest 10%), geometry."""
import glob, os, sys, numpy as np
from astropy.io import fits
from scipy.fft import rfft2, ifft2, fft2
from scipy.ndimage import shift as ndshift
T, O = sys.argv[1], sys.argv[2]
n = 256; yy, xx = np.mgrid[:n, :n].astype(np.float32)
files = {}
for d in ('.',):
    for f in sorted(glob.glob(f'{T}/{d}/*.fits')): files.setdefault(os.path.basename(f)[:-5], f)
for name, f in files.items():
    if os.path.exists(f'{O}/{name}.npz'): continue
    with fits.open(f, memmap=True, do_not_scale_image_data=True) as h:
        H = h[0].header; raw = h[0].data; N = raw.shape[0]
        mean = np.zeros((n, n))
        for k in range(0, N, 100): mean += (raw[k:k+100].astype(np.float32) + 32768).sum(0)
        mean /= N; bg = np.median(np.r_[mean[:8].ravel(), mean[-8:].ravel()]); m = np.clip(mean - bg - .02*(mean.max() - bg), 0, None)
        cx, cy = (m*xx).sum()/m.sum(), (m*yy).sum()/m.sum()
        r = np.hypot(xx - cx, yy - cy); W = .5*(1 + np.cos(np.pi*np.clip((r - 90)/25, 0, 1)))
        PT = np.zeros((10, n, n)); per = []; frames_power = np.zeros((N,), dtype=float); sharp = np.zeros(N); flux = np.zeros(N)
        PQ = np.zeros((4, n, n)); keep = []
        # first pass: sharpness = sum I^2 / (sum I)^2
        for k in range(0, N, 50):
            a = raw[k:k+50].astype(np.float32) + 32768; b = np.median(np.concatenate([a[:, :8].reshape(len(a), -1), a[:, -8:].reshape(len(a), -1)], 1), 1)[:, None, None]; a = (a - b)*W
            flux[k:k+len(a)] = a.sum((1, 2)); sharp[k:k+len(a)] = (a*a).sum((1, 2))/flux[k:k+len(a)]**2
        q = np.argsort(np.argsort(sharp))*4//N; top = sharp >= np.quantile(sharp, .9)
        SA = np.zeros((n, n)); ST = np.zeros((n, n)); w_a = 0; w_t = 0
        for k in range(0, N, 50):
            a = raw[k:k+50].astype(np.float32) + 32768; b = np.median(np.concatenate([a[:, :8].reshape(len(a), -1), a[:, -8:].reshape(len(a), -1)], 1), 1)[:, None, None]; a = (a - b)*W
            F = fft2(a, workers=1); P = F.real**2 + F.imag**2
            for i in range(len(a)):
                PT[min(9, (k+i)*10//N)] += P[i]; PQ[q[k+i]] += P[i]
                j = np.unravel_index(a[i].argmax(), (n, n)); im = np.roll(a[i], (128 - j[0], 128 - j[1]), (0, 1)); SA += im
                if top[k+i]: ST += im
        cnt = np.bincount(q, minlength=4)
    np.savez(f'{O}/{name}.npz', PT=PT/(N/10), PQ=PQ/cnt[:, None, None], SA=SA/N, ST=ST/top.sum(), mean=mean, c=(cx, cy), sharp=sharp, flux=flux, obj=H['OBJECT'], filt=H['FILTER'], last=H['LAST'], ra=H['RA'], dec=H['DEC'], air=H['AIRMASS'], crpa=H['CRPA'], utc=H['UTC'], gain=H['EMGAIN'])
    print(name, H['OBJECT'], H['FILTER'], 'centre %.1f %.1f' % (cx, cy), 'flux %.3e' % flux.mean(), 'peak frame', int(raw[:50].max()) + 32768, 'sharp', '%.2e %.2e' % (np.median(sharp), sharp.max()), flush=True)
