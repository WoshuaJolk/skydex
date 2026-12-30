---
parent: xray-pulsar-ngc-3109-june-2025-hendrik
id: dark-before-and-a-hot-star
title: "Dark in 1992 and on 15 dates from 2014 to 2022, a pulse that quickened in June 2025, and a hot star at its place"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-31"
summary: "Hendrik's pulsar holds. ROSAT, Swift and eROSITA saw no such light from 1992 to 2022. The period of 46.6653 seconds got shorter within 25 hours. Falling gas, an orbit or a wandering pulse can do that. A hot star is the best candidate for the partner, but missed our own mark."
evidence:
  - label: "The pulse of June 2025"
    value: "Counted again from the entry's 18,299 photons: 46.67 seconds, in all three cameras"
  - label: "ROSAT, May, June and November 1992"
    value: "5 photons where June 2025's light would have given 291. At most 5 in 100 of that light in each of two recordings"
  - label: "Swift, July 2014 to October 2022"
    value: "2 photons in 25 visits, 420 expected. On 15 dates below a third of June 2025's light, the other visits were too short"
  - label: "Exact period"
    value: "46.6653 ± 0.0002 seconds in the middle of the recording, at the center of the Solar System"
  - label: "Its change"
    value: "-8.5 ± 1.7 × 10⁻⁸ seconds per second, together 0.008 seconds. An orbit or a wandering pulse can imitate it"
  - label: "Hot star"
    value: "0.2 arcseconds from the X-ray place, magnitude 22.0. One like it is there by accident in 9 of 100 cases. Our mark was 5"
  - label: Data
    value: "The entry's photon times, ROSAT, Swift, eROSITA, XMM-Newton's source list, Hubble (programs 16104 and 17520), Gaia"
images:
  figure: findings/followups/xray-pulsar-ngc-3109-june-2025-hendrik/assets/dark-before-and-a-hot-star/three-results.webp
  figure_caption: "Left: how bright it can have been. Middle: the pulse against an even clock, with standard errors. Right: Hubble, 3 November 2020, F475W, north up, east left. Circles of 0.6 and 0.9 arcseconds. The small dot left of the hot star shows only in this color and is sharper than a star, so probably a particle hit"
reproduce:
  command: python3 findings/followups/xray-pulsar-ngc-3109-june-2025-hendrik/code/dark-before-and-a-hot-star/check.py
  data_inputs: "The attached tables and the entry's own photon times are enough. The other programs need public files of HEASARC, ESA, MAST and VizieR"
  files:
    - path: findings/followups/xray-pulsar-ngc-3109-june-2025-hendrik/code/dark-before-and-a-hot-star/README.md
      label: "Files, method, all marks and their outcome, what can't be counted again from here, sources"
    - path: findings/followups/xray-pulsar-ngc-3109-june-2025-hendrik/code/dark-before-and-a-hot-star/check.py
      label: "Counts the numbers of this follow-up again (plain Python)"
    - path: findings/followups/xray-pulsar-ngc-3109-june-2025-hendrik/code/dark-before-and-a-hot-star/MARKS.md
      label: "The marks, written before each step"
    - path: findings/followups/xray-pulsar-ngc-3109-june-2025-hendrik/code/dark-before-and-a-hot-star/swift.csv
      label: "Swift, 25 visits: photons seen and expected. Beside it rosat.csv, erosita.csv and swift-first-count.csv"
    - path: findings/followups/xray-pulsar-ngc-3109-june-2025-hendrik/code/dark-before-and-a-hot-star/sun-center.csv
      label: "How much later each moment of the recording is at the center of the Solar System"
    - path: findings/followups/xray-pulsar-ngc-3109-june-2025-hendrik/code/dark-before-and-a-hot-star/stars.csv
      label: "Hubble's stars within 3 arcseconds. Beside it hot-stars.csv, gaia-pairs.csv and steady.csv"
    - path: findings/followups/xray-pulsar-ngc-3109-june-2025-hendrik/code/dark-before-and-a-hot-star/before.py
      label: "Photons in Swift and ROSAT"
    - path: findings/followups/xray-pulsar-ngc-3109-june-2025-hendrik/code/dark-before-and-a-hot-star/period.py
      label: "Period, its change and made-up copies"
    - path: findings/followups/xray-pulsar-ngc-3109-june-2025-hendrik/code/dark-before-and-a-hot-star/place.py
      label: "X-ray place, stars, chance, red light. Beside it nicer.py and figure.py"
---

**Hendrik's pulsar holds.** It lies toward NGC 3109, a small galaxy 4.2 million light-years away. The X-ray telescope XMM-Newton caught it in June 2025. We counted its pulse again from the page's 18,299 photons, with the page's program and with our own. (An X-ray pulsar is a neutron star, the small and very heavy remnant of an exploded star. Gas falls onto it and shines in X-rays, and with every turn we see the bright spots pass.)

We add three things. In the older recordings we looked at, the pulsar was dark. Its pulse got a little faster during the 25 hours of June 2025: the period shrank by about 8 thousandths of a second. And a hot star stands at its place. That star is the best candidate for the partner that feeds the pulsar, but **it missed the mark we had set before looking**, so we don't name it as the partner.

## Dark before

We counted photons at the place in recordings the page doesn't use. "Expected" is what June 2025's light would have given.

| Recording | When | Photons seen | Empty sky beside it | Expected | At most, June 2025 = 100 |
|---|---|---:|---:|---:|---:|
| ROSAT | 26 to 28 May and 10 June 1992 | 3 | 4 | 169 | 5 |
| ROSAT | 18 November 1992 | 2 | 4 | 122 | 5 |
| Swift | 25 visits, July 2014 to October 2022 | 2 | 4 | 420 | 1.5, all visits together |

"At most" is 95 in 100 certain. Many of Swift's visits were short, so one by one they say less: on 15 of the 25 dates the pulsar was below a third of June 2025's light. For the other ten we can't tell. (That is the stricter of two counts. The other has 17 dates.)

The telescope eROSITA passed over three times in 2020 and 2021. Its list, all passes added up, has sources within 8 arcminutes with only a seventh of June 2025's light, but none at this place.

So none of them saw a spell like that of June 2025. One between the visits would have been missed. And "dark" doesn't mean switched off: outbursts more than twenty times weaker, as many such pulsars have, would have escaped them. The page's own earlier looks run from December 2022 to May 2024 and show almost nothing, too. When the pulsar switched on after that stays open. NICER watched a neighbor until May 2025, but too far beside the pulsar to say anything.

**The weak point:** ROSAT saw only soft X-rays, which gas swallows first. With much more gas in front in 1992, its limit would be 25 instead of 5.

## The exact period, and its change

The page warns that its photon times aren't moved to the center of the Solar System. Earth and satellite move, and that shifts the pulses. We took the motion out.

| | |
|---|---|
| Period in the middle of the recording | 46.6653 ± 0.0002 seconds |
| Its change | -8.5 ± 1.7 × 10⁻⁸ seconds per second |

The change is five times its error. The pulses at both ends come about two seconds earlier than an even clock set in the middle foretells. Of 5,000 made-up recordings with a steady period none showed so much. The pn camera and the two MOS cameras show it separately. It doesn't come from light that grows or fades, nor from one of the two maxima growing: 1,000 made-up recordings of each kind show nothing like it. What would look the same is a pulse that wanders by 4 in 100 of a turn, there and back, while the period stays as it is. Such pulsars can do that. As far as our points leave room for it, wandering makes a bend like this in about 2 to 4 of 100 cases.

**Why it quickened, we can't tell.** Falling gas makes a neutron star turn faster. At June 2025's light the theory of Ghosh and Lamb (1979) gives -5 to -10 × 10⁻⁸ for usual magnetic fields. That fits. But a pulsar on an orbit, just being pulled toward us, shows the same. Round orbits up to about 20 days are strong enough, stretched ones even longer. One recording can't separate the two. So we say that the pulse quickened, not that the star spun faster.

## A hot star at the place

XMM's raw places are off by 1.1 arcseconds in this recording. We measured them again against 11 stars of Gaia, the most exact map of the stars: **RA 150.76147, Dec -26.14304**, ± 0.24 to 0.35 arcseconds in each direction. That gives a circle of 0.6 to 0.9 arcseconds, 95 in 100 certain. Hubble's list of 3 November 2020 has two stars in it and a third just outside:

| Star | Distance | F225W | F275W | F336W | F475W | F814W |
|---|---:|---:|---:|---:|---:|---:|
| Hot star, 150.761512 -26.143082 | 0.2″ | 21.90 | 21.91 | 21.86 | 22.00 | 22.42 |
| Faint one | 0.4″ | 25.41 | 25.24 | 25.05 | 24.73 | 24.66 |
| Red one | 0.9″ | not seen | not seen | 26.08 | 24.20 | 22.87 |

(The columns run from ultraviolet to deep red. Magnitudes grow as stars get fainter, and 2.5 of them mean ten times less light.)

Only the first is hot and bright. (Its color passes our mark for "hot" only by a hair, -0.51 against -0.5.) In NGC 3109 it would be a heavy star of type late O or early B, the usual partner of such pulsars. For that it is a little too red. Dust in front (0.1 to 0.25 magnitudes of reddening) or a gas disk would explain it.

**The missed mark.** We wanted to name a star only if one like it stood within 1 arcsecond by accident in at most 5 of 100 cases. It is 9 in 100, because this region is full of hot stars. In the circles of 0.6 and 0.9 arcseconds, set afterwards, it is 3 and 7.

ESA's own corrected place lies 0.6 arcseconds from ours and 0.6 from the star. That is within the errors.

## What would settle it

Hendrik's page already asks for a spectrum of the blue stars at the place and for a new X-ray recording. We would begin with this hot star: hydrogen shining in its spectrum would show a gas disk, as many partners of such pulsars have. And we would take several recordings, days and weeks apart: on an orbit the period swings back and forth.

Earlier work: the pulsar, its period and the photon times are Hendrik's. Sources and thanks to the archives are in the README.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
