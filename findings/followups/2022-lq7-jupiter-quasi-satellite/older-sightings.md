---
parent: 2022-lq7-jupiter-quasi-satellite
id: older-sightings
title: "The result holds over eleven years: 2022 LQ7 shows in pictures of 2011 and probably of 2021"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-31"
summary: "2022 LQ7 is a quasi-satellite of Jupiter now, in all copies of an orbit that reaches back to October 2011. The state is at least about 3,700 years old. Before it the asteroid probably moved like a Trojan behind Jupiter."
evidence:
  - label: "Quasi-satellite now"
    value: "200 of 200 copies of the new orbit, with the page's own test"
  - label: "October 2011"
    value: "Seen by CFHT on 24 October (10 to 11 times the error) and in Pan-STARRS's pictures of 19 October along the same path"
  - label: "2 May 2021"
    value: "A weak light, 2 to 3 arcseconds from the foretold place. Probably the asteroid. Every result is given with and without it"
  - label: "In the state since"
    value: "At least about 3,700 years. The upper end is open: 41 to 82 of 200 copies were in it 10,000 years ago"
  - label: "Before that"
    value: "Always behind Jupiter, like a Trojan, in 86 of 101 copies, without 2021 in 148 of 156"
  - label: Data
    value: "Public pictures of CFHT, the Dark Energy Camera and Pan-STARRS1, 52 places of 2022 from the Minor Planet Center"
images:
  figure: findings/followups/2022-lq7-jupiter-quasi-satellite/assets/older-sightings/sightings-2011.webp
  figure_caption: "2011. Left: the light in CFHT's picture. Middle: no light there in other years. Right: 14 pictures added along the foretold path"
reproduce:
  command: python3 findings/followups/2022-lq7-jupiter-quasi-satellite/code/older-sightings/check.py
  data_inputs: "The attached tables are enough. The other programs use JPL DE440 and public pictures of CFHT, DECam and Pan-STARRS1"
  files:
    - path: findings/followups/2022-lq7-jupiter-quasi-satellite/code/older-sightings/README.md
      label: "Files, method, all tests, what can't be counted again from here, sources"
    - path: findings/followups/2022-lq7-jupiter-quasi-satellite/code/older-sightings/check.py
      label: "Counts the numbers of this follow-up again (plain Python)"
    - path: findings/followups/2022-lq7-jupiter-quasi-satellite/code/older-sightings/sightings.csv
      label: "The two older places as measured"
    - path: findings/followups/2022-lq7-jupiter-quasi-satellite/code/older-sightings/orbit.json
      label: "New orbit with its errors. orbit-without-2021.json leaves the weak light out"
    - path: findings/followups/2022-lq7-jupiter-quasi-satellite/code/older-sightings/copies.csv
      label: "200 copies: how long in the state, and what came before. copies-without-2021.csv: the same without 2021"
    - path: findings/followups/2022-lq7-jupiter-quasi-satellite/code/older-sightings/swing.py
      label: "Follows the copies for 10,000 years. second.py does it again in another way"
    - path: findings/followups/2022-lq7-jupiter-quasi-satellite/code/older-sightings/forecast.py
      label: "Fits the orbit and foretells the places of 2011 and 2021"
    - path: findings/followups/2022-lq7-jupiter-quasi-satellite/code/older-sightings/panstarrs.py
      label: "Adds Pan-STARRS's pictures of 2011 along the path. cfht.py, decam.py and march.py measure the single lights"
    - path: findings/followups/2022-lq7-jupiter-quasi-satellite/code/older-sightings/slip.py
      label: "The page's own programs with one solar mass in both places"
---

**Paul Friend's result holds: 2022 LQ7 is a quasi-satellite of Jupiter now.** The page followed 200 slightly different copies of the orbit, as far apart as the measurements allow. All were in that state. All 200 copies of a sharper orbit are, too, with or without the light of 2021.

The page asks for older sightings, because the asteroid had been followed for only 147 days in 2022. It shows in public pictures of October 2011, and probably in one of May 2021. So the track is now eleven years long.

A **quasi-satellite** goes around the Sun in step with a planet, so that it seems to circle the planet. A **Trojan** shares the planet's orbit as well, but always stays far ahead of the planet or far behind it.

## The older sightings

The Canadian archive's search for solar system objects (SSOIS) lists public pictures along an asteroid's path. Two of them show a light near the foretold place:

| Middle of the exposure (UTC) | Telescope | Place (J2000, degrees) | Magnitude | Light, in units of its error |
|---|---|---|---|---|
| 24 October 2011, 14:06:58 | CFHT in Hawaii, 150 seconds | 53.691269, +44.821520 | 22.9 (red) | 10 to 11 |
| 2 May 2021, 04:11:59 | Blanco in Chile (DECam), 256 seconds | 193.516526, -28.241672 | about 23 (near infrared) | 5 to 7 |

The higher the magnitude, the fainter the light. An arcsecond is a 3,600th of a degree.

**2011 is firm.**

- The places of 2022 alone put the asteroid of 2011 on a short line in the sky, known to 0.1 or 0.2 arcseconds across, but only to 40 or 60 along it. The light lies 0.3 beside this line, a little more than expected, and 3 to 6 from its middle. Its brightness fits.
- **The strongest test:** Pan-STARRS, a survey telescope in Hawaii, took 14 pictures of the path on four other nights of that autumn. They had no part in the orbit. Added along the path, they show a light at 7 times the noise, 0.5 arcseconds from the foretold place and on the same side as CFHT's. At the foretold place itself it is 3.5. None of 6,504 random places without a star came above 3.6, and none above 4.0 when we searched around them in the same way.
- Most of it comes from two pictures of 19 October, 5.0 and 4.3 times the noise. They were taken 19 minutes apart, and the foretold place moves by 7 arcseconds in between. A star would stand still. An unrelated asteroid that crossed the path on 24 October would not have been on it five days before.

**2021 is weaker.** A light like this turns up by chance within 3 arcseconds of a given place about 2 times in 1,000, and in 2025 the place is empty. But it lies 2 to 3 arcseconds from where the orbit of 2011 and 2022 puts it. That is 2 to 3 times the expected error, and up to 5 times if one trusts the place of 2011 fully. One orbit still fits all places. So we say "probably" and give each result with and without it.

**A second picture of 2021 speaks for it.** The same camera took it on 27 March. At the place that the orbit with the light of May foretells, it shows a faint light, about 0.2 arcseconds off and of the right brightness. Two programs written apart give it 4.5 and 4.7 times the noise. At the place foretold without the light of May there is nothing. Of 30,000 random places without a star, 3 in 1,000 show a light as strong. We measured this picture last, so it isn't in the orbit or in any other number here.

![Left: the light of 24 October 2011, in the circle. The white stripe is a dead column of the camera. Middle: the same place in Pan-STARRS's sum of several years, empty. Right: 14 pictures of autumn 2011 added along the foretold path. The other dots are stars.](findings/followups/2022-lq7-jupiter-quasi-satellite/assets/older-sightings/sightings-2011.webp)

The mean distance from the Sun is now 5.20499 au (Sun to Earth is 1 au). Its error falls from 0.0001 to 0.000002 au without 2021 and to 0.0000008 with it.

## Since when?

We followed 200 copies of each orbit 10,000 years back, with the Sun and seven planets as separate bodies (Mercury counts with the Sun):

| Swinging around Jupiter without a break | With 2021 | Without 2021 |
|---|--:|--:|
| began 3,650 to 5,000 years ago | 57 | 119 |
| began earlier, within the 10,000 years | 61 | 40 |
| was already in the state 10,000 years ago | 82 | 41 |
| Shortest of all copies | 3,910 years | 3,688 years |

So the state is **at least about 3,700 years old**, a little less than the page's 4,000. How much older, we can't say: that hangs on the light of 2021 and on tiny changes of the orbit.

Ahead, 40 copies of each orbit all stay quasi-satellites for 10,000 years.

## What was it before?

In 101 copies with 2021 one can see what came before. In 86 of them the asteroid stayed behind Jupiter for the 400 years or so that we looked at, mostly by 50 to 100 degrees, and in 14 ahead of it. Without 2021 it is 148 of 156 behind and 7 ahead. That is how a Trojan moves. So 2022 LQ7 probably came from the Trojans' region behind Jupiter, the kind of change that the page quotes from Ding and others (2023).

## A small thing in the program

`analyze.py` works out the start values for the Sun alone, but the long run uses a Sun that also holds the four inner planets. So the start speed is three millionths too high, which shifts the mean distance by 0.00012 au. That is only as much as the error of the orbit of 2022, and the page's main result doesn't change:

| Years back (5, 50 and 95 in 100 copies) | As on the page | One mass in both places |
|---|---|---|
| Orbit of 2022 | 4,055 / 5,478 / 10,000 | 4,252 / 5,469 / 10,000 |
| New orbit | 5,476 / 5,477 / 5,478 | 4,261 / 4,261 / 4,261 |

It only matters for a sharper orbit. With the inner planets as bodies of their own the page's test then gives 3,911 to 10,000 years for 40 copies, much like our table. Done that way with the orbit of 2022, the page's "at least 4,000 years" becomes about 3,600. Our own first version had a slip of the same kind, with Mercury.

## Still open

- We haven't sent the two places to the Minor Planet Center.
- The long runs hold gravity only, without relativity. Gas from a sleeping comet would change the far past.
- Old pictures could decide about 2021. SSOIS lists 83 by the Subaru telescope, of 2019, 2020 and 2023. On 23 March 2020 the asteroid was near magnitude 25, and the two orbits lay more than 2 arcseconds apart. We haven't opened any of them. In February 2027 it is 2.6 arcseconds, but the asteroid is near magnitude 26 then.

Earlier work: the quasi-satellite is Paul Friend's find. The 52 places of 2022 come from Pan-STARRS and other observers through the Minor Planet Center. All credits are in the README.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
