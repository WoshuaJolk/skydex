# What was done differently from PLAN.md

PLAN.md was written at 03:01 UTC on 25 December 2026, before any mass was fitted. It asked whether the star stays light with a new distance and
with the 2014 observation. The answer to that question, done as planned, is yes: 0.68 Suns with the new distance. The result of this entry
came from the plan's own checks (section 6 of the plan: circle size, scattering off, one camera at a time), so it was not the question we started with.
All masses are in Suns: median, then the 68% range. "2022 dust" is one sheet at 88% of the way, scattering as strongly as the full absorbing column.
"Image dust" is dust laid out so that it fits the star's own X-ray images.

## The planned items and their results

| planned | done | result |
|---|---|---|
| Set A, reproduction (must pass) | yes | passes: 0.69 (0.55 to 0.87), 9.7 km; published 0.77 (0.60 to 0.97), 10.4 km. Suzaku was not needed |
| Set B, parallax 0.399 +- 0.020 mas | yes | 0.68 (0.55 to 0.90). The new distance alone changes nothing |
| Set C, 2014 alone, as planned (2022 dust, all light) | yes | 0.37 (0.34 to 0.41), but the model does not fit |
| Set D, everything, as planned | yes | 0.40 (0.37 to 0.44), but the model does not fit |
| 1. mass, radius, P(<1.0), P(<1.17) | yes | `tables/masses.csv` |
| 2. does one carbon atmosphere fit | partly | see "Quality of fit" below |
| 3. mass against distance | yes, 1.5 to 4.0 kpc | with image dust and pn above 1.2 keV, 1.17 Suns enters the 95% range at 1.63 kpc and the 68% range at 1.76 kpc (nsx: 1.73 and 1.86) |
| 4. do the years agree with 2014 | yes | with all light: no (0.37 against 0.68, and 2014 does not fit). Above 1.2 keV: yes |
| 5. rivals | yes | `rivals.csv`. One blackbody is excluded. Two blackbodies, a hot spot on a 1.4-Sun star, and nsx all fit as well as carbatm. Hydrogen on a tenth of a normal star, not in the plan, was added and fits too |
| 6. sensitivity | yes | see below |

### Sets C and D with image dust, 20 arcsec circle, calibration errors

| set | atmosphere | pn from 0.4 keV | chi-square, p | pn from 1.2 keV | chi-square, p |
|---|---|---|---|---|---|
| C, 2014 alone | carbatm | 0.41 (0.13 to 0.59) | 197/169, 0.07 | 1.45 (0.97 to 1.75) | 136/138, 0.54 |
| C, 2014 alone | nsx | 0.17 (0.12 to 0.27) | 195/169, 0.08 | 1.51 (0.95 to 1.70) | 134/138, 0.59 |
| D, everything | carbatm | 0.75 (0.60 to 0.96) | 1256/1176, 0.05 | 1.48 (1.27 to 1.61) | 1108/1100, 0.43 |
| D, everything | nsx | 0.34 (0.17 to 0.59) | 1254/1176, 0.06 | 1.45 (1.35 to 1.54) | 1107/1100, 0.43 |

With photon noise only, C reads 0.17 (243/169, p = 0.0002) from 0.4 keV and 1.69 from 1.2 keV; D reads 0.66 (1385/1176, p = 0.00002) and 1.51 (1185/1100, p = 0.04).
So the 2014 observation gives a light star only through pn light below 1.2 keV, and then the model fits badly. The second analysis, which uses 1 to 5 keV and
so keeps the pn light from 1.0 to 1.2 keV, still gets a light star from 2014 alone, 0.89 (0.72 to 1.16), and 1.15 (0.81 to 1.54) when 2014 is added to the older spectra.
**2014 pulls the mass down, and we do not know why.** It is left out of the headline number, as it was left out in 2022.

### Quality of fit
PLAN.md wanted chi-square without and with a 2% error and by simulation. Instead of a flat 2% we used calibration errors that change smoothly with energy (3%, plus an error of the energy scale).
With 2022 dust and all light, photon noise only: 2007 to 2013 fits (1064/1009, p = 0.11); 2014 alone does not (337/184, p = 5e-11); everything together does not (1540/1310, p = 0.00001; 1421/1310, p = 0.02 with calibration errors).
The p-values come from the chi-square law. The planned simulations of the quality of fit were not made.

### Sensitivity
- 40 arcsec circle: 1.40 (1.08 to 1.63) in the second analysis, against 1.42 in the 20 and 1.37 in the 50 arcsec circle.
- Dust scattering switched off, planned set-up: 0.65 (0.52 to 0.82).
- 2022 set-up, one camera type: pn only 0.61 (0.47 to 0.79), MOS only 1.22 (0.90 to 1.40). This is what led us to the cameras.
- Second analysis: pn only 1.35, MOS1 only 1.39, MOS2 only 1.42, Chandra only 1.53.
- Each year alone, with dust placed from the reddening of stars at full strength: 1.40 (2007), 1.42 (March 2013), 1.24 (October 2013).
- Background 10% higher or lower: 1.38 to 1.45 (20 arcsec) and 1.13 to 1.28 (50 arcsec), dust from the reddening of stars.
- Free cross-calibration: the level of each spectrum was free by 5% (second analysis: 4% per camera, 5% in common) in all fits except sets A to D as planned and the XSPEC fits, which held the levels fixed.

## Changes, with the reason and what they did

1. **The place of the dust. Not in the plan.** The planned checks of circle size and scattering gave masses that did not agree: 0.71 in the 50 arcsec circle and about 1.3 in the 20 arcsec circle,
   with the same 2022 dust. The size of the scattering loss decides between them, so we measured the glow around the star in the XMM-Newton and Chandra images. A sheet at 88% with the full column predicts three times
   the glow that is there. Effect in the 2022 set-up: 0.71 to 1.07.
2. **pn only above 1.2 keV. Chosen after seeing that the cameras disagree, not before.** At 0.9 to 1.1 keV pn has 1.37 +- 0.05 and MOS 0.90 +- 0.05 of the light a common model expects. Effect in the 2022 set-up: 0.71 to 1.25.
   Because the cut was chosen after seeing the data, we asked other telescopes (they side with MOS, 0.93 +0.09 -0.08), looked at 19 other absorbed sources (pn also reads high there, by 11 +- 4%; in that same test this star reads 25 +- 7% high), and ran the second analysis.
   In 40 simulated stars the same cut moved the mass by at most 0.31, against a jump of 0.54. In a harder test, 30 simulated stars of 1.4 Suns weighed with the 2022 dust, 2 reached the full step from both corrections. So chance is unlikely, not impossible.
3. **A second analysis that fixed its method before fitting a mass** (DECISION.md, 05:36 UTC). It uses 1 to 5 keV in all cameras, the 20 arcsec circle and calibration errors. Its number is the headline, 1.42 (1.14 to 1.60).
   It was not blind to everything: it was given the dust measured from the images, and it had compared the cameras before choosing the energy range.
4. **Chandra added.** Two images (2008, 2021) for the glow, five observations for the camera question. The 2010 Chandra spectrum also entered set D and one variant of the second analysis.
5. **Bins and statistic.** Set A used at least one count per bin and the W statistic, as planned. All later fits use at least 25 or 30 counts per bin, at least a third of the energy resolution, and chi-square with the variance from the model,
   because calibration errors can then be included exactly. The same 2022 set-up gives 0.69 one way and 0.71 the other. XSPEC with cstat has its best mass at 0.68.
6. **Energy range.** Planned: pn 0.4 to 10, MOS 0.2 to 10 keV. Later fits stop at 8 keV and start at 0.4 keV in both, since there is almost only background outside.
7. **Calibration errors** replaced the flat 2%. They widen the ranges and move the mass by less than 0.1: 1.40 without and 1.32 with them.
8. **The circle of the headline number** is 20 arcsec instead of 50, because the glow and the star next to it matter least there.
9. **Distance.** While we worked we found a 2026 paper that puts the remnant at about 1.8 kpc. PLAN.md covers this through mass against distance. At 1.8 kpc the mass is 1.07 (0.87 to 1.21), so the answer depends on the distance.

## What speaks against our reading
- **The glow leans to a shorter distance.** We fitted the images again with the dust placed as the reddening of stars shows it, plus one free layer close to the star. Dust positions then fix the distance. The best fit is near 1.8 to 1.9 kpc (95% about 1.6 to 2.4);
  2.5 kpc is worse by 1.5 to 2.6 sigma with standard dust grains and by 0.6 to 1.7 sigma with somewhat larger ones. Neither 1.8 nor 2.5 kpc can be ruled out. At 1.8 kpc a star of 1.4 Suns and 12 km with a carbon surface is excluded (chi-square worse by 37 to 48).
- **That dust layout scatters less** (0.55 to 0.63 of the full column) and gives somewhat lower masses at 2.5 kpc: 0.93 (0.74 to 1.17) in the 50 arcsec circle with all light, 1.30 (1.15 to 1.44) with pn above 1.2 keV, 1.24 (0.97 to 1.44) with calibration errors too. In the 20 arcsec circle: 1.32 and 1.33.
- **An ordinary star with the second atmosphere model.** 1.4 Suns and 12 km is worse than the best fit by 3.4 in chi-square with carbatm, but by 10.9 with nsx, unless the star is about 3.1 kpc away. The published star (0.77 Suns, 10.4 km) is worse by 10.7 with carbatm and by only 3.9 with nsx.
- **The telescopes do not simply split into pn against the rest.** Between 1.2 and 1.35 keV Chandra (0.93) and Suzaku (0.91) lie below both XMM-Newton cameras (1.05 and 1.03). If that is a slow drift of the calibration with energy, the comparison prefers neither pn nor MOS. The common model was fitted to MOS, so MOS lies near 1 by construction.
- The spectra alone slightly prefer less scattering than the images show (chi-square better by 4 to 13 for the 2022 dust in the 50 arcsec circle, equal within 5 in the 20 arcsec circle).
- A sheet at 88% that scatters at about 30% of the full column fits the two Chandra images well (see `reproduce_output.txt`) and gives a low mass if all pn light is kept (0.63 in the 50 and 1.02 in the 20 arcsec circle). With the XMM-Newton images added it is worse than the best layouts by about 60 in chi-square: disfavoured, not excluded.
  What is excluded is the sheet at full strength, the one behind the published mass (chi-square 4963 against 1870 to 1940 for 1818 degrees of freedom).
- With nsx, image dust and all pn light in the 50 arcsec circle the mass stays at 0.77 to 0.86.
- The spectra cannot tell a light from a normal star well: 0.8 and 1.4 Suns differ by at most 1% in any band from 1 to 5 keV. In tests with made-up spectra the second analysis read 1.48 for a true 1.40 and 1.02 for a true 0.80.

# The second round

`second_round/PLAN2.md` was written at 11:06 UTC on 25 December 2026, before any of its tests was run. In that file and in the `DECISION.md` files only paths and working names were changed afterwards.

| planned | done | result |
|---|---|---|
| 1. grating spectrometer as umpire | yes | undecided. It agrees with both cameras within about 1 sigma, and the lean changes sign with the background used |
| 2. distance from the remnant's own absorption | yes, with changes | see below |
| 3. why pn sees more | yes | a low-energy tail is missing in the public response file. It explains a quarter to a half of the star's extra light, not all of it |
| 4. one mass with everything free | yes | first run 1.12 (0.66 to 1.93, 95%); repeated with the repaired response and the distance limit: 1.26 (1.01 to 1.50) |

- **Test 2 changed after a check.** PLAN2.md notes "D > 2.0 kpc (95%)". A second look that timed the vanishing of the stars directly, without the shape of the prior, gave a cloud at 1.96 +- 0.08 kpc and allows the remnant to touch it: beyond about 1.85 kpc. The entry gives this weaker limit.
  The mass fit used the earlier distance likelihood. Reweighted with the later one the mass is 1.22 to 1.29, with a flat distance 1.17, and with the remnant touching the cloud at 1.96 kpc 1.13 (0.92 to 1.23).
- **Test 2 is not strong against 1.81 kpc.** The odds are about 30 to 1, but only 2 or 3 to 1 if the darkest half of the cloud is a nearer cloud. Our own XMM-Newton columns alone are too weak to tell.
- **The planned prior tied to 1.81 kpc** (Liu et al. 2026) was run only in the first run of test 4, before the response was repaired: 1.02 (carbatm) and 1.04 (nsx) Suns, radius 7 to 8 km. A normal star (1.4 Suns, 12 km, uniform carbon) is excluded at that distance.
- **Test 3.** The size of the tail depends on the shape assumed for it (12 to 18% for mean losses of 100 to 50 eV). It is measured at 1.49 keV and assumed to hold at 1.0 to 1.4 keV. We first wrote 14%; the check gave 8 to 12% for all events together.
- **The fits set the camera errors themselves.** They ask for 0.56 of the size we assumed. With the full size, 1.4 Suns is only 2 to 5 times better than 0.77, and 0.77 lies inside every 95% range.
- **No cut of ours:** in the 2022 set-up 0.77 is favoured over 1.4 Suns by 74 to 1, and still by 12 to 1 after the pn response is repaired (carbatm). The step to 1.3 or 1.4 also needs the camera errors and the 1 to 5 keV range.
- **The 2014 pn data** no longer lower the mass once the response is repaired: 1.43 from 1.5 keV, 1.46 from 1 keV.
- **Made-up data:** in 50 fake data sets the 68% range held the true mass 35 times (distance free) and 34 times (2.5 kpc), the 95% range 48 times. None of the 25 fakes of a 0.77-Sun star gave a ratio as large as the real star.
- **Range of light, dust stars, random start** changed one at a time move the main number between 1.21 and 1.28.

# The third round

`third_round/PLAN3.md` was written at 09:16 UTC on 27 December 2026, before any of its tests was run. Afterwards only paths, working names and one wrong clock time in the title were changed.

| planned | done | result |
|---|---|---|
| A. pulses and hidden patches | yes | no pulse. One hot patch is unlikely up to 2 kpc. Two opposite patches, and any patch at 2.5 kpc, cannot be excluded |
| B. no cut, no pn | yes | by the letter of the plan **not robust**: at 2.5 kpc the two energy ranges agree (1.24 and 1.33), with the distance free they differ by 0.153 where 0.15 was allowed. The full range does not pull the mass below 1.0 |
| C. distance | yes | no upper limit; the link with the massive star is about 50:50 |
| D. odds of normal against light | yes | within 10 to 1 either way: "the data cannot tell" |

- **Pulses.** NICER was left out: the star gives about a fifth of its counts at 1 keV. Three full-frame XMM-Newton observations were added for periods above 0.15 s. A first search showed two false signals, made by our own time bins beating with the camera frames; the bins were changed and nothing else.
  The 1.01 s candidate of Halpern & Gotthelf (2010) is absent in the longer 2014 data.
- **Patches.** The fits allow a whole range of patches, from 36% of the star at 2.1 million K to 0.3% at 4 million K. The small, hot ones hide best. If the surface shone evenly in all directions, two patches would hide in 47% of orientations at 1.81 kpc, not 2%, for the best patch.
- **Test B.** The pull to lower masses comes from 5 to 8 keV, not from soft light. In 68 made-up stars the true mass lay inside the 68% range 43 times and inside the 95% range 67 times. MOS response files contain ESA's own correction towards pn; without it 1.18 instead of 1.24.
  The lamp shows no missing tail in MOS.
- **Test C changed after a first run.** The first version gave a 90% chance that the massive star belongs to the neutron star. Two ingredients were then added: fast O stars have fewer massive neighbours, and few supernovae set such a star free. Both weaken the link.
  If the remnant touches the dust cloud, the distance is about 2.0 to 2.2 kpc; this is the strongest rival.
- **Test D.** The method was changed to importance sampling after the first evidences were seen; a second method agrees within 0.15 in ln. The share of hidden orientations was computed for 1.4 Suns and carbon, and used for light stars and hydrogen too. At 2.5 kpc none of 27 made-up stars (18 light, 9 normal) gave odds above 10 to 1 for the wrong side.
- **An error in the second round.** The loss of light by dust was 8 to 11% too small near 0.6 keV. Only fits that use light below 1 keV together with image dust were touched. Rerun with the 2022 recipe: 0.84, 1.01 and 1.16 (carbatm), 0.61, 0.73 and 1.01 (nsx) for the public response, the repaired one, and the repaired one with extra pn errors.
  Before: 1.01 and 0.75 for the repaired one, 1.16 and 0.91 with extra errors. The main numbers use 1 to 5 keV and did not change.
