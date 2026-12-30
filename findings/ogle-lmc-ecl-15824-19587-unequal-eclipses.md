---
id: ogle-lmc-ecl-15824-19587-unequal-eclipses
name: "Two LMC eclipsing pairs with unequal eclipses: OGLE-LMC-ECL-15824 and OGLE-LMC-ECL-19587"
short_description: "Two known star pairs with one long and one short eclipse that two plain stars did not fit in our tests"
claim: "In our tests two plain stars on a stretched orbit do not fit two known eclipsing pairs of the Large Magellanic Cloud: OGLE-LMC-ECL-15824 because of its colours, OGLE-LMC-ECL-19587 because of the shape of its light curve and its colours. What eclipses them is open, and nothing here shows a disc."
claim_type: follow-up of known objects
kind: eclipsing-binary
uat:
- Eclipsing binary stars
- Large Magellanic Cloud
moving: false
discoverer: "Prashanth BN (@praz88)"
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
coords:
  ra_deg: 81.674083
  dec_deg: -70.626806
  epoch_mjd: null
identifiers:
- OGLE-LMC-ECL-15824
- MACHO 7.7537.254
- Gaia DR4 4651865643644696960
- OGLE-LMC-ECL-19587
- MACHO 81.8756.43
- Gaia DR4 4657245902002039296
summary_rows:
- label: Periods
  value: 38.03 d (15824) and 84.04 d (19587)
  dim: from OGLE; both pairs were known
- label: Long eclipse over short, in time
  value: 2.7 (15824) and 3.5 (19587)
  dim: at half depth
- label: Two plain stars, shape alone
  value: 15824 fits (reduced chi2 0.91); 19587 does not (1.81)
  dim: limit 1.14
- label: Two plain stars, colours
  value: chi2 +86 (15824) and +350 (19587)
  dim: ten ordinary pairs +14.7 at most, 8 of them under the limit of 10; all at our middle choice of limb darkening
- label: Dark body instead
  value: 15824 about as good; 19587 closer, but does not fit
  dim: no proof of a disc
viewer_data:
  export_pill: "OGLE-IV I band, folded on 38.03 d and 84.04 d"
  plot:
    mode: phase
    title: "One long and one short eclipse in each orbit"
    x_label: "Part of the orbit (0 = middle of the long eclipse)"
    y_label: "Fainter by (magnitudes, I band)"
    invert_y: true
    series:
    - label: "OGLE-LMC-ECL-15824"
      color: '#2a78d6'
      style: points
      points: [[-0.2475, -0.002], [-0.2425, -0.021], [-0.2375, -0.0195], [-0.2325, -0.015], [-0.2275, -0.0105], [-0.2225, -0.011], [-0.2175, -0.005], [-0.2125, -0.013], [-0.2075, -0.01], [-0.2025, -0.012], [-0.1975, -0.008], [-0.1925, -0.003], [-0.1875, -0.0005], [-0.1825, 0.0], [-0.1775, -0.003], [-0.1725, -0.009], [-0.1675, -0.007], [-0.1625, 0.005], [-0.1575, 0.012], [-0.1525, 0.006], [-0.1475, 0.009], [-0.1425, 0.006], [-0.1375, 0.018], [-0.1325, 0.019], [-0.1275, 0.021], [-0.1225, 0.021], [-0.1175, 0.016], [-0.1125, 0.016], [-0.1075, 0.0305], [-0.1025, 0.031], [-0.0975, 0.034], [-0.0925, 0.04], [-0.0875, 0.051], [-0.0825, 0.067], [-0.0775, 0.081], [-0.0725, 0.1065], [-0.0675, 0.1315], [-0.0625, 0.141], [-0.0575, 0.1745], [-0.0525, 0.1915], [-0.0475, 0.23], [-0.0425, 0.253], [-0.0375, 0.2665], [-0.0325, 0.272], [-0.0275, 0.282], [-0.0225, 0.302], [-0.0175, 0.3205], [-0.0125, 0.316], [-0.0075, 0.303], [-0.0025, 0.3145], [0.0025, 0.3115], [0.0075, 0.318], [0.0125, 0.321], [0.0175, 0.328], [0.0225, 0.2975], [0.0275, 0.3], [0.0325, 0.29], [0.0375, 0.264], [0.0425, 0.242], [0.0475, 0.237], [0.0525, 0.1875], [0.0575, 0.191], [0.0625, 0.143], [0.0675, 0.12], [0.0725, 0.1055], [0.0775, 0.081], [0.0825, 0.074], [0.0875, 0.052], [0.0925, 0.046], [0.0975, 0.0405], [0.1025, 0.026], [0.1075, 0.036], [0.1125, 0.027], [0.1175, 0.021], [0.1225, 0.0125], [0.1275, 0.0125], [0.1325, 0.0175], [0.1375, 0.018], [0.1425, 0.01], [0.1475, 0.011], [0.1525, 0.003], [0.1575, 0.0105], [0.1625, 0.006], [0.1675, 0.0095], [0.1725, 0.014], [0.1775, -0.0115], [0.1825, -0.004], [0.1875, -0.003], [0.1925, -0.002], [0.1975, 0.0], [0.2025, -0.005], [0.2075, -0.011], [0.2125, -0.011], [0.2175, -0.015], [0.2225, 0.003], [0.2275, -0.0135], [0.2325, -0.013], [0.2375, -0.01], [0.2425, -0.021], [0.2475, -0.01], [0.2525, -0.019], [0.2575, -0.021], [0.2625, -0.0175], [0.2675, -0.012], [0.2725, -0.015], [0.2775, -0.021], [0.2825, -0.009], [0.2875, -0.0105], [0.2925, -0.008], [0.2975, -0.004], [0.3025, -0.008], [0.3075, -0.012], [0.3125, -0.009], [0.3175, -0.002], [0.3225, 0.0], [0.3275, -0.004], [0.3325, 0.003], [0.3375, 0.003], [0.3425, 0.0085], [0.3475, 0.012], [0.3525, 0.007], [0.3575, -0.001], [0.3625, 0.003], [0.3675, 0.005], [0.3725, 0.013], [0.3775, 0.02], [0.3825, 0.026], [0.3875, 0.014], [0.3925, 0.0215], [0.3975, 0.027], [0.4025, 0.034], [0.4075, 0.035], [0.4125, 0.0365], [0.4175, 0.0275], [0.4225, 0.033], [0.4275, 0.0355], [0.4325, 0.036], [0.4375, 0.026], [0.4425, 0.04], [0.4475, 0.0415], [0.4525, 0.05], [0.4575, 0.049], [0.4625, 0.045], [0.4675, 0.05], [0.4725, 0.051], [0.4775, 0.094], [0.4825, 0.117], [0.4875, 0.113], [0.4925, 0.1185], [0.4975, 0.122], [0.5025, 0.124], [0.5075, 0.129], [0.5125, 0.126], [0.5175, 0.113], [0.5225, 0.063], [0.5275, 0.047], [0.5325, 0.052], [0.5375, 0.051], [0.5425, 0.032], [0.5475, 0.032], [0.5525, 0.048], [0.5575, 0.0425], [0.5625, 0.04], [0.5675, 0.034], [0.5725, 0.039], [0.5775, 0.035], [0.5825, 0.0315], [0.5875, 0.0375], [0.5925, 0.03], [0.5975, 0.02], [0.6025, 0.025], [0.6075, 0.03], [0.6125, 0.026], [0.6175, 0.02], [0.6225, 0.011], [0.6275, 0.02], [0.6325, 0.01], [0.6375, 0.016], [0.6425, 0.012], [0.6475, 0.009], [0.6525, 0.002], [0.6575, -0.002], [0.6625, 0.006], [0.6675, 0.0065], [0.6725, -0.005], [0.6775, 0.0], [0.6825, -0.0115], [0.6875, -0.012], [0.6925, 0.001], [0.6975, -0.009], [0.7025, -0.0145], [0.7075, -0.0075], [0.7125, -0.012], [0.7175, -0.003], [0.7225, -0.0115], [0.7275, -0.019], [0.7325, -0.0175], [0.7375, -0.013], [0.7425, -0.0045], [0.7475, -0.017]]
    - label: "OGLE-LMC-ECL-19587"
      color: '#e8a33d'
      style: points
      points: [[-0.2475, -0.009], [-0.2425, -0.007], [-0.2375, -0.006], [-0.2325, -0.0065], [-0.2275, -0.005], [-0.2225, -0.007], [-0.2175, -0.006], [-0.2125, -0.006], [-0.2075, -0.002], [-0.2025, -0.0045], [-0.1975, -0.005], [-0.1875, -0.002], [-0.1825, -0.0015], [-0.1775, -0.001], [-0.1725, 0.0005], [-0.1675, -0.002], [-0.1625, 0.003], [-0.1575, 0.009], [-0.1525, 0.0035], [-0.1475, 0.007], [-0.1425, 0.007], [-0.1375, 0.008], [-0.1325, 0.01], [-0.1275, 0.008], [-0.1225, 0.012], [-0.1175, 0.0115], [-0.1125, 0.013], [-0.1075, 0.018], [-0.1025, 0.0155], [-0.0975, 0.025], [-0.0925, 0.035], [-0.0875, 0.045], [-0.0825, 0.0875], [-0.0775, 0.097], [-0.0725, 0.158], [-0.0675, 0.177], [-0.0625, 0.209], [-0.0575, 0.2435], [-0.0525, 0.257], [-0.0475, 0.294], [-0.0425, 0.319], [-0.0325, 0.369], [-0.0275, 0.384], [-0.0225, 0.4], [-0.0175, 0.407], [-0.0125, 0.42], [-0.0075, 0.413], [-0.0025, 0.41], [0.0025, 0.412], [0.0075, 0.4185], [0.0125, 0.4265], [0.0175, 0.422], [0.0275, 0.4015], [0.0325, 0.3905], [0.0375, 0.352], [0.0425, 0.336], [0.0475, 0.2795], [0.0525, 0.254], [0.0625, 0.188], [0.0675, 0.173], [0.0725, 0.132], [0.0775, 0.128], [0.0825, 0.091], [0.0875, 0.084], [0.0925, 0.077], [0.0975, 0.052], [0.1025, 0.048], [0.1075, 0.034], [0.1125, 0.032], [0.1175, 0.0205], [0.1225, 0.022], [0.1275, 0.0205], [0.1325, 0.013], [0.1375, 0.014], [0.1425, 0.0115], [0.1475, 0.01], [0.1525, 0.013], [0.1575, 0.0065], [0.1625, 0.007], [0.1675, 0.005], [0.1725, 0.004], [0.1775, -0.003], [0.1825, 0.003], [0.1875, 0.004], [0.1925, 0.0], [0.1975, -0.001], [0.2025, -0.006], [0.2075, -0.005], [0.2125, -0.002], [0.2175, -0.003], [0.2225, -0.0025], [0.2275, -0.0055], [0.2325, -0.0075], [0.2375, -0.003], [0.2425, -0.008], [0.2475, -0.011], [0.2525, -0.0065], [0.2575, -0.0075], [0.2625, -0.003], [0.2675, -0.009], [0.2725, -0.005], [0.2775, -0.006], [0.2875, -0.006], [0.2925, -0.006], [0.2975, -0.003], [0.3025, -0.003], [0.3075, -0.009], [0.3125, -0.004], [0.3175, -0.003], [0.3225, -0.001], [0.3275, -0.004], [0.3325, 0.0], [0.3375, 0.001], [0.3475, 0.001], [0.3525, 0.0015], [0.3575, 0.0035], [0.3625, 0.0065], [0.3675, 0.009], [0.3725, 0.007], [0.3775, 0.005], [0.3825, 0.01], [0.3875, 0.009], [0.3925, 0.007], [0.3975, 0.013], [0.4025, 0.009], [0.4075, 0.013], [0.4125, 0.013], [0.4175, 0.0165], [0.4225, 0.018], [0.4275, 0.021], [0.4325, 0.017], [0.4375, 0.022], [0.4425, 0.022], [0.4475, 0.0225], [0.4525, 0.026], [0.4575, 0.027], [0.4625, 0.035], [0.4675, 0.031], [0.4725, 0.034], [0.4775, 0.039], [0.4825, 0.057], [0.4875, 0.131], [0.4925, 0.129], [0.4975, 0.1365], [0.5025, 0.13], [0.5075, 0.127], [0.5125, 0.116], [0.5175, 0.096], [0.5275, 0.033], [0.5325, 0.033], [0.5375, 0.027], [0.5425, 0.027], [0.5475, 0.022], [0.5525, 0.022], [0.5575, 0.021], [0.5625, 0.018], [0.5675, 0.0165], [0.5725, 0.016], [0.5775, 0.014], [0.5825, 0.017], [0.5875, 0.013], [0.5925, 0.013], [0.5975, 0.013], [0.6025, 0.009], [0.6075, 0.013], [0.6125, 0.008], [0.6175, 0.012], [0.6225, 0.009], [0.6275, 0.003], [0.6325, 0.008], [0.6375, 0.0035], [0.6425, 0.0045], [0.6475, 0.004], [0.6525, 0.005], [0.6575, 0.003], [0.6625, 0.0], [0.6675, 0.0], [0.6725, -0.001], [0.6775, -0.004], [0.6825, -0.005], [0.6875, 0.001], [0.6925, -0.005], [0.6975, -0.008], [0.7025, -0.003], [0.7075, -0.006], [0.7125, -0.004], [0.7175, -0.0075], [0.7225, -0.0065], [0.7275, -0.01], [0.7325, -0.009], [0.7375, -0.005], [0.7425, -0.008], [0.7475, -0.0035]]
reproduce:
  command: python3 findings/code/ogle-lmc-ecl-15824-19587-unequal-eclipses/reproduce.py
  files:
  - path: findings/code/ogle-lmc-ecl-15824-19587-unequal-eclipses/reproduce.py
    label: Reads the main numbers from the two tables; eclipse lengths from the binned curve come out rougher than those of the note
  - path: findings/code/ogle-lmc-ecl-15824-19587-unequal-eclipses/folded-light-curves.csv
    label: Folded OGLE-IV light curves in 200 bins, with the number of points in each; a bin with fewer than 3 points is blank
  - path: findings/code/ogle-lmc-ecl-15824-19587-unequal-eclipses/results.csv
    label: One row per pair with positions, names and the results of the note; its columns are explained in the README of the Zenodo record
  data_inputs: "Public light curves of OGLE-III, OGLE-IV and MACHO; sizes from Gaia DR4. Fits, controls and figures: doi:10.5281/zenodo.25758702"
credit:
  observed_by: "OGLE; MACHO; ESA Gaia Mission"
  measured_by: "Prashanth BN, with AI agents (Claude, Anthropic) that wrote the programs, ran the analysis and drafted the text"
  found_by: "Both pairs were found by the MACHO and OGLE surveys; tests by Prashanth BN (@praz88)"
data:
  survey: "OGLE; MACHO; Gaia"
  release: "OGLE-III, OGLE-IV; MACHO; Gaia DR4"
  usage_rules: "Public data; derived tables only, CC BY 4.0"
known_check:
  date: '2026-12-29'
  sources:
  - "Zenodo, arXiv, GitHub (names and descriptions of projects, not inside their code) and Hugging Face (28 and 29 December 2026)"
  - "SkyDex, open and closed requests included (28 and 29 December 2026)"
  - "The web, and VizieR by position (28 December 2026); Gaia DR4 tables by source number (29 December 2026)"
  - "SIMBAD: its paper lists of 20 December 2026, and the same papers in its South African copy, which ends on 22 April 2026 (29 December 2026)"
  result: "Both stars are known eclipsing pairs, listed by MACHO, OGLE and Gaia. Mowlavi et al. (2017, A&A 606, A92) measured their unequal eclipses without a word on the cause; Alcock et al. (1997, AJ 114, 326) fitted 15824 as two stars on a round orbit, and so does Gaia DR4 (2 December 2026, table nss_two_body_orbit: 38.03 days, goodness of fit 7.8, which is poor); a round orbit gives both eclipses the same length (Gaia lists 7.65 days for each), which the OGLE light curve contradicts; Gaia DR4 has no such solution for 19587; a second Gaia DR4 table (vari_eclipsing_binary) gives the shallow eclipse of 15824 as the longer one (0.400 of the period against 0.309), the opposite of OGLE, but 0.400 is the largest length in that whole table and Gaia has 74 points in all, where OGLE-IV has 237 I points within that eclipse's width at half depth alone (version 2 of the note says 253, a count that was off the middle of the eclipse), so we keep the OGLE lengths; for 19587 it agrees with OGLE; the search for disc eclipses of Meng et al. (2014, MNRAS 441, 3733) picked out neither. We found no other work on what eclipses these two, beyond these two-star fits. The full list is in the note."
reported_to: "Zenodo, 29 December 2026, doi:10.5281/zenodo.25758702"
---

## Plain-language summary
Two known star pairs in a neighbour galaxy have one long and one short eclipse in every orbit. Two ordinary stars on a stretched orbit could do that, but in our tests they fit neither pair, and we can't tell what covers the stars.

## Introduction
Two round stars give eclipses of unequal length, half an orbit apart, only on a stretched (eccentric) orbit seen along its long axis. A large dark body round one of the stars can do it too, as in the known disc pair OGLE-LMC-ECL-17782. The question was whether two plain stars are enough for these two pairs.

## Methods
We fitted two round stars, darker towards their edge as plain stars are, to the light curves of OGLE-IV, first in I alone, then in V and I together with stars that glow as blackbodies. A second model puts a small hot star inside a dark, partly see-through body in front of a giant. The colour test was also run on ten ordinary pairs of giants, and the dark-body model on the known disc pair, on the ordinary pair 12075 and on ten made-up pairs of round stars per star. The first rules were written before looking; many fits and repairs came after, and the note says which.

## Results
Positions (J2000, degrees): 15824 at 81.674083, -70.626806; 19587 at 83.641583, -69.995889.

- **15824:** the stretched orbit fits the brightness (reduced chi2 0.91), but not the colours. Holding the stars to blackbody colours costs chi2 +86; a weaker test without blackbodies, added after looking, costs 22 to 25, against at most 0.1 in the ten ordinary pairs.
- **19587:** the stretched orbit does not fit the shape (reduced chi2 1.81, limit 1.14), and the same two colour tests cost +350 and 122 to 124.
- **A dark body instead:** for 15824 it fits the I light as well as two stars do (reduced chi2 0.78 for both on the same points), but colours measured by MACHO go against one of its two versions; the other was not compared with them. For 19587 it comes closer than two stars (1.33 against 1.77), and still fails the limit. None of the made-up pairs was taken for a dark body, for bodies up to 0.5 of the orbit.

## Discussion
- The models take the stars as round, with no change of brightness over the surface but the usual darkening towards the edge. In the best two-star fit of each pair one star is too big for its Roche lobe, the region in which it can hold its own gas, and stars near that limit are pulled out of round and unevenly bright. No ordinary pair in our test is that close to it, so this is the main doubt. For 15824 a fit that keeps both stars inside costs only chi2 12 to 13 more; for 19587 it costs 936 to 2,540, or 14 to 285 if its stars hardly spin.
- The ordinary pair 12075 is a weak control: two stars win there only by 14 to 38 in BIC, about the penalty for the extra free numbers of the dark body.
- The long eclipse of 15824 was 1.16 +- 0.04 times as deep in 2001 to 2009 as from 2010 on. We do not know why.
- In a check made after looking, the data after 18 April 2014 alone leave 15824 just under the limit of the weaker colour test (8.5, limit 10).
- The rule we wrote before looking would have called both pairs a disc. Saying that the cause is open is our more careful choice, made after looking.
- We found no spectra of either pair in the ESO archive, MAST or APOGEE DR17. For 19587 Gaia DR3 holds a low-resolution one, of which we used only the strength of H-alpha; it is like that of field stars, which decides nothing. Gaia DR4 lists low-resolution spectra and radial-velocity data of both, which we did not look at. Spectra of 15824 round its 38-day orbit would give its speeds, the shape of the orbit and any light from a gas disc, and would be the test that decides most; whether those of Gaia are good enough for this we did not check.

Claude (Anthropic) was used, at my direction, to write the analysis code, analyze the data, make the figures, search the literature, and draft this text. I reviewed the text and take responsibility for it. Licence CC BY 4.0.
