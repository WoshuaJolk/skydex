# Timing and detector response for FFI 1054002

Run from the directory holding the 35×35 TESScut stamp and the fitted scene. Python 3, NumPy, Astropy and curl suffice. The scripts fetch about 5 MB of digest-checked FITS byte ranges. Omit `--fetch` after the first run. Omit `--contacts geometry_contacts.npz` to skip the geometry draws.

```sh
python3 crm.py --fetch --stamp data/stamp.fits --scene scene.npz --folder data
python3 guide.py --fetch --stamp data/stamp.fits --scene scene.npz --folder data --contacts geometry_contacts.npz
```

## Clock

Subtract `BARYCORR` from [FFI](https://archive.stsci.edu/missions/tess/ffi/s0087/2024/357/1-3/tess2024357183933-s0087-1-3-0284-s_ffic.fits) `TSTART`, or `TIMECORR` from TESScut `TIME` for mid-exposure, restore JD 2457000 and convert TDB to UTC. The start on 2024-12-22 is 18:39:31.138410 and the midpoint is 18:41:11.128362. The nominal closest approach at 18:41:17.479917 is 106.341507 s after start. Relative to camera 1 CCD 1, camera 1 CCD 3 and camera 3 CCD 3 start 0.040 and 0.540 s later. These match `TMOFST13` and `TMOFST33`. Applying another delay would duplicate the [pipeline correction](https://archive.stsci.edu/missions/tess/doc/tess_drn/tess_sector_20_drn27_v03.pdf). Digits indicate computational precision. The [relative timing field](https://archive.stsci.edu/missions/tess/doc/EXP-TESS-ARC-ICD-TM-0014.pdf) `TIERRELA` is 1.002 s. We leave clock uncertainty unmodeled.

## Injection

The headers give 100 frames, 1.98 s integration every 2 s. [Onboard cosmic-ray mitigation](https://heasarc.gsfc.nasa.gov/docs/tess/TESS-CosmicRayPrimer.html) drops each pixel’s highest and lowest value in each group of ten, leaving 158.4 s live. A square occultation removes only target photons during integration. Event and control share surviving Poisson counts and Gaussian read noise. Independent Poisson counts restore blocked photons to the control. Output D has 10.166 electrons read noise and 5.24 electrons per digital count. Round before trimming. Only affected groups contribute to the paired difference.

[Camera 1 guide quaternions](https://archive.stsci.edu/missions/tess/engineering/tess2025014101257_sector87-quat.fits) perturb the fitted scene via linear gradients. We approximate motion by twice (q₂, −q₁) radians at 21 arcsec/pixel, removing each FFI mean. The guide record nearest each frame end best tracks the (25, 5) comparison star in 420 nearby FFIs using alternating 25-frame holdouts. We also test ±1 record and ±25% amplitude. This proxy neglects roll, field distortion and nonlinear blur. Guide measurement noise, finite source size, diffraction and actual cosmic-ray hits remain uncertain.

CSV depths are positive fractions. `paired_sd` describes a simulated difference, distinct from the measured photometric error. The optional marginal table uses one paired realization per geometry draw. Compare it to observations with a separate empirical noise model. Nominal contact pairs are the MAST+GR DR4 rows with zero parallax correction.

NASA TESS data via MAST. Analysis by @uson1x with OpenAI Codex assistance.
