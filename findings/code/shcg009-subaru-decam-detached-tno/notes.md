# SHCG009: detailed checks

## Who found what
- COIAS volunteers measured H482707 (6 January 2019, 5 positions) and H263040 (8 March 2019, 4 positions). Both are in the MPC's Isolated Tracklet File.
- dkbk (github.com/dkbk/misc_coias, TNO_observations_to_ITF.txt, public since 30 June 2026) joined the two and added one place on 12 December 2018, three on 4 January and two on 8 January 2019. The list gives no orbit. We measured those images again ourselves, and one more of 8 January (visit 161862).
- New here: the detections of 2020 and 2022, and the orbit.

## January and February 2020, Subaru
- Five images on five nights. The orbit came from 2018 and 2019 only. The place was known to 5–7″ along one line.
- A first version of the search was dropped before the place was read: it found 3% of simulated objects, because light of galaxies and stars got past its mask. The second version was tuned on one half of each detector, checked on the other half, and locked.
- Simulated objects of the expected brightness: 333 of 400 found. Random places: 1 of 2,000 reaches S/N 5, none is as strong as the object.
- The single test: joint S/N 7.9, 1.12 times the expected flux.
- Nights: 1 January i 6.1; 19 January z, covered by a bright star; 22 January g 4.3; 28 January Y 1.6; 25 February r 5.3. Only 1 January and 25 February are used.
- After the test: without the i, r or g image the joint S/N is 6.6, 6.5 or 6.8, at a place at most 1.4″ away.

## March 2022, DECam
- Nine detector images on five nights, filters N540 and N708 (Merian survey). The orbit used 2018 to 2020. The place was known to 0.4″.
- Zero points come from Subaru stars on each detector. The one in the N540 headers is 0.7 mag off them.
- Simulated objects of the expected brightness: 108 of 400 found (the plan asked for 25%); at 1.12 times the brightness, 198 of 400. Random places: none of 2,000 reaches S/N 5.
- The single test: joint S/N 7.2, 1.57 times the expected flux.
- Nights, at each night's own best place: 4 March N540 3.5; 5 March N540 3.9; 8 March N708, covered by a bright star; 9 March N708 2.6; 10 March N708 5.0, from two images that give 3.2 and 3.9 alone. Only 10 March is used.
- After the test: leaving out any one night keeps S/N 5.3 to 7.2 on the same best orbit. N540 alone gives 4.7, N708 alone 5.5. At each night's place the other nights show nothing (S/N at most 1.4).

## Positions
- Subaru images of the survey release are on its own astrometric solution, which agrees with 583 Gaia DR3 stars to 0.01″ in the median (0.015″ scatter). The raw image of 25 February 2020 was fitted to 40 Gaia stars (0.023″ rms). The DECam images were shifted to Gaia by 109 and 118 stars (0.05″).
- The errors of the volunteers' positions are not given in the file. We took 0.18″.
- The fit uses the Sun and the giant planets. chi2 39.6 for 28 degrees of freedom (chance 0.07). RMS per axis: 0.08″ for the new positions, 0.15″ for all.
- Each season predicted from the others: 2020 missed by 0.5″ and 1.8″ where 0.5″ and 1.9″ were expected (chance 0.13); 2022 by 0.6″ where 0.4″ was expected (chance 0.11).
- Second program: Find_Orb on the same 17 positions gives barycentric a 61.35 au, e 0.406, q 36.44 au.
- The ADES file leaves out 12 December 2018. That night has one position, and the arc also ends with one; the MPC rejects such links without a fit. The position lies 0.15″ from the orbit.
- Also left out: one exposure of 4 January 2019 (S/N 4.3), and our own measurements of the nine exposures that the volunteers reported. Shallow images of 15 November 2018 (joint S/N 5.5, but 11% of random places do as well) and 15 March 2019 (joint S/N 4.6) prove nothing and are not used.

## Brightness
- g from three images (6 January 2019), r from three (8 March 2019), i from six (December 2018 and January 2019), on the survey's AB scale.
- H_r = r − 5 log10(86.16 × 85.25), without phase correction. Sizes use H_V = H_r + 0.25 and the usual 1329 km relation.

## Dynamical class
Each test orbit was integrated for 10 Myr with the Sun and the four giant planets (symplectic Wisdom-Holman map, 120-day step, elements saved every
1,000 years, planet positions from JPL Horizons). The inner planets are added to the Sun, in mass and in motion. Pluto was run as a control and stays in
the 3:2 resonance with an amplitude of 82°. An object counts as resonant in a 500,000-year window if the resonance angle leaves a gap of at least 30° and
never goes round the circle. Resonances up to 12th order were tried. Classes follow Gladman et al. (2008): scattering if a changes by more than 1.5 au in
10 Myr, detached if e is above 0.24, classical otherwise. dynamics.csv has one row per test orbit: the fit, and 40 orbits drawn from its full covariance.

- a changes by 0.3 to 0.9 au in 10 Myr (median 0.5).
- The 3:1 resonance lies near 62.6 au, 1.2 au outside the orbit. Its angle does not librate in any window of any test orbit.
- 10 Myr says nothing about the age of the Solar System: with q near 36.4 au the orbit may scatter later.

## Known objects
MPCORB and the Isolated Tracklet File were compared on local copies, SkyDex on a local copy of 1 January 2027, 14:42 UTC; comments under SkyDex records were not searched. MPChecker and SkyBoT were asked for predicted places within 5′. As a control, both found 2017 BG237 on 10 March 2022.
