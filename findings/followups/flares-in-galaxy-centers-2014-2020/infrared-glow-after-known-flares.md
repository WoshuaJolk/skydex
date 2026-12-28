---
parent: flares-in-galaxy-centers-2014-2020
id: infrared-glow-after-known-flares
title: "An infrared glow alone doesn't tell a torn star from a supernova: 22 of 39 against 15 of 69"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: 2026-12-28
summary: "WISE saw an infrared glow after 22 of 39 torn stars, 15 of 69 supernovae of heavy stars and 20 of 333 of type Ia. A glow alone doesn't decide. Five of our 53 flares glowed more brightly than 372 ordinary supernovae. Jiang and others knew that sign. It doesn't show a torn star."
reproduce:
  command: python3 findings/followups/flares-in-galaxy-centers-2014-2020/code/infrared-glow-after-known-flares/recount.py
  files:
  - path: findings/followups/flares-in-galaxy-centers-2014-2020/code/infrared-glow-after-known-flares/recount.py
    label: Works out the shares, their ranges and the brightness counts again
  - path: findings/followups/flares-in-galaxy-centers-2014-2020/code/infrared-glow-after-known-flares/galaxies.csv
    label: Every known flare and invented date with its rise in infrared light
  - path: findings/followups/flares-in-galaxy-centers-2014-2020/code/infrared-glow-after-known-flares/our-six.csv
    label: Six flares of the entry, measured in the same way
  - path: findings/followups/flares-in-galaxy-centers-2014-2020/code/infrared-glow-after-known-flares/README.md
    label: Columns, and what the program doesn't recount
  data_inputs: "NEOWISE and AllWISE (NASA, through IRSA); the Transient Name Server's public list of 22 December 2026."
images:
  figure: findings/followups/flares-in-galaxy-centers-2014-2020/assets/infrared-glow-after-known-flares/glow.webp
  figure_caption: "Each dot is a flare, in the lowest row an invented date. Blue: the center glows. The two gray dots right of the line got brighter in only one of WISE's two colors."
evidence:
- label: Torn stars with a glow
  value: "22 of 39 (56%, chance allows 40 to 72%)"
- label: Supernovae of heavy stars (II, Ib, Ic)
  value: "15 of 69 (22%, 13 to 33%)"
- label: Supernovae of type Ia
  value: "20 of 333 (6%, 4 to 9%)"
- label: Invented dates
  value: "14 of 347 (4%, 2 to 7%)"
- label: Forecast for our own flares
  value: "missed, so their light stayed closed in this count"
---

## Findings

**If a galaxy center glows in the infrared after a flare, that alone doesn't tell you what flared.** NASA's satellite WISE saw such a glow after 22 of 39 known torn stars (56 percent; chance allows 40 to 72), after 15 of 69 supernovae of heavy stars (22 percent; 13 to 33) and after 20 of 333 supernovae of type Ia, exploded white dwarfs (6 percent; 4 to 9). So a glow comes about two and a half times as often after a torn star as after the supernova of a heavy star (chance allows 1.5 to 4.4 times). Beyond 430 million light-years the gap is larger: 18 of 31 against 4 of 32. That is a hint, no more. A missing glow doesn't rule out a torn star: 17 of the 39 showed none.

**Three things limit these shares.**

- **Who was picked.** Astronomers had chosen the known torn stars for a closer look. These lie about twice as far away as the supernovae of heavy stars.
- **What WISE can see.** Supernovae of heavy stars glowed in 11 of 37 cases within 430 million light-years (redshift 0.03), but only in the 4 of 32 beyond. In the near ones WISE probably sees the supernova's own fading light.
- **Which supernovae count.** Those in thick gas or unusually bright (types IIn and SLSN) stand apart, because thick gas can glow for years by itself: 6 of 12. Centers that are always restless were left out.

A torn star is one that came too close to a galaxy's giant black hole. The flash can warm dust around the black hole, and the dust then glows for a year or more. We compared WISE's light 90 to 800 days after each flare with the light before it. "Glow" means a rise above a limit that we had set at invented dates, where nothing had flared: 2 in 100 of one half of them exceed it. The last row of the table counts the other half.

| Group | With a glow | Share | Range that chance allows (95%) |
|---|--:|--:|--:|
| Torn stars | 22 of 39 | 56% | 40 to 72% |
| Supernovae IIn and SLSN | 6 of 12 | 50% | 21 to 79% |
| Supernovae II, Ib and Ic (heavy stars) | 15 of 69 | 22% | 13 to 33% |
| Supernovae Ia (white dwarfs) | 20 of 333 | 6% | 4 to 9% |
| Invented dates in ordinary galaxies | 14 of 347 | 4% | 2 to 7% |

So even where nothing happened we see a glow in 4 of 100 cases. Supernovae of type Ia aren't clearly above that.

## Who studied this before

- **Torn stars:** [van Velzen and others 2016](https://arxiv.org/abs/1605.04304) were among the first to find such glows in WISE's pictures. [Jiang and others 2021](https://arxiv.org/abs/2102.08044) saw changes after 11 of 23, eight of them like warm dust.
- **All kinds side by side:** [van Velzen and others 2024](https://arxiv.org/abs/2111.09391) measured torn stars, active centers and supernovae by one rule and show them in their figure 3. We found no share for each kind in their text. That is what our table adds.
- **Brightness as a sign:** [Jiang and others 2020](https://arxiv.org/abs/2012.06806) list 137 galaxies with infrared outbursts. Four are supernovae. The others, above 10⁴² erg per second (about what 260 million Suns shine in all), are markedly brighter than known supernovae, they write. They had looked at WISE's light of all supernovae in the public list from 2008 to 2018. [Sun and others 2022](https://arxiv.org/abs/2204.09419) saw infrared light from 10 of 11 superluminous supernovae and suggest an upper limit for supernovae. [Wang and others 2022](https://arxiv.org/abs/2111.12729) took spectra of 54 of these galaxies and call the outbursts "a mixed bag" of sources. [Masterson and others 2024](https://arxiv.org/abs/2401.01403) used the same limit, at the peak, to find hidden torn stars. One of theirs is 2018gn, a supernova in the official list.
- **Supernovae by type:** [Szalai and others 2019](https://arxiv.org/abs/1803.02571) sorted 119 supernovae seen by the Spitzer telescope, out of more than 1,100, by type. About 60 more, mostly very close to galaxy centers, they had to leave out. [Fox and others 2011](https://arxiv.org/abs/1104.5012) saw late infrared light from 10 of 68 of type IIn.
- **Late brightening:** [Myers and others 2024](https://arxiv.org/abs/2405.14663) found 17 of heavy stars that brighten late, at least 3 percent. [Mo and others 2025](https://arxiv.org/abs/2410.14644) found the same for at least 0.05 percent of type Ia. They asked for a late brightening. Ours may simply be the supernova itself, still fading.
- **On Skydex:** Josh Ludan showed infrared glows after three [listed supernovae of type IIn](https://skydex.org/supernovae-that-were-something-else) and calls two of them probable black hole flares.

We know of no paper that gives the shares for torn stars and supernovae side by side. We searched the web three times and went through the titles on Skydex that speak of infrared echoes.

## Brightness says more, as others had found before us

This sign isn't ours. Jiang and others ([2018](https://arxiv.org/abs/1812.01295), [2020](https://arxiv.org/abs/2012.06806)) and [Sun and others 2022](https://arxiv.org/abs/2204.09419) had found that even the brightest supernovae they looked at, those in thick gas or unusually bright, reach only about 1 to 2 × 10⁴² erg per second at their peak. Jiang and others took brighter outbursts for the likely work of black holes. We add shares for each kind, weaker glows and invented dates. We hadn't planned this part, so it is a hint for the next count, not a result.

- **Very bright glows** gave more than 10⁴² erg per second of extra light at 4.6 micrometers. They came after 7 of 36 torn stars, but after none of 372 supernovae of types Ia, II, Ib and Ic in calm centers. The brightest of those reached six tenths of it.
- **This "none" isn't clean.** Five more supernovae of these types lie above the limit, but our cut for restless centers had thrown them out. Four of the centers had flickered before (2019nqr, 2019lnt, 2021afzz, 2019spg). The fifth, 2016ezh, had been calm in the infrared. Later papers argue that it is a torn star, in a galaxy whose black hole was known to be active ([Blanchard and others 2017](https://arxiv.org/abs/1703.07816), [Jiang and others 2025](https://arxiv.org/abs/2501.15966)). A sixth, 2018gn, fell out, too. Our list has no distance for it. With the one from Masterson and others (redshift 0.0375) its glow has about 15 times the light of the limit.
- **A very bright glow doesn't mean "torn star" either.** It came after 8 of 11 flares in active centers, where the black hole is always feeding, and after one of 12 supernovae of types IIn and SLSN. That one, SN 2020edi, lies in an active center. It also came at one of 638 invented dates.

## Five of our 53 flares

Some of the 53 centers of the entry had grown brighter in the infrared after their flare. We knew six such cases from the earlier search and put them on the same scale:

| Galaxy | Our word in the entry | Mean rise at 4.6 micrometers | Extra light, 10⁴² erg per second |
|---|---|--:|--:|
| J0810+4908 | very probably a supernova | 295% | 24 |
| J0347-1828 | can't tell | 49% | 4.0 ± 0.4 |
| J0122+1757 | probably a torn star | 61% | 2.2 ± 0.1 |
| J1621+2711 | can't tell; published by others as a torn star | 63% | 1.4 ± 0.1 |
| J1344-1658 | probably a torn star | 34% | 1.4 or 2.2, by the distance |
| J1420+4834 | very probably a torn star | 17% | 1.1 ± 0.4 |

These words come from rules fixed before the search. None of them changes, and we claim no torn star.

- **The first five glowed more brightly than any of the 372 supernovae.** That speaks against ordinary supernovae there, at J0810+4908 also against our own word. **It doesn't show a torn star:** active centers glow like that, and so can a supernova in thick gas.
- **What 372 supernovae can't show.** They show only what is common. A kind that makes up less than 1 in 100 could be missing, and our search went through 3.3 million galaxies. The 372 are also mostly nearer: 39 lie beyond redshift 0.08, none as far as J0347-1828 and J0810+4908.
- **The brightest supernovae that Jiang and others and Sun and others found come close** to J1621+2711, J1344-1658 and J0122+1757. Only J0347-1828 and J0810+4908 lie clearly above them, both with rough distances.
- **One listed supernova glowed more brightly than all of ours:** SN 2020edi, with 61 × 10⁴² erg per second. It lies in an active center, and its kind is doubtful. Thévenot and others reported its glow in 2021, and [Necker and others 2025](https://arxiv.org/abs/2407.01039) suggest that the black hole may have made this flare.
- **We had picked the five because they glowed,** and we saw only afterwards that brightness parts the groups. The entry's other unexplained flares weren't looked at here.
- **J1420+4834 says nothing either way.** Its light lies at the limit, and a rise like that comes by chance about once among 53 galaxies.
- **Three distances are rough,** those of J0810+4908, J0347-1828 and J1344-1658.
- **J1621+2711 counts twice:** it is one of the 39 torn stars, too, and one of the seven bright ones. In all, five of the 39 come from the entry, where others had known them before.
- **Not all of these glows are our finds.** [Necker and others 2025](https://arxiv.org/abs/2407.01039) list that of J0810+4908, and [Hendrik](https://skydex.org/galaxy-nuclei-changing-hendrik) showed that of J1344-1658. [Naelis](https://skydex.org/flares-in-galaxy-centers-2014-2020#followup-j1621-2711-published-xray-flare) measured that of J1621+2711, 44 percent by another sum.

## Tests

Plan and marks were fixed before we looked at any light of this count.

| Test | Mark | Outcome |
|---|---|---|
| False alarms at invented dates | at most 5% | Passed: 14 of 347 |
| Known torn stars are noticed | at least 25% | Passed: 22 of 39 |
| Supernovae glow at most half as often | at most 28% | Passed: 22% |
| Forecast for our own flares: do "all torn stars" and "all supernovae" lie far enough apart? | 5.7 glows | **Missed:** 10.0 against 7.1, so 2.9 |

**What the missed test means.** We had wanted to judge the unexplained flares of the entry by their glows. The forecast said that the difference would be too small, so their light stayed closed in this count. The forecast was too rough: it took near and far supernovae together. With shares by distance it would have passed, but we saw that only after the numbers, so it stays missed.

A second AI agent counted again with its own programs: 22 of 39 torn stars, 15 of 69 supernovae of heavy stars, 23 of 333 of type Ia, 5 of 11 of types IIn and SLSN, 14 of 344 invented dates. Both agents are of one AI model and may share blind spots. No astronomer has checked this.

## What speaks against it

- **Our cut threw out long glows,** because it also read the light more than 1,500 days after the flare. Judged only by the light before, 24 of 41 torn stars glow, 17 of 71 supernovae of heavy stars and 20 of 332 of type Ia.
- **The labels can be wrong.** They come from the official name server. It calls 2016ezh and 2018gn supernovae, and later papers argue for torn stars (for 2018gn: [Wang and others 2023](https://arxiv.org/abs/2312.12015)). Five of the 69 are listed only as "SN I" and may be of type Ia.
- **Active centers do the same.** Of 51 flares in known ones 38 fell out as restless. One couldn't be measured. Of the other 12, 10 glow.
- **Faint galaxies** (fainter than magnitude 14.5 at 4.6 micrometers) were judged at 3.4 micrometers alone.
- **Many galaxies gave two invented dates,** so the range in the last row is a little too narrow.
- **Few cases.** With 39 torn stars the share is known only roughly.

## What would settle it

A new count with the brightness limit and with "calm" judged only before the flare, both fixed beforehand. It needs at least 60 supernovae beyond 1.2 billion light-years (redshift 0.08), as far away as the flares in question, and more of types IIn and SLSN. The attached table can serve as a start.

**Credit.** Infrared light: NEOWISE and AllWISE (NASA, JPL-Caltech, UCLA), through NASA's archive IRSA. Names, days and kinds: the Transient Name Server and everybody who found and classified these flares. Count: @emrgnt-cmplxty.

Made with AI agents. No journal has reviewed it.
