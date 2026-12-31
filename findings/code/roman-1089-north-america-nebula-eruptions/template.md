---
id: roman-1089-north-america-nebula-eruptions
name: 'Brightening of the young star 2MASS J20570733+4337043 in the North America Nebula'
short_description: 'Young star 2MASS J20570733+4337043 is about {f30} times brighter at 2.2 micron than in 2000; the cause is open'
claim: 'The young star 2MASS J20570733+4337043 in the North America Nebula was about {f30} times brighter at 2.2 micron in 2025-2026 than in 2000. Its K magnitude was {k00} in 2000 (2MASS), {k06} in 2006 and {k11} in 2011 (UKIDSS), and {k26} between {sp0} and {sp1} ({nk} SPHEREx exposures). In Roman images of December 2026 its core is too bright to measure (K {kr} or brighter). At 3.4 micron (WISE) it rose by {dw1} mag from 2010 to 2018-2024. It was already a published WISE variable (VarWISE); we found no earlier report of the rise in K. The cause is open, an eruption or clearing dust: its coarse SPHEREx spectrum does not decide it, and we have no K measurement between 2011 and 2025. It does not meet the rule we had set beforehand for a "long eruption candidate", and it was noticed in our image check, not by our selection. In the same search {ny} other likely young stars changed by about 1 mag or more in K between 2006 or 2011 and December 2026; {nnone} of them are in none of the variability lists we checked.'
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
  ra_deg: {ra}
  dec_deg: {dec}
identifiers:
- '2MASS J20570733+4337043'
- '[RGS2011] 205707.32+433704.8'
- '{varwise}'
summary_rows:
- label: K magnitude
  value: '{k00} (2000), {k06} (2006), {k11} (2011), {k26} (2025-2026)'
  dim: '2MASS, UKIDSS, SPHEREx; we have no K data between 2011 and 2025'
- label: Rise in K
  value: '{r00} mag since 2000 (about {f30} times), {r11} mag since 2011'
- label: Roman, December 2026
  value: 'K {kr} or brighter'
  dim: 'core too bright to measure; within {offup} arcsec of the UKIDSS star'
- label: Cause
  value: 'Open: an eruption or clearing dust; its coarse SPHEREx spectrum does not decide it'
  dim: 'our own rule for a "long eruption candidate" is not met: {rule} mag in WISE, {need} needed'
- label: Already known
  value: 'Class I young star (Rebull+ 2011); WISE variable (VarWISE, Paz+ 2026)'
- label: Other changed stars
  value: '{ny} likely young stars, {nnone} of them in none of the variability lists checked'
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
    label: The {nkept} changed stars kept by the image check
  - path: findings/code/roman-1089-north-america-nebula-eruptions/not_looked_at.csv
    label: The {nnot} changed sources we have not looked at
  - path: findings/code/roman-1089-north-america-nebula-eruptions/prereg.md
    label: Plan written before the search
  - path: findings/code/roman-1089-north-america-nebula-eruptions/amendments.md
    label: Every later change with its reason (A1 to A16)
---

## The star
| Date | K (Vega) | Source |
|---|---|---|
{ktable}

- **It has stayed bright.** The four half-yearly SPHEREx values, over {spm} months, lie within {spr} mag. At 3.4 micron the star rose from {w10} (2010) to {w18} (median of {nw18} WISE visits from 2018 to 2024), with a dip to {wdip} in {wdipy}. WISE starts to saturate near this brightness, but for test stars of W1 7 to 8 its later visits agree with 2010 to {sat} mag.
- **It is the same star.** The Roman catalogues have a source within {offup} arcsec of the UKIDSS star in {n106} of 3 exposures in F106, {n184} of 3 in F184 and {n213} of 3 in F213, where the overexposed image breaks into pieces.
- **The SPHEREx light is its own.** The pixels are 6 arcsec wide, but the only other UKIDSS source within 9 arcsec has K {nb9}. A steady star in the same images (K {c0}) came out at {c1}. A fainter one (K {f0}) came out at {f1}, with a scatter of {f2} mag in {f3} exposures. Adding up the light without our fit gives {ap216} (possible in {nap} of the {nk} exposures); beyond 2.14 micron it is {apl} mag fainter than the fit.
- **What was known.** Rebull+ 2011 list it as Class I, a star still deep in its envelope, in the "Gulf" cluster, where HBC 722 erupted in 2010. It is probably the far-infrared source IRS 7 of Bally+ 2014 (by position only). VarWISE gives a W1 amplitude of {vwa} mag and an automatic label "long-period variable" with {vwp} days. WISE looked only twice a year, so it can't fix such a period, and the few SPHEREx visits can't test it.

## The cause is open
**Clearing dust?** Thinning dust brightens a star most at short wavelengths. Two published dust laws (Indebetouw+ 2005, Nishiyama+ 2009) predict these rises for the one measured in K:

| Wavelength | Measured rise | From dust alone |
|---|---|---|
| J (1.25 micron), since 2006 | {dj} mag | {pj0} to {pj1} |
| H (1.63 micron), since 2006 | {dh} mag | {ph0} to {ph1} |
| 3.4 micron, 2010 to 2018-2024 | {dw1} mag | {p10} to {p11} |
| 4.6 micron, since 2010 | {dw2} mag | {p20} to {p21} |

Dust fits at 3.4 micron and nearly fits in H. In J and at 4.6 micron the star rose much less than predicted. The J test is weak, because the faint J light of 2006 may have been scattered. So a simple screen of thinning dust does not fit, but a more complex change in the dust is not excluded.

The rise in K used here is {dk} mag since 2006 and {dk11} since 2011. The {r11} above is for 2.16 micron; at 2.20 micron, the wavelength of the UKIDSS filter, the star has K {k220}. J, H and 4.6 micron are read from the SPHEREx spectrum in the same way, and a steady neighbour so read is off by at most {emax} mag. The rise at 3.4 micron is from WISE, because SPHEREx flags the star as overflowing there; with those values kept it agrees with WISE ({w1s} against {w18}). At 4.6 micron WISE was near saturation in 2010, but other stars as bright (W2 6 to 7) changed by only {sat2} mag between 2010 and its later visits.

- **The spectrum does not decide it.** FU Ori outbursts show water vapour in SPHEREx spectra (arXiv 2602.07129), so we fixed a rule before reading ours (A14). The star shows the band at 1.9 micron ({d19} per cent deep). The one at 1.4 micron ({d14} per cent, error {e14}) is at the limit of the rule: we asked for 5 sigma, our first run gave {s500}, and one with more random draws gives {s30k}. Our test case, the outburst HBC 722, could not be used: all its {nh} measurements carry an error flag ({nho} of them for overflow), and our code leaves those out. So by the plan we draw no conclusion. Seen only afterwards (A16): with the overflow values kept, HBC 722 shows both bands and a steady neighbour of our star shows neither. Cool giants show them too, so they would not prove an eruption.
- **Ice.** A dip at 4.25 micron ({dco} per cent) fits carbon dioxide ice in cold dust in front of the star. The steady neighbour shows a weaker one ({dcon} per cent, error {econ}), so part of it may come from the cloud or from our method.
- **An eruption?** Gas falling onto such a star can make it brighter for decades. Nothing here proves that.
- **Our own rule is not met.** We had reserved the words "long eruption candidate" for likely young stars that rose by {ek} mag or more in K and, in WISE, are at least {need} mag brighter in every visit of the last {eyr} years or more than in the median of all earlier visits. In K the star passes ({r11}). In WISE it reaches {rule}, because the rise was gradual; every visit since {rulefrom} is at least {vs10} mag brighter than 2010. We kept the rule and don't use the words.
- **What would settle it:** a sharper infrared spectrum and any K image taken between 2012 and 2024. The WINTER survey observes this nebula in J and H (arXiv 2509.04560) and may have followed the rise.

## How it was found
We compared Roman images of the whole nebula with UKIDSS K images of 2005-2006 and 2010-2012. In our list this star was a *fade*, because the Roman catalogue has no good value for its saturated core. The blind image check called it brighter. It is therefore outside every count below. A search of {ntb} UKIDSS stars for the same fault, designed after this star was seen, found no second one.

By our plan the stars below would lead this page, because no star earned the words "long eruption candidate". The owner of this run asked for this star to lead. The word "eruptions" in the address of this page is the name of the search, not a result.

## Other changed stars
{ny} likely young stars changed: {nfa} faded and {nbr} brightened, by {imin} to {imax} mag on the images ({im1} of them by 1 mag or more). {nk0} were in the variability lists we began with and {npub} more are in published tables of WISE variables. These {nnone} are in none:

| Star (J2000 position) | K 2006 | K 2011 | Change from 2006 to December 2026, on the images |
|---|---|---|---|
{ntable}

WISE cannot separate stars closer than about 6 arcsec: {nw} lies {nws} arcsec from a VarWISE source.

- **Long fade:** {fade} faded by {faded} mag in K and by {fadew} mag in WISE, where it has stayed faint since {fadey}. It is a published WISE variable (Petrosky+ 2021); we found no description of the fade. It is the only star besides the known {fade2} (Lucas+ 2017) that meets our words "long fade".
- **Not classified:** {u1} and {u2} have no UKIDSS star at their place. The second is Pelican IRS 17 of Bally+ 2014; we found nothing on the first. A third such source is an ordinary steady star that UKIDSS missed, and {giant} is likely a giant.

## How sure
- **Tests before the list was opened.** Our code found {g1} of {g1of} known variables again between the two UKIDSS dates. Only {g2} of {g2n} measurements of ordinary stars showed a change, and {g3} per cent of the changes planted at {g3n} young stars were found. The first run of that last test failed ({g3a} per cent, 70 needed); we used the one repair the plan allowed (A7).
- **Image check.** An AI agent that saw only numbered images called none of {ncon} unchanged stars changed. It kept {nkept} of {ncand} candidates.
- **Fades with other causes.** Red stars far from the young ones also fade in the catalogues: {fa} per cent of those with the best data and {fb} per cent of the blended ones. At that rate up to {ch} of the fades among {g3n} young stars would have nothing to do with youth; the image check will have removed some of them.
- **Changes after the list of {nopen} was opened.** We set aside {ngap} sources that were missing from only one UKIDSS epoch or were in 2MASS (A8) and {nmov} moving stars, and chose which {ncand} to look at (A9). The other {nnot} are in no claim.
- **"Likely young"** means listed as a candidate young star ({nlist}) or with infrared excess inside the cloud ({nexc}); the lists hold mostly candidates. A giant is not excluded: from WISE alone we recognised only {mira} of {miran} test Miras.
- **Three dates in K** don't show what kind of variation it is. We quote changes from the images, because the catalogues exaggerate them for some stars in nebula light.

## Not checked
TNS, papers citing Armond+ 2011, the variable list of arXiv 2511.22071 (not public yet) and Gaia alerts after January 2025. The Astronomer's Telegram was searched only through the web.

Commit hashes quoted in the plan are those of our private copy.

{code_line}
