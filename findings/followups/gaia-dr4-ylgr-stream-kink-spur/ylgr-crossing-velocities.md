---
parent: gaia-dr4-ylgr-stream-kink-spur
id: ylgr-crossing-velocities
title: Stars only 3 arcminutes apart in the Ylgr stream field differ in radial velocity by 43 km/s
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-27'
summary: Three nights of Sloan spectroscopy show a persistent velocity difference in a close pair. A giant candidate 2.67° off the Ylgr track matches a prediction from Gaia motions. Most forecasts farther afield fail.
images:
  cutout: findings/followups/gaia-dr4-ylgr-stream-kink-spur/assets/ylgr-crossing-velocities/motions.webp
  crosshair: false
  cutout_label: Pan-STARRS1 DR1 image via CDS. The overlay shows the fitted radial velocity of C minus A in six Sloan exposures, combined and by night. The sky image is fixed.
  figure: findings/followups/gaia-dr4-ylgr-stream-kink-spur/assets/ylgr-crossing-velocities/spectra.webp
  figure_caption: Model and measured radial velocities. Bars show catalog errors. The first three velocities were already known. Pink marks a flagged Gaia source and the northern Sloan miss.
evidence:
- label: Published pair
  value: 2.97 arcmin apart. Their radial velocities differ by 42.6 ± 7.5 km/s and their proper-motion directions by 5.76° ± 0.36°.
- label: Nearby motions
  value: 20 and 17 stars near the two motions, with 4 in an equal-sized window between them. Historical members were excluded.
- label: Gaia DR4 3545978983024102528
  value: 2.67° off the published track. The predicted radial velocity was +355 km/s and Gaia measured +358.4 ± 1.7 km/s.
- label: Northern test
  value: The only new outer Sloan candidate above the selection threshold gave +134.8 ± 4.4 km/s, far below +249 km/s predicted.
reproduce:
  command: python3 -B findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/review.py
  data_inputs: The offline audit uses the attached Gaia, Sloan, DESI and DELVE measurements and fitted models. README.md gives independent orbit checks and public archive replay commands.
  files:
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/FORECASTS.md
    label: FORECASTS.md
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/METHODS.md
    label: METHODS.md
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/README.md
    label: README.md
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/SOURCES.md
    label: SOURCES.md
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/aperture.csv
    label: aperture.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/archive.py
    label: archive.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/auxiliary.json
    label: auxiliary.json
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/benchmark.csv
    label: benchmark.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/benchmark_results.csv
    label: benchmark_results.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/blind-lock.json
    label: blind-lock.json
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/block_boot.csv
    label: block_boot.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/blue.csv
    label: blue.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/bridge.csv
    label: bridge.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/bridge.py
    label: bridge.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/bright.py
    label: bright.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/bright_rvs.csv
    label: bright_rvs.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/calibrate.py
    label: calibrate.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/calibration_stars.csv
    label: calibration_stars.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/cluster_refs.csv
    label: cluster_refs.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/colors.csv
    label: colors.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/counts.py
    label: counts.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/desi.csv
    label: desi.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/desi_candidates.csv
    label: desi_candidates.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/desi_tests.csv
    label: desi_tests.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/dynamics.py
    label: dynamics.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/empirical_shifts.csv
    label: empirical_shifts.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/encounters.py
    label: encounters.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/even.csv
    label: even.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/faintphoto.csv
    label: faintphoto.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/far_rvs.csv
    label: far_rvs.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/gaia_parameters.csv
    label: gaia_parameters.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/geometry.py
    label: geometry.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/injections.csv
    label: injections.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/integrate.cpp
    label: integrate.cpp
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/known_tracks.csv
    label: known_tracks.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/legacy.csv
    label: legacy.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/local_models.csv
    label: local_models.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/local_poisson.csv
    label: local_poisson.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/lum_candidates.csv
    label: lum_candidates.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/lum_packet.csv
    label: lum_packet.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/luminous_colors.csv
    label: luminous_colors.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/luminous_measured.csv
    label: luminous_measured.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/luminous_robust.csv
    label: luminous_robust.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/luminous_tracks.csv
    label: luminous_tracks.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/models.json
    label: models.json
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/motion.py
    label: motion.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/nearpair_counts.csv
    label: nearpair_counts.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/north.py
    label: north.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/northern.csv
    label: northern.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/odd.csv
    label: odd.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/offsets.py
    label: offsets.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/omit.csv
    label: omit.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/outer_rvs.csv
    label: outer_rvs.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/packet_models.csv
    label: packet_models.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/packet_targets.csv
    label: packet_targets.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/pair_prediction.csv
    label: pair_prediction.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/parallax_checks.csv
    label: parallax_checks.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/peripheral_test.csv
    label: peripheral_test.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/perspective.csv
    label: perspective.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/photomember.csv
    label: photomember.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/photometry.py
    label: photometry.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/phototest.csv
    label: phototest.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/plate_frozen.csv
    label: plate_frozen.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/poles.py
    label: poles.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/population.py
    label: population.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/predictive.csv
    label: predictive.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/receipts.json
    label: receipts.json
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/reference.csv
    label: reference.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/release_check.csv
    label: release_check.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/release_states.csv
    label: release_states.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/repeat_contrasts.csv
    label: repeat_contrasts.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/repeat_summary.csv
    label: repeat_summary.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/reserve_3.csv
    label: reserve_3.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/reserve_rings.csv
    label: reserve_rings.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/reserve_scores3.csv
    label: reserve_scores3.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/review.py
    label: review.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/robust_assignments.csv
    label: robust_assignments.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/rr_controls.csv
    label: rr_controls.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/rr_measured.csv
    label: rr_measured.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/rr_parallaxes.csv
    label: rr_parallaxes.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/rr_rvs.csv
    label: rr_rvs.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/rvs_members.csv
    label: rvs_members.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/scores.csv
    label: scores.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/sdss.csv
    label: sdss.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/seven_stars.csv
    label: seven_stars.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/sideband.csv
    label: sideband.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/six_stars.csv
    label: six_stars.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/sloan_pixels.csv
    label: sloan_pixels.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/sources.json
    label: sources.json
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/spectra.py
    label: spectra.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/stars.csv
    label: stars.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/survey_checks.py
    label: survey_checks.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/validation.csv
    label: validation.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/visuals.py
    label: visuals.py
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/wing_candidates.csv
    label: wing_candidates.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/wing_cv.csv
    label: wing_cv.csv
  - path: findings/followups/gaia-dr4-ylgr-stream-kink-spur/code/ylgr-crossing-velocities/wings_test.csv
    label: wings_test.csv
---

## A close pair with different motions

Ylgr is a stellar stream in the Milky Way halo. An apparent bend in its path could arise if several groups of stars overlap. I tested whether stars moving differently across the sky also have different radial velocities.

The closest pair among 20 [catalogued Ylgr stars](https://doi.org/10.3847/1538-4357/ad382d) with measured radial velocities lies at stream longitude −7.6°. This is outside the reported −5° to +3° bend in a similar coordinate frame. Gaia DR4 sources 3565536644885084160 (A) and 3565537675677236352 (C) are 2.97 arcminutes apart. Their proper-motion directions differ by 5.76° ± 0.36°. Their published radial velocities differ by 42.6 ± 7.5 km/s.

I refitted the absorption lines in six Sloan exposures. On 9, 12 and 13 April 2008 the measured differences were +39 ± 10, +49 ± 21 and +51 ± 14 km/s. These are the same spectra underlying the catalog values. The blue and red wavelengths disagree by about 30 km/s in the combined fit. Four days cannot exclude binaries.

## Do other stars show the same split?

I fitted the Gaia motions after excluding historical members and the 2° circle around the pair. Inside that circle, 20 fainter stars lie near one predicted motion and 17 near the other. Just four lie in an equal-sized window between them. I chose these windows after inspecting the data.

Using Gaia motions and a distance scale from DECam colors, I predicted +341 and +287 km/s for two additional Sloan stars. Their measured velocities were +342 ± 8 and +270 ± 12 km/s.

**Gaia DR4 3545978983024102528** lies 2.67° off the published track. It was the only additional candidate passing the Gaia velocity cuts in a wider search. Before inspecting its velocity I recorded +355 km/s. Gaia reports **+358.4 ± 1.7 km/s** from 39 transits. Its estimated temperature of 4,921 K and surface gravity of log g = 1.67 suggest a red giant. It is a useful target for repeat spectroscopy.

## Where the model fails

A northern Sloan candidate gave +135 ± 4 km/s against +249 predicted. Only 7 of 17 additional DESI stars and 1 of 25 in a second selection came within 35 km/s of their forecasts with [Fe/H] below −1.2. Adjusting the forecasts after the first sample improved the second result to 6 of 25.

I followed a group of eight especially metal-poor DESI stars farther north. None of nine additional stars there matched both the predicted velocity and the stricter chemistry cut. For one, Sloan and DESI agree within their errors but straddle the looser velocity threshold.

The evidence supports different motions in the same field. The preference for overlapping ridges over a single stepped ridge depended on which sky regions were withheld. Unrelated halo stars, binaries, multiple streams and different wraps of one stream remain possible. These observations cannot identify a compact perturber or establish what caused the bend.

Analysis by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).
