# 2MASS J18525795+0717358: what each file is

| file | content |
|---|---|
| `measure.py` | works out the numbers quoted on the page from the tables below; writes `numbers.json` and `wise_temperatures.csv` |
| `make_figure.py` | draws the figure (run `measure.py` first) |
| `photometry.csv` | brightness and limits, survey by survey; Vega magnitudes |
| `plates.csv` | eight plates: how far each lone star of the IGAPS catalogue, and the target, stands out above the sky noise |
| `plate_peaks.py` | how `plates.csv` was made; needs the scans and the IGAPS table |
| `int_frames.csv` | 15 single frames of the Isaac Newton Telescope, 2004 to 2013: brightness or 5-sigma limit at the place |
| `int_frames.py` | how `int_frames.csv` was made; needs the frames |
| `cfht_frames.csv` | two frames of the Canada-France-Hawaii Telescope, 2024: 5-sigma limit at the place |
| `cfht_frames.py` | how `cfht_frames.csv` was made; needs the frames |
| `wise_visits.csv` | medians of the single WISE exposures, one row per half-yearly visit |
| `wise_temperatures.csv` | the same with temperatures from the 3.4 minus 4.6 micron colour: plain, with foreground dust removed, for grains with emissivity slope 1, and with the neighbours taken away |
| `wise_mergers.csv` | the same medians for two known stellar mergers |
| `spherex.csv` | SPHEREx brightness, one row per image |
| `ukidss_near.csv` | the 12 UKIDSS sources nearest to the place (June 2010) |
| `filters.csv` | filter curves from the SVO Filter Profile Service (W3 and W4 thinned out five times) |
| `stamps.json` | the cut-outs in the figure, 60 x 60 pixels of 0.5 arcsec, north up, east left, scaled to 0-255 |

Run `python measure.py` with numpy, pandas and scipy, and `python make_figure.py` with numpy, pandas, matplotlib and pillow.

## How the numbers were made
AI agents did the work: one group found the star, another agent tried to break the result, a third measured everything again without seeing the first numbers, a second group found the plates and frames that show the climb, two more agents checked that group in the same two ways, a reader checked the draft, and a last agent measured the plates, frames and infrared data once more with code of its own. Where they differ, the page gives a range or the more cautious value.

- **Plates.** Digitized Sky Survey scans. The place lies near the corner of four fields of the second Palomar survey, so neighbouring plates give more dates than the usual image servers return. "Seen" means a peak above 5 sigma in the smoothed scan.

  | date | plate | colour | target | comparison |
  |---|---|---|---|---|
  | 1951-07-04 | XE571 | red | 1.5 sigma | at least 80% of lone stars seen to r 19.0-19.5 |
  | 1987-07-29 | XP808 | red | 2.2 sigma | to r 19.5-20.0 |
  | 1988-07-08 | XJ808 | blue | 1.9 sigma | to g 20.5-21.0; the star's own g is not known, so this plate says little and is left off the page |
  | 1990-08-19 | XP807 | red | 2.4 sigma | to r 19.5-20.0 |
  | 1991-05-21 | XP735 | red | 2.2 sigma | to r 19.5-20.0 |
  | 1993-07-08 | XI735 | near infrared | 6.0 sigma | i 18.5 |
  | 1994-07-05 | XI807 | near infrared | 12.1 sigma | i 17.8 |
  | 1996-06-14 | XI808 | near infrared | 19.7 sigma | i 16.9 |

  The i values are those of lone stars that stand out as much, for a star as red as this one was in 2004. Stars that look alike, whatever their colour, give 18.2, 17.8 and 16.9 (scatter 0.3 to 0.5). Four other readings with different code gave 18.5 to 18.6, 17.8 to 18.0 and 16.9 to 17.0. The plates of 1993 and 1996 differ by 1.3 to 1.6 mag for the target; of 133 lone stars none differs by more than 0.55. Three more plates (1987-05-30, 1990-07-16, 1995-06-24) show no stars at this spot and were not used; two blue plates of June 1990 say as little as the one of 1988.
- **Isaac Newton Telescope, 2004.** Two catalogues of the same night, 4 July 2004, give i = 15.67 (IPHAS) and 15.81 (IGAPS); our reading of the two frames is r 17.98, i 15.76. r minus H-alpha (0.7) is that of ordinary stars in the field with the same r minus i, so there is no strong H-alpha emission.
- **Isaac Newton Telescope, 2008 to 2013.** Not seen on any of 11 frames in r or i. The limits on the page (5 sigma, the two frames of a night together) are the most cautious of five readings with different code; `int_frames.csv` holds one of them, frame by frame. 2012 and 2013 go deeper (r 21.6 and 21.9, i 20.8). So the star vanished in red light between 4 July 2004 and 6 July 2008.
- **Canada-France-Hawaii Telescope, 2024.** Two frames of 320 seconds through a wide g+r+i filter, 30 August and 25 September 2024. Nothing at the place (0.3 and 0.4 sigma); a field star of ordinary colour would show to r 24.2 and 24.4. Two faint neighbours, 1.4 and 1.7 arcsec away and also in the UKIDSS list, are seen.
- **ASAS-3.** Lists nothing brighter than V of about 14 at the place on some 235 nights between July 2004 and July 2008. The longest gap is 259 days (June 2006 to March 2007), so a short, bright outburst could have been missed.
- **UKIDSS.** Galactic Plane Survey DR11, catalogue rows only. The nearest sources listed in J are 1.4 arcsec (J 18.83) and 2.7 arcsec away (J 18.65), so "fainter than about 19" is as far as the J limit goes, although the survey sees single stars to J 20 nearby.
- **Pan-STARRS and Gaia.** Nothing within 2 arcsec in Pan-STARRS1 DR2; nothing within 4 arcsec in the Gaia DR4 table of all sources.
- **Dust in 2010.** One glowing body fitted to H, K (June 2010), 3.4 and 4.6 micron (mean of April and October 2010), 12 and 22 micron (April 2010), through the filter curves. `measure.py` gives 479 to 597 K, depending on the emissivity (constant, or rising with frequency with slope 0.5 or 1) and on the foreground dust (A_K 0, 0.6 or 0.8). Another extinction law with A_V 6.5 to 8 gave 613 to 623 K. The largest misses are 0.16 to 0.50 mag; slope 0.5 without foreground dust fits best, slope 1 worst. The source changed by 0.2 mag at 4.6 micron within 2010, so a perfect fit is not expected. Starlight is not needed, but not excluded either: fitted without H, the dust leaves at most about a third of the June 2010 H light for a star, or up to 58% with slope 1, and H had by then lost 4.6 mag. Fits with slope 0 to 0.5 leave no extra light at 22 micron; those with slope 1, which fit worst, leave 0.3 mag.
- **AKARI.** 0.161 +- 0.023 Jy at 9 micron in 2006-07, about half of what the 2010 fits predict there (0.32 to 0.38 Jy). The dust was there by 2006-07, and probably fainter.
- **WISE temperatures.** The table uses the filter curves. Treating each band as a single wavelength gives 13 to 18 K more. Taking away the UKIDSS stars within 6 arcsec (together about W1 = 14.7) gives less: 239 instead of 258 K in early 2021 and 275 instead of 287 K in early 2023. That is the largest possible correction, because the WISE star fitting removes part of the blend by itself. The page gives the filter-curve values with and without the neighbours; the rebound stays in each. Foreground dust of A_K 0.8 would add 4 to 28 K (4% or less from 2014 on). Grains with emissivity slope 1 would take off 6 to 10% from 2014 on, 13% in 2010. WISE reads stars this bright (W2 near 7) a little wrong; five steady stars nearby show less than 0.1 mag in W2.
- **Neighbours in WISE.** Their share of the 3.4 micron light is under 10% until 2018, 18% in early 2020, 28% in early 2021, 15% in early 2023 and could be all of it in April 2024. The temperature of that last visit is an upper limit.
- **SPHEREx.** Star images fitted to 335 single images from three visits (September 2025, spring 2026, September 2026). A glowing body alone gives 220, 222 and 210 K from 2.4 to 5.0 micron. Values below 3.8 micron are slightly negative (about -0.5 mJy) because the sky around the star holds other stars. With a constant offset as a third free number the fits improve and give 239, 239 and 227 K (errors 5 to 10 K); from 3.8 micron up they give 229, 228 and 217 K. A separate reading of the public DR1 all-sky cube from 4.35 to 5.0 micron, not attached, gives 195 +- 22 K. The page says roughly 220 K, uncertain by about 20 K. In 1999 the star gave 8 to 11 mJy in J, H and K, where SPHEREx now sees nothing.
- **Radio.** Four quick-look images of the VLA Sky Survey (Lacy et al. 2020; National Radio Astronomy Observatory) of 2017, 2020, 2023 and 2025 show nothing at 3 GHz above about 0.5 mJy. Not used on the page.
- **Light.** The fits of 2010 give 5 to 10 Suns x (distance in kpc)^2. The 4.6 micron light of October 2014 alone needs at least 7 Suns x (distance in kpc)^2 for a single glowing body of any temperature. Without a distance this does not separate a faint star from a luminous one. If the SPHEREx light of 2025-26 is read the same way, the total is 1.8 to 9.0 times that of 2010, depending on the grains and on the sky offset (`measure.py`).
- **Colours before it vanished.** In 1999, J-H 0.78 and H-K 0.47 do not fit a bare cool giant with ordinary foreground dust. A warm or hot star (A0 to F0) behind A_V of 6 to 7 comes closest for 1999 alone, but it does not fit r-i of 2.2 to 2.4 in 2004: 57 field stars with the same J-K (1.1 to 1.35) have a median r-i of 1.7, and none is as red. So either it was a cool star, perhaps with some hot dust, or it had reddened between 1999 and 2004. The two dates are five years apart and the star was changing.

## What it could be
- **Merger.** WISE colours of OGLE-2002-BLG-360, treated the same way, fall from about 450 K (2010) to 230 K (2024), close to this star; WISE is overexposed on that object until about 2021, so its earlier values are rough. V1309 Sco went the other way, from about 530 K (2014) to 700 K (2024).
- **Young star.** A climb of a decade followed by deep dust dimming can also be an eruption of a young star. Against it: no strong H-alpha in 2004, little or no extra light at 22 micron in 2010 (young stars usually keep cooler dust), and no listed star-forming region nearby: the nearest are 57 arcmin (Avedisova 2002) and 60 arcmin away (WISE HII regions, Anderson et al. 2014). The place does lie within the listed extent of the large dark cloud LDN 638, and a Planck cold clump is 13.5 arcmin away, so this is an argument, not a proof.
- **R Coronae Borealis star.** Those are bright most of the time; this one is missing on four red plates over 40 years.
- **Classical nova.** No 11-year climb is expected, and there was no strong H-alpha.
- **Active galaxy.** Edelson & Malkan (2012) list the star with a score of 1.194. The same formula applied to H-K of 2MASS (1999) and the colours of the WISE All-Sky catalogue (2010) gives 1.194 again (`measure.py`). It joins two states of the source that never existed at the same time.

## How it was found
2MASS stars with ordinary near-infrared colours were compared with AllWISE (2010) over the whole sky, looking for a strong new glow at 3.4 micron. V838 Mon came out first and V1309 Sco was recovered as well.

## Not done
SIMBAD was offline on 26 December 2026; its South African mirror answered on 24 December and had nothing within 57 arcsec. The UKIDSS images could not be fetched. The Transient Name Server was not searched. The list of variable WISE sources by Kang et al. (arXiv:2511.22071) was not searched. The catalogue of the WISE Transients Project had no table at IRSA on 26 December 2026. This star may well be in both. The VarWISE catalogue (Paz et al. 2026) does not list the star. A spectrum from 1 to 5 micron, and images from July 2004 to July 2008, would help most.
