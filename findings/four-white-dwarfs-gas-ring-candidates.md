---
id: four-white-dwarfs-gas-ring-candidates
name: "J1959+2208 and three less certain candidates: white dwarfs with calcium lines like those of a gas ring"
batch_count: 4
short_description: "Calcium glows at J1959+2208 as if a ring of gas circled it. A close pair could imitate it. Three more are less certain."
claim: "J1959+2208 is the best of four candidates for a ring of gas around a white dwarf. It shows the three infrared lines of calcium (8500, 8544 and 8665 angstroms) that such a ring makes, 19.4 ± 1.0 angstroms together, on 10 and 11 August 2024. On both nights they stand at the same place to within about 50 kilometers a second, and its light shows no steady beat of about 2 percent or more within 8 hours. That makes a pair of stars less likely, but doesn't rule it out. A pair that circles more slowly could hide. J0039-0356 (30.1 ± 2.3 angstroms), J1742+0058 (24.8 ± 2.9) and J0413+0721 (17.9 ± 2.7) are less certain: they have one night each, and the tests for a pair say nothing about them. All four show neither glowing hydrogen nor a red star in their spectra, and stand in none of the lists of such rings asked on 29 December 2026. We found them among 18,839 white dwarfs with new spectra of Sloan's release 20. One rule, fixed before, picked 63 of these. 47 are pairs or probably pairs, the great lookalike, far more than expected. About one false hit is to be expected, and up to about five can't be ruled out. Three hits about as sure as the weakest candidate fell out later. Two of them didn't show the lines on another night, a test that of the four only J1959+2208 has passed. A fifth star, J2307-0002, belongs to Swan and others (2026), who saw its lines first, as tentative features. We saw them again in Sloan's spectra of 2010 and 2022."
claim_type: candidate
kind: white-dwarf-gaseous-debris-disk
uat:
- White dwarf stars
- Circumstellar gas
- Debris disks
- Planetary system evolution
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  figure: findings/assets/four-white-dwarfs-gas-ring-candidates/lines.webp
  figure_caption: "Light around the three calcium lines (dashed). A ring of gas makes humps there, many with two peaks. A close pair of stars can, too (bottom left). An ordinary white dwarf has none (bottom right). Every chart has its own scale."
coords:
  ra_deg: 299.80432
  dec_deg: 22.14785
identifiers:
- "J1959+2208 = WD J195913.04+220852.31 = Gaia DR3 1827014701883095680 = TIC 1849099830"
- "J0039-0356 = WD J003934.14-035647.20 = Gaia DR3 2527617665632689024 = TIC 610706393"
- "J1742+0058 = WD J174234.09+005824.24 = Gaia DR3 4372422152102398720"
- "J0413+0721 = WD J041326.55+072109.27 = Gaia DR3 3297624010960666624"
summary_rows:
- label: Word for all four
  value: "candidates for a ring of gas, J1959+2208 the best, the other three less certain"
  dim: "a close pair of stars can make the same lines"
- label: J1959+2208
  value: "19.4 ± 1.0 angstroms, on 10 and 11 August 2024"
  dim: "RA 299.80432, Dec +22.14785, G 16.8, 570 light years. No sign of a close partner in two tests, which is a hint, not a proof. A slow pair could hide"
- label: J0039-0356
  value: "30.1 ± 2.3 angstroms, 22 November 2022"
  dim: "RA 9.89221, Dec -3.94657, G 18.9, 1,280 light years. In four lists of possible quasars, perhaps a galaxy behind it"
- label: J1742+0058
  value: "24.8 ± 2.9 angstroms, 22 April 2021"
  dim: "RA 265.64194, Dec +0.97331, G 18.7, 700 light years. Nothing but its lines"
- label: J0413+0721
  value: "17.9 ± 2.7 angstroms, 1 November 2024"
  dim: "RA 63.36048, Dec +7.35241, G 18.2, 690 light years. The weakest lines, but calcium on its surface and warm dust. Sloan's program calls it a feeding pair"
- label: What the rule picked
  value: "63 of 18,839 stars, 47 of them pairs or probably pairs"
  dim: "also four listed rings, two known to teams with Hubble, one tentative before, five unclear or not seen again"
- label: False hits
  value: "about one to be expected, up to about five possible"
  dim: "three hits have fallen out already, two of them on a second night"
- label: J2307-0002
  value: "seen first by Swan and others 2026, again by us in 2010 and 2022"
  dim: "not one of our four"
reproduce:
  command: python3 findings/code/four-white-dwarfs-gas-ring-candidates/recount.py
  files:
  - path: findings/code/four-white-dwarfs-gas-ring-candidates/recount.py
    label: Counts the numbers of the entry again (plain Python, no packages)
  - path: findings/code/four-white-dwarfs-gas-ring-candidates/candidates.csv
    label: "The four and J2307-0002: places, brightness, temperatures, lines, spectra"
  - path: findings/code/four-white-dwarfs-gas-ring-candidates/hits-63.csv
    label: "All 63 stars the rule picked and what became of them"
  - path: findings/code/four-white-dwarfs-gas-ring-candidates/other-nights.csv
    label: "The hits on other nights, 2000 to 2024"
  - path: findings/code/four-white-dwarfs-gas-ring-candidates/known-answers.csv
    label: "The test on stars with a known answer, before the look"
  - path: findings/code/four-white-dwarfs-gas-ring-candidates/nameless-checks.csv
    label: "The two measurements without names, piece by piece"
  - path: findings/code/four-white-dwarfs-gas-ring-candidates/all-stars.csv
    label: "All 18,872 stars: Gaia number and strength of the three lines"
  - path: findings/code/four-white-dwarfs-gas-ring-candidates/README.md
    label: "Columns, the exact rule, and what the program does not count again"
  repo: null
  data_inputs: "Spectra of Sloan's release 20 (one per star and run of nights) and release 17, DESI's release 1, light curves of TESS every two minutes (sectors 41, 81, 92, 97 and others) from MAST, CatWISE2020. All public. File names of the five stars' spectra in candidates.csv."
credit:
  observed_by: "Sloan Digital Sky Survey (SDSS-V, release 20, and SDSS and BOSS, release 17); Dark Energy Spectroscopic Instrument (release 1); NASA's TESS and WISE; ESA's Gaia"
  measured_by: "Places, brightness, distances and temperatures: ESA/Gaia/DPAC and Gentile Fusillo and others 2021"
  found_by: "The lines of the four: @emrgnt-cmplxty. The lines of J2307-0002: Swan and others 2026. J0625+4134 and J0005+5805 were known before to the teams of Boris T. Gaensicke (Hubble programs 16502 and 17422) and Vedant Chandra (Gemini program GN-2021B-FT-207). The first ring of this kind: Boris Gaensicke and others 2006. Pairs among the 63: Swan and others 2026, Cavalier and others 2026, Adamane Pallathadka and others 2025, Josh Ludan and joce on Skydex, the Variable Star Index and others, star by star in hits-63.csv"
data:
  survey: "SDSS, DESI, TESS, WISE, Gaia"
  release: "SDSS DR20 and DR17, DESI DR1, Gaia DR3, CatWISE2020, TESS sectors as served on 29 December 2026"
  usage_rules: "Funding for the Sloan Digital Sky Survey V has been provided by the Alfred P. Sloan Foundation, the Heising-Simons Foundation, the National Science Foundation, and the Participating Institutions. DESI's release 1 is under CC BY 4.0. This work includes data collected by the TESS mission, obtained from the MAST archive, and data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. Full thanks in the README. Our tables, program, picture and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Lists of gas rings: Manser and others 2020 (arXiv 2002.01936), Dennihy and others 2020 (2010.03693), Melis and others 2020 (2010.03695), Gentile Fusillo and others 2020 (2010.13807), Saker and others 2025 (2509.05180), Bhattacharjee and others 2025 (2502.05502), Ma and others 2025 (2510.25097), Gentile Fusillo and others 2026 (2610.37773), Swan and others 2026 (2609.04314)"
  - "Skydex: ELG-54, ELG-55 and ELG-56, and all texts and tables by name, Gaia number and place, state of 29 December 2026, 16:49 UTC"
  - "The full texts of 53 papers on white dwarfs with debris, with infrared light or in feeding pairs"
  - "VizieR: all tables at the places of J1959+2208, J0039-0356 and J0413+0721. For J1742+0058 the answer broke off each time, so there only the tables that hold one of the others, and lists of white dwarfs and pairs"
  - "SIMBAD (two to five papers for each star, none about a ring), arXiv, Zenodo and DataCite by name"
  - "For all 63 stars, 29 December 2026, after this entry went online: the Variable Star Index (VizieR B/vsx, within 3 arcseconds), joce's tables on Skydex by Gaia number, SIMBAD"
  - "Who pointed a telescope there: MAST, the Canadian archive (Hubble, Webb, Gemini), Keck's archive, and ESO's observing log in VizieR's copy"
  result: "None of them names one of the four as a ring of gas. J1959+2208 stands as a pair with a red star in Rebassa-Mansergas and others 2025, probably because of a far star beside it. J0039-0356 stands in four lists of possible quasars. J0413+0721 has known extra infrared light (Favieres and others 2024), Sloan's program calls it a feeding pair, and one catalog a galaxy. J2307-0002 is in Swan and others 2026. ESO's own archive and the Zwicky survey's light curves gave no answer. Sloan's own team may know more than is in print. Most of the 47 pairs, and 18 of the 19 beats we found, were known before."
reported_to: "not yet"
---

## Plain-language summary

**J1959+2208, a burnt-out star, shows three glowing lines of calcium like those of a ring of gas, on two nights. It is a candidate: a close pair of stars could imitate it. Three more, J0039-0356, J1742+0058 and J0413+0721, show such lines on a single night and are less certain.** None of the four stands in the lists of such rings we asked.

A white dwarf is what remains of a star like the Sun, as small as Earth. A few have torn their asteroids or planets apart, and the rubble circles them as a ring. In about one of 1,500 white dwarfs the ring also holds gas that glows. About 25 such stars had been published.

**What speaks against it most:** a white dwarf with a small star close by can show the same lines. Of the 63 stars that our rule picked, 47 are such pairs or probably are, far more than we had expected. For J1959+2208 we saw no sign of a close partner, but that doesn't rule one out. A pair that takes more than 8 hours for one round could hide. For the other three our tests say nothing, and they have one night each. That matters: of our own hits without a sign of a pair three had a second night, and only J1959+2208 showed its lines again.

A fifth star, J2307-0002, isn't ours. Swan and others saw its lines first ([2026](https://arxiv.org/abs/2609.04314)), as tentative features. We saw them again in spectra of 2010 and 2022. AI agents of one model made and checked all this, no astronomer has.

## What was seen

Sloan's newest release (number 20, 2026) holds new spectra, light spread into its colors, of 18,872 white dwarfs. We asked them for three infrared lines of calcium; 18,839 could be judged. One side of a ring comes toward us, the other goes away. So its lines are broad and often have two peaks.

| Star | Light years | Seen on | Three lines, angstroms | Times the error | Light at 3.4 and 4.6 microns, times a bare star's |
|---|--:|---|--:|--:|---|
| **J1959+2208** | 570 | 10 and 11 Aug 2024 | 19.4±1.0 | 19.5 | star beside it |
| **J0039-0356** | 1,280 | 22 Nov 2022 | 30.1±2.3 | 13.3 | 5 and 11 |
| **J1742+0058** | 700 | 22 Apr 2021 | 24.8±2.9 | 8.5 | star beside it |
| **J0413+0721** | 690 | 1 Nov 2024 | 17.9±2.7 | 6.6 | 9 and 20 |
| J2307-0002, Swan and others | 1,060 | 2010, 2021 (theirs), 25 Sept 2022 | 28.2±3.8 | 7.4 | 4 and 9 |

A strength of 20 means: the lines add as much light as a strip of the star's own spectrum 20 angstroms wide (an angstrom is a ten-billionth of a meter). The listed rings that our rule found have 6 to 42. The last column tells of warm dust, which nearly all known gas rings have.

J0413+0721 has the weakest lines of the four, but more speaks for it. A dark line shows calcium on its surface: 3.4 ± 0.2 angstroms at 3934.8, where none of 20 ordinary white dwarfs reaches 1. A white dwarf soon loses such elements, so something fell onto it not long ago, most likely rock. We measured this after the look. J1742+0058 has nothing but its lines.

For astronomers (places of 2016 from Gaia, equivalent widths in angstroms, vacuum wavelengths):

| | J1959+2208 | J0039-0356 | J1742+0058 | J0413+0721 | J2307-0002 |
|---|--:|--:|--:|--:|--:|
| Gaia DR3 | 1827014701883095680 | 2527617665632689024 | 4372422152102398720 | 3297624010960666624 | 2651256614304360576 |
| RA, Dec (degrees) | 299.80432, +22.14785 | 9.89221, -3.94657 | 265.64194, +0.97331 | 63.36048, +7.35241 | 346.97057, -0.03540 |
| G magnitude | 16.78 | 18.91 | 18.75 | 18.23 | 19.20 |
| Dark lines | He, weak H | H | H | He, H, Ca | He, H |
| Kelvin, from Gaia's colors | 15,400 (He), 18,300 (H) | 16,600 | 11,100 | 19,400 | 20,200 |
| Ca II 8500.35, 8544.44, 8664.52 | 5.9±0.5, 7.1±0.5, 6.4±0.5 | 10.2±1.1, 10.0±1.0, 9.9±1.6 | 7.0±1.5, 9.5±1.5, 8.2±1.7 | 4.4±1.3, 6.7±1.2, 6.8±1.6 | 9.8±1.6, 12.5±1.5, 6.0±2.8 |

SDSS numbers, files, widths and other temperatures are in `candidates.csv`, plates and other nights in `other-nights.csv`.

## What became of all 63

| What they are | Number | Stars |
|---|--:|---|
| **Candidates** | **4** | J1959+2208, J0039-0356, J1742+0058, J0413+0721 |
| Tentative before, seen again | 1 | J2307-0002 |
| Listed rings | 4 | J0846+5703, J0845+2257, J1930-5028, J0859+0438 |
| Known to teams with Hubble, in no list we found | 2 | J0625+4134, J0005+5805 |
| Pairs: the white dwarf feeds on its neighbor | 16 | in `hits-63.csv` |
| Pairs: a red star shows | 7 | in `hits-63.csv` |
| Pairs: steady change of light in lists on Skydex, and a narrow peak of hydrogen by eye | 5 | J0644-0045, J0741-1304, J1509-0945, J2208-0115, J2245+2016 |
| Probably pairs: hydrogen or helium glows in a narrow line | 19 | in `hits-63.csv` |
| Not seen again | 3 | J2133+2427, J1520-0354, J0540+4038 |
| Unclear | 2 | J0546+2635 (a nebula disturbs), J2151-5729 (perhaps weak hydrogen) |

**Most of these pairs were known,** 44 of the 47, as pairs or at least as stars of changing light. Some have been for long, such as HV Virginis (J1321+0153). We asked the first three lists here for all 63 stars only after this entry had gone online.

- The Variable Star Index holds 39 of the 63, among them all 16 pairs in which the white dwarf feeds and 15 of the 19 "probably pairs". For 30 it gives a period. J2151-5729, unclear to us, stands there as an eclipsing star with 8.7 hours, so it's probably a pair, too. None of the four candidates and none of the known rings is in it.
- joce's tables ([first](https://skydex.org/white-dwarf-periodic-candidates-gaia-dr4-ztf-tess), [second](https://skydex.org/white-dwarf-periodic-candidates-gaia-dr4-ztf-tess#followup-fainter-batch-g18-19)) give a steady change of light and its time for 19 of our 63, among them the five "in lists on Skydex". joce calls such stars periodic, not proven pairs. None of the four is in them.
- SIMBAD, the register of papers on each star, has 23 of our 63 stars as pairs.
- [Swan and others 2026](https://arxiv.org/abs/2609.04314) list six as a white dwarf with a red star and give their periods: J0253-0130, J0437-0857, J0811+0539, J1811+4455, J1818+4657 and J2208-0115. Their table names earlier work, too: Silvestri and others 2006 (J0811+0539, J2208-0115), Drake and others 2010 (eclipses of J2208-0115), Ren and others 2014 (J0253-0130).
- J1106-0410 is one of the ten eclipsing pairs of [Cavalier and others 2026](https://arxiv.org/abs/2606.03850). SinatrasC measured its period again on Skydex ([entry](https://skydex.org/gaia-dr4-3788606324138190848-eclipse-period)).
- [Adamane Pallathadka and others 2025](https://arxiv.org/abs/2509.02906) call J1922+1401 a candidate for a feeding pair, with 2.68 hours, and J0637+0203 one for a pair of white dwarfs, because its lines move.
- On Skydex, Josh Ludan measured how the lines of J0657-0504, J0934-0251, J1818+4657 and J2026+4116 swing ([entry](https://skydex.org/nine-white-dwarfs-moving-companion-lines)). The notes there name J2245+2016 as doubtful. The Variable Star Index has 7.8 hours for it, twice our beat.

## How we tested the rule

| Test | Mark | Outcome |
|---|---|---|
| Five known rings in old Sloan spectra | at least 3 | 4 |
| 49 ordinary white dwarfs there | at most 1 | none |
| 998 stars, asked at wrong places of the spectrum | at most 1 | 1 in 7,984 tries |
| 300 planted rings of usual strength | at least 65 of 100 | 84 of 100 |
| Known rings in the new list, not looked at before | at least 2 | 2 of 3, just met |
| Hits on no list | at most 15 | **missed:** 59, because pairs are far more common than we had guessed |

- **False hits:** with our practice that is 1 in about 20,000 tries, so about one is to be expected. Up to about five can't be ruled out. Three hits have already fallen out. With one expected, chance gives three or more in only 7 of 100 cases. So our estimate may be too low, or such lines can come and go.
- **The three that fell out** were about as sure as our weakest candidate (6.6 times its error). J2133+2427 (7.9 times) didn't show the lines one night earlier: 1.3 times, where 7.4 were to be expected. J1520-0354 (6.3 times) didn't show them on another night either. J0540+4038 (7.8 times) had them in only half of its exposures. Their lines were weaker than those of the candidates, 4 to 9 angstroms against 18 to 30, in mostly cleaner spectra.
- **A second night is the test that counts.** Of our own hits without a sign of a pair, three had one, not counting J0546+2635, which a nebula disturbs. J1959+2208 showed the lines again, J2133+2427 and J1520-0354 didn't. Of all hits below 9 times their error, six had another night in the same release: three known rings showed the lines again, these two and J1509-0945, a pair, didn't. J1742+0058 (8.5 times) and J0413+0721 (6.6 times) lie below 9, too, and have only one night. In all three less certain candidates both halves of that night's exposures show the lines, at 4.2 times the error or more.
- **J2133+2427 (WD J213352.72+242747.79) is not the listed ring J2133+2428,** as we thought at first. That one, WD J213350.72+242805.93, lies 33 arcseconds away and isn't in our list.
- **Three listed rings and one tentative case didn't come back.** J0738+1835 and J0529-3401 reach 4.9 times their error. The lines of J0234-0406 are wider than our rule allows. The tentative one is J0857-2245 (Swan and others 2026), with weak lines, partly dark ones. Our rule sees nothing there.
- **Without names:** two other AI agents of the same model measured spectra under numbers, with programs of their own. The first said yes to all four candidates and to none of 19 ordinary stars, but also to four pairs, J2133+2427 and J1520-0354. So a yes doesn't tell what makes the lines or whether they last. The second got other nights and said yes to J1959+2208 and J2307-0002, and to none of 18 ordinary stars.
- **The night sky** explains at most 6 of 100 parts of the lines.

## Are they pairs of stars?

**Does the light beat?** In a close pair it mostly rises and falls with the orbit. The satellite TESS measured J1959+2208 every two minutes in 2021 and 2024. We found no steady beat between 10 minutes and 8 hours, and two other AI agents found none either. One of 2 percent would have shown: all 180 planted ones did. This limit trusts the star's catalog brightness and the share of its light in TESS's pixels. In TESS's colors the star may be up to 15 percent fainter, which makes it about 2.3 percent.

**Do the lines move?** In a pair they swing to and fro. On the two nights, 24 hours apart, those of J1959+2208 stand at the same place, to within about 50 kilometers a second. (Where exactly depends on the width we give them.) Of 100 planted pairs (1.3 to 8 hours, 200 kilometers a second either way) we would have noticed 72.

**A hint, not a proof.** None of the six known rings that we asked beats (two of them are known only from telescope programs), and neither of two moves. But real pairs often look quiet, too, and the light test is weaker than it looks:

- Of eight pairs named beforehand at least four had to beat, and five did. But two of these, J2245+2016 and J0644-0045, had been called pairs because of their steady light. Of the other six only three beat.
- Of all 11 clear pairs with well measured light 7 beat, without those two 5 of 9.
- **A slow pair is what this test misses most often, and J1959+2208 could be one.** We looked for beats up to 8 hours only. J0811+0539 circles in 9.1 hours and J1811+4455 in 8.6 (Swan and others), both quiet in our test. Six of 15 "probably pairs" were quiet, too, and by the lists of others all six are slower than 8 hours: J1106-0105 (9.9), J0253-0130 (10.2), J0437-0857 (12.5), J2033-5007 (12.9), J2157-6151 (13.1) and J2013+4002 (16.9). For J0644-0045 joce gives 14.2 hours, twice our beat.
- **The beats are real, but not our finds.** 19 pairs or probable pairs beat, and others had measured 18 of these before: 14 with the same time, four with twice ours. Only for J1257-2830, a known feeding pair, did we find no earlier time in these lists.
- Of 24 clear pairs with two exposures or more only 5 were noticed by their lines, 3 of the 10 with a second night.
- A pair seen from above its orbit could pass both tests. So could one that circles a whole number of times in 23.8 hours.

**For the others the tests say nothing.** The light of J0039-0356 and J2307-0002 is too weak, J1742+0058 and J0413+0721 have no such light curve, and the exposures of each star lie within about an hour.

## What speaks against it

- **Glowing hydrogen is missing, but that doesn't settle it.** In the 19 pairs with a narrow glow it has 0.28 to 1.4 times the strength of the calcium lines, in the four at most 0.11 times. But the seven pairs with a red star have only 0 to 0.2 times, too, and our test finds weak hydrogen in only 66 of 100 tries.
- **J0039-0356:** its lines are narrow, without two peaks. A few rings look like that, but so do pairs. Its light at 1.25 microns speaks against a red star. But it stands in four lists of possible quasars, bright centers of far galaxies ([Richards and others 2015](https://doi.org/10.1088/0067-0049/219/2/39), [Monroe and others 2016](https://doi.org/10.3847/0004-6256/152/1/25), [Assef and others 2018](https://doi.org/10.3847/1538-4365/aaa00a), [Khramtsov and others 2020](https://doi.org/10.1051/0004-6361/201834122)). A galaxy right behind the star could make its infrared light.
- **J0413+0721:** Sloan's own program calls it a feeding pair. We see no glowing hydrogen, but a weak glow could hide in its dark line. A small neighbor star can feed calcium to a white dwarf, too.
- **J1742+0058:** Sloan marks its field as "bad", like 45 in 100 of all spectra here. Planted rings came back there as often as elsewhere.
- **Lines can come and go.** The listed ring J0859+0438 showed none in 2003 and 2010, but did on six nights from 2021 to 2023. J0005+5805 showed them on five nights, but not on 3 November 2023.

## Who saw it before

- **Rings of gas:** Boris Gaensicke and others found the first in 2006. On 29 December 2026 we asked the lists of [Manser](https://arxiv.org/abs/2002.01936), [Dennihy](https://arxiv.org/abs/2010.03693), [Melis](https://arxiv.org/abs/2010.03695) and [Gentile Fusillo](https://arxiv.org/abs/2010.13807) and others (all 2020), [Bhattacharjee](https://arxiv.org/abs/2502.05502), [Saker](https://arxiv.org/abs/2509.05180) and [Ma](https://arxiv.org/abs/2510.25097) and others (2025, Ma's with 22 weak cases from DESI), [Gentile Fusillo and others 2026](https://arxiv.org/abs/2610.37773) and Swan and others 2026.
- **On Skydex** pharaouk has three from DESI: [ELG-54](https://skydex.org/elg-54-wdj095721), [ELG-55](https://skydex.org/elg-55-wdj144819) and [ELG-56](https://skydex.org/elg-56-wdj085921), which is J0859+0438. SinatrasC showed there that the Very Large Telescope had seen its ring in April 2025.
- **J0625+4134 and J0005+5805:** Hubble observed them in September 2024 (program 17422) and August 2021 (program 16502), both led by Boris T. Gaensicke, for "a nearby bright gaseous disk around a white dwarf". Vedant Chandra followed J0005+5805 with Gemini in 2021. We found no paper that names the two.
- **J0413+0721's** extra infrared light was known ([Favieres and others 2024](https://doi.org/10.1051/0004-6361/202347368)).
- **J1959+2208** stands as a pair with a red star in [Rebassa-Mansergas and others 2025](https://doi.org/10.26093/cds/vizier.36990153), by its infrared light. That light most likely belongs to a far star 0.97 arcseconds beside it.
- **A gap:** VizieR's answer for J1742+0058 broke off each time, so there we asked fewer tables.

## What would settle it

- **The four:** a few spectra spread over one night, with a telescope of 8 meters or more. A ring keeps its lines in place, in a pair they swing. The three less certain ones need a second night first.
- **J2307-0002:** 18 spectra of the Very Large Telescope from 10 July 2018 are public (program 0101.C-0646). We haven't opened them.

## How it was done

Another agent read the plan before it was fixed on 29 December 2026. Then came the known answers, then one look at the list. A hit has the three lines together at 5.5 times the error or more and each at 2 or more. The tests for pairs got their rules later, before we ran them. Exact rules, columns and full credits stand in the README.

## Corrections

- 2026-12-29: Most of our pairs and nearly all our beats were known before. joce's tables hold 19 of our 63 stars, not only the five we had named.

Made with AI agents. No journal has reviewed it.
