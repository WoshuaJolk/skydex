---
id: roman-1089-north-america-nebula-eruptions
name: 'Brightening of the young star 2MASS J20570733+4337043 in the North America Nebula'
short_description: 'Young star 2MASS J20570733+4337043 is about 30 times brighter at 2.2 micron than in 2000; the cause is open'
claim: 'The young star 2MASS J20570733+4337043 in the North America Nebula was about 30 times brighter at 2.2 micron in 2025-2026 than in 2000. Its K magnitude was 13.25 in 2000 (2MASS), 12.14 in 2006 and 11.89 in 2011 (UKIDSS), and 9.54 between May 2025 and November 2026 (18 SPHEREx exposures). In Roman images of December 2026 its core is too bright to measure (K 10.6 or brighter). At 3.4 micron (WISE) it rose by 1.3 mag from 2010 to 2018-2024. It was already a published WISE variable (VarWISE); we found no earlier report of the rise in K. The cause is open, an eruption or clearing dust: its coarse SPHEREx spectrum does not decide it, and we have no K measurement between 2011 and 2025. It does not meet the rule we had set beforehand for a "long eruption candidate", and it was noticed in our image check, not by our selection. In the same search 37 other likely young stars changed by about 1 mag or more in K between 2006 or 2011 and December 2026; 10 of them are in none of the variability lists we checked.'
claim_type: candidate
status: candidate
kind: variable-star
moving: false
discoverer: '@lbillings-pixel with Claude (Anthropic)'
discovered_date: '2026-12-31'
viewer: figure
images:
  figure: findings/assets/roman-1089-north-america-nebula-eruptions/lead.webp
  figure_caption: 'Left: the star in 2006 (UKIDSS) and December 2026 (Roman), 12 arcsec wide, north up, east left, on one brightness scale. Right: its K and W1 magnitudes. Dotted lines cross gaps in the data; the date and shape of the rise in K are not known'
coords:
  ra_deg: 314.28053
  dec_deg: 43.61788
identifiers:
- '2MASS J20570733+4337043'
- '[RGS2011] 205707.32+433704.8'
- 'VarWISE J205707.32+433704.4'
summary_rows:
- label: K magnitude
  value: '13.25 (2000), 12.14 (2006), 11.89 (2011), 9.54 (2025-2026)'
  dim: '2MASS, UKIDSS, SPHEREx; we have no K data between 2011 and 2025'
- label: Rise in K
  value: '3.72 mag since 2000 (about 30 times), 2.35 mag since 2011'
- label: Roman, December 2026
  value: 'K 10.6 or brighter'
  dim: 'core too bright to measure; within 0.2 arcsec of the UKIDSS star'
- label: Cause
  value: 'Open: an eruption or clearing dust; its coarse SPHEREx spectrum does not decide it'
  dim: 'our own rule for a "long eruption candidate" is not met: 0.44 mag in WISE, 0.7 needed'
- label: Already known
  value: 'Class I young star (Rebull+ 2011); WISE variable (VarWISE, Paz+ 2026)'
- label: Other changed stars
  value: '37 likely young stars, 10 of them in none of the variability lists checked'
  dim: '323 more changed sources were not looked at and are in no claim'
credit:
  found_by: '@lbillings-pixel with Claude (Anthropic)'
  measured_by: '@lbillings-pixel with Claude (Anthropic)'
  observed_by: 'Nancy Grace Roman Space Telescope, Wide Field Instrument, program 1089; SPHEREx; UKIDSS Galactic Plane Survey (UKIRT); 2MASS; WISE and NEOWISE'
data:
  survey: Roman WFI program 1089 (F213, F184, F106); UKIDSS GPS; SPHEREx; 2MASS; WISE
  release: 'MAST public products as of 2026-12-31; UKIDSS DR11PLUS; SPHEREx images at IRSA as of 2026-12-31'
known_check:
  date: '2026-12-31'
  sources: [Skydex and its open PRs, SIMBAD, VizieR tables, VarWISE, VSX, arXiv, Zenodo, GitHub]
  result: 'Published WISE variable; no report of the rise in K found. TNS and the newest WISE table (arXiv 2511.22071) not checked'
reproduce:
  command: python3 findings/code/roman-1089-north-america-nebula-eruptions/verify.py findings/code/roman-1089-north-america-nebula-eruptions findings/roman-1089-north-america-nebula-eruptions.md
  files:
  - path: findings/code/roman-1089-north-america-nebula-eruptions/verify.py
    label: Recompute the numbers on this page from the tables (Python 3, no packages)
  - path: findings/code/roman-1089-north-america-nebula-eruptions/light_curve.csv
    label: Light curve of the star (2MASS, UKIDSS, SPHEREx, Roman, WISE)
  - path: findings/code/roman-1089-north-america-nebula-eruptions/spherex.csv
    label: Single SPHEREx exposures in K, with the comparison stars
  - path: findings/code/roman-1089-north-america-nebula-eruptions/spectrum.csv
    label: SPHEREx spectra (1.1 to 5 micron) of the star, HBC 722 and a neighbour of each
  - path: findings/code/roman-1089-north-america-nebula-eruptions/stars.csv
    label: The 41 changed stars kept by the image check
  - path: findings/code/roman-1089-north-america-nebula-eruptions/not_looked_at.csv
    label: The 323 changed sources we have not looked at
  - path: findings/code/roman-1089-north-america-nebula-eruptions/prereg.md
    label: Plan written before the search
  - path: findings/code/roman-1089-north-america-nebula-eruptions/amendments.md
    label: Every later change with its reason (A1 to A16)
---

## The star
| Date | K (Vega) | Source |
|---|---|---|
| June 2000 | 13.25 | 2MASS |
| July 2006 | 12.14 | UKIDSS |
| September 2011 | 11.89 | UKIDSS |
| May 2025 | 9.49 | SPHEREx, 5 exposures, at 2.16 micron |
| October 2025 | 9.51 | SPHEREx, 6 exposures, at 2.16 micron |
| May 2026 | 9.54 | SPHEREx, 3 exposures, at 2.16 micron |
| November 2026 | 9.59 | SPHEREx, 4 exposures, at 2.16 micron |
| December 2026 | 10.59 or brighter | Roman F213, core without a value |

- **It has stayed bright.** The four half-yearly SPHEREx values, over 17 months, lie within 0.11 mag. At 3.4 micron the star rose from 9.34 (2010) to 8.03 (median of 13 WISE visits from 2018 to 2024), with a dip to 9.19 in November 2015. WISE starts to saturate near this brightness, but for test stars of W1 7 to 8 its later visits agree with 2010 to 0.01 mag.
- **It is the same star.** The Roman catalogues have a source within 0.2 arcsec of the UKIDSS star in 3 of 3 exposures in F106, 3 of 3 in F184 and 1 of 3 in F213, where the overexposed image breaks into pieces.
- **The SPHEREx light is its own.** The pixels are 6 arcsec wide, but the only other UKIDSS source within 9 arcsec has K 16.3. A steady star in the same images (K 10.03) came out at 9.98. A fainter one (K 12.19) came out at 12.00, with a scatter of 0.33 mag in 6 exposures. Adding up the light without our fit gives 9.58 (possible in 16 of the 18 exposures); beyond 2.14 micron it is 0.1 mag fainter than the fit.
- **What was known.** Rebull+ 2011 list it as Class I, a star still deep in its envelope, in the "Gulf" cluster, where HBC 722 erupted in 2010. It is probably the far-infrared source IRS 7 of Bally+ 2014 (by position only). VarWISE gives a W1 amplitude of 0.55 mag and an automatic label "long-period variable" with 190 days. WISE looked only twice a year, so it can't fix such a period, and the few SPHEREx visits can't test it.

## The cause is open
**Clearing dust?** Thinning dust brightens a star most at short wavelengths. Two published dust laws (Indebetouw+ 2005, Nishiyama+ 2009) predict these rises for the one measured in K:

| Wavelength | Measured rise | From dust alone |
|---|---|---|
| J (1.25 micron), since 2006 | 4.7 mag | 6.9 to 8.3 |
| H (1.63 micron), since 2006 | 3.9 mag | 4.3 to 4.8 |
| 3.4 micron, 2010 to 2018-2024 | 1.3 mag | 1.3 to 1.4 |
| 4.6 micron, since 2010 | 0.3 mag | 1.0 to 1.1 |

Dust fits at 3.4 micron and nearly fits in H. In J and at 4.6 micron the star rose much less than predicted. The J test is weak, because the faint J light of 2006 may have been scattered. So a simple screen of thinning dust does not fit, but a more complex change in the dust is not excluded.

The rise in K used here is 2.76 mag since 2006 and 2.52 since 2011. The 2.35 above is for 2.16 micron; at 2.20 micron, the wavelength of the UKIDSS filter, the star has K 9.37. J, H and 4.6 micron are read from the SPHEREx spectrum in the same way, and a steady neighbour so read is off by at most 0.17 mag. The rise at 3.4 micron is from WISE, because SPHEREx flags the star as overflowing there; with those values kept it agrees with WISE (8.01 against 8.03). At 4.6 micron WISE was near saturation in 2010, but other stars as bright (W2 6 to 7) changed by only 0.04 mag between 2010 and its later visits.

- **The spectrum does not decide it.** FU Ori outbursts show water vapour in SPHEREx spectra (arXiv 2602.07129), so we fixed a rule before reading ours (A14). The star shows the band at 1.9 micron (15 per cent deep). The one at 1.4 micron (21 per cent, error 4) is at the limit of the rule: we asked for 5 sigma, our first run gave 4.9, and one with more random draws gives 5.3. Our test case, the outburst HBC 722, could not be used: all its 182 measurements carry an error flag (172 of them for overflow), and our code leaves those out. So by the plan we draw no conclusion. Seen only afterwards (A16): with the overflow values kept, HBC 722 shows both bands and a steady neighbour of our star shows neither. Cool giants show them too, so they would not prove an eruption.
- **Ice.** A dip at 4.25 micron (64 per cent) fits carbon dioxide ice in cold dust in front of the star. The steady neighbour shows a weaker one (24 per cent, error 6), so part of it may come from the cloud or from our method.
- **An eruption?** Gas falling onto such a star can make it brighter for decades. Nothing here proves that.
- **Our own rule is not met.** We had reserved the words "long eruption candidate" for likely young stars that rose by 1.5 mag or more in K and, in WISE, are at least 0.7 mag brighter in every visit of the last two years or more than in the median of all earlier visits. In K the star passes (2.35). In WISE it reaches 0.44, because the rise was gradual; every visit since November 2016 is at least 0.96 mag brighter than 2010. We kept the rule and don't use the words.
- **What would settle it:** a sharper infrared spectrum and any K image taken between 2012 and 2024. The WINTER survey observes this nebula in J and H (arXiv 2509.04560) and may have followed the rise.

## How it was found
We compared Roman images of the whole nebula with UKIDSS K images of 2005-2006 and 2010-2012. In our list this star was a *fade*, because the Roman catalogue has no good value for its saturated core. The blind image check called it brighter. It is therefore outside every count below. A search of 893,725 UKIDSS stars for the same fault, designed after this star was seen, found no second one.

By our plan the stars below would lead this page, because no star earned the words "long eruption candidate". The owner of this run asked for this star to lead. The word "eruptions" in the address of this page is the name of the search, not a result.

## Other changed stars
37 likely young stars changed: 30 faded and 7 brightened, by 0.87 to 2.52 mag on the images (30 of them by 1 mag or more). 6 were in the variability lists we began with and 21 more are in published tables of WISE variables. These 10 are in none:

| Star (J2000 position) | K 2006 | K 2011 | Change from 2006 to December 2026, on the images |
|---|---|---|---|
| J205019.16+444955.4 | 15.59 | 14.62 | 1.67 mag brighter |
| J205242.19+443412.2 | 15.62 | 15.76 | 1.44 mag brighter |
| J205658.47+434311.1 | 15.77 | 16.11 | 0.95 mag fainter |
| J205706.93+435125.9 | 13.51 | 13.84 | 0.96 mag fainter |
| J205419.26+445353.1 | 15.60 | no value | 0.98 mag fainter |
| J205412.85+443714.5 | 16.21 | 16.91 | 1.02 mag fainter |
| J205959.06+442409.3 | 14.24 | 14.59 | 1.05 mag fainter |
| J205848.96+442910.2 | 15.92 | 16.86 | 1.41 mag fainter |
| J205131.36+450553.1 | 12.77 | 12.77 | 1.57 mag fainter |
| J205608.34+433654.3 | 13.42 | no value | 2.03 mag fainter |

WISE cannot separate stars closer than about 6 arcsec: J205658.47+434311.1 lies 4.9 arcsec from a VarWISE source.

- **Long fade:** J205528.06+444728.1 faded by 2.1 mag in K and by 1.9 mag in WISE, where it has stayed faint since 2014. It is a published WISE variable (Petrosky+ 2021); we found no description of the fade. It is the only star besides the known J205009.41+442652.5 (Lucas+ 2017) that meets our words "long fade".
- **Not classified:** J205015.83+445539.6 and J205049.74+442340.1 have no UKIDSS star at their place. The second is Pelican IRS 17 of Bally+ 2014; we found nothing on the first. A third such source is an ordinary steady star that UKIDSS missed, and J205544.10+441220.5 is likely a giant.

## How sure
- **Tests before the list was opened.** Our code found 12 of 15 known variables again between the two UKIDSS dates. Only 6 of 727,897 measurements of ordinary stars showed a change, and 76 per cent of the changes planted at 1,751 young stars were found. The first run of that last test failed (61 per cent, 70 needed); we used the one repair the plan allowed (A7).
- **Image check.** An AI agent that saw only numbered images called none of 60 unchanged stars changed. It kept 41 of 60 candidates.
- **Fades with other causes.** Red stars far from the young ones also fade in the catalogues: 0.09 per cent of those with the best data and 0.8 per cent of the blended ones. At that rate up to 5 of the fades among 1,751 young stars would have nothing to do with youth; the image check will have removed some of them.
- **Changes after the list of 622 was opened.** We set aside 231 sources that were missing from only one UKIDSS epoch or were in 2MASS (A8) and 8 moving stars, and chose which 60 to look at (A9). The other 323 are in no claim.
- **"Likely young"** means listed as a candidate young star (33) or with infrared excess inside the cloud (4); the lists hold mostly candidates. A giant is not excluded: from WISE alone we recognised only 14 of 45 test Miras.
- **Three dates in K** don't show what kind of variation it is. We quote changes from the images, because the catalogues exaggerate them for some stars in nebula light.

## Not checked
TNS, papers citing Armond+ 2011, the variable list of arXiv 2511.22071 (not public yet) and Gaia alerts after January 2025. The Astronomer's Telegram was searched only through the web.

Commit hashes quoted in the plan are those of our private copy.

Code and history: https://github.com/lbillings-pixel/skydex/tree/a2f89e932096d128b46a9a92f8ef7a1b8600d898/analysis/roman-1089-north-america-nebula-eruptions
