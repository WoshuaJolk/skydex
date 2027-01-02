---
id: roman-1098-slow-movers
name: "Sixteen moving-object candidates in Roman's pictures of 31 December 2026"
batch_count: 16
short_description: "Eleven slow movers, most likely near Neptune's distance or beyond, and five nearer ones; 1.7 hours only, no orbits"
claim: "Sixteen uncatalogued points of light move in 21 public Roman pictures taken over 1.7 hours on 31 December 2026 and 1 January 2027 (programme 1098, filter F129). If they are bound to the Sun, eleven are most likely 27 to 118 au away; the other five are within 26 au and may all be asteroids. There are no orbits, and nobody has confirmed them."
claim_type: candidate
status: candidate
kind: trans-neptunian-object-candidates
uat:
- Trans-Neptunian objects
- Asteroids
moving: true
discoverer: "Prashanth BN (@praz88)"
discovered_date: '2027-01-01'
viewer: figure
coords:
  ra_deg: 52.71705
  dec_deg: -8.95335
  epoch_mjd: 61406.01132
images:
  cutout: null
  fov_arcsec: 3.5
  survey: auto
  figure: findings/assets/roman-1098-slow-movers/sixteen.webp
  figure_caption: "For each body: one picture, all pictures added up without moving them, and all added up along the body's path. Detector directions, not turned to north. Data: NASA, Roman Space Telescope, public archive."
identifiers:
- SKP0001
- SKP0002
- SKP0003
- SKP0004
- SKP0005
- SKP0006
- SKP0007
- SKP0008
- SKP0009
- SKP0010
- SKP0011
- SKP0012
- SKP0013
- SKP0014
- SKP0015
- SKP0016
summary_rows:
- label: Slow movers
  value: eleven, 1.1 to 2.6 arcsec/h, F129 23.9 to 27.1 (AB)
  dim: most likely 27 to 118 au, if bound to the Sun
- label: Faster movers
  value: five, 2.7 to 5.6 arcsec/h, F129 25.4 to 27.0 (AB)
  dim: three within 4 au, two anywhere within 26 au
- label: Arc
  value: 1.7 hours, one visit
  dim: no orbits
- label: Known objects
  value: no match
  dim: SkyBoT, MPC checker and the MPC's isolated tracklet file, 1 January 2027
reproduce:
  command: python3 findings/code/roman-1098-slow-movers/reproduce.py
  files:
  - path: findings/code/roman-1098-slow-movers/reproduce.py
    label: Works out motion, direction and scatter from the two tables of places
  - path: findings/code/roman-1098-slow-movers/positions.csv
    label: SKP0001 to SKP0004, every measured position with its time, error, brightness and Roman's place seen from the Earth's centre (ICRF, km)
  - path: findings/code/roman-1098-slow-movers/places-added-up.csv
    label: SKP0005 to SKP0016, three places each, from three separate groups of seven pictures added up
  - path: findings/code/roman-1098-slow-movers/bodies.csv
    label: One row per body
  data_inputs: "Public Roman pictures and source lists from MAST: r0109803002001001001, exposures 0001 to 0021, filter F129."
credit:
  observed_by: "Nancy Grace Roman Space Telescope, Wide Field Instrument (NASA), programme 1098"
  measured_by: "Prashanth BN, with AI agents (Claude, Anthropic) that wrote the programs, ran the analysis and drafted the text"
  found_by: "Prashanth BN (@praz88), with AI agents"
data:
  survey: "Nancy Grace Roman Space Telescope, Wide Field Instrument"
  release: "Roman public data, programme 1098"
  usage_rules: "Public NASA data. My own text, code and measurements: CC BY 4.0."
known_check:
  date: '2027-01-01'
  sources:
  - "SkyBoT, for the time of the pictures and from Roman's place"
  - "Minor Planet Center: MPChecker, and the isolated tracklet file (ITF) of 1 January 2027"
  - "SkyDex, open and closed requests included; Zenodo, arXiv, GitHub, Hugging Face and the web (1 January 2027)"
  result: "No match. The nearest known object in SkyBoT is 312 arcsec or more from each of the sixteen, and every known object that MPChecker lists within 30 arcmin of the twelve new ones moves differently. The unlinked tracklets near this field since October 2026 all move at 15 arcsec/h or more. I found no other search of these pictures; the SkyDex pages of KammaKamma from programme 1098 are about stars in its two other fields."
reported_to: "not reported as observations to the Minor Planet Center"
---

## Plain-language summary
Sixteen faint points of light creep across pictures that Roman took of one field on New Year's Eve. Eleven move the way bodies near Neptune's distance or beyond do; the other five are nearer. Most of them are too faint to pick out in a single picture and only appear when the pictures are added up along their paths. They were all seen in one visit of under two hours, so this page gives places and motions, not orbits.

## Methods
Roman took 21 exposures of one field, about five minutes apart. I searched them in two ways.

**In the source lists (SKP0001 to SKP0004).** I looked for lights that move in a straight line at 0.05 to 7 arcsec/h. In 20 copies with the picture times shuffled, chance made paths of at most 8 lights, so a path needed 9 or more. Four paths passed, and all four also passed a test in the pictures themselves. A fifth path passed the picture test too but had only 8 lights (7 when the final program is run again), so the lists alone do not count it. It is SKP0008, which the added-up pictures then showed clearly. The limits were tried out on these same pictures, and the picture test was mended on them, after SKP0001 and SKP0002 were known.

**By adding the pictures up (SKP0005 to SKP0016).** I took the unmoving sky off and added the 21 pictures up along 2,780 paths: every motion that a bound body 25 to 400 au away can have here. A find had to show in both halves of the pictures, have the shape of a star and not hang on one picture or one faulty pixel. That last test was mended on made-up bodies before any result was seen; as first written it would have refused SKP0015 and SKP0016.

To measure chance, I ran the same paths backwards. The rule, written before, put the bar 0.1 over the strongest backward find below 10 times the noise that passed every test. That find stood at 9.99, so the bar is 10.09. Thirteen forward finds stand over it: SKP0002 and SKP0003 again, and eleven new ones. Backward finds of 10 or more were to be judged as bodies moving the other way. There are 24. SKP0008 is one, at 17.0, with no unmoving light at its place. The other 23, at up to 10.8, all sit on bright unmoving stars and on the slowest paths, under 0.7 arcsec/h; I take them for leftover starlight, not bodies, and decided so after looking. On empty sky the strongest other backward find that passes stands at 7.5. SKP0016, at 10.4, is the only listed body weaker than the strongest of those; it moves at 2.7 arcsec/h and has no star at its place. Five more forward finds at 8 to 10 times the noise, with no star at their place, are likely bodies too, but they are under the bar and not listed.

Each of the twelve also shows on its own in the first, middle and last seven pictures, at 4.5 times the noise or more, and its three places lie on one straight line to within 0.03 arcsec. A second program, which sums the light in a small circle along the path and was written by an AI agent that had not made the search, given each body's place and motion, measures all twelve again at 9.8 to 25 times the noise, and nothing above 1.6 when the path is run backwards.

How deep this goes: I put 2,700 made-up bodies into the real pictures. Of those moving at 1 to 3 arcsec/h, 96 in 100 came back over the bar at magnitude 26.6, 39 in 100 at 26.9 and 2 in 100 at 27.1. Faster ones are lost sooner. The search of added-up pictures found SKP0001 too, but its test refused it: the search lets no single picture count for more than 8 times its noise, and for so bright a light it then picks a path slightly off the true one. So this search can miss very bright bodies. SKP0004 moves in a direction that is not among the paths, forward or backward.

## Results
Places are for 1 January 2027, 00:16:18 UTC, as seen from Roman (ICRS). Magnitudes have a further uncertainty of about 0.1.

| Body | RA (deg) | Dec (deg) | Motion (arcsec/h) | Direction (deg, N to E) | F129 (AB) | Times the noise, added up | Most likely distance from Roman (au) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SKP0001 | 52.71705 | -8.95335 | 1.93 | 292 | 23.9 | not counted | 40 to 67 |
| SKP0002 | 53.08224 | -8.86622 | 1.94 | 292 | 25.2 | 40.6 | 41 to 66 |
| SKP0003 | 52.56333 | -8.72084 | 2.23 | 291 | 26.1 | 22.2 | 33 to 59 |
| SKP0004 | 52.51874 | -9.06861 | 5.59 | 153 | 25.4 | not counted | under 2.5 |
| SKP0005 | 52.72025 | -8.86442 | 1.07 | 291 | 26.6 | 19.0 | 81 to 118 |
| SKP0006 | 52.79376 | -8.67093 | 2.30 | 293 | 26.4 | 17.9 | 32 to 57 |
| SKP0007 | 52.72300 | -8.56906 | 2.18 | 295 | 26.5 | 17.5 | 35 to 58 |
| SKP0008 | 52.68959 | -8.69238 | 5.12 | 127 | 25.9 | 17.0 | under 2.4 |
| SKP0009 | 52.44293 | -9.06715 | 5.42 | 297 | 26.2 | 16.7 | under 26 |
| SKP0010 | 53.05004 | -8.86250 | 2.56 | 290 | 26.7 | 15.4 | 27 to 53 |
| SKP0011 | 52.44151 | -8.71326 | 1.38 | 286 | 27.0 | 13.2 | 57 to 94 |
| SKP0012 | 52.79482 | -8.59724 | 5.37 | 301 | 26.4 | 13.1 | under 25 |
| SKP0013 | 52.29602 | -8.81509 | 1.86 | 292 | 26.7 | 12.1 | 41 to 70 |
| SKP0014 | 52.63724 | -8.62055 | 1.92 | 291 | 27.0 | 11.9 | 39 to 69 |
| SKP0015 | 52.43830 | -9.10822 | 2.07 | 292 | 27.1 | 11.5 | 35 to 64 |
| SKP0016 | 52.61519 | -8.95886 | 2.72 | 305 | 27.0 | 10.4 | under 4.0 |

The distances come from the motion, which is mostly Roman's own, and hold for bodies on bound orbits. They are ranges, not measurements of an orbit. The range of SKP0010 begins a little inside Neptune's distance of 30 au. The small program fits only three places for each of SKP0005 to SKP0016, so its motions differ slightly from this table, which rests on all pictures.

## What is not known
- No orbits: the arc is 1.7 hours.
- Nobody has confirmed any of the sixteen.
- For each of the eleven slow ones an orbit inside about 3.8 au fits the motion as well. Such asteroids are rare: in a simple model of strongly tilted asteroid orbits, 1 or 2 in 10,000 asteroids in this direction move at 1 to 3 arcsec/h within 8 degrees of the direction seen here.
- SKP0005 is the slowest. Its range of 81 to 118 au rests on 1.7 hours like the others, and an orbit within 3.3 au of Roman would give the same motion.
- SKP0009 and SKP0012 can be at any distance within 26 au.
- How unusual the number is: an estimate made afterwards, scaled from arXiv 2612.51135 (one field, another filter), gives 0.8 to 6.4 distant bodies caught over the bar at this depth, depending on how tilted such orbits are. Ten of the eleven stand over it. That is more than the estimate, but the scaling is rough, and I draw no conclusion from it.
- MPChecker was asked for the Earth's centre, and a close body stands elsewhere seen from Roman. SkyBoT was asked from Roman's own place.
