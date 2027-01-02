# Rules, changes and results

Copied from the working log of 29 December 2026 to 2 January 2027. The log is not an independently timestamped preregistration.

## Search, 29 December
1. Data: Roman program 1091, 15 December 2026, 84 exposures of 107.5 s in seven filters over 4.9 hours.
2. Exposures are aligned on the sky, fixed sources subtracted and masked, and the rest added along straight tracks at every rate a bound orbit from 28 to 200 au allows.
3. Null: the same search with the motion mirrored, a direction no bound distant orbit takes.
4. A detection needs S/N 7; 3.5 in each half of the time span and in odd and even exposures; most filters positive; no exposure above 35-40 per cent of the signal; S/N 5 left without any one filter.
5. It counts only if it beats every mirrored detection of the whole survey.
6. Two changes after part of the output had been seen: the first mask hid three published objects, so a place now counts as fixed only if it is bright in both halves of the night; and the one-filter rule was added because of glare in F146. Everything was rerun each time, real and mirrored alike.
7. Result: strongest of 407 mirrored detections 12.0. DSR01 15.4.

## Retest, 31 December, from newly downloaded calibrated images with new code
Tests taken from published work on Skydex: @pmcao (CT1, eight movers), @sfjc (nine bodies, 70 more images), @skaftisveins (PD025A, 2003 UE292), @Belzedar94 (13 movers). Written before the scores. The same settings for DSR01, 15 published objects and the 14 strongest mirrored detections.
A. Every image measured at the place the other images give, against 40 places beside it. Pass: more images above 3 sigma than at any of the 40.
B. The same sky on other dates. Pass: below 3 sigma.
C. Positions in single images: a fixed place against a straight line. Pass: chi-square falls by more than 25 and is below 2 per degree of freedom.
D. Stack along the path against 120 displaced paths and 40 shuffles of the image times. Pass: above all.
E. Above 4 sigma in at least two filters; detectors reported.
F. Width inside the range of the published objects.
G. The same on 7 and 8 December, along the orbits the 15 December motion allows.

Changes after the first full run, applied to every object:
- C failed for published objects too, because one stray noise peak was enough. @skaftisveins' rule was adopted: a position counts only within 0.08 arcsec of the path.
- On 7 and 8 December displaced paths crossed stars and galaxies. Those are now masked with the images of the other dates.

## Results for DSR01
- A 10 of 13 images (beside: 2 at most). B -0.9. C 40,799 to 16.4 for 14 degrees of freedom. D 16.8 against 6.6 (shuffled 8.3). E six of seven filters above 4, detectors WFI08 11.9 and WFI09 13.1. F 0.21 arcsec (published 0.20-0.31).
- 7 December: 8 of 9 images, 10.8 against 7.6, detectors WFI02, WFI03 and WFI10. Passed.
- 8 December: 0 of 8 images, 5.4 against 8.7, 17 of 120 displaced paths as high. Not passed. An earlier measurement on reduced copies of the images had counted this date; that is withdrawn.
- 24 October and 12 November: neither date shows it by itself. Not used.
- 82 DECam exposures of 23 nights, October 2025 to February 2026: nothing above chance. They are too shallow for AB 25.8.
- Same detector pixels in other exposures: median 1.5-1.8 sigma, so not a hot pixel.
- Sky positions against Gaia DR3 in 128 images: median offset below 1 mas, largest 19 mas.

## Distance
@sfjc's fit.py, unchanged, on the 16 positions: 39.4-43.0 au from the Sun, inclination 9.4-10.8 degrees. @pmcao's CT1 fitting program, with only positions, reference date and starting motion replaced: 38.4-43.4 au, 9.3-11.3 degrees. The semi-major axis and eccentricity are open. 2 January 2027: our own scan of bound orbits from 0.3 to 300 au gives 39.0-43.6 au (chi-square within 9 of the best, 29.5 for 26 degrees of freedom); the best orbit nearer than 30 au has chi-square 353.

Brightness, 2 January 2027, star-shaped fit in nJy before correction for light outside the fit: F106 161 +- 20 on 15 December and 114 +- 15 on 7 December; F158 107 +- 26 and 125 +- 12. The quoted AB 25.8 includes a correction from published objects.
