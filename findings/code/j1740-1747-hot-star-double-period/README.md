# Files for j1740-1747-hot-star-double-period

The star: Gaia DR4 4123319138591415808 = ATO J265.1278-17.7966 = ASASSN-V J174030.64-174748.1.

| File | What it is |
| --- | --- |
| `measure.py` | Every measured number on the page (cycle, unequal dips, control with shuffled nights, colour of the wave, pulsators, temperature). About 20 seconds. Writes `numbers.json` and `control_stars.csv`. |
| `model.py` | The model part: radius, shape of a tidally stretched star, heating of an ordinary partner. About two minutes. Writes `model.json`. |
| `make_figure.py` | Draws the figure. |
| `light_curves.csv` | Gaia DR4 (G, BP, RP), ZTF (g, r) and ASAS-SN (V, g) measurements. Times are BJD in TDB; the ZTF times are heliocentric, which differs by at most about 4 seconds. |
| `tess_s92.csv` | TESS sector 92, 200-second images, weighted with the image of the wave itself; slow changes removed; scale set by the TESS magnitude 14.4 (nominal, so the wave looks smaller than in Gaia). |
| `pulsators.csv`, `pulsators_gaia.csv` | 69 randomly drawn ASAS-SN stars of class HADS (high-amplitude delta Scuti) with periods of 0.07 to 0.12 days, and their Gaia DR4 photometry (times minus 2,450,000). |
| `spectra.csv` | Gaia DR3 low-resolution spectra, 336 to 700 nm, scaled to 1 at 500 nm: the star, 65 of the pulsators, 22 B stars (temperatures from LAMOST spectra, Xiang et al. 2022) and 30 hot subdwarfs (temperatures collected by Geier et al. 2017). |
| `model_ir_flux.csv` | Surface flux of TLUSTY model stars in J and Ks, as AB magnitudes (add -5 log10 of the angular radius in radians to get the magnitude in the sky), from the SVO theory server. |

## Method in short
- "Difference of the dips" is 2 (c1 + c3), where c1 and c3 are the cosine terms of the first and third harmonic with phase zero on the deeper dip. The mean of the six light curves is scaled to the size of the main wave in Gaia G. Errors come from resampling whole nights.
- Shuffled nights: each night is moved by half a cycle or not, at random. If the true period were half as long, the difference would not care.
- Balmer jump: brightness at 350 to 365 nm against a line through 418 to 540 nm. Dust hardly changes it.
- The shape fit uses the four cosine terms only. The Doppler term is compared afterwards.
- The control star in `model.py`, CD-30 11223 (Vennes et al. 2012; masses of Geier et al. 2013), was measured by us in TESS 2-minute data (sectors 11 and 38); its four wave sizes are written in the script.

## How separate analyses compare
Before these scripts were written, three analyses were made with separate code, one of them without knowing what the others had found. The scripts here fit the light curves anew; the definition of the Balmer jump and the layout of the shape model were taken over from one of the three, so those two are not a fourth independent test.

| Quantity | This script | Others |
| --- | --- | --- |
| Difference of the dips | 18.9 +- 1.1 mmag | 18.1 +- 1.2; 18 to 19; 20.0 +- 1.1 (a later check with other weights) |
| BP/RP size of the wave | 1.15 +- 0.04 | 1.08 +- 0.09; 1.12; 1.15 +- 0.03 |
| Lowest BP/RP among the 69 pulsators | 1.39 | 1.28; 1.36 +- 0.15 (the same star each time) |
| ZTF g/r | 1.10 +- 0.06 | 1.10 +- 0.05; 1.13 +- 0.04 |
| Temperature | 17,700 and 18,300 K (Balmer jump) | 20,000 K (16,000 to 24,000), 18,000 to 22,000 K, 17,700 to 19,100 K; published 17,700 K (from the same Gaia spectrum) |
| Radius | 0.45 (0.42 to 0.49) Suns | 0.445 +- 0.030; 0.435 +- 0.04 |
| Partner | 0.3 to 1.05 Suns | 0.23 to 1.20 |
| Heating by a partner of 0.18 Suns that absorbs all the light | 30 to 35 mmag (orbit tilted by 60 degrees) | 25 to 41; 24 to 36 mmag (tilts of 50 to 90 degrees, other radii) |

Open point: the hydrogen line H-beta of the star is deeper in Gaia's spectrum (2.5 nm) than in any of the hot comparison stars. We do not know why.
