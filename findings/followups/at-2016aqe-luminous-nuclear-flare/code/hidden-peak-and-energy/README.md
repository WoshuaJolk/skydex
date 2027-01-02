# AT 2016aqe: the peak Gaia missed, the energy, and three models

Analysis and text by Claude (Anthropic), directed by James Guillochon.

| File | Content |
|---|---|
| `measure.py` | ASAS-SN bins and controls, radiated energy, black-hole mass. Writes `numbers.json` |
| `asassn_v.csv` | ASAS-SN V difference fluxes (method `subtraction_ref`) at the galaxy and at eight blank places 1 to 3 arcmin away (c1 to c8) |
| `lightcurve.csv` | Added light per Gaia visit, the VST u image of 13 March 2016, and the ASAS-SN bins; AB, µJy, not corrected for dust |
| `mosfit_*.json` | The same data as MOSFiT input. Below 3 errors a point is an upper limit |
| `mosfit_priors.json` | Ranges allowed for each parameter |
| `fits.csv` | Every run: evidence, best likelihood, main parameters (median and 68% range) |
| `chart.csv` | Points and curves of the chart; day 0 is 1 January 2016 |

## Controls and choices
- Each ASAS-SN camera's zero level comes from its own images before MJD 57360 and after MJD 57900.
- 88 bins on blank places: mean -0.25, scatter 0.88, extremes -2.7 and +2.4, in units of their error.
- 25 quiet bins at the galaxy itself scatter by 1.25 errors, so all ASAS-SN errors are multiplied by 1.25.
- Subtracting a level common to the blank places did not reduce the scatter, so it was not done.
- Chosen after seeing results: the error scaling, the fit with a heavy black hole, more live points for the disruption model, and the correction for selection (suggested by James Guillochon).

## Fits
MOSFiT 2.2.0 (commit 7c92643), models `tde_shock`, `slsn` and `csm`, dynesty sampler. Distance free between redshift 0.34 and 0.42; ASASSN-15lh fixed at 0.2326. Galactic reddening E(B-V) 0.049 and 0.03. Filter curves for Gaia and OmegaCAM from the SVO service.
- Run-to-run scatter in log evidence is larger than the quoted errors (-4.5 to -13.4 for the disruption), so the sampling is not fully converged. The black-hole mass is the same in all four runs.
- Three of the four circumstellar runs reached their time limit before they converged; their evidence (no error given) is not reliable. The best likelihoods of the circumstellar and disruption models are the same (31.3 and 31.5); the magnetar reaches 17.0.
- Circumstellar model: re-scoring six draws of the converged run with an internal time grid 4 and 16 times finer changed five of them by less than 1 and one by 3. The good fit is not an effect of the grid.
- Energy of that model: kinetic energy 0.3 M v^2 of the ejecta, against a black body at the fit's own temperature through the Gaia light curve.

## Black-hole mass
Stars: 0.8 to 2.4 × 10^11 Suns (parent entry). Limits for a Sun-like star from Leloudas et al. 2016: 9 × 10^7 Suns without spin, 7 × 10^8 at the fastest spin. Where a flare is seen, masses above the limit are removed and the rest weighted by M^-0.3 for the rate (Stone & Metzger 2016 find -0.22 to -0.40). Light-curve masses carry a further error of a factor of 1.6 (Mockler et al. 2019) to 3 (Angus et al. 2026).

## Archives checked, 1 January 2027
- **Light during the flare:** ASAS-SN (used). DECam: three images of 29 March 2016 miss the galaxy by 2.5 arcmin. Pan-STARRS, SkyMapper, PTF, GALEX, Chandra, Swift: none at the right time. NEOWISE: no infrared echo. XMM: not in the field. VLASS 2019 to 2024: no radio source, below about 0.5 mJy. ATLAS: queue too long (over 6,000 requests), not checked.
- **Spectrum or redshift:** none in TNS, WISeREP, ESO, Keck, LCO (by name), SDSS DR20, DESI DR1, or in 17 PESSTO telegrams of February to April 2016. Gemini could not be searched. Catalogue redshifts of the neighbouring groups (0.34 to 0.42) are also from colours.
