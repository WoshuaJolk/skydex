# Third round, fixed 27 December 2026, 09:16 UTC, before any of these tests was run
Known before: all numbers of rounds 1 and 2 (1.42 at one fixed set-up; 1.26, 68% 1.01-1.50, with everything free; 1.38 at 2.5 kpc; 0.90/0.63 in the 2022 recipe with only the pn response repaired). So nothing here is blind to earlier masses.
Searched first (09:15 UTC): no newer pointed X-ray observation holds the star. XMM's 2023 plane survey and the 2025 NuSTAR pointing pass 22-26' away. ESA has published no newer pn redistribution file than EPN_REDIST_0013.

Question: can archive data tell a light star (0.77 Suns) from a normal one? The open points are the surface, our energy cut, the disputed camera, and the distance.

## Test A. Surface: can a hot spot hide?
A star of 1.4 Suns and 12 km needs, at 1.8-2.5 kpc, a hotter patch on a cooler carbon surface. A patch that turns must pulse.
1. Own search for pulses, 5 ms (or the shortest the data allow) to 100 s, in XMM pn 2014 (small window), pn timing 2012, Chandra 2010 and NICER 2018 if usable, in energy bands fixed beforehand: 0.5-8, 1-2, 2-5 keV. Detection only below 1e-4 chance after all trials AND seen in a second data set. Otherwise 95% upper limits per band and period range, checked by injecting fake pulses.
2. Predicted pulse per band for the best patch models at 1.81, 2.0 and 2.5 kpc: light bending, redshift, carbon-atmosphere beaming, one patch and two opposite patches, all viewing angles.
3. Number: share of random orientations in which the patch hides below OUR limit. Call "a hot patch is unlikely" if below 10%, "cannot be excluded" if above 10%.

## Test B. No cut of ours, no disputed camera
Same uniform-carbon fit with (B1) MOS only, (B2) MOS + Chandra 2010, (B3) B2 + pn doubles, each over 0.5-8 keV (the widest range used by the 2022 paper that the camera supports) and over 1-5 keV. Dust from the images. Camera errors at full published size, never shrunk by the fit. Both atmospheres. At 2.5 kpc and with free distance.
Number: median, 68%, 95%, and best-fit likelihood of 1.4 over 0.77 Suns. "Robust" if B2 full range and 1-5 keV agree within 0.15 Suns and with the 1.26 / 1.38 of round 2 within 0.2; if the full range pulls the mass below 1.0, our cut was doing the work and we say so in the first lines.
Coverage with fakes of 0.77 and 1.4 Suns.

## Test C. Distance
1. Odds that the O star 25" away is a chance neighbour, with every ingredient written out (O star counts, area, distance range, direction of motion), as a full posterior: same place (2.50 +0.14 -0.12 kpc) or not.
2. An upper limit: X-ray column of star and remnant against dust in front of stars beyond 2 kpc; clouds seen in CO beyond 2 kpc that do not absorb the remnant.
3. One combined distance curve for the mass fit, and variants that leave out each ingredient in turn.

## Test D. The verdict
Bayes factor of "normal" (mass drawn from measured neutron stars, 1.17-2.0) against "light" (0.6-1.0) with the radius either (i) as nuclear physics and NICER give it, (ii) small, as a quark star, or (iii) free 6-16 km. Surfaces: uniform carbon; carbon with a hot patch, multiplied by the share of orientations allowed by Test A. Distance: combined curve of Test C, also 1.81 and 2.50 kpc fixed.
Words fixed now: above 10 to 1 "favours", above 100 to 1 "decisive", between 1:10 and 10:1 "the data cannot tell". Reported whatever it is, with the choice that moves it most.

---

# Test A (pulse), rules fixed before any pulse search. Written 27 Dec 2026, time stamp in the last line.
Seen before writing: event counts per circle and band, exposure, light curve of the 2012 data in 200 s steps, NICER rates, the published limits (7.3-8.3%), the two-temperature fits of round 2. No periodogram of any kind.

## Data
| set | events | circle / strip | background | time step | shortest period used |
|---|---|---|---|---|---|
| pn14: 0722190201 pn small window, 24-25 Feb 2014, 128 ks | FLAG 0, PATTERN<=4, quiet times (flare curve <=0.10) | 30" circle at X,Y 24774,24216 | 50" circle at 25774,27516 | 5.67 ms | 11.4 ms |
| pn12: 0673930101 pn timing, 2 Mar 2012, 22 ks | FLAG 0, PATTERN<=4 | RAWX 38 +- 3 (up to +-5 if S2/N is better) | RAWX 4-13, 54-61 | 0.03 ms | 5 ms |
| cc10: Chandra 11234 S3, 18 May 2010, 40 ks | level 2 | strip around the peak of sky_1d chosen by S2/N in counts | 25-60 pixels off | 2.85 ms | 5.7 ms |
| pn07, pn13a, pn13b: full frame 0405680201, 0694030101, 0722090101 | as pn14, flare limits 0.60, 0.40, 0.40 | 30" circles of specjobs1/2.txt | 90" circles there | 73.4 ms | 150 ms |
The full-frame sets are my addition to PLAN3 (fixed now), only for periods above 0.15 s.
NICER (52 ks, 2' off): star about 0.02 of 0.093 counts/s at 0.9-1.1 keV, i.e. S2/N of a few thousand against 51000 in pn14: hopeless for a limit. It will only be used to test a candidate, if one appears. MOS timing 2012: not used.

## Bands, periods, steps
Bands 0.5-8, 1-2, 2-5 keV. Ranges: A 5-11.4 ms, B 11.4-150 ms, C 0.15-1 s, D 1-100 s.
Times to the barycentre: SAS barycen (XMM), CIAO axbary (Chandra), star at 263.01421 -34.75461; own astropy check for one set.
Statistic Z^2 with one harmonic (2|sum exp(i 2 pi f t)|^2/N) by FFT of the binned list (bin <=1 ms, or 0.5 ms for A), zero-padded to at least twice the span, so steps are at most 1/(2T).
No derivative: over 128 ks a drift below one step needs |fdot| < 6e-11 Hz/s; only Crab-like stars break that. No orbit is expected.

## Detection
Chance after all trials (independent frequencies x 1.5 for the oversampling x 3 bands x number of sets) below 1e-4, AND at the same period (allowing |fdot|<=1e-11 between epochs) chance below 1e-2 after the trials of that window in a second set. Known instrument frequencies (frame rate and its harmonics, 1/dither periods 707 and 1000 s) are excluded.

## Limits
Pulsed fraction = (max-min)/(max+min) of the star's light = semi-amplitude of a sine, after background: a_star = a_all * N/(N-B). Corrected for the smearing by the time step and mean loss between trial steps.
95% limit per set, band, range: the amplitude which gives a power above the largest seen one in 95% of cases, for the worst (highest) frequency of the range.
Main combined limit: the amplitude at which the chance that ALL sets stay below their own largest powers is 5% (steady pulsed fraction; no link of phase or frequency between years).
Second limit, "stacked": summed power at the same frequency in all sets; needs |fdot| below about 1e-13 Hz/s, as known central compact objects have. Reported beside the main one, not instead of it.
Check: false pulses put into the real lists by redrawing each photon's phase within its cycle, then the frame step; at the limit at least 95% (+-3%) must exceed the threshold, otherwise the limit is raised until they do.

## Prediction
Schwarzschild bending exact (integral), no Doppler or delay (slow star). Hot patch round, one or two opposite and equal; rest of the star at the cooler temperature. Hot and cool light per band from the fitted two-temperature models of global/normal.json with the star's own N_H and the pn14 response.
For every orientation the patch radius is set so that the phase-averaged hot light equals the fitted one; orientations that need more than a hemisphere per patch (one patch) or more than the whole star (two) cannot make the spectrum and count as "not possible", i.e. not hidden; the share with those left out of the count is given too.
Beaming: carbon, digitised from Suleimanov et al. 2017 (Figs 3, 5); brackets: isotropic, and the carbon curve squared.
Light scattered by dust into the circle arrives hours late and is unpulsed: the prediction is lowered by its share.
Hidden = first AND second harmonic below the limit in all three bands. Main limit: the largest of ranges B, C, D for each band; range A given separately; published 8% (0.5-8 keV only) beside it.
Orientations: spin axis and patch axis both random (uniform in cosine), 60 x 60 grid or finer.
Main number: share hidden, carbatm, 1.81, 2.0, 2.5 kpc, one patch and two. PLAN3 words: below 10% "a hot patch is unlikely", above 10% "cannot be excluded".
Range: patch from normal.json and from other fits with -2lnP within 6, beaming brackets, 1.2-1.6 Suns, 11-13 km, nsx.
Sun Dec 27 09:20:28 UTC 2026

## Change 1 (09:27 UTC, after the first search run, kept as search_v1.*)
The first run showed large powers at 4.517-4.527 Hz in the three full-frame sets and 47.410 Hz in pn14. Both are my own time bins beating with the camera frames: 4 x 13.6305 Hz - 1/(0.02 s) = 4.52 Hz; 400 Hz - 2 x 176.31 Hz = 47.38 Hz. (The three full-frame values also differ from each other, as frame beats must and a star's pulse must not.)
Bins are now exact fractions of the frame (frame/2, frame/4, 2.85 ms/3), which puts all frame harmonics at zero. Nothing else changed.

## Notes added afterwards (nothing in the rules changed)
- XMM times: the camera's own frame time (TIME_RAW) was used where present, not the time SAS randomises within the frame. Chandra strip: sky_1d 4096.2 +- 3 (the image of the star is double there, 3.3 pixels apart).
- Range B limits had to be raised by 3-6% after the false-pulse check, as foreseen.
- Known tests added: Kes 79 pulsar (kestest.py), 1.01 s candidate of 2010 (hgcheck.py), repeat of the 2017 geometry number (sulei.py), direct sum over the surface (brute.py), barycentre (barycheck.py).
- "Other fits with -2lnP within 6" turned out to be a long ridge (scan.jsonl); the report gives the ridge, not only the best patch.

---

# DECISION, written 2026-12-27 09:19:45 UTC, before any mass of this test
Not blind: I know the round 1-2 masses (1.42; 1.26; 1.38; 0.90/0.63) and second_analysis' variants, e.g. MOS alone about 1.4 and "0.5-8 keV everywhere" 1.33 with pn in. I have fitted nothing of B1-B3.
Everything not named here is as in final/DECISION.md (14 parameters, image likelihood / 3.5, DECaPS 6' star curve, dust tied to the images, both atmospheres, bins of >=30 counts and >=1/3 resolution).

## Data
| set | spectra | circle |
|---|---|---|
| B1 | MOS1 and MOS2 of 0405680201, 0694030101; MOS2 of 0722090101 (MOS1's chip was dead) | 20" (tag r20) |
| B2 | B1 + Chandra ACIS-S3 11234 (2010, continuous clocking), red/chandra/spec/acis_a | strip +-2.5", background strips 12-42" both sides |
| B3 | B2 + pn DOUBLE events only of 0405680201, 0694030101, 0722090101 (camera_test/sp/*_pn_d20) | 20" |
- pn doubles: the star's rows are 117, 150, 122. Row 150: response as delivered (lamp_test: doubles clean above row 135). Rows 117 and 122: 10.4% of events lose 75 eV on average (lamp_test, doubles, rows 103-132). 2014 doubles are NOT used: lamp_test finds a 9.5% wing in small-window doubles whatever the row, and the 2014 mismatch is unexplained.
- Energy: 0.5-8 keV in every camera, and 1-5 keV. No calibration document that I read rules a part of 0.5-8 out: CAL-TN-0018 (2025) gives its errors for the whole band, the CXC Calibration Status Report quotes 5% for 0.5-7.0 keV, the CC-mode caveat page gives no lower limit (it does say its example source is background-dominated below 1 and above 6 keV; my background is subtracted with its own 4% error), and the CC memo (ccmode_final_doc03) finds CC and timed exposures equal to 2% in flux. CAL-TN-0018 warns about the redistribution of BOTH EPICs below 2 keV without a number.
## Calibration errors (1 sigma, fixed: the inflation number of round 2 is held at 1, so the fit cannot shrink them)
| | MOS1, MOS2 (each its own) | Chandra | pn doubles | source |
|---|---|---|---|---|
| level | 3% own + 10% common to XMM | 5.4% own (5% and 2% CC against timed) | 2% own + the same 10% | CAL-TN-0018 Table 1; Chandra Calibration Status Report; CC memo |
| smooth shape at 0.5, 0.75, 1.0 / 1.25 / 1.6-5 / 8 keV | 10 / 5 / 3 / 10% | 10 / 5 / 5 / 10% (1.0 keV: 10%) | as MOS | +-10% for O and Ne lines at 0.57-1.02 keV: Plucinsky et al. 2017; +-3% relative area: CAL-TN-0018; 5%: Chandra report; 8 keV: +-10% absolute area |
| common tilt, XMM only | 5% per factor e (= 10% from 1 to 8 keV) | none | as MOS | so that the published +-10% absolute error can also be a slope |
| energy scale | 10 eV | 0.5% of the energy | 12.5 eV | CAL-TN-0018; CC memo (<0.5%), report 0.3% |
| light in the circle | 2% | in the level | 2% | CAL-TN-0018 |
| background | 4% of each spectrum | 4% | 4% | mine, as round 2 |
| extra pn errors | - | - | 20/17.5/10/5% below .7/.95/1.2/1.5 keV | camera_test |
The published numbers are "maximum errors"; I take them as 1 sigma, which is generous on purpose.
Known limit: the MOS effective area of SAS 22 contains ESA's empirical MOS-to-pn correction (arfgen applyxcaladjustment=yes), so "MOS only" is not wholly free of pn. Variant x: MOS areas made again without that correction (and without the NuSTAR one, applyabsfluxcorr=no).
## Priors
T 1-3.6 MK, N_H 0.5-4e22, R 6-20 km flat; distance 2.50 +0.14 -0.12 (b) and flat 1.4-4 kpc x lnL_D.txt (a). Mass flat from 0.6 to 2.8 Suns (as round 2, so that numbers compare); chains are run from 0.3 and the 0.6 floor applied by cutting, both are given.
## Numbers and rule
- For every run: median, 68%, 95%; best chi-square / degrees of freedom; L(1.4)/L(0.77) from the penalised profile (all else free). "Both" = equal mixture of the atmospheres.
- PLAN3 rule, applied to "both" medians, at each distance setting separately: ROBUST if |B2 full - B2 1-5| <= 0.15 AND both are within 0.2 of round 2 (1.38 at 2.5 kpc, 1.26 free distance). Robust overall only if both distances pass. If B2 full is below 1.0 at either distance: "our cut was doing the work", first line.
- "favours" above 8:1, "excludes" above 90:1 (round 2).
- Per data set: the same ratio with only MOS1, only MOS2, only Chandra, only pn doubles in the likelihood (with images), 2.5 kpc, both ranges.
- Coverage: B2 full at 2.5 kpc, fakes of 0.77/10.4 and 1.4/12 at 2.5 kpc, >= 10 each, carbatm (nsx if time allows); neighbour's distance drawn anew.
- MOS lamp: MOS1 and MOS2 lamp spectra (CalClosed) against their responses, same wing model as for pn; B1 and B2 then repeated with the largest wing the lamp allows.
## Checks that must pass before masses
Loss curves: emulator against direct calculation, 0.5-8 keV, < 1% rms. New strip formula for Chandra against a direct sum over the halo. Atmosphere tables against XSPEC at 0.5-8 keV, < 2%. Folding of the acis spectrum against XSPEC < 0.5%.
Nothing here is changed after seeing masses; repairs are noted below with their time.

## Notes
- (09:24, before any mass) Checks: strip formula = direct sum to 4 digits; folding against XSPEC 1.0000 (acis, MOS2, pn doubles; only the first acis bin differs by its edge); atmosphere tables against XSPEC at 59 random stars, 0.45-8.5 keV: rms 0.002-0.003 (carbatm, max 0.02), 0.0002-0.0008 (nsx). Dust loss: round 2's energy nodes were too coarse below 0.9 keV (loss wrong by 8-11% at 0.6-0.65 keV, 4% at 0.78, 1% at 0.92 keV; nothing above 1 keV); repaired here with 28 nodes: error now 1.8% at 0.5 keV, below 0.8% at 0.6-0.8, below 0.1% above 0.9 keV. This also touched round 2's 0.7-5 keV and 0.4-8 keV runs, not its main runs.
- (09:44, after the first chain of every B1-B3 run) Seen: B2 "both" medians 1.23 / 1.31 (2.5 kpc, full / 1-5) and 1.146 / 1.297 (free distance): the free-distance difference is 0.151 against the limit 0.15, a miss by less than the chains' own wobble (about 0.02-0.05). Three more chains of all eight B2 runs were already queued (09:33, when the first carbatm pair had shown 1.19 / 1.37); the rule will be read from all four chains pooled, whatever they give, and the first reading is reported too.
- Variants queued before any of their results: x (MOS areas without ESA's corrections), w5 / wm (5% wing added / 4% taken out of both MOS responses; MOS2's lamp gives -3 to -4%), c50 / c10 (calibration errors halved / a tenth), all B2 at 2.5 kpc.
- (10:20) 12 fakes per star with carbatm done (as decided); queued for precision: 12 per star with nsx and 15 more per star with carbatm, all reported.
- (10:42) Added for information after seeing that the free-distance pair misses the 0.15 limit: B2 at 0.5-5 and 1-8 keV, to see which end pulls.

---

# DECISION, Test C distance. Written 27 Dec 2026, about 09:25 UTC (clock times in this file corrected afterwards from the shell log), before any combined curve was computed
Not blind: I have read all round 1 and 2 reports (wall 1.96, O star 2.50, glow 1.8-2.1). Seen so far of this test: scripts/pairs.py only (how often OB stars have an O star beside them).
Grid D = 1.40-4.00 kpc, step 0.02. Every percentile uses a flat prior in D on that grid (a prior, not data).

## 1. Cloud, L_cloud(D)
L = Pb(D) + (1-Pb(D)) exp(-x); Pb = normal cdf((D-m)/s). Contact with the wall counts as behind. Average over
m,s = 1.96,0.082 (NW field; weight 0.45), 2.01,0.080 (all dense cloud; 0.25), 1.83,0.105 (darkest half; 0.30) and x = 2 (0.35), 5.4 (0.45), 10 (0.20). From cloud_test section 4 (dlim.py). The weights are my judgement.
Upper side: flat unless section 3 finds something inside 4 kpc.

## 2. O star, L_O(D), all per kpc and per pc2 at the star's place
- Nothing in common: rho = p/(pi 0.29^2) per pc2 and per kpc, p = chance of an O star inside the circle per kpc of depth near 2.5 kpc. Main p = 0.6e-4 per kpc (ALS II, mean of 3 and 2 deg: 0.4 and 0.8e-4).
- Noticed afterwards: rho is multiplied by F = 3 (range 1-10): other neighbours, separations or star types would also have caught the eye.
- Neighbour (same star-forming place): f_b = 0.003 (range 0.001-0.01), the share of O8-B3 stars at 0.8-4 kpc in ALS II with another O star inside 0.29 pc: 1 of 254 counted, 9 of 254 inside 1 pc x (0.29)^2 = 0.3%. Same catalogue as p, so missing stars nearly cancel.
- Former companion: f_a = 0.125 (unbound companions above 5 Suns, Kochanek 2021, arXiv 2107.13559) x share of these above 22 Suns (own Monte Carlo) x 0.3 (it must have been a triple, since the O star has a companion now; Kochanek: unbound triples below 11.4-18.9%). Place density
  = integral over age t (flat in log, 2.4-9 kyr) of g(v_star + offset/t)/t^2, g = 2-D normal per axis, half sigma 265 km/s, half 100 km/s (assumed kicks).
- O star distance: 90% split normal 2.50 +0.14 -0.12, 10% normal 2.50 +- 0.30 (orbit solution poor). The pair has the same D.
- L_O(D) = F rho + [f_b/(pi 0.29^2) + f_a place density] N(2.50 | D).

## 2b. Motion (separate variant, not in the main curve: unpublished candidate)
pm (-17.6,+19.8) +- (6.4,6.2) mas/yr. No link: integral of g(v) N(pm | v/4.74D + rotation (-0.3,-1.8)). Former companion: same integral over t with pm fixed by offset/t + star's motion (1.65,-3.27).

## 3. Upper limit: tests
(a) X-ray columns of the remnant regions against CO of -110..-60 km/s (3-kpc arm, 5.2-6.1 kpc); (b) growth of dust (cl_dc) 2.5 to 4 kpc against N_H, version with normal gas-to-dust ratio; (c) size: radius 0.25 deg D against other TeV shells. (a) and (b) enter main only if they move ln L by more than 0.5 inside 4 kpc. (c) is a variant only, because it leans on a selected sample.
The star's own X-ray column is NOT used: it is in the mass fit already.

## 4. Glow, L_glow(D)
Histogram of D in global/chains/c_flat_img.npz (images only, flat prior), smoothed 0.06 kpc, floor = value where the chain has under 5 counts. It leans on images that the mass fit uses.

## 5. Files
main = cloud x O star x glow. noOstar, noCloud, noGlow leave one out. **for_massfit = cloud x O star, no glow, no motion.** Extra: with_motion, for_massfit_noOstar.
## 6. Breakers
f_b, p, F at range ends; O star at 2.43; cloud = darkest half or x = 2 only; absorption_map curve; glow undivided or spread twice; extra weight (30%) for contact with the wall (Maxted, Liu say associated); prior D^2; size prior; motion.
Posterior of "same place" = integral of the linked part of L over the whole, flat prior in D, with the cloud (and with/without glow).

## Addendum about 09:25 UTC, AFTER a first run of all curves (deviation)
The O star moves at about 30 km/s against its surroundings. scripts/pairs2.py: in ALS II O stars faster than 20 km/s have 0.10 massive neighbours each inside 3 pc, slow ones 3.4 (10 pc: 1.8 against 10.0). A fast star is therefore a much less likely "neighbour".
I had not thought of this before. New factor k = 0.1 on f_b (range 0.02-1; 1 = as first fixed). It LOWERS the weight of the O star. It becomes main; the first version stays on file as *_asfirstfixed.
Further changes, about 09:27 UTC, also after the first run, before the second:
- Former companion: f_a x 0.3 more, because breaking up a triple releases the O star at 8-14 km/s against 30 observed (ostar report, overlooked in the first version).
- Independent count (ocount.py): 3.5e-4 per kpc for hot stars as bright in K as ours, 6 x the ALS number. Same colour class for the pair fraction (pairs3.py): f_b 0.004-0.008. Ratio f_b/p = 11-23 against 50 in ALS. Main keeps f_b = 0.003, p = 0.6e-4, F = 3, i.e. an effective ratio of 17; the colour class enters the range.
- Speed test repeated with the colour class (pairs4.py): k = 0-0.3, only 2 fast stars. k stays 0.1.
- Section 3: (a) disfavours only distances beyond the 3-kpc arm (5-6 kpc); (b) has opposite signs in different dust maps. Neither enters main. No upper limit inside 4 kpc.

---

# DECISION of Test D, written 2026-12-27 09:22:46 UTC, before any evidence was computed
Not blind: I have read the results of rounds 1 and 2 (among them normal.json: best fits of 1.4-Sun stars with and without patches). Follows PLAN3.md, Test D.

## Likelihood
As final run "a": 8 spectra (2007-2013, 20" circle, 1-5 keV, repaired pn responses with extra pn errors), image emulator chi-square / 3.5, camera errors marginalised with the ln det term.
The error matrix is frozen once, at the best uniform carbatm star (flat distance, free mass), and is the same for every hypothesis, atmosphere, distance and fake of the star itself. The spectra and images are used, no distance curve: Z(D) holds only what images and spectra say at that distance.
## Priors common to all hypotheses
N_H flat 0.5-4e22; eight dust numbers as published; ln(camera inflation) = 0 +- 0.5 ("free") or 0 ("fixed at 1").
Mass and radius are independent apart from the families below; radius at each mass renormalised to R > 2.9 GM/c2 (sound speed below light) and 6-16 km.
## Mass
- normal: birth-mass function of You et al. (arXiv:2412.05524, eq. 20-21, Ext. Data Table 4, column ANA: turn-on 1.10, width 0.24, slope 6.47), cut to 1.17-2.0 Suns. Reason: this star is 2-6 kyr old and never gained mass. Median near 1.4.
  Variants by reweighting: two-Gaussian distribution of millisecond pulsars (Antoniadis et al., arXiv:1605.01665: 1.393+-0.064, 1.807+-0.178, second share 0.425); flat 1.17-2.0.
- light: flat 0.6-1.0 Suns.
## Radius families
- (i) nuclear: normal 12.2 +- 0.8 km at every mass 1.17-2.0; light 12.1 +- 0.85 km at 0.6-1.0. R(1.4) = 12.26 +0.80 -0.91 km (95%) in Koehn et al. (arXiv:2402.04172); I keep the wider 0.8 as 1 sigma as in round 2.
  Matching value for light stars from my own structure calculation (tov.py) with the published fits of Read et al. (arXiv:0812.2163): for the seven with largest mass above 1.95 Suns and R(1.4) 10.5-13.9 km, R(0.6-1.0) - R(1.4) = -0.05 to -0.10 km, scatter 0.11-0.26.
- (ii) small, light only: R = R77 (M/0.77)^(1/3), R77 flat 8.6-10.2 km. Bag model with B = 57.3-70 MeV/fm3 (values of Horvath et al., arXiv:2303.10264) gives 9.3-8.7 km at 0.77 Suns (tov.py); quark-star fits to pulsars give R(1.4) = 11.3-11.9 km (arXiv:2506.22781), which the same scaling turns into 9.6-10.1 km. The 10.4 km published for this star itself is not used.
- (iii) flat 6-16 km, both.
Pairs reported: normal(i)/light(i), normal(i)/light(ii), normal(iii)/light(iii).
## Surfaces (all three for normal AND light)
- U: one temperature, log-flat 1-4 MK, carbon.
- S: carbon, patch T_hot log-flat 1-4 MK on a share f of the surface, log-flat 0.001-0.5; rest T_cool log-flat 1 MK-T_hot (tables end at 1 MK; colder parts are invisible above 1 keV behind this gas).
- H: hydrogen at T_H log-flat 1-4 MK on a share f log-flat 0.001-1, carbon at T_C log-flat 1-4 MK on the rest.
- Beaming is ignored (surface-averaged spectra, as in round 2).
- Pulse penalty: S and H are multiplied by the posterior mean of share(p) from ../pulse/share.csv, p = share of 1-5 keV pn counts from the patch (S: hot part; H: the part covering less than half the surface). U gets none.
- Total over surfaces: plain mean of Z(U), Z(S)*share, Z(H)*share.
## Atmospheres
carbatm and nsx for carbon, nsx hydrogen for H. Each alone, and the mean of the two Z ("both").
## Distances
1.6, 1.81, 2.0, 2.2, 2.35, 2.5, 2.7, 2.9, 3.2, 3.6 kpc. ln Z(D) interpolated with a cubic. Total = integral of Z(D) x distance curve, normalised over 1.6-3.6 kpc; also fixed 1.81, 2.0, 2.5.
Main number: total over surfaces, family (i), both atmospheres, inflation free, combined curve. It is given together with (ii) and (iii).
## Method
Tempered sequential Monte Carlo; all temperature levels are combined (multistate reweighting) to get Z of the sub-families; inflation fixed at 1 from the same samples (exact one-dimensional integral over the inflation). Two independent runs per case give the error.
Checks: a Gaussian with known Z in the same number of dimensions; importance sampling with a fitted mixture for at least one real case. If the two runs differ by more than 0.5 in ln Z where the case matters for a total, it is rerun with more points.
## Words (PLAN3)
above 10 to 1 "favours", above 100 to 1 "decisive", between 1:10 and 10:1 "the data cannot tell".
## Fakes
At 2.5 kpc: at least 5 of a light uniform star (0.77 Suns, 10.4 km, and if time allows 9.3 km) and 5 of a normal star (1.4 Suns, 12 km) with a hot patch, noise as in final/sims.py; Bayes factor at fixed 2.5 kpc, carbatm.
Nothing here will be changed after seeing evidences; repairs are noted below with time.

## Notes
- (09:36 UTC, before the grid was complete; the first evidences at 2.5 kpc from the method tests had been seen: ln Z within 1-3 of each other) Method: importance sampling with a fitted mixture (gis.py) turned out 10 times more precise than the tempered runs (0.01-0.1 against 0.3-0.5 in ln Z), agrees with them, and becomes the main method; the tempered run stays as its start and as the second method. No prior changed.
- Atmosphere tables: carbatm within 0.2% (median) of XSPEC, 2% at 1.0-1.2 MK; wrong by up to a factor 3 only in the corner of gravity above 10^14.86 (R < 7.2 km at 1.5-1.65 Suns), 3 of 150 random points. Below gravity 10^13.7 (light stars above 13-16 km) the spectrum of 10^13.7 is used with the right redshift and area.
- Fake patchy star: patch fixed to 10% of the surface, both temperatures fitted to the real spectra.
- Pulse share: for each posterior draw, from patch area and light share, one patch, carbon beaming, column hidden_main of ../pulse/share.csv. If a patch is darker than its area share the same excess is used.
- (10:06-11:10 UTC, after seeing the first pass) Second independent pass of all S and H cases with 5000 draws, because at 1.6-2.2 kpc the hidden share rests on few draws; 4.0 kpc added for information. For the fakes the pulse share is 1.
