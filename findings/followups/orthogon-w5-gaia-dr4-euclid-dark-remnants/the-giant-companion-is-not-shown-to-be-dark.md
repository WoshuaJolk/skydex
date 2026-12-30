---
parent: orthogon-w5-gaia-dr4-euclid-dark-remnants
id: the-giant-companion-is-not-shown-to-be-dark
title: "The 2.5-sun companion of the giant is not shown to be dark: 20,000 giants give a larger parallax correction"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The proof that the companion is dark rests on a parallax correction of 0.028 mas. We measured 0.055 with other giants. Then a dark companion is 2.2 sigma off and two normal stars fit better. The second candidate is dark, but 1.15 to 1.25 suns is enough."
reproduce:
  command: cd findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/run.sh
      label: "Runs every test"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/quad.py
      label: "Helper"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/lit.py
      label: "Helper: companions that shine"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/eem.py
      label: "Helper: light of normal stars"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/pop.py
      label: "Fetches the orbits of 46,000 binaries"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/zp.py
      label: "Measures the parallax correction"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/zp.txt
      label: "Its output"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/giant.py
      label: "The giant: dark or shining, with controls"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/giant.txt
      label: "Its output"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/smclip.py
      label: "The small star: the bad pass"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/smclip.txt
      label: "Its output"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/small.py
      label: "The small star: orbit, mass, light"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/small.txt
      label: "Its output"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/pts_pop.csv
      label: "Points of the plot, ordinary giants"
    - path: findings/followups/orthogon-w5-gaia-dr4-euclid-dark-remnants/code/the-giant-companion-is-not-shown-to-be-dark/pts_giant.csv
      label: "Point of the plot, the giant"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds, source and orbit tables; Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Companion mass for a giant of 1.3 suns (suns)"
  y_label: "Sky orbit / speed orbit (1 = dark or very faint)"
  series:
    - label: "Ordinary giants, middle value"
      color: "#2855A7"
      style: line
      points:
        - [0.25, 1.01]
        - [0.35, 1.003]
        - [0.45, 0.999]
        - [0.55, 0.998]
        - [0.65, 0.992]
        - [0.75, 0.987]
        - [0.85, 0.976]
        - [0.95, 0.965]
        - [1.1, 0.917]
        - [1.3, 0.867]
        - [1.55, 0.915]
        - [1.85, 0.921]
        - [2.25, 0.814]
        - [2.75, 0.641]
    - label: "The giant of the entry"
      color: "#C2410C"
      style: points
      points:
        - [2.38, 0.953]
evidence:
  - label: "Parallax correction, measured"
    value: "0.055 +- 0.002 mas (412 similar giants); entry 0.028, Gaia table 0.067"
  - label: "Giant: sky orbit / speed orbit"
    value: "0.95 +- 0.02; entry 1.009"
  - label: "Giant: dark companion"
    value: "Chi2 4.9 worse than the best ratio"
  - label: "Planted dark companions"
    value: "1 of 100 looks as bad"
  - label: "Giant: companion mass"
    value: "2.22 or 2.49 suns, by the mass of the giant"
  - label: "Small star: dark companion"
    value: "1.15 or 1.25 suns; entry 1.25 or 1.36"
---

## Findings

The entry has two candidates: a giant with a dark companion of 2.50 suns, and a small star with a dark companion of 1.25 to 1.36 suns. We refitted both from the raw Gaia data. **Both orbits are real.** The question is what the companions are.

### The giant, Gaia DR4 2917354822118727680: not shown to be dark

The entry's main proof is a comparison of two sizes. If the companion is dark, the orbit on the sky and the orbit from the speeds have the same size. The entry finds a ratio of 1.009. If the companion shines, the ratio drops below 1.

The ratio depends on a small correction to the Gaia parallax. The entry used 0.028 mas. Gaia's own table lists 0.067 mas for this star. So we measured it.

**We measured the correction with thousands of other giants.** For a giant with a small companion, both orbits must match. The correction that makes them match is **0.055 +- 0.002 mas** for 412 giants like this one. That is twice the value in the entry.

| Parallax correction | Sky orbit / speed orbit | Extra chi2 if dark |
|---|---:|---:|
| None | 1.10 +- 0.03 | 16.0 (above 1, not possible) |
| 0.028 (entry) | 1.02 +- 0.02 | 0.7 |
| **0.055 (measured)** | **0.95 +- 0.02** | **4.9** |
| 0.067 (Gaia table) | 0.93 +- 0.02 | 12.9 |

With the measured value, the match for a dark companion is off by 2.2 sigma. Companions that shine fit as well or better:

| Companion | Chi2 against dark, giant of 1.10 suns | Chi2 against dark, giant of 1.46 suns |
|---|---:|---:|
| Two equal normal stars | -5.0 | -1.9 |
| Normal star + white dwarf of 1.2 suns | -3.2 | -4.9 |
| Three equal normal stars | -1.6 | -2.9 |
| Dark | 0 | 0 |
| One normal star | +2.7 | +4.6 |

The mass itself holds: 2.22 suns for a giant of 1.10 suns, and 2.49 for 1.46. Gaia lists both masses for the giant. But this mass can be two ordinary stars of about 1.1 suns each. The entry names this case as the one that is still open. Our result makes it more likely.

The plot shows the same ratio for ordinary giants. It stays near 1 for small companions and drops for heavy ones, because heavy companions often shine.

### The small star, Gaia DR4 4895923419320946944: dark, but no neutron star needed

- One of the 146 raw passes is 10 sigma off. Without it we find 1,459 days, close to the 1,456 of the entry.
- The companion is dark. Two, three or four equal normal stars reach at most a quarter of the measured mass function. None of 200 redrawn data sets came near.
- The entry left out the parallax correction here (0.061 mas in Gaia's table). With it, the companion is lighter:

| Mass of the visible star | Entry | With the correction, Gaia table | Our fit, redrawn passes (95% range) |
|---|---:|---:|---|
| 0.49 suns | 1.25 | 1.15 | 1.15 (0.94 to 1.44) |
| 0.615 suns | 1.36 | 1.25 | 1.25 (1.03 to 1.55) |

A single heavy white dwarf explains this. A white dwarf of 1.08 to 1.20 suns with a small red star of 0.2 suns next to it works too.

## How we did it

- We took all Gaia orbits that have both a sky orbit and a speed orbit, a parallax between 0.05 and 1.5 mas, and a well measured speed swing: 46,371. After quality cuts, 20,240 giants remain.
- For each one, the correction is (sky orbit in mas) / (speed orbit in au) - parallax. We used giants whose companion is below 0.7 suns, because those give almost no light next to a giant.
- For the giant of the entry, we fitted one orbit to 116 raw passes and 75 raw speeds. The light of normal stars comes from the Pecaut & Mamajek table.
- For the small star there are no usable speeds, so we fitted 145 raw passes alone.

## Controls

- **Does the correction depend on the choice of giants?** For G 11 to 12.5, slices in colour, parallax and period give 0.046 to 0.055. The very lightest companions give 0.062. At 0.050 the dark case costs 2.8, at 0.062 it costs 8.8. No slice comes near 0.028.
- **Is the ratio reliable?** For 5,947 ordinary giants with small companions, the scatter is 0.96 of the listed error. Only 2% are more than 2 sigma below 1.
- **Planted orbits.** With a dark companion planted, 1 of 100 data sets looked as bad for dark as the real one. With two normal stars planted, 43 of 100 did.
- **Dropping one twelfth of the time.** The ratio stays between 0.94 and 0.97. This error is 0.021, the same as from the fit.
- **Period of the small star.** Periods from 1,400 to 1,550 days fit within chi2 5.4. The mass changes by less than 0.1 suns over that range.

## Limits

- 2.2 sigma is a hint. It does not prove that the giant's companion shines. It does remove the main proof that it is dark.
- We did not repeat the entry's ultraviolet test. That test speaks against two stars of 1.25 suns each, but the entry says itself that it does not settle two stars of 1.1 suns.
- The light of the normal stars is for average dwarfs. Older stars of 1.1 to 1.25 suns are brighter, which would lower the ratio of a pair further.
- We measured the correction for bright giants. The small star is much fainter (G 17.8), so for that one we relied on Gaia's table.
- We assumed 1.3 suns for every giant when we sorted them by companion mass.

## Next steps

- Take one blue spectrum of the giant. Two stars of 1.1 suns would show up there.
- Use 0.055 mas for the giant in the entry, and add the correction for the small star.
- The same check works for any Gaia candidate around a giant with both kinds of orbit.
