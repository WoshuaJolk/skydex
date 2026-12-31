---
parent: four-distant-worlds-roman-1400-orbits
id: orbits-d026-d044-and-check
title: "Orbits for D026 (a {a26} au), D044 (a {a44o} au) and three more candidates, and a second check of five published ones"
kind: follow-up
author: "@lbillings-pixel with Claude (Anthropic)"
date: "2026-12-30"
summary: "A separate search of DECam images of 2024 to 2026 gives five more candidates an orbit and finds five of the main page's again, with semi-major axes within {damax} au. D026 is the least certain: it passes only the looser of two limits. D026 and S126 have no test in 2023."
images:
  figure: findings/followups/four-distant-worlds-roman-1400-orbits/assets/orbits-d026-d044-and-check/stacks.webp
  figure_caption: "The five new orbits. Top: DECam signal-to-noise maps of both seasons added along each orbit. Bottom: the same images along a path 20 arcsec further east. Each panel is 12 arcsec wide; north is up, east is left. The orbits were fitted to these images, so the pictures are not a separate test."
evidence:
- label: New orbits (semi-major axis)
  value: "{newa}"
- label: Orbits of the main page checked
  value: "{chk}: semi-major axes within {damax} au. {dis} differs by more than our formal errors, by {disap} arcsec at most in the images."
- label: Chance
  value: "At most {fl} false links expected over all {t} candidates (95 per cent limit). {n44} of {nc} chance searches reach the score of D044's first match in 2025."
- label: Test in a third season (2023)
  value: "{c23} were seen again within {reg} arcsec of the predicted place: scores {s23}; the highest of 90 shifted paths {h23}. D026 and S126 have no images then."
- label: Two limits
  value: "{weak} pass only the looser one ({ta}, after a change of rule, A17); the other {both} also pass the one from the shifts first planned ({tr}). Both were fixed before the own path in 2024 of any of the {t} candidates was scored."
- label: Known objects
  value: "None of the {n} is in the Minor Planet Center's orbit files ({mpcorb}) or its Isolated Tracklet File ({mpcitf})."
reproduce:
  command: python3 findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/verify.py findings/followups/four-distant-worlds-roman-1400-orbits/orbits-d026-d044-and-check.md
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive; public Roman WFI program 1400 detector catalogues from MAST; JPL Horizons vectors; Minor Planet Center files of {mpcorb} and {mpcitf}; orbits.csv and the image tables of the parent page"
  files:
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/verify.py
    label: "Recomputes the links, limits, orbits and this page's numbers from the tables (Python 3, no packages)"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/orbits.csv
    label: "Our 10 orbits and S084's: state vectors with covariance"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/ranges.csv
    label: "Ranges of a, e, i and q from the fit and from test objects"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/nights.csv
    label: "The orbits with one night left out at a time"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/parent_compare.json
    label: "Our orbits against those of the parent page"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/searches.csv
    label: "Every chance search with its best score in 2025"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/peaks.csv
    label: "The ten paths of each candidate, and every chance path that reaches 8.0 in 2024"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/test2023.csv
    label: "The 2023 test: own, shifted and planted scores"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/reversed.csv
    label: "The search turned round for {rvids}: 2024 first, then 2025"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/verdicts.json
    label: "Verdict for each of the {ntest} tested candidates under both limits"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/orbits-d026-d044-and-check/prereg.md
    label: "Plan written before the search, with all later amendments and notes"
---

## Credit and what is new
James Guillochon (@guillochon) published the orbits on the main page first, that of S084 after Wentao Li (@VictorLiwentao). We searched the same public archive with our own code, from the Roman positions alone, for the {t} candidates of [our first list](https://skydex.org/roman-1400-xmm-lss-tnos) brighter than AB 25, besides S084; {ntest} had enough images. All our 2025 paths were committed on {tour} UTC, before the first DECam orbit of S117 or S140 was merged here (#4964, {tthe} UTC). The analysis read the main page only when all its results were committed.

## Five new orbits
Each object is too faint for single images. We added the images along every orbit that the Roman positions allow, first in June 2025 to February 2026. The ten best paths were then tested in images of June 2024 to February 2025, which had no part in finding them.

| Object | AB | Distance (au) | a (au) | e | i (deg) | q (au) | Score 2025, 2024 | 2023 |
|---|---|---|---|---|---|---|---|---|
{rows}

Barycentric, for {epoch}. The score is the added signal divided by its noise, on the final orbit. † Passes only the looser of our two limits (below). The ranges in brackets cover the fit's own 95 per cent, every fit with one night left out, and the errors found with test objects (only {p44n} for D044). **They say how well the orbit is fixed if the link is right, not whether it is.**

- **D026 is the least certain.** It passes only the looser limit, has no 2023 test, and its 2025 score barely beats the best of {nc} chance searches ({s26} against {c26}). @devanshi-s04 searched images of September 2025 to February 2026 and [did not find it](https://skydex.org/roman-xmm-lss-nine-distant#followup-rxl0204-12-year-orbit) (#5671). That page is about another object, RXL0204, which was 3.4 degrees away in December 2026; its orbit happens to be almost the same size (115.8 au). Its search for D026 expected r near 25.3, where few test objects come back, but recovers most at r 25.0. We measure about r {r26}, so it should usually have found D026. This counts somewhat against our link.
- **D044** has the weakest match of 2025: {n44} of {nc} chance searches score as high as its first match ({s44p}), {n44f} as high as its final orbit; for the other four none does. But it was seen again in 2023, at {t44} against {h44} on the best shifted path. It was brighter then ({a44} times what Roman's brightness suggests, {f44} in 2024 and 2025); we don't know why.
- **S126** has no 2023 test either, but passes both limits.
- **{c23}** were seen again in 2023, on orbits fixed before any 2023 image was opened. They score {s23}, where their earlier brightness predicts {e23}.
- **Turned round** (a check made after the results, for {rvids} only): searching 2024 first gives the same orbit for all three, within {rvoff} arcsec. They score at least {rv24} there and then {rv25} in 2025; 40 shifted paths each reach at most {rvs24} and {rvs25}. We left out D032 and S146, which have the 2023 test, to save time.

By the limits of Gladman et al. (2008), on today's orbits without a long integration, {main5} are in the main classical belt. {wide5} has such an orbit too, but may be in the 3:5 resonance: the two differ by {d35} au, less than the uncertainty in the resonance's place. {scat5} is scattering or detached; we can't tell which. {nep5} comes inside Neptune's distance, so it is scattering, or protected by a resonance. Taking 30.07 au for Neptune, no range of a holds the exact place of the six resonances we tested (2:3, 3:5, 4:7, 1:2, 2:5 and 1:3), but resonances have a width and some are close ({res5}). D026's range holds the weaker 2:15 ({r215} au).

## Check of five orbits of the main page

| Object | a, ours (au) | a, main page (au) | Score 2025, 2024 | Apart in our images | Apart before June 2024 |
|---|---|---|---|---|---|
{rows2}

Last two columns in arcsec: the largest distance between the two orbits, and the median distance of our prediction from the main page's places in older images. parent_compare.json has the other elements.

- **{agr}** agree with the main page within our formal errors.
- **{dis}** is the same object, but the orbits differ by more than our formal errors (chi-squared {dischi} for six parameters). The likely cause is our cap on what one night may count, which {cap5} of its {capn} nights of 2025 exceed: without our caps the main page's orbit fits our own images better. It is the better orbit, with an arc of {arc21} years, and lies inside our ranges.
- **D031** passes only our looser limit. From our images alone it would stay a candidate; the main page's images back to 2014 are the stronger evidence. @AMongolNamedFrank also has it in [single images of September 2014](https://skydex.org/dso0764-extreme-orbit-r1400-d031-2014), sent to the Minor Planet Center.
- **What the agreement tests.** {shlo} to {shhi} per cent of our exposures of the five are also in the main page's lists, so it tests the searches and fits, not the sky twice. Our orbits also predict its places of {y0} to {y1}, which we never used, within about {sigmax} of our standard errors ({siglo} to {sighi} arcsec that far back).
- **S084** is a side fit: it was one of our two controls, and its link was already published.
- **S068 was seen but fell below our limit.** Our best path is the main page's object, within {s68d} arcsec in every image. It scores {s68a} in 2025 but {s68b} in 2024, where we asked for {ta}, so we do not count it as found.
- **{unt}** had images on fewer than 5 nights in one of our seasons.

## How sure the links are
- **Chance.** Each limit is by construction the lowest that no false link passes in {ns} searches along shifted paths. A separate test, {nsh} searches with the 2025 nights in shuffled order, gives no false link either. Together they allow at most {fl} over all {t} candidates. The shuffled searches alone allow {flsh}. The searches share images, so they are not fully independent.
- **A19: beating chance in 2025 too.** Without this rule {fs} of the shuffled searches count as false links and the limit is {fl0}. All end within {fd} arcsec of the target's own path in 2024: a meaningless 2025 path is often drawn to the real object.
- **Test objects.** Of {pl} put into the images, {pr} came back on their own orbit and {pw} on a wrong one ({pr0} and {pw0} without A19). At the brightness Roman suggests, {zero5} came back in 0 of 40 cases and {some5}. The search finds such objects only if they are brighter, as these links are ({bmin5} to {bmax5} times), so a missing link means little.
- **Controls.** S084 and 2025 VG39, found from the Roman positions alone, lie within {ctl} arcsec (median) of the places published by @VictorLiwentao.
- **Repeats.** Weak 2025 paths differ a little from run to run; we used the ones committed first.

## What changed after images were opened
The rules were written first; prereg.md has every change with its reason. These came before any target's own path in 2024 was scored.
- **A4:** all ten 2025 paths go on to 2024, not only those above a minimum. A6 to A8 made it easier for the controls to pass.
- **A17, the looser limit:** shifts below 40 arcsec were replaced, because a slightly shifted path can meet the object itself, as a high score of D030 (9.91) suggested. The limit fell from {tr} to {ta}; {weak} depend on it. D031's own signal very probably sets it: only its shifted paths pass above 8, up to {d31max}. So D030 and D031 were partly seen before their test.
- **A19,** the stricter rule above, was added after a test object came back on a wrong orbit.
- **Not blind to everything.** A17 and A19 date from 29 and 30 December, after the main page appeared. The analysis had not read it, but our separate [follow-up on D031](https://skydex.org/four-distant-worlds-roman-1400-orbits#followup-d031-billion-years) had used its orbit on 29 December.

## Left out
- **Older images.** The main page follows its objects back to between {yf0} and {yf1}. We did not try this for the five new orbits. *Added 31 December:* James Guillochon [has now done it](https://skydex.org/four-distant-worlds-roman-1400-orbits#followup-five-orbits-older-images). D032, D044, S126 and S146 are seen where our orbits predict, back to between 2013 and 2015; S126 is the weakest. For D026 the older images are too shallow to tell, but a separate search of 2024-25 finds it again on our orbit, in images of the same seasons as ours.
- **Not claimed.** {poss} is possible: its 2024 match passes, but its 2025 match is no better than chance often gives. {short} fell just short, like S068: its best path scores {sh25} in 2025, above all {nc} chance searches, and {sh24} in 2024, where we asked for {ta}. We do not claim it. {nl_ids} were not found, and are not excluded.
- **No positions for single nights.** The signals are sums over many nights. We sent nothing to the Minor Planet Center.
- **Known objects.** We compared {nk} orbits beyond 25 au and {nt} million isolated positions. The control 2025 VG39 was found only by a second rule, added because its published orbit rests on {arc} (A25). {Onn} distant orbits within 3 degrees rest on one opposition each; none fits ours on its own dates. Isolated positions were tested with made-up entries only.
- **Earlier claims** (31 December 2026, UTC). For the five new orbits we found no earlier one on Skydex (pages, follow-ups and pull requests, also closed ones, among them #4964, #5008, #5671 and DSO0764), in JPL's database, SkyBoT or arXiv, or in public lists on Zenodo, Hugging Face and GitHub. One restricted Zenodo list of 78 Roman objects in this field can't be seen. Positions published without an orbit were compared only in Skydex's own tables.

Commit hashes quoted in prereg.md are those of our private copy.

{code_line}
