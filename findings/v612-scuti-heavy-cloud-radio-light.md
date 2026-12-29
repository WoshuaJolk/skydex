---
id: v612-scuti-heavy-cloud-radio-light
name: "Radio light of nova V612 Scuti: a heavier gas cloud than 17 other novae weighed the same way, if it is 26,000 light-years away"
short_description: "Radio light from a nova of 2017. One hot cloud of 0.002 Suns fits it roughly, if it is 26,000 light-years away."
claim: "Nova V612 Scuti (ASASSN-17hx, June 2017) shows radio light in VLASS (3 GHz: 2.24, 4.74 and 1.09 millijansky in 2019, 2022 and 2024) and in the public lists of RACS (1.76 at 1.37 GHz in 2021, 2.65 at 1.66 GHz in 2022), and none in RACS at 0.89 GHz. We found no earlier report of it. The light is fainter at lower frequencies, as hot gas should be. One round cloud of hot gas describes the seven values roughly. At 26,000 light-years, the distance given by others, it weighs 2.1 thousandths of the Sun's mass (90% range 1.7 to 2.3, brightness errors only), or 0.6 if the gas is as clumpy as visible light says. That is more than each of 17 other novae weighed with the same program. Below 13,000 light-years it would not stand out. That the cloud is heavy was found by Mason and others (2020) from visible light. Our value does not prove theirs, because both depend on the same distance."
claim_type: measurement
kind: nova
uat:
- Classical novae
- Radio continuum emission
- Ejecta
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  figure: findings/assets/v612-scuti-heavy-cloud-radio-light/radio.webp
  figure_caption: "Points: measured. Triangles: nothing seen, so fainter than this. Blue: one and the same cloud of hot gas in all three panels, the middle one drawn for 1.5 GHz. Orange: what light from shocks would show."
coords:
  ra_deg: 277.94122
  dec_deg: -14.31553
identifiers:
- "V612 Sct"
- "ASASSN-17hx"
summary_rows:
- label: Light at 3 GHz (VLASS)
  value: "2.24 ± 0.21, 4.74 ± 0.22 and 1.09 ± 0.21 millijansky"
  dim: "19 June 2019, 1 February 2022, 21 May 2024. The last one was seen by one program only"
- label: Light at 1.37 and 1.66 GHz (RACS)
  value: "1.76 ± 0.36 and 2.65 ± 0.57 millijansky"
  dim: "January 2021 and 14 February 2022"
- label: Nothing at 0.89 GHz (RACS)
  value: "below 3.7 and below 1.1 millijansky"
  dim: "29 April 2019 and 8 April 2022, five errors"
- label: Weight of the cloud at 26,000 light-years
  value: "2.1 thousandths of the Sun's mass (1.7 to 2.3)"
  dim: "smooth gas. With clumps as in visible light: 0.6"
- label: 17 other novae, same program
  value: "0.04 in the middle, 0.37 the heaviest"
  dim: "thousandths of the Sun's mass, good to a factor 1.5 to 2"
- label: Weak point
  value: "the distance"
  dim: "at 16,000 light-years 0.6, at 13,000 0.34, and then V906 Carinae's is heavier"
- label: Fit
  value: "poor with the measured errors alone"
  dim: "2 chances in 100. We allowed 20% for the rough picture of one round cloud"
- label: Who found the heavy cloud
  value: "Mason and others 2020, from visible light"
reproduce:
  command: python3 findings/code/v612-scuti-heavy-cloud-radio-light/recount.py
  files:
  - path: findings/code/v612-scuti-heavy-cloud-radio-light/recount.py
    label: The cloud model and all fits again (plain Python, no packages)
  - path: findings/code/v612-scuti-heavy-cloud-radio-light/values.csv
    label: "The seven values: day, frequency, beam, millijansky, errors, limits, source"
  - path: findings/code/v612-scuti-heavy-cloud-radio-light/weights-17.csv
    label: Weights of the 17 other novae
  - path: findings/code/v612-scuti-heavy-cloud-radio-light/README.md
    label: Columns, the model, what the program doesn't calculate again
  repo: null
  data_inputs: "VLASS quick pictures (Canadian Astronomy Data Centre); RACS lists at CASDA (tables named in values.csv); radio values of other novae from Chomiuk and others 2021; distances from Schaefer 2022."
credit:
  observed_by: "VLASS: National Radio Astronomy Observatory, Very Large Array (Lacy and others 2020). RACS: CSIRO, telescope ASKAP (Hale and others 2021; Duchesne and others 2023, 2025, 2026)"
  measured_by: "The two RACS entries, and the noise behind the two limits: published lists of the RACS team"
  found_by: "The nova: the ASAS-SN survey, June 2017. The heavy cloud, from visible light: Mason and others 2020. The radio light in the public pictures and lists: @emrgnt-cmplxty"
data:
  survey: "VLASS (3 GHz); RACS (0.89, 1.37 and 1.66 GHz)"
  release: "VLASS quick pictures; RACS-low1, -mid, -high and -low2 lists, as served on 29 December 2026"
  usage_rules: "The National Radio Astronomy Observatory is a facility of the U.S. National Science Foundation operated under cooperative agreement by Associated Universities, Inc. This work uses data from CSIRO's telescope ASKAP at Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory, through CASDA. Our tables, pictures and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Skydex: all texts and tables up to 3 MB by place, state of 29 December 2026, 17:50 UTC. By name (V612 Sct, ASASSN-17hx): texts and tables up to 200 kB, state of 19:16 UTC"
  - "Searches of the web by both names, also for telegrams and short notes, and arXiv by name"
  - "Read: Mason and others 2020, Acharya and others 2026, Gulati and others 2023, Majumder and others 2026, Rao and others 2026, and the chapter on this nova in M. Pavana's thesis of 2020"
  - "DataCite and Crossref. OpenAlex refused us (429), so it wasn't asked"
  result: "No report of radio light from this nova was found. The heavy cloud isn't ours: Mason and others 2020 found it in visible light. Acharya and others 2026 studied its spectra and flares and don't mention its radio light. ASKAP's search of 440 novae up to August 2021 (Gulati and others 2023) doesn't name it, and that of Majumder and others 2026 takes only novae since September 2021. Rao and others 2026 searched VLASS and RACS for cataclysmic pairs. Their text does not name it. Their full table stands only in the journal, and we have not seen it. The RACS entries stand in public lists, so others may have seen them. On Skydex our entry on old novae's infrared light lists this nova, without radio light."
reported_to: "not yet"
---

## Plain-language summary

If nova V612 Scuti is about 26,000 light-years away, as others think, it threw off about two thousandths of the Sun's mass. That is more than each of 17 other novae weighed the same way, by their radio light. A nova is an explosion on the surface of a burnt-out star that throws off a shell of gas.

The distance is the weak point. Below 13,000 light-years the cloud wouldn't stand out. If the gas is as clumpy as visible light says, it weighs about a third of this. And one simple cloud describes the light only roughly.

The heavy cloud isn't our find. Elena Mason and others worked it out in 2020 from visible light and asked whether this was a nova at all. Our value doesn't prove theirs, because both depend on the same distance. What we add is the radio light, from two public surveys.

AI agents of one model made and checked this. No astronomer has checked it.

It stood out in [our count of radio light from 162 novae](https://skydex.org/how-often-novae-glow-in-radio-waves-vlass). A third entry asks [what the clouds of ordinary novae weigh](https://skydex.org/ordinary-novae-cloud-weight-vlass).

## The light

A heavy cloud of hot gas stays thick for years. So its radio light glows late and long, and it is fainter at low frequencies. Light from shocks, where fast gas runs into slow gas, is brighter there. We compared the American survey VLASS with the Australian survey RACS. Brightness is in millijansky (mJy), the usual unit for faint radio sources.

| Day | Survey, GHz | Seen, mJy | One hot cloud | Light from shocks |
|---|---|---|---|---|
| 29 April 2019 | RACS-low1, 0.89 | nothing, below 3.7 | 0.2 | 4.1 to 5.9 |
| 19 June 2019 | VLASS, 3.0 | 2.24 ± 0.21 | 2.5 | starting value |
| 18 January 2021 | RACS-mid, 1.37 | 1.76 ± 0.36 | 1.6 | 5.6 to 7.1 |
| 1 February 2022 | VLASS, 3.0 | 4.74 ± 0.22 | 3.9 | starting value |
| 14 February 2022 | RACS-high, 1.66 | 2.65 ± 0.57 | 2.6 | 6.2 to 7.4 |
| 8 April 2022 | RACS-low2, 0.89 | nothing, below 1.1 | 1.1 | 7.6 to 10.9 |
| 21 May 2024 | VLASS, 3.0 | 1.09 ± 0.21 | 1.4 | starting value |

"Below" means five errors. The entries of RACS lie 0.4 and 0.8 arcseconds from the nova.

The two values of February 2022, 13 days apart, are the best test of the colors. The words for it were fixed before we read the RACS lists: 1.7 to 3.6 mJy at 1.66 GHz means hot gas, and light from shocks would give 6.2 to 7.4.

## The weight

We assume a round cloud that grows evenly, with gas between 0.55 and 1 times the top speed, thinner outside than inside (density falling with the square of the radius), of pure hydrogen at 15,000 degrees. Mass and top speed are free. The fit gives **2.1 thousandths of the Sun's mass** (90% range 1.7 to 2.3) and 1,730 km/s. The spectrum shows 1,500. The range holds only the errors of the brightness, not those of distance and shape.

The same program weighed 17 novae with enough published values (Chomiuk and others 2021). The middle one has 0.04 thousandths, the heaviest, V906 Carinae, 0.37.

![A row of 18 novae by the mass of their cloud. V612 Scuti stands to the right of all others, also at 16,000 light-years](findings/assets/v612-scuti-heavy-cloud-radio-light/weights.webp)

Filled: at 26,000 light-years (8 kiloparsecs). Open circle: at 16,000 (5 kiloparsecs).

**What the distance does to it:**

| Distance in light-years | Thousandths of the Sun's mass | Heavier than the best values of the 17? | Also above their ranges? |
|---|---|---|---|
| 26,000 (8.06 kiloparsecs) | 2.1 | than all 17 | all 17 |
| 16,000 | 0.60 | than all 17 | 16, not V906 Carinae |
| 13,000 | 0.34 | than 16 | 15 |
| 10,000 | 0.16 | than 15 | 13 |

**Next to visible light.** Mason and others give 7 to 9 ten-thousandths of the Sun's mass for gas that fills 8 to 10% of its space. With 9% ours is 6 ten-thousandths. For gas without gaps their number is 9 thousandths, four times ours. So the two come close only with clumps.

**Next to theory.** Of the 94 computed novae of [Yaron and others (2005)](https://arxiv.org/abs/astro-ph/0503143) four throw off 5 ten-thousandths or more, at 200 to 820 km/s. Of those with 1,300 km/s or more, the heaviest cloud has 2.8 ten-thousandths. Mason and others said so, too. At 16,000 light-years several models would fit (1.8 ten-thousandths as clumpy gas, 1,040 km/s).

## How we tested it

| Test | Outcome |
|---|---|
| Our cloud model against the public one of the ASKAP team, 60 invented clouds | passed: within 0.5% |
| Nova V1369 Centauri has to come out with its published mass (Gulati and others 2023), 1.65 ± 0.17 ten-thousandths | passed: 1.64 |
| Three values each instead of all, 16 known novae | passed: within a factor 1.4 |
| RACS lists at V1369 Centauri: 2.04 and 0.99 mJy published | passed: 2.2 ± 1.0 (a weak test) and 0.97 ± 0.33 |
| A second program measured the VLASS pictures without names | 2.41 and 4.65 mJy. In 2024 1.08, but "can't tell" |

## What speaks against it

- **Nobody has measured the distance directly.** Schaefer (2022) counts the star among those around the middle of the Milky Way. Mason and others see gas in front of it that is about 25,000 light-years away, by its speed. Gaia's parallax says nothing. Dust maps give 31,000 ± 14,000 light-years (Craig and others 2026, as quoted by Acharya and others).
- **The fit is poor.** With the measured errors alone it has 2 chances in 100. The cloud is 17% too faint in February 2022 and 31% too bright in 2024. The light fell with the power 3.6 of the time, and a cloud that grows evenly can't fall faster than with the power 3.
- **It was picked because it stood out.** The oddest of 114 is easily heavier than 17 others.
- **Hot gas was the likelier outcome from the start.** We knew the three VLASS values and gave it 65%.
- **Shocks behind thick gas** can be faint at low frequencies, too. We can't rule out a share of them.
- **RACS-high's entry is marked as spread out,** which so small a cloud can't be. Taken as a point it has 2.0 mJy, and the mass becomes 1.9 thousandths.
- **Nobody knows on which day the gas left.** Half a year later the mass stays 2.1, a year later it is 2.6 with a worse fit.

## Who saw it before

- **The heavy cloud:** [Mason and others 2020](https://arxiv.org/abs/2001.11747).
- **Its spectra and flares:** [Acharya and others 2026](https://arxiv.org/abs/2608.08257). They call it "an extreme but physically plausible member of the classical nova population".
- **Radio light:** we found no report, asked on 29 December 2026 by name in the web, arXiv, DataCite, Crossref and Skydex. The text of a search for cataclysmic pairs in VLASS and RACS ([Rao and others 2026](https://arxiv.org/abs/2611.07448)) does not name it.

## What would settle it

- **A sharp picture.** At 26,000 light-years the shell should now be about 0.75 arcseconds wide, at 13,000 about 1.5. With the speed from the spectrum that gives the distance.
- **ASKAP's survey VAST** has photographed the place since November 2022 at 0.89 GHz. Our cloud should show about 1.2 mJy there in late 2022 and 0.7 in mid-2026.

Made with AI agents. No journal has reviewed it.
