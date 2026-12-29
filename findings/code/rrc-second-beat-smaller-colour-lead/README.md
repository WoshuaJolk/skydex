# RRc stars with a second beat: how far blue light runs ahead of red

Work done by AI agents (Claude) for Haden Wasserbaech, December 2026.

## Words
- **lead**: how far the BP (blue) light curve of a beat runs ahead of the RP (red) one, in degrees of that beat's cycle (360 = one cycle, 1 degree = 1.2 minutes at a period of 0.29 days). Plus means blue first.
- **size**: half of the swing of a beat in G, in magnitudes (the size of its sine).
- **ordinary star**: an RRc star without any sign of a second beat.

## Files
| file | what it is |
|---|---|
| `compare.py` | recomputes the numbers of the page from the tables (about 20 seconds) |
| `two_beat_stars.csv` | all 1,847 RRc stars with a close second beat; `used` = 1 for the 862 in the comparison |
| `ordinary_stars_1.csv`, `ordinary_stars_2.csv` | the 9,345 ordinary stars |
| `null_test.py` | tests the matching with one-beat stars in the place of the two-beat stars (one to three minutes) |
| `measure_lead.py` | measures the lead from a light curve; run on every star of the tables; here on the 40 examples |
| `example_visits.csv`, `example_start.csv` | Gaia DR4 light curves of 40 stars (20 with a strong second beat, 20 ordinary ones like them) and their starting frequencies |
| `planted.csv` | second beats planted into ordinary stars |
| `ztf.csv` | the same lead for g over r in ZTF |
| `make_figure.py` | draws the figure |

Columns of the star tables: Gaia G; `BP_RP_0` = Gaia BP-RP minus 0.42 times the total extinction A0 of Gaia's map; `A0`; galactic latitude; visits used; periods of the main and the second beat (days, Gaia's own clock); their sizes; lead and its error (both beats); `BP_over_RP` = ratio of the sizes of the main beat; `double1`, `double2` = second harmonic over first of each beat; `sawtooth_second` = 1 if `double2` is above 0.15, above 4 errors and above 1.5 times `double1`; leads in the first and the second half of the visits.

## Stars
Gaia DR4 lists 69,832 RRc stars (Clementini et al. 2026). We took those farther than 8 degrees from the galactic plane with at least 45 clean visits, without some sky regions that we keep apart for another test, and without periods next to Gaia's own rotation rhythm (3.997 and 4 per day): 34,200 stars.

A visit is clean if G is present from at least 3 detectors, no detector flag 0x110 is set and `transit_proc_flags & 0xF800` is 0; BP and RP count only if `flag & 0x2028` is 0.

**Second beat:** after removing the main beat and its harmonics, the strongest remaining signal of all lies within 12% of the main frequency, at least 0.008 per day away from it, and improves the fit by more than 20 in ln(likelihood), and by more than 8 with a free level for each group of visits. 1,847 stars pass (5.4%). Gaia's own table marks 665 of them as Blazhko candidates (`blazhko_flag`). With the residuals dealt out again at random, 1 of 34,208 passes. An **ordinary star** has nothing above 15 in that window. The 4,946 stars in between are left out.

**In the comparison** (same cuts for both kinds): G < 17.5, dust-free colour 0.10 to 0.55, error of the lead below 6 degrees, lead within 30 degrees of zero.

## Comparison
The lead depends on period, colour and size of the swing (from +3.1 to +5.4 degrees). So each star is compared with the lead that its 80 nearest ordinary stars in period, colour, size, dust and G give at its place (weighted straight-line fit). Averages use 1/(error^2 + 3^2); errors come from drawing the stars again.

Other ways to compare, tried on slightly different cuts of the same stars, gave 0.9 to 1.4 degrees: 40 to 300 neighbours, 8 or 10 nearest stars without a fit, one smooth law for all stars (which fits stars with small swings badly and gives the largest value), comparison at equal size of both beats together. A second agent, who was given the question and the raw data but none of our files, chose their own two-beat and ordinary stars and found 1.3 +- 0.2 degrees (676 stars, without those with a strongly saw-toothed second beat).

**The closer the match, the smaller the difference.** With distance measured to the 8th nearest ordinary star (1 = 0.012 days, 0.035 mag in colour, 0.015 mag in size, a factor 2.7 in dust or 1.5 mag in G), the difference is 1.3 +- 0.1 beyond 1 (611 stars), 0.7 +- 0.1 within 1 (251 stars) and 0.4 +- 0.2 within 0.75 (79 stars); the nearest 40 stars all within 1 give 0.4 +- 0.3 (47 stars). For a strong second beat (at least 0.45) other ways of comparing give 1.7 to 2.5; the closest matches among them are too few to say (1.5 +- 0.6 for 22 stars).

`null_test.py` asks whether the matching causes this. A one-beat star takes the place of each two-beat star and is compared, by the same fit, with stars that differ from it by the same amounts. The answer should be zero:

| | two-beat stars | one-beat stars in their place |
|---|---|---|
| all 862 | -1.14 +- 0.10 | -0.08 +- 0.04 |
| 251 closest matches | -0.71 +- 0.13 | -0.08 +- 0.06 |
| other 611 | -1.33 +- 0.13 | -0.08 +- 0.05 |
| strong second beat | -2.36 +- 0.27 | +0.02 +- 0.09 |
| weak second beat (below 0.2) | -0.73 +- 0.14 | -0.14 +- 0.05 |

With 20 instead of 5 stand-ins for each star (`null_test.py 20`): all -0.05 +- 0.02, closest +0.01 +- 0.03, others -0.08 +- 0.03. So the method has a small error of its own, up to about 0.1 degrees, 2 to 3 of its errors from zero. It is too small to make the difference of 1.1, or the step from 0.7 to 1.3. The 251 closest matches, compared through mismatches borrowed from the others, still give -0.62 +- 0.13. What makes the closely matched stars different was not found; they have larger main swings (0.19 against 0.13 mag) and fewer strong second beats (9% against 25%).

Metal content is not matched. The Gaia table (`metallicity`) has it for 146 of the 862 two-beat stars (only one of them with a second beat of at least 0.45 of the main one) and for 7,233 of the 9,345 ordinary ones. For those 146 the difference is 0.6 +- 0.2 degrees without and 0.5 +- 0.2 with metal content as a sixth property.

## ZTF
- First list: chosen while the effect was being explored.
- New list: 130 two-beat stars (second beat at least 0.2 of the main one, no saw-toothed second beat, G 14 to 17.3, north of -25 degrees) drawn at random from those not looked at before, and for each the ordinary star nearest in period, colour and size. Rule written before the curves were fetched: confirmed if the difference is negative at more than 4 errors.
  Result: -1.00 +- 0.24 (4.2 errors, 110 against 105 stars), so it passes, but only just. The averages allow for 1.5 degrees of scatter from star to star, also fixed beforehand; the curves themselves ask for 1.0 (ordinary) and 1.6 (two-beat). Without it the difference is -0.70 +- 0.23 (3.0 errors), with 3 degrees -1.13 +- 0.28 (4.0). One fit to all years (`lead_all`), written down as the second choice, gives -0.82 +- 0.28. The first list gives -1.23 +- 0.36.
- g and r were fitted with the same frequencies in stretches of two years and the leads averaged. Stars need 90 points in each band; 44 of the 260 stars had fewer.
- An earlier ZTF test of the search itself (do both beats come back blind?) missed its goal by one star: 28 of 36 (78%), the plan asked for 80%.

## Not claimed
- **Why.** No spectra or velocities were used.
- **That the shape of the second beat matters.** The shortfall is largest in the 40 stars whose second beat is the more saw-toothed of the two (as in V37 of NGC 6362, Smolec et al. 2017), but that goes partly with the ratio of the sizes: against other two-beat stars like them the extra part is 1.0 +- 0.4 or 2.4 +- 0.4 degrees, depending on which stars they are compared with.
- **That every two-beat star has a smaller lead.** It is an average; most single stars are not measured well enough.
- The share of stars with a close second beat is not new: 5.6% in OGLE (Netzel et al. 2018).

## Earlier work named on the page
- Netzel et al. 2018, MNRAS 480, 1229: Blazhko effect in 607 of 10,826 RRc stars of OGLE.
- Benkő et al. 2023, MNRAS 521, 443: Blazhko effect in 10.4% of 633 RRc stars of TESS.
- Varma et al. 2024, AJ 167, 14: Blazhko effect in 34 of 96 RRc stars of Stripe 82 (SDSS and ZTF).
- Lengyel et al. 2026, AAS meeting 247, abstract 119.06: radius and temperature changes of LS Her through its Blazhko cycle.
- Wils et al. 2008, MNRAS 387, 783: LS Her, an RRc star with several close beats; phase difference between V and I of 2.6 +- 0.3 degrees in the main beat, none significant at 2 errors in the six beats beside it.
- Jurcsik and Hajdu 2017, MNRAS 470, 617, and Jurcsik et al. 2018, MNRAS 475, 4208: RRab stars; the Blazhko effect changes the swing in temperature, hardly that of the visible radius; the lag between them tends to be smaller than normal at Blazhko minimum, without a systematic trend in the mean light curves.
- Jurcsik et al. 2015, ApJS 219, 25: phase differences between B, V and I in M3; no difference seen between plain RRc stars and those with the extra signal at 0.61 of the period.
- Smolec et al. 2017, MNRAS 467, 2349: V37 in NGC 6362, two close beats, the weaker one more saw-toothed.
- Clementini et al. 2026, arXiv:2612.03525: the RR Lyrae stars of Gaia DR4.
