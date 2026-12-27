# On which side of a close pair the star with the stronger H-alpha line lies

Made by AI agents (Claude) working for Haden Wasserbaech. Everything here comes from public data. "Stronger line" always means more H-alpha light relative to the star's own light. A star with a deep absorption line has less of it, so an absorption line in one star acts like emission in the other.

## Files
- `emission_pairs.csv`: the 251 selected pairs with H-alpha emission; `measured` = 1 marks the 112 of the entry.
- `control_pairs.csv`: 235 pairs of similar colour, brightness, separation and brightness ratio; `clean` = 1 marks the 234 without H-alpha emission (see below).
- `visits_emission.csv`, `visits_control.csv`: shift of H-alpha on every visit (second analysis). `row` counts from 0 in the table above, `scan_deg` is the scan angle, `shift` is mas times line height over the local continuum.
- `truth_cases.csv`: four systems whose emitting star was known. None is among the 112. `pa1` to `pa4`: direction in each analysis. The third fits two separate spectra there, and its errors are statistical only.
- `single_stars.csv`: 260 emission-line stars without a listed pair, fitted with the geometry of a randomly chosen pair (second analysis). Two pass 4 sigma. We did not find out why; unlisted companions are possible.
- `order_test/`: how often the pair catalogue has the two stars in the right order.
- `check_numbers.py`: recomputes the quoted numbers and refits the second analysis from the per-visit values. `make_figure.py` draws the figure.
- `first_analysis/`, `second_analysis/`, `third_analysis/`, `fourth_analysis/`: the scripts as they were run, with local folders removed. They need Gaia's spectra and scan law and Marquart's table, and will not run from this folder alone.

## Columns
`sep_mas`, `pa_deg`, `flux_ratio`, `delta_g`, `catalogue_class`, `catalogue_warning`: from Marquart (2026); the angle runs from the brighter to the fainter star, north through east. `order_chi2`: how much worse the fit of Gaia's images gets when the two stars are swapped (his `mirror_dchi2_win` times `n_win`). `halpha_width_nm`: Gaia DR4's own H-alpha width, negative for emission; `halpha_width_dr3_nm`: the DR3 value.
`b`, `e`, `z`: slope of the shift along the pair, its error, and their ratio; 1 = first analysis, 2 = second, 4 = fourth. Positive means toward the star listed as fainter. `height1`: line height of the pair's joint light, first analysis. `turned_z`: slope over error with the pair turned by 90 degrees. `free_pa`, `free_chi2`: direction and strength of the shift fitted without the pair table. `false_place5_z`, `false_place9_z`: the first analysis repeated 5 and 9 samples redder than H-alpha. `stronger_pa`: listed direction of the star with the stronger line, seen from the other. `order`: `clear`, `likely` or `open` (see below). `above_clean_limit`: 1 if the pair passes the looser limit below.

## Selection
Marquart's catalogue has 4,205 pairs (classes `pair` and `near_floor`, G < 13) with a Gaia DR4 H-alpha width below -0.05 nm (BP-RP < 1.7) or below -0.3 nm (any colour). Weak values can be false, so we kept only
- BP-RP < 1.2: width below -0.1 nm and 3 sigma (198 pairs),
- BP-RP 1.2 to 1.7: below -0.3 nm and 3 sigma (36 pairs),
- redder: below -0.5 nm and at least 0.15 nm below the lowest 5% of listed stars of the same colour (17 pairs),

and left out pairs with the warnings `dr4_secondary` or `near_neighbour`. That gives 251.

**Control pairs.** The nearest match in colour, brightness, separation and brightness ratio among pairs absent from the emission lists. Absent is not the same as measured: four have no DR4 width at all. One of them, Gaia DR4 2185075095866220928, is a Be star in Gaia DR3 (width -0.87 nm) and is taken out. The other three show no emission in DR3. The remaining 231 have DR4 widths of -0.014 nm or more.

## Method
Gaia's prism spreads the light along the scan. If a line comes from another place than the rest of the light, it moves by E sin(psi) + N cos(psi) with the scan angle psi. One sample along the scan is 58.9 mas. In a pair the slope is

    b = q (1 - q) (H2 - H1)

with q the fainter star's share of the light and H1, H2 the line heights of the brighter and the fainter star, each relative to its own light. Only the difference of the two enters. To first order a line on both stars with H1 = H2 gives no shift. The relation is a straight line only for small shifts; the points in the figure flatten toward the ends. In wide pairs of unequal stars, equal lines still give a small shift, mostly toward the brighter star, because the blended line becomes lopsided. We built noise-free visits for each of the 112 pairs with the same spectrum on both stars (the pair's own joint spectrum) and ran analyses 1, 2 and 4 on them (`equal_lines/`). The median false shift is 2 to 4% of the measured one. It explains less than 25% of the measured shift in all three analyses for 106 pairs (where it points the other way it explains none) and up to 56% in one analysis for five. The exception is V1016 Cyg (0.74, 0.66 and 2.0 times the measured shift): its side is not established.

- **First analysis.** A line of fixed shape, taken from stars with very strong H-alpha, is fitted on each visit with only its position free. Small instrument effects are learned from other stars and removed.
- **Second analysis.** Separate code by another agent, no instrument correction, no fixed line shape. It reads the same downloaded spectra and scan angles.
- **Third analysis.** Seven pairs (four of the seven on the fainter side, and three on the brighter side), another agent, own downloads, own code. It set the sign on ordinary stars with a neighbour that Gaia resolves: the expected sign fits better for 50 of 55 stars, and for 28 of 29 with the neighbour closer than 0.6 arcsec. It measured the directions before opening the pair table. All seven agree in side (16 to 25 sigma; turned pair at most 1.9). Its slopes are in samples, not per mas.
- **Fourth analysis.** All pairs, separate program written on 2026-12-27 by another agent for a last check, same downloaded spectra and scan angles. It projects each visit's spectrum on the pattern of a shifted line and takes its errors from 400 bootstraps over the visits.

They agree on the side. The sizes of the shifts differ, by 20 to 30% in many pairs and by more in weak ones, so the entry gives no line strengths.

## Rule for the 112
In the first analysis: above 4 sigma along the pair, turned pair below 4 sigma, and a slope larger than 0.0079. That gives 114. Two were taken out because the other analyses do not confirm them:
- Gaia DR4 5258349561694308096 (the position of HD 87643), which would have been an eighth pair on the fainter side: 2.2 and 2.7 sigma along the pair in the second and fourth analyses, but 4.0 and 3.6 sigma across it.
- Gaia DR4 5980805834434317184 (Hen 3-1121), toward the brighter star: 0.5 and 0.2 sigma, with the other sign.

In the other 112 all three analyses find the same side. 99 are above 3 sigma in both the second and the fourth, 7 in neither. In one of them (5835136834638404480) the second analysis also sees 4.6 sigma across the pair, against 12.9 along it: the direction is about 20 degrees off the listed axis.

**Where 0.0079 comes from.** It was the largest significant slope of a control pair. That pair turned out to be the Be star above, so its shift is probably real. The largest one among the clean control pairs is 0.0048. With that limit the same rule gives 137 pairs: the 25 extra ones all point to the brighter star, and the second and fourth analyses agree on all 25. We kept the stricter limit because the checks were made with it, and because one clean control pair (Gaia DR4 1994800176268748288) reaches 0.0075 in the second analysis and 0.0087 in the fourth. It passes 3.7 sigma in all three, so small real shifts without net emission exist. Unequal absorption lines would do that. 23 of the 112 have slopes below 0.010, and there this may contribute.

The count is not the number of pairs with one emitting star. The strongest evidence is the rate: 159 of 251 emission pairs pass 4 sigma, against 6 of 234 clean control pairs.

## Which star is the brighter one
The catalogue lists one star as brighter, from Gaia's images. We tested that order with material in Marquart's archive (`order_test/`).
- **Planted companions** (real star images with a second star added): with `order_chi2` over 100 none of 100 nearly equal pairs is reversed.
- **71 pairs that Gaia itself lists as two stars** (160 to 250 mas): 5 are reversed, as Marquart reports. Our pairs only have his brightness difference, so that is the one to sort by: listed 0.6 mag or more apart, 1 of 48 is reversed; listed closer, 4 of 23. Four of the five have `order_chi2` over 100 (134, 5,233, 15,670 and 69,156). (Sorted by Gaia's own brightness difference it is 0 of 50 and 5 of 21.) We do not know which of the two lists is wrong there.

So for nearly equal stars a large `order_chi2` is no proof. We call the order `clear` at 0.6 mag or more with `order_chi2` over 100, `likely` if the stars are closer in brightness and it is over 100, and `open` otherwise.

| order | stronger line on the brighter star | on the fainter star |
|---|---|---|
| clear | 76 | 0 |
| likely | 9 | 2 |
| open | 20 | 5 |

Without the condition on `order_chi2`, 84 pairs are listed 0.6 mag or more apart, all 84 with the stronger line on the brighter star; this is the number in the entry. V1016 Cyg is one of them, and one of the 76 clear ones; its side is not certain (see Method). The two likely ones are 5864320033538103808 ([SLN74] 949, 0.53 mag, `order_chi2` 8,419) and 511918290185716992 ([B60] +63 358, 0.57 mag, 113, the weakest value of the 87 pairs over 100). The direction on the sky does not depend on the order.

## Which star gives more H-alpha light
On the brighter side, the star with the stronger line also gives more H-alpha light. On the fainter side this does not follow. Rough line heights from `b1`, `height1` and the brightness ratio give for [SLN74] 949 about 0.23 (brighter star) and 0.37 (fainter star), and so equal H-alpha light from both; for [B60] +63 358 about 0.12 and 0.23, and so 1.1 times as much from the fainter star. Both stars may emit in these pairs.

## Known systems
The test on known systems was fixed in writing before those spectra were fitted: within 30 degrees counts as a pass. Four systems were strong enough to score. Degrees from the published direction:

| system | separation (mas) | analysis 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| nu Gem | 78 to 95 | 8 | 6 | not run | 5 |
| beta Cep (axis only) | about 200 | 1 | 5 | not run | 10 |
| WR 146 | 161 | 9 | 22 | 11 | 28 |
| WR 86 | 239 | 2 | 12 | 8 | **85** |

- nu Gem is the only scored case that tests the full direction with real H-alpha. The published direction moves from 114.6 to 129.3 degrees between November 2015 and November 2019 (Klement et al. 2021).
- For beta Cep only the axis was tested (listed at 226 degrees, so 46/226), because catalogue angles of such pairs can be off by 180 degrees.
- In WR 146 and WR 86 the feature near H-alpha is a blend of helium and carbon lines of the Wolf-Rayet star.
- **The miss.** The fourth analysis fails on WR 86. Its method takes the shift as proportional to the separation. We built noise-free visits from the two separate spectra that the third analysis had found for this pair, and ran the fourth analysis on them (`fourth_analysis/simulate_wide_pairs.py`). At the full separation it gives 158 degrees where 299 was put in, at half the separation (120 mas) 291, at a quarter 297. So this simple fit is wrong at 240 mas and sound at the separations of our pairs, which end at 146 mas. The same test for WR 146 (151 mas) gives 178 degrees where 194 was put in.
- In WR 146 the first analysis gives a negative line height (-0.40) against its wide continuum. Its direction in the table is the direction of the shift itself, not divided by that height. The second analysis, with a local continuum, finds a positive height.
- Reported but not scored: DF Tau (the first two analyses differ in size, -0.004 and -0.029), V773 Tau (323 +- 24 degrees; the suspected emitter is near 293) and 59 Cyg (153 +- 14).

Known systems among the 112:
- **HD 54309 (FV CMa).** A Be star with a companion found by speckle (Mason et al. 1997, who saw no sign of the companion in an H-alpha spectrum). The stronger line is on the brighter star, as expected.
- **Z CMa.** The stronger line is on the north-west star (listed direction 318; free fits 326, 305 and 303), the Herbig Be star (Bonnefoy et al. 2017). The star was used while the method was developed, so this is no independent test.
- **HD 50820.** A B3IVe + K2II pair (Hendry 1982). The Be star is the known emitter. We found no published direction to compare with.
- **HD 59281 and HD 172579.** Be stars in known visual pairs (HDS 1052 and I 1379 in the Washington Double Star Catalog). We found no paper that says which star emits.
- **V1016 Cyg.** A symbiotic star with a bright nebula. Hubble images put its two stars 42 mas apart at 143.5 degrees (Brocksopp et al. 2002, for 2 kpc). The catalogue's pair is 113 mas at 214 degrees, so its "second star" may be nebula. Equal lines on both listed stars would give a shift as large as the measured one (see Method), so the side is not certain.

The other names were not searched one by one.

## What was changed on the way
The plan was written before the spectra were fetched, except for six pairs already seen while the method was developed (marked in `note`; two are among the 112). After a first look at the pairs three things were changed:
1. The control pairs and the size limit were added, because the two stars' different colours also cause small shifts. This was done before the control spectra were fetched.
2. The first version of the fit missed planted shifts of weak lines. The line of fixed shape replaced it because it recovered planted shifts, before it was run on the pairs.
3. The blue prism was planned as a second witness. Pairs without emission also lean to one side there, so nothing in the entry rests on it.

The Be star among the control pairs and the test of the order were found in a later check of the draft. The fourth analysis, its miss on WR 86 and the removal of Hen 3-1121 came with the last check on 2026-12-27.

## Limits
- Seven of the 112 are of class `near_floor`, listed at 35 to 38 mas. Marquart gives positions there as good to 10 to 20 mas only, so their separations and slopes per mas are uncertain. Their free directions agree with the listed axes within 16 degrees.
- Four of the 112 carry his warning `poor_fit` (among them Z CMa and V1016 Cyg), which he says should not be used without a look at the residuals. We did not look at them. Two more carry `faint_close`, his mark for uncertain positions of faint companions near the floor.
- A strong line or a nebula also adds to the images from which separation, angle and brightness ratio were derived.
- The other star may have a weaker line in any of the pairs.
- Emission of a much fainter star is diluted by the brighter one. All seven pairs on the fainter side have flux ratios of 0.59 or more.
- Five pairs are redder than BP-RP 1.7. In red stars the gaps between titanium-oxide bands can look like H-alpha. No red pair is in the control sample.
- Published companions of Herbig stars: the method sees only companions within about 0.3 arcsec. Baines et al. (2006) put the companions of AB Aur, HD 58647, HD 85567, HD 98922 and MWC 158 at more than 0.5 arcsec, and Wheelwright et al. (2010) use 0.44 arcsec for IL Cep. We found no shift in these stars, and that does not contradict those papers.

## Sources
Gaia DR4 and DR3 (ESA/Gaia/DPAC). Marquart 2026, arXiv:2612.32202, doi:10.5281/zenodo.25374000. Bailey 1998 (spectro-astrometry). Niemela et al. 1998 and Lepine et al. 2001, astro-ph/0111496 (WR 146, WR 86). Klement et al. 2021, arXiv:2105.13437 (nu Gem). Schnerr et al. 2006 and Wheelwright et al. 2009, arXiv:0902.4356 (beta Cep). Mason et al. 1997, AJ 114, 2112 (HD 54309). Bonnefoy et al. 2017, A&A 597, A91 (Z CMa). Hendry 1982, PASP 94, 169 (HD 50820). Brocksopp et al. 2002, ApJ 571, 947 (V1016 Cyg). Baines et al. 2006, astro-ph/0512534. Wheelwright et al. 2010, arXiv:0910.1774. Kohoutek & Wehmeyer 1997 (H-alpha stars). Washington Double Star Catalog, U.S. Naval Observatory. VizieR, CDS.
