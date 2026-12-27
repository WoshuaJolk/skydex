---
id: unnamed-infrared-line-5-658-microns
name: "The infrared line at 5.658 µm that nobody can name for sure"
short_description: "A nameless infrared line shines in nebulae of two galaxies. Germanium is our best guess for its maker, not proven."
claim: "An emission line at 5.658 µm, printed without a name for the Orion Bar (Van De Putte et al. 2024) and listed as He II in NGC 6302 (Matsuura et al. 2025), also stands in public JWST/MIRI spectra of the planetary nebulae IC 418 (62 times the noise), NGC 6720, NGC 6644, NGC 7027 and SMP LMC 058 in the Large Magellanic Cloud. Its maker is not known for sure. [Ge II] at 5.65817 µm is our best guess, a candidate only: it has no second line there to check, and in NGC 7027 it would need 4 to 21 times the Sun's Ge/Ar for likely collision strengths (4 to 16) at the published densities (1.9e4 to 1.9e5 per cm3), if both lines come from the same gas."
claim_type: link of existing observations
kind: unidentified-emission-line
uat:
- Spectral line identification
- Planetary nebulae
- Infrared spectroscopy
- Photodissociation regions
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-24'
status: candidate
viewer: data-plot
images:
  cutout: null
  survey: dss2
  fov_arcsec: 120
  scale_label: '120" across, IC 418'
  figure: findings/assets/unnamed-infrared-line-5-658-microns/six-nebulae.webp
  figure_caption: "How clearly the line stands out of the noise in six planetary nebulae. Gray: the most that helium can give."
coords:
  ra_deg: 81.8675
  dec_deg: -12.6973
  epoch_mjd: null
identifiers:
- IC 418
summary_rows:
- label: The line
  value: "5.658 µm"
  dim: "first printed in 2024 by Van De Putte et al., without a name"
- label: Shown here, IC 418
  value: "62 times the noise"
  dim: "4 km/s from germanium's place"
- label: Where else
  value: "Ring Nebula, NGC 6644, NGC 7027, SMP LMC 058, Orion Bar"
  dim: "weakly in Tc 1 and near the Milky Way's center; in NGC 6302 listed as helium by others"
- label: Helium instead?
  value: "at most 1% in IC 418"
  dim: "in NGC 6302 about a third"
- label: Against germanium
  value: "4 to 21 times the Sun's share needed in NGC 7027"
  dim: "against argon, if both shine from the same gas"
- label: Not known
  value: "what makes the line"
viewer_data:
  plot:
    mode: spectrum
    x_label: "Wavelength (µm), motion of the nebula taken out"
    y_label: "Light of IC 418 (smooth light beside the line = 1)"
    legend_pos: top-left
    x_min: 5.57
    x_max: 5.726
    y_min: 0.8
    y_max: 2.3
    annotations:
    - x: 5.5829
      y: 1.05
      text: "helium's sister line: hardly any"
      align: left
    - x: 5.658
      y: 1.47
      text: "the line without a sure name"
      align: right
    - x: 5.7115
      y: 2.12
      text: "hydrogen"
      align: right
    series:
    - label: "IC 418, Webb (MIRI)"
      color: "#2a78d6"
      style: line
      points:
      - [5.57129, 0.8584]
      - [5.57209, 0.8571]
      - [5.57289, 0.8608]
      - [5.57369, 0.8666]
      - [5.57449, 0.8722]
      - [5.57529, 0.8723]
      - [5.57609, 0.8761]
      - [5.57689, 0.8707]
      - [5.57769, 0.8723]
      - [5.57849, 0.8776]
      - [5.57929, 0.8908]
      - [5.58009, 0.9069]
      - [5.58089, 0.9079]
      - [5.58169, 0.9071]
      - [5.58249, 0.9000]
      - [5.58329, 0.8901]
      - [5.58409, 0.8870]
      - [5.58489, 0.8813]
      - [5.58569, 0.8772]
      - [5.58649, 0.8744]
      - [5.58728, 0.8747]
      - [5.58809, 0.8755]
      - [5.58889, 0.8735]
      - [5.58969, 0.8770]
      - [5.59049, 0.8835]
      - [5.59129, 0.8875]
      - [5.59208, 0.8938]
      - [5.59288, 0.8943]
      - [5.59368, 0.8975]
      - [5.59448, 0.9022]
      - [5.59528, 0.9285]
      - [5.59608, 0.9493]
      - [5.59688, 0.9250]
      - [5.59768, 0.9081]
      - [5.59848, 0.8976]
      - [5.59928, 0.8954]
      - [5.60008, 0.9001]
      - [5.60088, 0.9030]
      - [5.60168, 0.9028]
      - [5.60248, 0.8986]
      - [5.60328, 0.8967]
      - [5.60408, 0.8944]
      - [5.60488, 0.8930]
      - [5.60568, 0.8983]
      - [5.60648, 0.9018]
      - [5.60728, 0.9013]
      - [5.60808, 0.9046]
      - [5.60888, 0.9069]
      - [5.60968, 0.9112]
      - [5.61048, 0.9147]
      - [5.61128, 0.9165]
      - [5.61208, 0.9211]
      - [5.61288, 0.9254]
      - [5.61368, 0.9297]
      - [5.61448, 0.9283]
      - [5.61528, 0.9317]
      - [5.61608, 0.9276]
      - [5.61688, 0.9247]
      - [5.61768, 0.9251]
      - [5.61848, 0.9328]
      - [5.61928, 0.9311]
      - [5.62008, 0.9386]
      - [5.62088, 0.9376]
      - [5.62168, 0.9355]
      - [5.62248, 0.9349]
      - [5.62328, 0.9372]
      - [5.62408, 0.9430]
      - [5.62488, 0.9456]
      - [5.62568, 0.9547]
      - [5.62648, 0.9604]
      - [5.62728, 0.9713]
      - [5.62808, 0.9750]
      - [5.62888, 0.9621]
      - [5.62968, 0.9533]
      - [5.63048, 0.9508]
      - [5.63128, 0.9614]
      - [5.63208, 0.9651]
      - [5.63288, 0.9716]
      - [5.63368, 0.9610]
      - [5.63448, 0.9612]
      - [5.63528, 0.9666]
      - [5.63608, 0.9711]
      - [5.63688, 0.9764]
      - [5.63767, 0.9796]
      - [5.63847, 0.9808]
      - [5.63927, 0.9784]
      - [5.64008, 0.9778]
      - [5.64088, 0.9810]
      - [5.64168, 0.9798]
      - [5.64247, 0.9759]
      - [5.64327, 0.9738]
      - [5.64407, 0.9790]
      - [5.64487, 0.9729]
      - [5.64567, 0.9726]
      - [5.64647, 0.9747]
      - [5.64727, 0.9774]
      - [5.64807, 0.9780]
      - [5.64887, 0.9765]
      - [5.64967, 0.9809]
      - [5.65047, 0.9826]
      - [5.65127, 0.9912]
      - [5.65207, 0.9913]
      - [5.65287, 0.9896]
      - [5.65367, 0.9897]
      - [5.65447, 0.9915]
      - [5.65527, 0.9914]
      - [5.65607, 0.9999]
      - [5.65687, 1.0959]
      - [5.65767, 1.3581]
      - [5.65847, 1.3684]
      - [5.65927, 1.1113]
      - [5.66007, 1.0090]
      - [5.66087, 0.9991]
      - [5.66167, 0.9969]
      - [5.66247, 0.9989]
      - [5.66327, 1.0032]
      - [5.66407, 1.0066]
      - [5.66487, 1.0029]
      - [5.66567, 1.0042]
      - [5.66647, 1.0091]
      - [5.66727, 1.0110]
      - [5.66807, 1.0029]
      - [5.66887, 1.0000]
      - [5.66967, 1.0027]
      - [5.67047, 1.0056]
      - [5.67127, 1.0091]
      - [5.67207, 1.0141]
      - [5.67287, 1.0205]
      - [5.67367, 1.0302]
      - [5.67447, 1.0231]
      - [5.67527, 1.0187]
      - [5.67607, 1.0109]
      - [5.67687, 1.0134]
      - [5.67767, 1.0142]
      - [5.67847, 1.0156]
      - [5.67927, 1.0129]
      - [5.68007, 1.0097]
      - [5.68087, 1.0154]
      - [5.68167, 1.0147]
      - [5.68247, 1.0085]
      - [5.68327, 1.0067]
      - [5.68407, 1.0097]
      - [5.68487, 1.0110]
      - [5.68567, 1.0100]
      - [5.68647, 1.0086]
      - [5.68727, 0.9990]
      - [5.68806, 1.0028]
      - [5.68886, 1.0060]
      - [5.68966, 1.0038]
      - [5.69046, 1.0062]
      - [5.69126, 1.0088]
      - [5.69207, 1.0124]
      - [5.69286, 1.0106]
      - [5.69366, 1.0068]
      - [5.69446, 1.0065]
      - [5.69526, 1.0055]
      - [5.69606, 1.0034]
      - [5.69686, 1.0046]
      - [5.69766, 1.0046]
      - [5.69846, 1.0087]
      - [5.69926, 1.0127]
      - [5.70006, 1.0145]
      - [5.70086, 1.0129]
      - [5.70166, 1.0203]
      - [5.70246, 1.0195]
      - [5.70326, 1.0280]
      - [5.70406, 1.0233]
      - [5.70486, 1.0211]
      - [5.70566, 1.0147]
      - [5.70646, 1.0159]
      - [5.70726, 1.0275]
      - [5.70806, 1.0644]
      - [5.70886, 1.1001]
      - [5.70966, 1.1113]
      - [5.71046, 1.5005]
      - [5.71126, 2.1589]
      - [5.71206, 1.6530]
      - [5.71286, 1.1164]
      - [5.71366, 1.0421]
      - [5.71446, 1.0271]
      - [5.71526, 1.0210]
      - [5.71606, 1.0195]
      - [5.71686, 1.0209]
      - [5.71766, 1.0218]
      - [5.71846, 1.0221]
      - [5.71926, 1.0278]
      - [5.72006, 1.0322]
      - [5.72086, 1.0397]
      - [5.72166, 1.0439]
      - [5.72246, 1.0426]
      - [5.72326, 1.0337]
      - [5.72406, 1.0329]
reproduce:
  command: python3 findings/code/unnamed-infrared-line-5-658-microns/numbers.py
  files:
  - path: findings/code/unnamed-infrared-line-5-658-microns/numbers.py
    label: Measures the line again in IC 418 and SMP LMC 058, and how much germanium it needs
  - path: findings/code/unnamed-infrared-line-5-658-microns/ic418_spectrum.csv
    label: The spectrum of IC 418 from 5.30 to 5.74 µm
  - path: findings/code/unnamed-infrared-line-5-658-microns/smp_lmc_058_spectrum.csv
    label: Three spectra of SMP LMC 058 around the line
  - path: findings/code/unnamed-infrared-line-5-658-microns/nebulae.csv
    label: "The nebulae: strength, speed, helium, amount of germanium"
  - path: findings/code/unnamed-infrared-line-5-658-microns/README.md
    label: Columns, origin of the numbers, credits
  repo: null
  data_inputs: "Public JWST/MIRI medium-resolution spectra (channel 1), among them programs 8387 (IC 418), 1558 (Ring Nebula), 4489 and 1523 (NGC 7027), 1049 (SMP LMC 058)."
credit:
  observed_by: "James Webb Space Telescope, instrument MIRI (NASA, ESA, CSA, STScI), and the teams of the programs"
  found_by: "The line: Van De Putte et al. 2024 in the Orion Bar, without a name; Matsuura et al. 2025 list it in NGC 6302 as helium. The line in the other nebulae and the proposed name: @emrgnt-cmplxty"
data:
  survey: "JWST MIRI/MRS"
  release: "Public archive data"
  usage_rules: "Measurements from public Webb files, with credit to NASA, ESA, CSA and STScI. Our tables and the chart, which we drew ourselves: CC BY 4.0."
known_check:
  date: '2026-12-24'
  sources:
  - "Web searches for an earlier name of the line"
  - "Line lists of eight papers, among them arXiv:2404.03111 (Orion Bar) and arXiv:2508.19332 (NGC 6302)"
  - "NIST level tables (all 279 up to 5 eV), hydrogen, helium, molecular hydrogen, water"
  result: "On 24 December 2026 we found no paper that names this line as germanium in a nebula. The line itself was known: without a name in the Orion Bar (2024), as helium in NGC 6302 (2025). Germanium that has lost one electron, the form we propose, was listed before in the gas in front of the star of IC 418, as a weak ultraviolet line (Williams et al. 2003). Jerkstrand et al. (2025) predict germanium's line for merging neutron stars. In our studies of 26 December 2026 we found no paper that has the line in NGC 7027 or SMP LMC 058. For NGC 7027 we did not read everything ever written about it. For SMP LMC 058 the list of Jones et al. (2023, arXiv:2301.13233, 51 lines from the same observations) lacks it, but it holds only lines with a name. Not checked with a list: the molecules HD and OH. Others may be working on it."
reported_to: "not yet"
---

## Plain-language summary

An infrared line at 5.658 micrometers shines in shells of gas around dying stars, in our galaxy and a neighboring one, and weakly in some ordinary gas, too. Nobody can say for sure what makes it. The line is real: it moves with the gas, and helpers found it in spectra without names. Others printed it before us. Our best guess is germanium, a rare element that some stars make shortly before they die, but that name is only a candidate.

What speaks against it most: one line can't prove an element. And in the nebula NGC 7027 germanium would have to be 4 to 21 times as common as in the Sun, compared with argon, if both shine from the same gas. Another team found only about half the Sun's share there, though not firmly.

## Results

Each kind of atom shines at its own wavelengths, called lines. This one stands in six planetary nebulae, glowing shells of dying stars:

| Nebula | Line, times the noise | Off from germanium's place | Most that helium can give | Strength (hydrogen's line at 5.7115 = 1) |
|---|---|---|---|---|
| **IC 418** (graph) | 62 | −4 km/s | 1% | 0.385 |
| NGC 7027 | 34 | +1 km/s | 7% | 2.5 |
| Ring Nebula, two positions | 17 and 8 | +3 and +7 km/s | 1% and 4% | 2.03 and 1.52 |
| SMP LMC 058, Large Magellanic Cloud | 12 | +5 km/s | 1% | 0.49 |
| NGC 6644 | 10 | +4 km/s | 20% | 0.286 |
| Tc 1 (counts for little: a helper missed it) | 5 | +6 km/s | 3% | 0.095 |

"Off" is the difference in wavelength, written as a speed, good to about 10 km/s. The nebulae move at −94 to +270 km/s, and the line goes along. In the Orion Bar, a glowing edge of the Orion Nebula, it lies 6 ± 4 km/s off and follows iron, which behaves like germanium.

**In ordinary gas the line is weak.** Ordinary gas means gas that no dying star has thrown off. Near the Milky Way's center it stands at 5 times its error, just at our mark. Compared with argon's line at 6.985 micrometers it is about five times weaker there than in IC 418 (0.0014 ± 0.0003 against 0.0069), and it may come from cooler gas beside argon's. In HST10, a disk in the Orion Nebula, we don't see it, and around the young star IRAS 16071-5142 we can't tell. This says nothing new about the maker. We didn't look for papers that list the line in these three places.

In the graph, the bump at 5.581, beside the words "helium's sister line", is another line. The one at 5.596 is probably an afterglow in the camera, as in Orion.

## What was known before

- **The line.** [Van De Putte and others (2024)](https://arxiv.org/abs/2404.03111) printed it for the Orion Bar, among 18 nameless lines. [Matsuura and others (2025)](https://arxiv.org/abs/2508.19332) list it in the nebula NGC 6302 as helium. By our count helium gives at most about a third there. Our part is the look at more nebulae and the proposed name: germanium that has lost one electron.
- **Germanium in such nebulae** has been known since 2002, from ultraviolet light ([Sterling and others](https://arxiv.org/abs/astro-ph/0208516)). In 2003 [Williams and others](https://arxiv.org/abs/astro-ph/0210551) listed this very form of it in the gas in front of the star of IC 418, as a weak dark ultraviolet line about three times as strong as its error.
- **The same line elsewhere.** [Jerkstrand and others (2025)](https://arxiv.org/abs/2510.12410) predict it for merging neutron stars.

On 24 December 2026 we found no paper that names this line as germanium in a nebula. For SMP LMC 058, [Jones and others (2023)](https://arxiv.org/abs/2301.13233) list 51 lines from the same observations, not this one, but they print only lines they could name.

## The light we used

Finished public spectra of one camera, MIRI on the Webb telescope.

| Object | Webb program | Read |
|---|---|---|
| Orion Bar | 1288 | by the first plan |
| IC 418, Ring Nebula, NGC 6644, Tc 1 | 8387, 1558, 7965, 4706 | after that plan had ended |
| NGC 7027, SMP LMC 058 | 4489 and 1523, 1049 | in two later studies |
| Gas near the Milky Way's center, HST10, IRAS 16071-5142 | 3166, 4332, 8887 | in a later study with its own plan |
| NGC 6543, NGC 6302 | 1047, 1742 | left out above: 4 times the noise, our mark is 5 |

At first we read only the 32 spectra where iron stands out clearly, and so missed NGC 7027 and SMP LMC 058. A run over all 69 found them.

## How we measured

- **Speed.** It comes from known lines in the same setting of the camera. Our line falls into the first of three settings, and at the edge of the second on other pixels.
- **The fit.** A bell curve, 88 km/s wide, on a smooth background, with the known lines beside it. The scatter of the same fit at 200 places without a known line is the noise.
- **The strength.** Divided by hydrogen's line at 5.7115 micrometers, measured the same way. The choice of method shifts it by up to about 16 percent.
- **Helium.** Its line lies only 6 km/s from germanium's, and germanium's place is known to 4, so the wavelength can't decide. But helium's sister line at 5.583 micrometers would be about 30 times as strong. The sister's strength plus twice the noise, times 0.058, is the most that helium can give. The star of IC 418, at about 33,500 degrees, is also too cool to make this light with helium.
- **Afterglow.** A bright line can leave a glow in the detector that looks like another line and fades within minutes. That explains five of Orion's 18 nameless lines (5.240, 5.596, 5.628, 7.878 and 10.385) and probably a sixth (6.366), but not ours.
- **Other atoms.** A later count took 257 kinds of atoms and their "forbidden" lines, which thin gas makes when electrons strike its atoms. Eight fit the wavelength. In IC 418 germanium needs at least 0.45 times the Sun's share, the next one 1,200 times. In NGC 7027, where germanium is in trouble, the next one needs 32,000 times.

The attached `numbers.py` has a simpler fit and gets 55 times the noise for IC 418, 11 for SMP LMC 058.

## How we tested it

The plan for the Orion Bar was frozen on 24 December 2026, before we read any data of the 18 lines. It allowed "very probably germanium" only if every test was passed. Two can't tell, so the word is "candidate". More tests are in the [README of the code folder](https://github.com/macrogrants/skydex/blob/main/findings/code/unnamed-infrared-line-5-658-microns/README.md).

| Test | Mark | Outcome |
|---|---|---|
| **Orion Bar, first plan:** not an afterglow | no known glow within 75 km/s, more than 0.6 of the light left after 11 minutes | Passed: no glow there, 1.52 ± 0.28 left |
| As strong in the second setting? | 0.5 to 2 | **Can't tell**: 0.41 ± 0.10 |
| Our line at germanium's place | within 25 km/s | Passed: 6 ± 4, and 5 ± 2 where iron is brightest (done late) |
| No other atom or molecule there | within 25 km/s | **Passed after a repair**: helium is there, but its sister line is missing. Rare elements: see below |
| It follows iron or nickel in 188 patches, not other gas | misfit smaller by 9 | Passed: iron 238, nickel 296, hydrogen 586, argon 625 and 740, molecular hydrogen 1,008 |
| Seen in 3 objects where iron predicts it | 10 times the noise predicted | **Can't tell**: iron predicted it nowhere clearly enough |
| **Other nebulae, marks written down before looking:** right place in four spectra | within 25 km/s, mean within 10 | Passed: −4 to +7 |
| As strong in the second setting? | 0.7 to 1.3 in both | Passed in the Ring Nebula, 0.95 ± 0.10. **Can't tell** in IC 418, 0.62 ± 0.10 |
| No line of any other element there, however rare | within 25 km/s | **Missed**: molybdenum, neodymium, erbium and tantalum have some, but only from levels above 3 electronvolts, which hardly any atom reaches in this gas |
| Glow left on our line's pixels in the first setting (done late) | less than a third of our line | Passed in the nebulae. **Can't tell** in Orion |
| The measurement repeated without names | 4 of 4 found, at most 1 false in 7 | Passed: 4 of 4, none false |
| **Two unopened spectra of SMP LMC 058, own plan** | 3 times the noise in each, 5 together, within 20 km/s of hydrogen's speed | Passed: 8.5 and 7.3, together 12.0, 5 km/s |
| Strength forecast from hydrogen | NGC 7027: 0.003 to 0.7. SMP LMC 058: 0.02 to 1.2 | **Missed**: 2.5. Held: 0.49, but so wide a range says little |
| Map of NGC 7027, own plan | the line in cool gas | **Missed**: it follows argon at the edge of the hot gas. By our rule that speaks neither for nor against germanium |

**Who measured blind.** An AI agent of the same model, who didn't know what we expected. It got twelve nameless spectra with secretly stretched scales and found the line in all four where it had to, at 59, 18, 7 and 8 times the noise (we: 62, 17, 8 and 10). It also found a false line that we had planted, and missed Tc 1, which the marks allowed. Another helper found the line in SMP LMC 058, at 10.7 times the noise.

**What we got wrong at first.** Our program had left helium out, so we wrote that nothing but germanium lies here. We wrote "very probably germanium", which our plan didn't allow. And for the Ring Nebula's second position we gave 24 times the noise. The blind helper's lower value was right: it is 8.

## What speaks against it

- **It would have to be very common in NGC 7027.** The line shines there with argon at the edge of the hot gas. If both come from the same gas, germanium must be 4 to 21 times as common as in the Sun, compared with argon (IC 418: 0.5 to 1.2, Ring Nebula: 1.2 to 3.2). Compared with hydrogen it is 0.7 to 1.1, but hydrogen shines from all of the hot gas. Sterling and others (2016) found about half the Sun's share there, 0.15 to 1.5 with its error, and not firmly. In four other nebulae the paper of 2002 estimates at least 3 to 10 times the Sun's share.
- **A missing number is only a weak excuse.** Nobody has published how easily electrons excite this line, its excitation number. But gas as dense as that of NGC 7027 limits how strong the line can get. Where argon shines, the measures of 2005 give 19,000 to 190,000 electrons in a cubic centimeter ([Zhang and others](https://arxiv.org/abs/astro-ph/0507155)). Even in the thinnest gas germanium needs at least 3.6 times the Sun's share for every likely number (4 to 16), at 48,000 electrons 4.5 times. To get down to 1.5, the most the share of 2016 allows, the number would have to be above 60 and the gas that thin. So either the two lines don't shine from the same gas, or the share of 2016 is wrong, or the line isn't germanium's.
- **The true share is probably larger still.** Light that makes this form of argon also takes a second electron from germanium. Only at the outer edge does germanium quickly get one back from hydrogen ([Sterling and Stancil 2011](https://arxiv.org/abs/1108.3838)), so that both can shine side by side.
- **In thin gas our amounts rest on a guess** of that number. This holds for IC 418 and the Ring Nebula.
- **Iron and nickel shine elsewhere in NGC 7027,** though they need nearly the same light. In Orion the line does follow iron. This contradiction is open. One explanation is known for iron: in NGC 7027 it marks shocks ([Moraga Baez and others](https://arxiv.org/abs/2210.01859)).
- **The second setting shows less of the line in Orion,** unexplained: an invented line put into both came back equally strong. Measured against iron, the difference is only 1.6 times its error. In IC 418 our method is off by about a third: for hydrogen's line, second setting against first, our single pictures give 1.26 ± 0.06 and Webb's finished spectra 0.92 ± 0.05.
- **Iron was a bad guide.** It let us expect 0.1 to 0.5 times the noise in the nebulae, and we found 5 to 62. Against iron the line is 19 to 96 times stronger there than in Orion. Perhaps most of the iron sits in dust. We haven't tested that.
- **The strongest evidence came after the first plan's end,** and by our own older rule SMP LMC 058 doesn't count for the name.
- **A fit alone is weak evidence.** A random place gets a possible name in 16 of 100 cases. Molecules and "permitted" lines, made by electrons that fall from far out, are not struck out. Manganese that has lost three electrons can't be judged, and two rare molecules, HD and OH, were not checked with a list.
- **We only checked ourselves.** The repeats used the same files, all our agents are the same AI model, and no astronomer has checked this.

## What would settle it

- **Do the line and argon shine from the same gas in NGC 7027?** If they do, the line is very probably too strong for the share of germanium found there in 2016.
- **How easily electrons excite germanium,** measured or calculated. It would give the amounts in thin gas, as in IC 418 and the Ring Nebula. For NGC 7027 it helps less, because the density counts there, too.
- **All these tests again,** planned from the start, in fresh nebulae. Germanium in this form has no second line in Webb's range that could help.

**Sources.** Sterling et al. 2016: [arXiv:1602.03188](https://arxiv.org/abs/1602.03188).

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-27: In NGC 7027 germanium needs 4 to 21 times the Sun's share, not 7 to 17, and the unknown excitation number is only a weak excuse.
- 2026-12-27: Williams and others (2003) had listed germanium in the gas of IC 418 before us.
- 2026-12-27: One announced test, that no other element however rare has a line here, was missed.
