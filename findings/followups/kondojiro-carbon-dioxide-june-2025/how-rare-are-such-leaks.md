---
parent: kondojiro-carbon-dioxide-june-2025
id: how-rare-are-such-leaks
title: "No leak like Kondojiro's seen at 5,093 more asteroids"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "With the first search, 8,700 to 8,900 asteroids would have shown a leak of 5 kilograms of carbon dioxide a second. Two did, one of them known since 2014. So by our data such leaks are rare. Among big bodies on comet-like paths we can't tell."
evidence:
  - label: "New search"
    value: "5,093 asteroids, 9,627 usable looks, no leak. 4,331 of them in the outer belt (2.8 to 3.7 au)"
  - label: "Would have shown 5 kg a second, both searches"
    value: "8,700 to 8,900 (sums of chances). Two did: Kondojiro and Don Quixote"
  - label: "Would have shown 1.5 times Kondojiro's leak for its size"
    value: "outer belt 1,300 to 1,800, none did. Comet-like paths 9 to 18, one did (Don Quixote, known before, isn't counted here)"
  - label: "Planted glows"
    value: "173 of 185 strong ones (8 errors and more) found"
  - label: "False calls"
    value: "5 in 57,170 looks at empty places, each a star that is there on other days, too. None in 5,846 looks in wrong colors"
  - label: "Not asked"
    value: "the inner and middle belt (nearer than 2.8 au), Hildas, Trojans, 15 degrees on each side of the Milky Way"
images:
  figure: findings/followups/kondojiro-carbon-dioxide-june-2025/assets/how-rare-are-such-leaks/dots.webp
  figure_caption: "Each dot is an asteroid that would have shown a leak 1.5 times as strong as Kondojiro's for its size, 2.7 to 3.5 au from the Sun. Drawn with the highest of our counts; the lowest gives 9 and 1,300"
reproduce:
  command: python3 findings/followups/kondojiro-carbon-dioxide-june-2025/code/how-rare-are-such-leaks/check.py
  data_inputs: "The attached tables are enough (plain Python 3, no packages). The tables: SPHEREx level 2 images, public at Amazon (nasa-irsa-spherex)"
  files:
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/how-rare-are-such-leaks/check.py
      label: "Counts the numbers again from the tables"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/how-rare-are-such-leaks/belt.csv
      label: "Outer belt: every usable look with its error, by two measurements"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/how-rare-are-such-leaks/others.csv
      label: "The same for the other bodies of the new search"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/how-rare-are-such-leaks/first-search.csv
      label: "The same for the first search, comet-like paths"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/how-rare-are-such-leaks/planted.csv
      label: "600 planted glows and which were found"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/how-rare-are-such-leaks/README.md
      label: "Columns, method, and what the program doesn't count again"
---

**By our data such leaks are rare among the asteroids we asked: 8,700 to 8,900 would have shown one like Kondojiro's, two did. Among its own kind, big bodies on comet-like paths, we can't tell: only 9 to 18 were asked well enough.**

The other one is Don Quixote, [known since 2014](https://arxiv.org/abs/1312.0673). After the 4,250 bodies of our first search we asked 5,093 more, most in the outer asteroid belt, with NASA's space telescope SPHEREx. No leak showed. The inner and middle belt wasn't asked.

| | Would have shown 5 kilograms a second | did | Would have shown 1.5 times Kondojiro's leak for its size | did |
|---|--:|--:|--:|--:|
| Outer belt | 3,900 to 4,000 | 0 | 1,300 to 1,800 | 0 |
| Others of the new search | 700 | 0 | 1 | 0 |
| Comet-like paths, first search | 4,100 | 2 | 9 to 18 | 1 |

*Sums of chances. Last two columns: looks 2.7 to 3.5 au from the Sun, without Don Quixote, because we knew its gas before.*

- **Is the belt different?** By kilograms no: chance alone gives such a split in one of four cases. By size it looks poorer, with fewer than 1 in 450 leaking (95 in 100 sure). But one of 9 to 18 can mean anything from 0.1 to 48 in 100, and Kondojiro itself gave us the question.
- **How we counted.** Every look has its own error. Planted glows tell how often a leak of a given size over that error is found. We join the chances of a body's looks and add up the bodies.
- **Tests.** 173 of 185 strong planted glows were found. Of 57,170 looks at empty places five gave a false call, each time a star. Sixteen looks at asteroids were bright enough, but failed the rule: 14 single bright pixels, a crowded place, a star.
- **Changed after the plan was fixed.** Our pattern of the gas's lines was wrong: as gas swallows light, not as it glows. The search stayed as it was, the counting was repeated. A second AI agent measured every look again with the right lines: the lower numbers. Counting in kilograms wasn't planned. Two bodies with wrongly read paths were taken out of the first search on 1 January 2027; no rate here changed.
- **Weak points.** One to three short looks for nearly every body, and a leak can sleep. 2 kilograms would have shown at only 2,200 to 2,800 of the belt's 4,331, 1 kilogram at 240 to 460. Very big bodies outshine their gas. The color alone can't name the gas.

**Earlier work.** We know of no earlier search for this gas at thousands of ordinary asteroids. [Webb found none](https://arxiv.org/abs/2604.22932) at the small comets of the belt it looked at. [Zer0codestuff](https://github.com/Zer0codestuff/exploringtheuniverse/tree/HEAD/nodes/no-hidden-comets-in-main-belt) looked for the push of escaping gas at 195,239 belt asteroids and found no convincing case. [Smith, Fernández and Schambeau](https://fsi.ucf.edu/wp-content/uploads/sites/4/2025/11/UCF_Daejhanae_Smith.pdf) had the idea of asking thousands of sleeping comets before us.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
