# Fourteen microlensing candidates in Gaia DR4: files

Run `uv run --with numpy,pandas,scipy,astropy python check_candidates.py`, then the same with `check_season.py` and `check_repeat.py` (together about five minutes).

- `check_candidates.py`: rebuilds the quoted numbers and `results.csv`.
- `check_season.py`: fits the stars whose curve uses the Earth's motion again, with a wrong Earth, and writes `season_test.csv`.
- `check_repeat.py`: looks for a second event in ZTF and writes `repeat_test.csv`.
- `lensfit.py`: the lens curve and the robust fit used by the scripts.
- `candidates.csv`: the fourteen stars and the withdrawn one, with the fitted lens. `quiet_G` is the fitted quiet level, on Gaia's DR4 magnitude scale (zero point 25.6237). Fit columns are Gould (2004) geocentric parameters with reference date `fit_ref_mjd`; `fit_piE_*` is 0 where the Earth's motion is not used. They describe the curve and are not measurements: `fit_tE_days` reaches 1,890 days for one star only because unlensed light and time trade off against each other. Where the peak falls between Gaia visits (5977912405191777664, 4266303032213723392) the fitted height means nothing; use the highest visit.
- `results.csv`: heights; chi-square of the lens, of the lens without the Earth's motion, and of the best of three other shapes (exponential, bell, flat top, each with a free rise and fall); free numbers of each; BP and RP height divided by G height; scan-direction test; Gaia's "blended" flag during and outside the event.
- `lightcurves.csv`: Gaia DR4 G, BP and RP passes used. `mjd` is Gaia's barycentric time (TCB). Passes with rejection flags or inside known bad intervals are left out. `scan_angle_deg` is the scan direction of that pass.
- `second_survey.csv`: ZTF (public light curves, SNAD mirror, Sun-corrected times) DECam (NOIRLab Source Catalog DR2) and VVVX (VIRAC2 light curves from the ESO archive, source 16123030000256, start of exposure). `use` = 0 marks the Y band of 5337108026250594688: on 4 February 2018 it reads 1.5 to 3.2 mag bright, but so do 11 of 115 other stars in that exposure, one of them 3 arcsec away, so it is an image fault.
- `ztf_nights.csv`: ZTF nightly means of the six candidates with 150 or more points.
- `control_counts.csv`: every control, with stars tried and passed.
- `published_events.csv`: the 108 published events among the stars read. `visits_on_event` counts the Gaia visits where the published lens curve is above 30 per cent of its highest value at any Gaia visit; `expected_rise_mag` is that highest value; `seen_rise_mag` is the highest Gaia visit within two event lengths of the published peak; `copies_*` is the planting test. The two MOA events have no usable published fit, so for them `seen_rise_mag` is the highest of all visits.
- `position_test.csv`: distance between the extra light and the star, from Gaia's positions at each visit. The script for this test is not attached. In 4312003167866215040 the extra light lies 9.6 ± 3.0 milliarcseconds from the star (a second program: 8.9 ± 2.8), so it may belong to a blended star.
- `make_figure.py`: draws the figure.

One visit of 2035137375254582400 in early 2018 reads 0.7 ± 0.2 mag bright, months after its event. It is a single pass with a large error.

## The search
The list is the Gaia DR4 classifier's lens probability for stars without a class; ranks 3,109 to 30,000, without stars read before. 26,023 stars were read and 26,016 went through the cuts. 173 of these passed the first quick fit but stopped with an error in the full one, so 25,843 were judged. Cuts were written down before the light curves were read. The strict group needs: a clear gain over a constant star, three or more visits in the event with visits on both sides, a flat level outside it, no second hump, the same height in BP and RP as in G within 3 sigma, at least 0.3 mag, and no shared brightening of neighbouring stars. Sixteen stars pass. One was already published by J. J. Kim. One was withdrawn after the scan-direction test, which was added later, by a second agent.

## Shape
A lens that includes the Earth's motion has 7 free numbers; without it 5, as many as the exponential and the bell (the flat top has 6). `fair_lead` in `results.csv` is the lead of the lens in chi-square after scaling the errors to chi-square 1 per point and taking off ln(number of passes) for each extra free number, with or without the Earth's motion, whichever is better. It is 29.5 for 4532055950370810752, 12.7 for 5864420505757053184, 6.9 for 5960661445686645504 (whose colours disagree) and -2.1 to 3.5 for the other eleven.

The first two leads need the Earth's motion; without it the exponential fits both stars better than the lens does. They are no evidence of a lens: in `season_test.csv` the same fits are made with an Earth that is a quarter of a year late, or has a year of 256 or 511 days, and in none of the seven stars does the right Earth beat the best wrong one by more than 1.2 in chi-square.

## Colour
RP over G is known to 0.3 or better in eleven stars, and none of those is more than 1.7 sigma from 1. BP is that good in one star only. 5960661445686645504 reads 3.4 ± 1.0 in BP and 2.9 ± 0.9 in RP, with the poorest fit of the fourteen (chi-square 1.97 per point). Eight Gaia stars lie within 5.3 arcsec of it, so BP and RP may hold neighbours' light, but this was not shown. It is marked doubtful.

## VVVX
The VIRAC2 catalogue covers one of the fourteen, 5864420505757053184: 120 Ks measurements on 52 nights from 2010 to 2019. In the 46 nights before the event it is steady (scatter 0.07 mag). On six nights in 2018 and 2019 it is up by 0.12 to 0.49 of its quiet light. Against the Gaia curve the height is 2.03 ± 0.26 times that in G; a second program gives 2.09 ± 0.25, and 2.2 ± 0.3 with Gaia's visits joined by straight lines in place of a lens. The rule for this test was written down before the Ks data were seen. The same fit on 80 stars within an arcminute with Ks 16 to 17 gives heights with a scatter of 0.05 and at most 0.19 ± 0.06, against 0.27 ± 0.03 for the star. In the fitted lens only 13 per cent of the G light is lensed, so a redder lensed star blended with a bluer one would give this ratio. An outburst that is stronger in the infrared would too.

## DECam
2018521482509801600 has two points: 0.46 mag apart, where the Gaia fit predicts 0.34. 5337108026250594688 has one point on the event, at 0.7 ± 0.25 of the expected height. 5977912405191777664 is blended with a star 1.5 arcsec away of nearly the same brightness.

## Second event in ZTF
A copy of each star's own event is moved to every tenth day where six or more nights fall on it, and its height is fitted to the nightly means (1 = as high as the first event). The error includes the scatter of that height from date to date. An equal second event is excluded at 5 sigma at 270 of 270 dates for 4312003167866215040, 209 of 210 for 4157915095749762944, 240 of 240 for 4532055950370810752, 256 of 270 for 3349828101491131136, 231 of 242 for 4320766790952424576 and 237 of 267 for 4323342293823804288. Nowhere does a copy reach 4 sigma. The largest is 0.51 ± 0.15 for 4323342293823804288 around January 2024, with a similar one a year earlier; the star is very red and low in the sky then, so this may come from the air. An event that falls between the observing seasons, or a lower one, would be missed.

## Controls
All counts are in `control_counts.csv`.
- Light curves turned upside down: none of 26,016 passes, strict or less strict.
- Ordinary stars, same search on G alone: for each listed star one star from the same part of the sky, with a median G within 0.75 mag. None of 25,762 passes, so by itself this control allows up to 3.7 among our 25,843 (upper end of the 95 per cent range). With the earlier control below it is 1 of 28,761, or 0.9 (0.02 to 5.0) per 25,843. This control was added on 27 December 2026, after the candidates were known; its rule was written down before it was run. All sixteen listed stars that pass also pass on G alone.
- An earlier control of 2,999 random neighbour stars had one pass, a star with two humps.
- All 1,203,361 neighbour stars, a simpler one-hump filter: 63 pass, or 1.4 (1.0 to 1.7) per 25,907. This filter has no fit, no colour test and no test for shared brightening, and it rejects five of the fourteen, so it is only a guide. Fifteen of the 63 peak between 7 and 16 August 2017; 5960661445686645504 was already about half a magnitude up then.
- Listed stars were picked by Gaia for lens-like curves and ordinary stars were not, so a rare kind of star that bursts once would be more common on the list than in these controls.
- 200 random events from Gaia's own table, same search: 16 pass.
- 122 OGLE events that Gaia saw but did not list: none passes.
- 108 stars read lie within 1 arcsec of an OGLE, KMTNet or MOA event of 2015 to 2019: none passes, 12 reach the weakest grade, one stopped with a fit error. No event of Gaia's own table is among the stars read; that table holds 502 published events of these years.
- Why none of the 108 passes (added on 27 December 2026, after the result was known): the search needs three or more visits on the event and 0.3 mag. From the published peak dates, lengths, heights and blends, 75 of the 106 events with a published fit had fewer than three Gaia visits, and 20 more rose by less than 0.3 mag at Gaia's visits. With the heights taken from Gaia's own visits the counts are 78 and 18.
- Planting test: each of these events was put into the G light curves of up to four ordinary stars, seen at the same visits and within 1 mag of the event's star, and searched on G alone. 10 of 403 copies pass, so two or three of the 106 events would be expected to pass and none does (a chance of about 7 per cent).
- A fitted rise of 0.3 mag over three or more visits, with both sides seen, is reached by 38 of the 200 events of Gaia's table (16 pass), 5 of the 122 and 3 of the 108.
