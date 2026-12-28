# HESS J1731-347: is its neutron star really that light?

In 2022 the neutron star XMMU J173203.3-344518 was weighed at 0.77 Suns, lighter than standard supernova theory makes
([Doroshenko et al. 2022](https://doi.org/10.1038/s41550-022-01800-1)). This folder holds the code and tables behind our second look.

Quick check, with numpy and scipy only (a few seconds):

    python reproduce.py

    python reproduce_second_round.py

They read the small tables here, print every main number and write `results.json` and `results_second_round.json`. `reproduce_output.txt` is what the first one printed for us.

    python reproduce_third_round.py

The last one (needs scipy) prints the odds of a normal against a light star and the pulse limits.

**Three rounds.** The first round (published 25 December 2026) fixed the distance and one dust layout and gave 1.42 Suns. The second round, the same day, tested the distance and the
camera on their own and then left everything free: 1.26 Suns. A third round, on 27 December, searched for pulses, left out the disputed camera, weighed the distance again and compared a normal with a light star: 1.32 Suns, and odds near even.
Most of this file describes the first round; the others are in "The second round" and "The third round" below.

## Files

| file | what it is |
|---|---|
| `reproduce.py` | the glow test, the masses and the telescope comparison, from the tables here |
| `reproduce_output.txt`, `results.json` | its output |
| `reproduce_second_round.py`, `results_second_round.json` | the mass with everything free, the vanishing stars and the calibration lamp, from the tables here |
| `second_round/`, `third_round/` | plans, choices and scripts of the later rounds |
| `extract_xmm.sh` | makes the XMM-Newton spectra from the public raw data, with every circle, background and flare limit |
| `fit_xspec.py` | the 2022 set-up, evenly spread dust and three dust sheets in XSPEC, mass stepped |
| `fit_mass.py` | the second analysis: calibration errors as covariance, sampler |
| `fit_rivals.py` | the rival models |
| `rivals.csv` | chi-square, degrees of freedom and p of every rival, first analysis |
| `rivals_refit.csv` | the same rivals as `fit_rivals.py` finds them, with other bins and the three dust sheets |
| `PLAN.md` | the plan, written before the first mass fit, unchanged |
| `DECISION.md` | the choices of the second analysis, written before its first mass fit, unchanged |
| `DEVIATIONS.md` | everything done differently from the plan, why, and all planned results, also the ones that speak against us |
| `pictures/` | the scripts behind the pictures (need matplotlib, scipy and Pillow) |
| `samples/everything_free.csv` | 2,000 samples for each run and atmosphere of the second round: mass, radius, distance |
| `samples/`, other files | 2,000 samples per case, picked from the full chains evenly in mass: mass, radius, temperature (million K), absorption (1e22 hydrogen atoms per square cm) |

`tables/`:

| file | what it is |
|---|---|
| `masses.csv` | median, 68% and 95% ranges and P(<1.0), P(<1.17) of every case, from the full chains |
| `masses_free.csv` | the same for every run of the second round |
| `masses_third_round.csv` | the same for the third round |
| `evidence.csv` | third round: ln evidence of each kind of star at each distance, and the share of orientations that hides a patch |
| `odds_vs_distance.csv` | odds of normal against light, and the distance curve |
| `pulse_limits.csv` | most pulsed light allowed (95%) per range of periods and band |
| `mass_profile.csv` | second round: how much worse the best fit gets at each fixed mass |
| `chandra_rings.csv`, `chandra_pileup.csv` | photons per ring and energy band in the two Chandra images; light lost where two photons arrive at once |
| `scattering_strength.csv` | how strongly the dust scatters at each energy, from XSPEC's `xscat` table |
| `xmm_ring_ratio.csv` | light within 50 over light within 20 arcsec in XMM-Newton, seen and predicted |
| `glow_profile.csv` | the glow at 1.4 to 2 keV against distance from the star |
| `xspec_masses.csv` | output of `fit_xspec.py`: fit statistic at each mass |
| `dust_layouts.csv` | the dust layouts used, and how well each fits the images |
| `telescope_bands.csv`, `telescopes_0.9-1.1_keV.csv` | the star's soft light in nine spectra from five instruments against one common model, which was fitted to the MOS spectra |
| `camera_groups.csv`, `camera_lookalikes.csv`, `camera_lookalikes_by_observation.csv` | XMM-Newton's pn against MOS for hundreds of other sources, and for 19 that look like this star |

## The choices that matter

1. **Where the dust is.** Dust between us and the star scatters some of its light into a glow. How much of the lost light comes back into the circle in which we measure depends on where the dust is.
   The 2022 paper put all of it in one sheet at 88% of the way. The glow in the images rules that out at the strength assumed. The two images hold 1,117 photons of glow between 11 and 56 arcsec; that sheet predicts about 3,580, evenly spread dust about 1,130.
   The place in the images is measured without any mass.
2. **Soft light below 1.2 keV.** XMM-Newton's cameras disagree there: pn sees more than MOS. Chandra and Suzaku side with MOS. We do not know that pn is wrong. We leave its light below 1.2 keV out and show both ways.
3. **Distance.** 2.5 kpc, as in 2022, unless said (free in the second round). Mass rises by about 0.45 Suns per kpc. At 1.8 kpc the fit gives about 1.1 Suns and a radius of 7.9 km, too small for an ordinary neutron star, so there the carbon model itself is in doubt. The glow slightly prefers a distance near 1.8 kpc (see `DEVIATIONS.md`).
4. **The atmosphere.** Pure carbon over the whole surface, one temperature. A 1.4-Sun star with a small hot spot, or with hydrogen on a tenth of its surface, fits as well, so the light alone does not prove what the star is.
   (The hydrogen fit wants 3.3 million K, just past the end of the `nsatmos` tables at 3.16; the model is continued there.)

## The masses in short (Suns), first round

| | median | 68% | 95% |
|---|---|---|---|
| 2022 set-up, our refit | 0.71 | 0.56 to 0.89 | 0.45 to 1.07 |
| dust put right | 1.07 | 0.88 to 1.25 | 0.73 to 1.39 |
| pn from 1.2 keV | 1.25 | 1.08 to 1.37 | 0.90 to 1.45 |
| both | 1.40 | 1.25 to 1.51 | 1.10 to 1.59 |
| both, with calibration errors | 1.32 | 1.10 to 1.47 | 0.84 to 1.60 |
| **second analysis, method fixed before the first fit** | **1.42** | 1.14 to 1.60 | 0.84 to 1.74 |

Chains started again give medians that differ by 0.01 to 0.03, so the last digit here and in `reproduce_output.txt` can differ.

## The second round

`second_round/PLAN2.md` was written before any of its tests was run; each `DECISION.md` was written before the numbers it names were seen. It was not blind to the masses of the first round.

| test | result |
|---|---|
| grating spectrometer against the cameras, 0.90 to 1.15 keV | undecided: seen over predicted 1.22 (+0.22, -0.21) for the MOS model, 0.85 (+0.15, -0.14) for the pn model; the two were expected to lie only 2.5 sigma apart |
| calibration lamp, Al line at 1.49 keV | 11 to 14% of pn single-pixel events lose 75 eV on average more than the public response file says; two-pixel events 0 to 10%, depending on the row of the detector |
| distance | dust cloud in front of the north-west at 1.96 +- 0.08 kpc; the remnant is behind it or touches it: beyond about 1.85 kpc (95%) |
| mass, everything free | 1.26 (1.01 to 1.50; 95% 0.75 to 1.89), radius 8.9 km, distance 2.27 kpc (2.00 to 2.76) |
| the same at 2.50 (+0.14, -0.12) kpc | 1.38 (1.13 to 1.53; 95% 0.80 to 1.65) |
| radius held at 12.2 +- 0.8 km | 1.33 with the distance free (then about 2.8 to 3.0 kpc), 1.06 at 2.5 kpc |
| 2022 set-up, only the pn response repaired | 0.90 (carbatm), 0.63 (nsx), against 0.71 and 0.52 before |
| the same with dust from the images | 1.01 (carbatm), 0.75 (nsx) |

The 1.38 at 2.5 kpc is the number to hold against the 1.42 of the first round. The scripts in `second_round/` are the ones we ran. They document the method and need the data products, so they do not run from this folder alone:
paths starting with `work/` stand for our working folder, and tables too large for this folder (atmosphere models, response files, the image emulator that `setup.py` trains) are left out.

## The third round

`third_round/PLAN3.md` holds the plan and, below it, the choices of each test, written before its numbers were seen. It was not blind to the earlier masses.

| test | result |
|---|---|
| pulses, six observations, 5 ms to 100 s | none. 95% limits at 0.5 to 8 keV: 4.3% (0.15 to 1 s), 4.1% (1 to 100 s), 6.0% (11.4 to 150 ms). Published before: 7 to 8% |
| can one hot patch hide on a normal star? | in 0.1 to 5% of orientations at 1.81 kpc, up to 7% at 2.0, up to 18% at 2.5. Two opposite patches: 7%, 15% and 57% on average, up to 41%, 73% and 100% |
| MOS and Chandra only, 0.5 to 8 keV | 1.24 (0.94 to 1.43) at 2.5 kpc, 1.14 (0.86 to 1.40) with the distance free |
| the same, 1 to 5 keV | 1.33 (0.93 to 1.53) and 1.30 (0.92 to 1.69) |
| distance | 2.57 kpc (2.35 to 3.29) from the dust cloud and the massive neighbour, on a flat scale from 1.4 to 4 kpc |
| mass with this distance curve | 1.32 (1.08 to 1.51; 95% 0.79 to 1.76), 9.0 km, 2.40 kpc. Without the neighbour star: 1.23 |
| normal against light star | 1.4 to 1, 1 to 1.5 or 3.4 to 1, depending on the radii allowed |

As in the second round, the scripts document the method and do not run from this folder alone. `patch_pulse.py` predicts the blinking, `evidence.py` computes the evidences, `spectra_without_pn.py` holds the camera errors.

## Running the full fits

1. Get the raw data (ODF) of observations 0405680201, 0694030101, 0722090101 and 0722190201 from the [XMM-Newton Science Archive](https://nxsa.esac.esa.int/) and unpack each into `odf/<number>/`.
2. `bash extract_xmm.sh` (SAS 22.1.0). The commands and numbers are the ones we used; we ran them one spectrum at a time, not as this one script.
3. `python fit_mass.py tables` once (needs XSPEC; writes a 400 MB file), then `python fit_mass.py fit`, `python fit_rivals.py` and `python fit_xspec.py 2022`.

The four steps, `rivals.csv`, the distances and sets C and D come from an earlier code of ours that does the same sums from tables of counts and takes the dust from the images with their errors. It is not in this folder;
`fit_mass.py`, `fit_rivals.py` and `fit_xspec.py` do the same jobs in a form that can be read and run. The Chandra spectrum in "with 2014 and Chandra" is not read by `fit_mass.py`.
No raw data are included. They are public at the XMM-Newton, [Chandra](https://cxc.harvard.edu/cda/) (9139, 11234, 22423, 22968, 23146), Suzaku (401099010) and Swift archives.
