---
id: gaia20cgf-at-2020jvp
name: "Gaia20cgf (AT 2020jvp): probably a supernova hidden behind the Milky Way"
short_description: "A red light that Gaia reported in 2020 was probably a supernova in a nearby galaxy behind Milky Way dust."
claim: "Candidate explanation for a known, unclassified transient. Gaia20cgf (AT 2020jvp), found and published by Gaia's alert service in May 2020, was probably a supernova, 2.0 arcmin from HIPASS J1221-59 (16 to 24 Mpc) and behind Milky Way dust of E(B-V) 1.23. Type II fits best, but that is less sure. Until 29 December 2026 we said 'very probably'. Then our program found a very faint light close to the place in pictures of 2024 (magnitude 24.4 in the i band, not confirmed by a second measurement), as a dwarf nova could leave; before 2020 we only know that nothing brighter than 21.9 was there. We know of no proper spectrum, and the galaxy was found by looking, not by a test fixed in advance."
claim_type: archival candidate
kind: supernova-candidate
uat:
- Supernovae
- Transient sources
- Interstellar dust extinction
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-23'
status: candidate
viewer: data-plot
images:
  cutout: null
  survey: dss2
  fov_arcsec: 300
  scale_label: '5 arcmin across'
  figure: findings/assets/gaia20cgf-at-2020jvp/light-curve.webp
  figure_caption: "Blue: the new light. Orange: SN 2018amc, picked because it looks alike. Line: how radioactive cobalt fades. Gaia data."
coords:
  ra_deg: 185.457292
  dec_deg: -59.713583
  epoch_mjd: null
identifiers:
- Gaia20cgf
- AT 2020jvp
summary_rows:
- label: Seen first by
  value: "Gaia's alert service, May 2020"
  dim: "S. T. Hodgkin and others"
- label: Rise
  value: "at least 4.8 magnitudes"
  dim: "about 80 times brighter or more"
- label: Level part
  value: "at least 54 days"
  dim: "five measurements on three dates"
- label: Slow fade
  value: "1.0 magnitude per 100 days"
  dim: "radioactive cobalt gives 0.98"
- label: Likely home galaxy
  value: "HIPASS J1221-59, 2.0 arcmin away"
  dim: "50 to 80 million light-years"
- label: An unrelated galaxy so close
  value: "0.2 to 0.4 of 100 cases, up to 1.3 on a wider count"
  dim: "counted after we had seen the match"
- label: In 2024
  value: "perhaps a very faint star at the place"
  dim: "magnitude 24.4, not confirmed; too faint for the older pictures"
- label: Missing
  value: "a proper spectrum"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Days since Gaia first saw it bright"
    y_label: "Magnitudes fainter than on the first night"
    invert_y: true
    legend_pos: top-right
    series:
    - label: "Gaia20cgf in Crux"
      color: "#257de0"
      style: points
      points:
      - [0.0, 0.0]
      - [11.5, -0.010]
      - [54.1, 0.084]
      - [112.9, 1.807]
      - [131.1, 2.013]
      - [175.3, 2.415]
      - [184.7, 2.511]
      - [226.5, 2.994]
    - label: "SN 2018amc, a known Type II, picked because it looks alike"
      color: "#f47230"
      style: points
      points:
      - [0.0, 0.0]
      - [29.5, 0.100]
      - [59.7, 0.205]
      - [105.8, 1.893]
      - [130.3, 2.062]
      - [170.8, 2.359]
      - [203.2, 2.609]
      - [227.2, 2.786]
      - [280.4, 3.401]
      - [321.6, 3.791]
reproduce:
  command: python3 findings/code/gaia20cgf-at-2020jvp/numbers.py
  files:
  - path: findings/code/gaia20cgf-at-2020jvp/numbers.py
    label: Recalculates the level part, the fade, the distance range and the gap to the galaxy
  - path: findings/code/gaia20cgf-at-2020jvp/light.csv
    label: Gaia's visits to both objects, also those that saw nothing
  - path: findings/code/gaia20cgf-at-2020jvp/README.md
    label: Columns, origin of the other numbers, credits
  repo: null
  data_inputs: "Gaia Photometric Science Alerts, pages of Gaia20cgf and Gaia18axx; DECaPS2, Dark Energy Camera pictures of March to May 2024, NEOWISE and AllWISE at RA 185.457292, Dec -59.713583; HIPASS and HIZOA-S for the galaxy."
credit:
  observed_by: "Gaia (ESA, DPAC, Photometric Science Alerts Team); DECaPS2 and program 2024A-444496 (Dark Energy Camera, NOIRLab); NEOWISE and AllWISE (NASA, IPAC); HIPASS and HIZOA-S teams"
  found_by: "The light: S. T. Hodgkin and others, Gaia Photometric Science Alerts, May 2020. The explanation and the match with the galaxy: @emrgnt-cmplxty. Kyoto University may have noted the galaxy in May 2020."
data:
  survey: "Gaia alerts; DECaPS2; Dark Energy Camera, 2024; NEOWISE; AllWISE; 2MASS; SkyMapper DR4; HIPASS; HIZOA-S"
  release: "Public archive data"
  usage_rules: "Measurements from public archives, with credit to each survey. The observations belong to the surveys. The chart is our own (CC BY 4.0)."
known_check:
  date: '2026-12-23'
  sources:
  - Transient Name Server, read by a person on 23 December 2026
  - Gaia's page of the alert
  - Purdue's list of bright supernovae, 13 December 2026
  - AAVSO Variable Star Index
  result: "The light is known since May 2020: Gaia announced it as a 'red transient' (category PSN). The Transient Name Server listed no classification, no spectrum and no home galaxy. Purdue's list had type 'unk' and host 'none'. The variable star index has it as 'UG:', an uncertain dwarf nova. A review of our work says that Kyoto University had noted the galaxy in May 2020; we have not found that note. A classification could exist elsewhere."
reported_to: "not yet"
---

## Plain-language summary

In May 2020 the Gaia satellite saw a red point of light in the Southern Cross, at a place where it had seen nothing before. It was probably a supernova, the explosion of a star, in a galaxy 50 to 80 million light-years away that the dust of our Milky Way hides from view. Most likely it was of Type II, the explosion of a massive star.

**Until 29 December 2026 this page said "very probably".** Pictures of 2024 cost us the "very". Added up, they show a very faint light close to the place, of about magnitude 24.4 (a larger number means fainter). The pictures from before 2020 reach only 21.9, ten times brighter, so nobody can say whether the faint light is new. A supernova as a rule leaves nothing that we could see years later at this distance. A dwarf nova, a small double star that flares, leaves its star, and this faint light may be that star. We had fixed before the look that a star too faint for the older pictures costs us the "very".

It is only a weak sign for a dwarf nova:

- **Any star too faint for the older pictures:** 42 to 52 of 100 known dwarf novae would leave one, and 6 of 100 quiet places nearby have one by chance. That is why we had made the rule.
- **One about as faint as this:** only 4 to 9 of 100 dwarf novae would leave one, and 2 of 100 quiet places have one by chance. We counted this only after the look, and we keep the rule.

**The star is not confirmed.** A second measurer, who did not know the place, counted none there. But that program finds only about half of the stars of magnitude 24.0 and one in six of 24.5, so its "no" weighs little.

What else speaks against a supernova: we know of no proper spectrum, and we found the galaxy only by looking around the place. A young star in outburst inside our own Galaxy is the most serious rival.

The light is not ours. Gaia's alert team announced it in 2020. We add an explanation and a measurement of how well the galaxy fits. This is a natural event. No astronomer has checked our work.

## Results

| What | Measured |
|---|---|
| Before | nothing on 63 visits of Gaia, August 2014 to March 2020, and nothing in deep pictures of 2016 and 2017 |
| Rise | at least 4.8 magnitudes, about 80 times brighter or more |
| Level part | at least 54 days, with a loss of 0.1 magnitude |
| Day 113 | 1.8 magnitudes fainter, about five times |
| After that | 1.0 magnitude per 100 days. Radioactive cobalt, which lights old supernovae, gives 0.98 |
| Infrared, 8 July 2020 | magnitude 13.2 at 3.4 micrometers, 12.8 at 4.6 |
| Galaxy beside it | HIPASS J1221-59, 2.0 arcminutes away |
| In 2024 | perhaps a very faint star, magnitude 24.4 near 0.8 micrometers, 0.23 arcseconds from the place. Not confirmed |
| True brightness there, visible light | -15.8 to -17.5 at the near end of the distance, -16.7 to -18.4 at the far end |

A lower magnitude means brighter. In a sample of 68 Type II supernovae the true brightness ranges from -13.8 to -18.3 ([Anderson et al. 2014](https://arxiv.org/abs/1403.7091)).

**The distance** follows from the speed at which the galaxy moves away. Compared with our own group of galaxies that is about 1,200 kilometers per second, or 16 to 17 megaparsecs. Compared with the cosmic background radiation it is about 1,690, or 22 to 24. The Great Attractor, a great mass in that part of the sky, pulls on the galaxies there, so even this range is rough.

In the plot, orange is SN 2018amc, a known supernova of Type II. We picked it because its curve looks alike, so the likeness is an illustration and no evidence.

## What was known before

- **The light.** S. T. Hodgkin and others published it as [Gaia20cgf](http://gsaweb.ast.cam.ac.uk/alerts/alert/Gaia20cgf/), also AT 2020jvp, in May 2020. They called it a "red transient", category PSN, as far as we know "possible supernova". That may be the usual choice on the form, so we do not count it as evidence.
- **The galaxy** was found by the radio glow of its hydrogen. Even the match may not be new: a review of our work says that Kyoto University had noted the galaxy in May 2020. We have not found that note.
- **The kind.** The Transient Name Server, the world's register of new lights, listed no kind, no spectrum and no home galaxy on 23 December 2026. A person read it for us, because it refuses programs. Purdue's list of bright supernovae had type "unk" and host "none" on 13 December 2026. The AAVSO's index of variable stars has "UG:", an uncertain dwarf nova. A classification could exist elsewhere.

## The light we used

| Source | When | For what |
|---|---|---|
| Gaia alerts, visible light | August 2014 to December 2020 | rise, level part, drop, slow fade |
| Gaia's 13 very coarse spectra | 2020 | color. For the kind they were too weak |
| NEOWISE, infrared | 2014 to 2024 | brightness, other outbursts |
| AllWISE catalog, infrared | 2010 | what stood there before |
| DECaPS2 pictures (Dark Energy Camera) | March 2016, January to April 2017 | what stood there before |
| Pictures with the same camera, near 0.8 micrometers | 17 March to 11 May 2024 | 20 added up, 100 minutes: what stands there now |

## How we measured it

- **The match came first.** We came to the galaxy by looking around the place, and counted afterwards how rare such a neighbor is.
- **The color.** We asked how much dust makes 18 known Type II supernovae as red as this light. The dust map of the sky gives a strength of 1.23 there. We fixed marks before we opened the spectra.
- **The fade.** We wrote a rule from this object's own curve (so its own passing says nothing): level for 50 days or more, a sudden drop, then a straight fade near the cobalt rate for 80 days or more. The rule ran once, on Gaia curves of objects of known kind.
- **The old pictures.** We fixed the marks, practiced on the fields beside it and opened the place last. Nine of ten stars that we planted came back down to magnitude 22.4, 21.9 and 21.3 in the bands r, i and z. The rise of 4.8 magnitudes follows for any color of a star hidden below that.
- **The pictures of 2024.** We hid the place, practiced at 300 other quiet places and with 1,500 planted stars, and wrote down what each outcome would mean. Then we opened the place once, on 29 December 2026. Four of 24 pictures were left out before, because a burnt-out star smears light over the place there. The same smear spoils three deep pictures of 2013, so we left those closed.

## How we tested it

We already suspected a Type II supernova when we fixed our marks. AI agents did all of the work.

| Test | Mark | Outcome |
|---|---|---|
| Does an unrelated galaxy lie so close by chance? | none | In 0.2 to 0.4 of 100 cases for galaxies found by hydrogen, up to 1.3 for all infrared galaxies. This is not the chance that we are wrong |
| Is it as red as the dust makes a supernova? | dust strength 0.9 to 1.6 | Passed: 1.02 and 1.23. One step in the wavelength scale moves the first to 0.90, right on the mark |
| Does that color tell the kinds apart? (counted afterwards) | none | **No.** 6 of 15 other Type II supernovae would pass, but so would 8 of 13 Type Ia and 7 of 13 erupting binaries. None of 7 young stars would |
| Do erupting binaries and young stars ever fade like this? | at most 1 of at least 40 | Passed: 0 of 81. But only 1 of 27 known Type II supernovae does |
| Was a star there before? | none above three errors within 0.35 arcseconds | Passed: nothing. In one color the depth met its mark by only 0.08 magnitudes |
| Could the old pictures have spoken against a supernova? | at most 3 of 100 random places hold a star | **Missed**: 3.5 of 100 |
| Do the coarse spectra show the kind? | a rule that recognizes at least 35 of 100 Type II supernovae and lets at most 2 others pass | **Missed**: 2 of 15 recognized, 1 of 29 others let pass. A second rule, for hydrogen alone, took 6 of 15 but also 5 of 29 others. We used neither |
| Does the last coarse spectrum, day 226, show a line of an old supernova? | within 15 nanometers of one | **Missed**: its light centers at 713 nanometers, 17 from the calcium line |
| Does a star stand there in the deeper pictures of 2024? | one too faint for the old pictures turns "very probably" into "probably" | **Perhaps:** a light of magnitude 24.4, 9.5 times the error of a lone star |
| Do stars planted at the place come back in them? | at least 8 of 10 at magnitude 24.0 | Passed: 10 of 10. But of planted stars of 24.5 the program finds only about half |
| How often does a quiet place have a star of its own in them? | at most 12 of 100 | Passed: 6 of 100 |
| Second measurement of the pictures of 2024 | star or no star within 0.25 arcseconds | **Not confirmed:** no star counted, but a faint point 0.27 arcseconds away. This program finds about half of the stars of 24.0 and one in six of 24.5, so its "no" weighs little |
| Second measurement of the Gaia and NEOWISE data | none | Same galaxy, same kind. Slow fade 1.02 ± 0.03 magnitudes per 100 days, or 0.96 ± 0.05 without the last point |
| Second measurement of the old pictures | none | Nothing there either. The first measurer knew what we suspected, the second did not know which place was ours |

**Who measured blind.** Another AI agent of the same model did not know our numbers. It had the same data, so this checks our work and not the sky. Its task asked for galaxies nearby, so it could guess that one may matter, but none was named. For the old pictures a helper, also such an agent, measured six nameless places. For those of 2024 another one judged 24 small pictures under numbers: ours, 11 other quiet places and 12 with planted stars.

**What the fading test means.** It speaks against the rivals and does not prove a supernova. One match among 108 curves, falling at random, would hit a Type II in one case of four. Of the 26 others, 23 never stayed level for 50 days on Gaia's few visits. Had we missed this mark, we would have said only "probably" from the start. Now we say so for another reason, the pictures of 2024.

## What else it could be

| Rival | Against it | What is left |
|---|---|---|
| A young star in outburst, the most serious one | Gaia had seen all 36 comparable young stars before their outburst, this one never. One outburst in ten years, a straight fade | Outbursts of 5 or 6 magnitudes exist. A very faint young star would be missing from our lists |
| A dwarf nova, a small double star that flares | It lost 0.1 magnitude in 54 days. The longest such outbursts lose about that much a day. It was too red, by our estimate | The old pictures exclude hardly any with so long an outburst. The faint light of 2024, if it is a star, would fit |
| A nova in our Galaxy | Even a faint one would have to be more than about 230,000 light-years away, far outside the disk | The old pictures say almost nothing against it |
| Two merging stars | In our Galaxy even the faintest of three with a measured peak ([Pastorello et al. 2019](https://arxiv.org/abs/1906.00812)) would be at least about 100,000 light-years away. In the hidden galaxy it would beat all of that study, at the faint end only just | A weaker one, or one wrapped in its own dust. This case is only moderate |

## What speaks against it

- **A very faint star may stand there today.** It may also be no star, a stranger in a crowded field, or one that stood there all along. And gas around an old supernova that still glows could look the same.
- **We know of no proper spectrum,** the light split finely into its colors. Gaia's coarse ones neither confirm nor exclude a supernova.
- **It lies far out,** 31,000 to 46,000 light-years from the center of a small galaxy, and it could be half as much again if the galaxy is tilted. That is about the edge of where we expect its gas.
- **The drop is shallow.** Carried back to day 80, the slow fade starts 1.4 magnitudes below the level part. Type II supernovae have 2.35 on average. Dust and Gaia's filter explain a part of it.
- **Nobody saw the drop** between day 54 and day 113, and the level part rests on five measurements on three dates.
- **It is bright for its kind in the infrared,** like the two brighter ones of three known cases ([Szalai et al. 2019](https://arxiv.org/abs/1803.02571)), and brighter than all three at the larger distance.
- **The infrared list of 2010 is shallow.** It covers the place and has no source within 13 arcseconds, but it ends at magnitude 14.5 at 3.4 micrometers and 15 at 4.6. It would have missed a faint young star.
- **One infrared picture of January 2019 has a bright spot there.** The others of those days do not: probably a cosmic ray hit.

## What we took back

Five statements of our own were wrong or too strong. The first we took back on 29 December 2026, the others on 23 December 2026:

- **"Very probably a supernova."** Now we say "probably". Pictures of 2024 show a very faint light close to the place, and we had fixed before the look that such a light costs us the word. None of our earlier measurements changed.
- **"Very probably a Type II supernova."** Our tests of the kind do not carry that. Type II fits best, but it is less sure than the supernova itself.
- **"The galaxy is new here."** Kyoto University may have noted it before us.
- **"No merger of two stars reaches magnitude -15."** Two in the study we used do (-15.0 and -15.5), so the case against a merger is weaker than we wrote.
- **"Mergers stay bright in the infrared for years."** Not all do, so how long the light lasted does not decide it.

## What would settle it

- **A spectrum taken in 2020,** if somebody has one. Broad lines of hydrogen would show a Type II supernova.
- **Deeper or sharper pictures of the faint light, or its color.** They would show whether it is a star, and tell a hot small double star from a cool stranger.
- **A deep infrared picture,** which could show the galaxy or a young star.
- **A second outburst** would rule out a supernova.

## Sources

Gaia's light, a program that recalculates the drop and the slow fade, and a README with smaller numbers and more tables are attached. Gaia: ESA, DPAC and the Photometric Science Alerts Team. The pictures of 2024 were taken by other astronomers for another purpose, program 2024A-444496 with the Dark Energy Camera (NOIRLab). We know of no publication that looks at this place in them, but we did not search again for one.

Made with AI agents. No journal has reviewed it.
