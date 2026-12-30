---
id: seventeen-new-lights-euclid-dr1
name: "17 new points of light in Euclid DR1, not found on TNS"
batch_count: 17
short_description: "17 points of light in Euclid DR1, absent or far fainter in older ground pictures; 2 are on SkyDex already, none is typed"
claim: "A catalogue search of Euclid DR1 found the 17 points of light listed here. Older ground-based pictures of 2013 to 2021 show no light above 3 sigma at 13 of the places and only faint light, at least 3 magnitudes fainter, at four, and none is in the Transient Name Server's full public list of 30 December 2026. Two of them were on SkyDex before this page and are credited below. By their infrared colours six are possibly type Ia supernovae; for eleven the class can't be told. None has a type from a proper spectrum. The whole search caught only 2 of 30 known lights, a test set chosen after looking, and the parts of it that gave these 17 caught none of the 30, so this is a list and gives no count or rate."
claim_type: candidate
status: candidate
kind: transient-candidates
uat:
- Transient sources
- Supernovae
- Surveys
moving: false
discoverer: "Prashanth BN (@praz88)"
discovered_date: '2026-12-20'
viewer: figure
images:
  cutout: null
  fov_arcsec: 12
  survey: auto
  figure: findings/assets/seventeen-new-lights-euclid-dr1/seventeen.webp
  figure_caption: "Each of the 17, by its number in the table: left the older ground picture with its years, right Euclid's visible picture with its month and VIS magnitude. Each square is 12 arcsec wide, north up, east left. Euclid pictures: ESA Euclid/Euclid Consortium/NASA/DR1-2026, CC BY-NC 3.0 IGO. Ground pictures: Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0."
identifiers:
- 'Euclid DR1 -429722379575963226'
- 'Euclid DR1 -786650401301816712'
- 'Euclid DR1 -663655841344620481'
- 'Euclid DR1 -603570210312187744'
- 'Euclid DR1 1960356759651663030'
- 'Euclid DR1 1825451890720072266'
- 'Euclid DR1 -504796088587403733'
- 'Euclid DR1 -389811582527773078'
- 'Euclid DR1 -799542352543765807'
- 'Euclid DR1 -702215134584160586'
- 'Euclid DR1 -897384016454094362'
- 'Euclid DR1 -595714649531958082'
- 'Euclid DR1 -192502724528563311'
- 'Euclid DR1 -407968418376168699'
- 'Euclid DR1 -385674611371827728'
- 'Euclid DR1 -342580255314393340'
- 'Euclid DR1 -369988868329273689'
summary_rows:
- label: On this list
  value: 17 lights
  dim: 2 of them on SkyDex before (numbers 2 and 13)
- label: Possibly type Ia
  value: "6"
  dim: from infrared colours only; the sign is not proven
- label: Can't tell
  value: "11"
  dim: for number 2 the distance is open too
- label: What the search catches
  value: 2 of 30 known lights, all parts of the search together
  dim: the parts that gave these 17 caught none of the 30, so no count or rate follows from this list
reproduce:
  command: python3 findings/code/seventeen-new-lights-euclid-dr1/reproduce.py
  files:
  - path: findings/code/seventeen-new-lights-euclid-dr1/reproduce.py
    label: Recounts the numbers of this page from the table
  - path: findings/code/seventeen-new-lights-euclid-dr1/lights.csv
    label: The 17 lights with positions, days, magnitudes, older pictures, class and remarks
  data_inputs: "Euclid DR1 merged catalogue (wide survey) and mosaics from IRSA; Legacy Surveys DR10 and, in the north, DR9; TNS."
credit:
  observed_by: "ESA Euclid and the Euclid Consortium; DECam, Bok and Mayall telescopes (Legacy Surveys)"
  measured_by: "Prashanth BN, with AI agents (Claude, Anthropic) that wrote the programs, ran the analysis and drafted the text"
  found_by: "Prashanth BN (@praz88); number 13 was on SkyDex before by Craig Vander Galien (@CraigVG), and number 2 by Hendrik (@Ginandstocks)"
data:
  survey: "Euclid"
  release: "Euclid DR1"
  usage_rules: "Public data; a derived table and small cut-outs only. Euclid pictures and catalogue values: CC BY-NC 3.0 IGO. Ground pictures: CC BY 4.0. My own text, code and measurements: CC BY 4.0."
known_check:
  date: '2026-12-30'
  sources:
  - "Transient Name Server: its full public list of 30 December 2026, 00:00 UTC, by position within 10 arcsec; its search page on the same day"
  - "SkyDex, open and closed requests included; Zenodo, GitHub, Hugging Face, arXiv (through DataCite) and the web (30 December 2026)"
  - "SIMBAD (copy with papers to April 2026); AAVSO's index of variable stars, VSX (30 December 2026)"
  result: "Not found on TNS on 30 December 2026: its full public list, made at 00:00 UTC that day (221,561 objects), holds none of the 17. As a test I laid all 18 known lights from my search over it: 16 are there, among them the 8 I had named beforehand as the test. The other two, ASASSN-25as and ZTF25aanjifw, stand in other public lists and not on TNS, so a light missing on TNS can still be known elsewhere. I rely on that list, not on TNS's search page: there two rounds gave nothing for the 17 but missed 2 of the same 8, and a third round missed all 4 known transients in it. A report made later, or kept private, would not show. SkyDex has two of the 17: number 13 in euclid-transient-pair (Craig Vander Galien, 16 December 2026) and number 2 in euclid-four-transients-hendrik (Hendrik, 27 December 2026). None of the 17 is in the other lists made from the same Euclid data that I found: Ian King's 28 candidates (TNS AstroNote 2026-381, 16 December 2026), Brian Jordan's space-rubin-2026-supernova-catalog (SkyDex, 24 December 2026) and Mark Pais's two (doi:10.5281/zenodo.24960230, 8 December 2026). Mark Pais's third light, a likely supernova seen on 7 and 9 February 2025 (doi:10.5281/zenodo.24959539, 8 December 2026, since withdrawn by its author as a duplicate), is none of the 17 either; TNS already had it as AT 2025aeo. Neither SIMBAD nor VSX has an entry for any of the 17. Nor is any of them among the six lights from Euclid DR1 that Giuseppe Conzo reported to TNS on 23 December 2026 (AT 2024aimh, AT 2024aimi, AT 2024aimj, AT 2024aimk, AT 2024aiml and AT 2025anfe). The other Euclid lists and pages I found cover single deep or Roman fields that hold none of the 17, such as TNS AstroNote 2026-404."
reported_to: "not reported to TNS"
---

## Plain-language summary
Euclid's pictures of 2024 and 2025 hold 17 points of light that are missing or far fainter in older pictures of the same places. They look like exploding stars or other outbursts, but none has been confirmed; the list is here so that others can match them or look again.

## Introduction
Sixteen of the 17 were seen on one day only, so nobody can tell from Euclid alone how they went on. **This is a list, not a count:** the same search, all parts together, caught only 2 of 30 known lights that were reported at magnitude 20 or brighter within about two weeks of Euclid's visit. Of 45 such lights I left out 10 outside the catalogue I searched and 5 that Gaia had seen. I chose the 30 after looking; the count I had set beforehand, known lights with a Euclid entry at VIS 20.5 or brighter, gives 2 of 13. Both came from the part of the search for lights brighter than VIS 19.5. The parts for fainter lights, which gave these 17, caught none of the 30.

## Methods
I compared points in Euclid's DR1 catalogue brighter than VIS 21.5 with Gaia and with older ground-based pictures, and judged the survivors by eye. The rules for the brighter lights were set after a trial patch; for the fainter ones (numbers 5 to 17) the new measurement in the older pictures, the 3-sigma cut for "new" and the judgement by eye came after I had looked at the pictures. No false lights were planted in the images themselves. "Possibly type Ia" means a dip in the J band that no smoothly glowing body has (Y-J of -0.60 or lower, AB, and at least two errors below -0.47). This rule was fixed before the colours of these lights were read, but it is not proven: in the blind test 2 of 3 usable type Ia supernovae showed the dip, and my bar was 4 in 5. I completed this count after looking, as I had first missed visits to the third. Types Ib and Ic can show the dip too.

## Results
The table lights.csv gives positions (ICRS), days, Euclid magnitudes in VIS, Y, J and H, the older pictures with their dates and depth, the class and a remark. In short (AB magnitudes):

| No. | Euclid DR1 number | RA (deg) | Dec (deg) | Seen (UTC) | VIS | Y | J | H | Class |
|---:|---|---:|---:|---|---:|---:|---:|---:|---|
| 1 | -429722379575963226 | 42.97224 | -57.59632 | 2024-06-30 | 19.92 | 20.45 | 20.77 | 21.15 | can't tell |
| 2 | -786650401301816712 | 78.66504 | -30.18167 | 2024-09-10 | 19.63 | 19.39 | 19.44 | 19.67 | can't tell |
| 3 | -663655841344620481 | 66.36558 | -34.46205 | 2024-08-27 | 20.01 | 20.94 | 21.91 | 22.06 | possibly type Ia |
| 4 | -603570210312187744 | 60.35702 | -31.21877 | 2025-02-10 | 20.24 | 21.06 | 21.76 | 22.04 | possibly type Ia |
| 5 | 1960356759651663030 | 196.03568 | 65.16630 | 2025-05-08 | 21.30 | 21.35 | 21.57 | 21.80 | can't tell |
| 6 | 1825451890720072266 | 182.54519 | 72.00723 | 2025-04-24 | 21.33 | 21.07 | 22.11 | 22.23 | possibly type Ia |
| 7 | -504796088587403733 | 50.47961 | -58.74037 | 2024-07-04 | 21.28 | 21.35 | 21.57 | 21.81 | can't tell |
| 8 | -389811582527773078 | 38.98116 | -52.77731 | 2024-07-02 | 20.68 | 20.48 | 20.55 | 20.72 | can't tell |
| 9 | -799542352543765807 | 79.95423 | -54.37658 | 2024-02-24 | 21.43 | 21.70 | 22.20 | 22.72 | can't tell |
| 10 | -702215134584160586 | 70.22151 | -58.41606 | 2024-07-30 | 20.98 | 21.79 | 22.45 | 22.81 | possibly type Ia |
| 11 | -897384016454094362 | 89.73840 | -45.40944 | 2024-09-25 | 21.24 | 21.34 | 22.80 | 22.42 | possibly type Ia |
| 12 | -595714649531958082 | 59.57147 | -53.19581 | 2024-07-26 | 21.34 | 21.46 | 21.76 | 22.04 | can't tell |
| 13 | -192502724528563311 | 19.25027 | -52.85633 | 2024-12-07, 2024-12-09 | 21.20 | 21.67 | 22.02 | 22.59 | can't tell |
| 14 | -407968418376168699 | 40.79684 | -37.61687 | 2025-01-12 | 20.49 | 20.82 | 21.08 | 21.45 | can't tell |
| 15 | -385674611371827728 | 38.56746 | -37.18277 | 2025-01-10 | 21.01 | 21.59 | 22.00 | 22.54 | can't tell |
| 16 | -342580255314393340 | 34.25803 | -31.43933 | 2025-01-09 | 21.36 | 22.06 | 22.66 | 22.98 | possibly type Ia |
| 17 | -369988868329273689 | 36.99889 | -32.92737 | 2025-01-11 | 21.17 | 20.97 | 21.15 | 21.42 | can't tell |

The errors in lights.csv are at least 0.04 mag, and the common scale adds up to about 0.1 mag.

**Faint older light:** at four places the older pictures hold light above 3 sigma: number 3 (3.7 sigma in g, 3.5 in r), 4 (3.7 in r), 8 (3.1 in z) and 17 (4.9 in r, about magnitude 24.7). It is at least 3 magnitudes fainter than what Euclid saw. At 4 and 17 a faint source or galaxy lies within 2.1 arcsec.

- **2:** on SkyDex by Hendrik as a possible superluminous supernova. Its distance is open: one broad line at 1.52 micron fits redshift 1.31, but about 0.18 is not excluded, nor is helium at redshift 0.40. At 1.31 a flaring galaxy centre is as good an explanation.
- **3:** a faint source lies about 1 arcsec west of it in Euclid's picture, and the older picture has a faint smudge on the same side. It may be the light's galaxy and the source of the older light.
- **4:** an older faint source (DES magnitude 24.28) lies 0.21 arcsec from its place, with a weak colour distance of redshift 2.44 +- 0.77. If that is its galaxy and the distance is right, type Ia is wrong.
- **9:** my rule called it a star that had moved in. The picture shows the older source, a galaxy, still in its place, so I overruled the rule after looking. A faint straight streak, as satellites leave them, runs about 1.5 arcsec east of it in Euclid's visible picture; the light itself is a round point and shows in Y, J and H too.
- **10:** seen in one Euclid visible exposure only, with a normal halo and clear infrared light. A few pixels in its middle are blank in that picture, so its visible magnitude may miss a little light.
- **13:** on SkyDex by Craig Vander Galien before my search; it brightened by about 0.2 mag in two days.
- **15:** the bright object 10.2 arcsec away is a star of the Milky Way, not a host galaxy.
- **16:** at the very edge of the type Ia rule. For 10 and 16 a type IIn supernova is not excluded either.

**Did a star simply move there?** For the 15 southern lights a look at the NOIRLab catalogue NSC DR2 found no star within 15 arcsec whose clear motion leads to the place; a star without a measured motion would not show. For the two northern ones (5 and 6) that catalogue has little or nothing. I looked them up in Pan-STARRS DR2 and Gaia DR4 and found no star that had moved there (one source my rule flagged beside number 6 is still in its place). But the same Pan-STARRS look-up found only 10 of 26 known fast stars, so for these two the motion counts as **not checked**. That test was my second try: the first sample of fast stars turned out to be false and was replaced after it failed.

**Left out:** a third northern light, Euclid 1441934668729628576 (144.19347, +72.96286, VIS 20.9 on 13 October 2024), came out of the same search. My rule for moved-in stars flagged it: Pan-STARRS has a source 8.8 arcsec away that Euclid no longer shows. That source was recorded within one hour of one night in January 2015 only, so it was hardly a star and the flag is probably false, but I keep to the rule. I found this light on no list either.

## Discussion
None of the 17 has a type from a proper spectrum. When does the dip show? I counted this after looking. Of 16 typed type Ia supernovae measured in Euclid's pictures I kept the eight that were seen 8 to 50 days after discovery, with all visits within two days, and clear of their galaxy. Five of them show the dip, all at day 26 or later; the three seen before day 15 do not. These eight are no independent test: the limits of the rule were chosen on them, among others. The blind test adds three: SN 2024xom showed it at all 18 usable visits between day 45.5 and day 49.8, and SN 2025ixn at day 20.8; SN 2024pvw did not at its only usable visit, day 12.7. Four other visits do not count by my rule, because one band has only exposures with warning flags: SN 2024pvw at day 31.8 and two of SN 2024xom, which look like a dip, and SN 2025ixn at day 12.9, which does not. So young ones can hide among the eleven. A deep picture and a spectrum of number 2 would settle its distance; for the others, a match with another survey's pictures of the same weeks would help most. Two starts: the ground camera DECam saw number 13 about 7.9 hours before Euclid, 0.15 arcsec from the place (Craig Vander Galien's page); I measured magnitude 21.0 +- 0.1 in that violet picture. A DECam picture taken 20 days before Euclid's shows light at the place of number 4 at only 4 sigma (r 21.9 +- 0.3), which is not firm.

Claude (Anthropic) was used, at my direction, to write the analysis code, analyze the data, make the figures, search the literature, and draft this text. I reviewed the text and take responsibility for it. My text, code and measurements: CC BY 4.0. The Euclid pictures and catalogue values stay under Euclid's licence, CC BY-NC 3.0 IGO. This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026, https://doi.org/10.57780/esa-d079c51.
