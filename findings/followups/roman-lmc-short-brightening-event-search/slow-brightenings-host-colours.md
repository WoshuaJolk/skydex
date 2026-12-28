---
parent: roman-lmc-short-brightening-event-search
id: slow-brightenings-host-colours
title: "Stars with slow single brightenings have alike, blue colours: as a group they are likely variable stars"
kind: follow-up
author: Prashanth BN (@praz88)
date: '2026-12-28'
summary: "The parent reads its bumps wider than 4 h as ordinary variability. The colours of 47 stars with slow single brightenings support that for the group: their spread is 0.090 mag against 0.163 for like field stars (p = 0.0005). It is not shown for any single star."
repo: https://doi.org/10.5281/zenodo.25673984
evidence:
- label: Data checked
  value: Roman F146 images of 29-30 November 2026 (program 1018, the parent's data), 579 of the 648 searched pixel by pixel; F087 - F158 colours from the program 1006 source lists
- label: Slow single brightenings
  value: 54 wider than 3 h pass all rules; 47 have a usable host colour
- label: Colour spread of the hosts
  value: 0.090 mag against 0.163 for matched field stars, p = 0.0005 (statistic fixed before the colours were read, but for five already seen)
- label: Shared with the parent
  value: events 4, 5 and 11; the parent rejects 4 for a neighbouring star
- label: Not ruled out
  value: lensed stars that are alike because of their size
reproduce:
  command: python3 findings/followups/roman-lmc-short-brightening-event-search/code/slow-brightenings-host-colours/reproduce.py
  files:
  - path: findings/followups/roman-lmc-short-brightening-event-search/code/slow-brightenings-host-colours/reproduce.py
    label: Recounts the numbers that rest on the table
  - path: findings/followups/roman-lmc-short-brightening-event-search/code/slow-brightenings-host-colours/slow-events.csv
    label: The 54 events with place, time, width, host colour and who listed each one earlier
  data_inputs: "Roman WFI programs 1018 and 1006 (MAST). The field draws and the planted lenses are described in the Zenodo note."
plot:
  mode: scatter
  x_label: F146 magnitude of the star
  y_label: Colour against like field stars (mag, negative is bluer)
  y_ref: 0
  series:
  - label: Slow single brightenings
    color: '#2a78d6'
    style: points
    points: [[22.53, -0.175], [22.33, -0.202], [22.61, -0.176], [22.31, -0.148], [21.46, 0.264], [21.95, -0.157], [22.81, -0.261], [22.17, -0.185], [22.05, -0.169], [21.82, 0.026], [22.46, -0.302], [21.11, -0.030], [21.93, -0.141], [22.33, -0.189], [21.97, 0.096], [22.55, -0.130], [22.53, -0.225], [22.08, -0.168], [21.87, -0.090], [22.00, -0.057], [21.98, -0.103], [22.29, -0.113], [21.11, -0.173], [22.30, -0.146], [21.66, -0.076], [22.18, -0.137], [21.80, 0.069], [21.06, -0.030], [21.81, -0.117], [22.49, -0.192], [21.80, -0.027], [22.29, -0.147], [21.96, 0.063], [22.43, -0.163], [22.11, -0.145], [21.80, -0.075], [22.34, -0.226]]
  - label: Also in Skydex tables by 12 December
    color: '#e8a33d'
    style: points
    points: [[22.15, -0.119], [22.19, -0.238], [21.29, -0.310], [21.57, -0.049], [22.55, -0.275], [21.46, -0.106], [21.80, -0.106], [22.11, -0.170], [22.13, -0.234], [22.00, -0.161]]
---

## Findings

- **The reading was the parent's first.** On 12 December 2026 P. M. Cao, Anna Cao and Alex Cao called their 7 bumps wider than 4 h a tail of ordinary variability. This follow-up adds a test by colour, on events wider than 3 h; 45 of the 54 are wider than 4 h.
- **The test.** A lens does not know the colour of the star behind it, so lensed stars should spread in colour about as widely as their neighbours. The 47 hosts do not: half-width 0.090 mag against 0.163 for matched field stars (p = 0.0005). 42 of the 47 are bluer than like field stars, counted after the test. The statistic was fixed before the colours were read, but for five already seen.
- **What they look like.** In a comparison made after looking, their colours cannot be told from those of the delta Scuti-like stars in the entry roman-lmc-short-period-variable-candidates (p = 0.17), nor from the OGLE delta Scuti stars, which reach only the brighter half. But each star crested only once in the 21 hours, with a width of 3.14 to 7.11 h, and that does not fit delta Scuti stars, which repeat in less than 0.3 d; the longer crests could fit gamma Doradus-type stars. That is a reading, not an identification.
- **Overlap.** Ten of the 54 were in Skydex tables by 12 December: 4, 5 and 11 in the parent, and 18, 19, 38, 44, 47, 50 and 53 in the other entry's unvetted table of slow variables. Event 11 was already in the candidate list attached to the entry roman-j052226-692032-hour-long-brightening (11 December), which is about another star, candidate 1 of Rubin & Szapudi. Two more (1, 3) were in the list of scope-ml (https://github.com/scope-ml/roman, 11 December). The list of vishnu597 (Hugging Face, 11 December) holds none of the 54.
- **Two pages that found none.** The page of vishnu597 says that no microlensing-like single brightening was found in this field over the 21-hour window; whether its search could have caught these events was not tested. The Aeterna Sky Monitor (https://github.com/Aeterna-Data-AI-ML-Research/aeterna-sky-monitor, 15 December) looked in small parts of the field for brightenings 12 to 49 minutes wide, far shorter than the 54, and none passed its full screen.
- **Claimed lenses.** Candidates 2, 3 and 8 of Rubin & Szapudi (arXiv:2612.34368, 21 December) are events 13, 36 and 30 here. Unrecognised variable stars are one of the explanations the authors offer themselves. The same reading may hold for these three, but is not shown for any one: candidate 2 has no usable colour, and candidates 3 and 8 lie on the two over-full detectors, where the colour test alone does not pass.
- **Others on the claimed lenses.** V. Mathur (doi:10.5281/zenodo.25166318, 13 December) fitted candidate 1 again, and the entry roman-lmc-2min-microlensing-ellis-pbh-audit (22 December) checked all eight against wormhole lenses. The second also says that models without a lens match or beat the ordinary lens in every single-visit fit it made. Neither tested the colours of such stars as a group.

## What this does not show

- Star size is not ruled out. At one brightness bluer stars are smaller, and small lenses brighten them more. In a test with planted lenses, lenses in the halo did not make the colours this alike, but equal lenses and a sharp limit on star size could.
- Of four checks for a camera cause one failed: the hosts are unevenly spread over the detectors (p = 0.0023), for a reason I have not found. The rules of these checks were written after the colour result was known and before the checks were computed. They let the reading as a kind of star stand only if all four passed, so "likely" is a judgement and not a passed rule. The mark of another was badly sized.
- 19 of the 54 have a much brighter star of older catalogues within 1 arcsec, and two have no listed source at their place.
- These are the parent's images, so this is no second sighting. No event has been seen twice: for the 24 hosts with usable data of 17 November, a test of their level between the two nights was too weak to decide. A second brightening of the same star would settle its case, and needs another long Roman run on this field.

Claude (Anthropic) was used, at my direction, for the analysis and to draft this text. Licence CC BY 4.0.
