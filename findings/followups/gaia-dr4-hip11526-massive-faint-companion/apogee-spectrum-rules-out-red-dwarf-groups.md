---
parent: gaia-dr4-hip11526-massive-faint-companion
id: apogee-spectrum-rules-out-red-dwarf-groups
title: "HIP 11526: the APOGEE spectrum shows no light from the hidden companion"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry leaves four options for the hidden object. Two of them contain red dwarfs. Those would show in the public APOGEE spectrum, and they do not. A neutron star or black hole and a pair of white dwarfs remain."
reproduce:
  command: cd findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups && python3 lst.py; python3 fetch.py; sh fetchm.sh; KIND=hip python3 go.py; ABS=0 python3 hpair.py; ABS=8 python3 hpair.py; ABS=0 python3 hreal.py; ABS=8 python3 hreal.py; python3 flags.py; python3 quiet.py
  files:
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/plan.txt
      label: "Rules fixed before looking at the targets"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/lst.py
      label: "Picks the target, similar stars and the companion patterns"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/list.csv
      label: "Its output"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/fetch.py
      label: "Fetches the APOGEE spectra"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/so.py
      label: "Search for a second star in one spectrum"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/go.py
      label: "Runs it on every star"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/go_hip.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/peaks_hip.csv
      label: "Strongest peak per star and companion type"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/hpair.py
      label: "Fake companions from models"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/hpair_0.csv
      label: "Results, simple test"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/hpair_8.csv
      label: "Results, harsher test"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/fetchm.sh
      label: "Fetches six real red dwarfs"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/hreal.py
      label: "Fake companions from real red dwarfs"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/hreal_0.csv
      label: "Results, simple test"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/hreal_8.csv
      label: "Results, harsher test"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/flags.py
      label: "Gaia DR3 signs of a binary in the similar stars"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/flags.csv
      label: "Its output"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/quiet.py
      label: "Shares used in the tables"
    - path: findings/followups/gaia-dr4-hip11526-massive-faint-companion/code/apogee-spectrum-rules-out-red-dwarf-groups/quiet.txt
      label: "Its output"
  data_inputs: "SDSS DR17 APOGEE spectra (aspcapStar files); 2MASS"
plot:
  mode: scatter
  x_label: "Second star: share of the infrared light (%)"
  y_label: "Strength of the signal (sigma)"
  series:
    - label: "75 similar stars"
      color: "#8a94a6"
      style: points
      points:
        - [0.61, 8.4]
        - [0.37, 6.6]
        - [2.46, 26.0]
        - [1.6, 13.9]
        - [0.5, 6.4]
        - [0.41, 3.4]
        - [0.42, 3.7]
        - [0.33, 2.5]
        - [0.41, 3.9]
        - [0.74, 7.1]
        - [0.33, 3.4]
        - [0.31, 4.7]
        - [0.58, 5.4]
        - [0.52, 4.0]
        - [0.5, 6.1]
        - [1.93, 12.9]
        - [1.03, 9.1]
        - [2.46, 28.9]
        - [0.2, 2.5]
        - [0.83, 7.4]
        - [3.57, 31.5]
        - [0.31, 4.1]
        - [0.47, 4.5]
        - [1.91, 24.3]
        - [2.27, 36.7]
        - [1.09, 15.7]
        - [1.21, 13.2]
        - [0.41, 5.9]
        - [1.52, 20.6]
        - [0.69, 5.7]
        - [1.27, 8.6]
        - [0.32, 3.8]
        - [0.23, 3.7]
        - [0.43, 7.4]
        - [0.67, 6.4]
        - [0.63, 5.6]
        - [0.62, 6.0]
        - [1.11, 8.6]
        - [0.56, 6.0]
        - [0.37, 2.5]
        - [0.7, 5.4]
        - [0.63, 5.3]
        - [3.02, 18.8]
        - [0.29, 1.9]
        - [0.47, 3.0]
        - [0.29, 3.6]
        - [0.65, 5.1]
        - [0.3, 3.9]
        - [1.43, 8.4]
        - [0.33, 5.1]
        - [0.39, 4.7]
        - [0.69, 5.6]
        - [0.54, 6.8]
        - [1.38, 10.6]
        - [0.25, 3.1]
        - [0.82, 9.0]
        - [0.38, 3.5]
        - [0.37, 5.7]
        - [1.42, 24.3]
        - [1.27, 9.9]
        - [2.44, 32.8]
        - [3.54, 33.2]
        - [4.22, 42.5]
        - [0.4, 3.4]
        - [3.92, 26.9]
        - [1.42, 17.5]
        - [0.63, 7.9]
        - [1.76, 24.4]
        - [0.3, 8.4]
        - [0.56, 7.1]
        - [0.5, 5.0]
        - [1.08, 9.5]
        - [1.94, 15.4]
        - [0.98, 8.2]
        - [0.55, 6.0]
    - label: "HIP 11526"
      color: "#ff9f43"
      style: points
      points:
        - [0.53, 6.8]
    - label: "With two 0.45-sun stars added"
      color: "#3aa0ff"
      style: points
      points:
        - [4.92, 21.8]
        - [4.92, 23.5]
        - [4.92, 26.2]
        - [4.92, 27.3]
        - [4.92, 28.2]
        - [4.92, 36.7]
    - label: "With six 0.37-sun stars added"
      color: "#2ec27e"
      style: points
      points:
        - [9.72, 31.9]
        - [9.72, 35.3]
        - [9.72, 37.0]
        - [9.72, 39.4]
        - [9.72, 43.2]
        - [9.72, 44.7]
evidence:
  - label: "Strongest signal of a second star"
    value: "6.8 sigma; 12 of 40 clean similar stars show as much"
  - label: "Two 0.45-sun red dwarfs added to the spectrum"
    value: "at least 16 sigma, 24 of 24 times"
  - label: "Six 0.37-sun red dwarfs added"
    value: "at least 25 sigma, 24 of 24 times"
  - label: "One 0.30-sun red dwarf added"
    value: "at least 10.6 sigma, 24 of 24 times"
  - label: "Options left"
    value: "Neutron star or black hole; two white dwarfs"
---

HIP 11526 is a nearby bright F star. The entry finds that something heavy, at least 1.87 suns, pulls on it. It leaves these options open: a neutron star or black hole, two cool white dwarfs, a white dwarf with two 0.45-sun red dwarfs, or six 0.37-sun red dwarfs.

Red dwarfs are faint in visible light but brighter in the infrared. The APOGEE survey took six infrared spectra of this star in 2018. The entry does not mention them. We searched them for a second star.

## Findings

**We see no light from the companion.** The strongest signal is 6.8 sigma, at 21 km/s from the bright star. That is normal: 29 of 75 similar stars show at least as strong a signal in the same speed range. So do 12 of the 40 stars without any sign of a binary in Gaia DR3. It fits best with a star of 5600 K. Such a star would give far more light than the 0.5% we measure, so this is a leftover of the fit and not a real star.

**Both options with red dwarfs should have been seen.** We added real red dwarf spectra to the spectrum of HIP 11526 and searched again:

| Added to HIP 11526 | Infrared light | Weakest signal in 24 tries | Seen in the real spectrum |
|---|---|---|---|
| Two 0.45-sun stars | 4.9% | 16 sigma | 6.8 sigma (8.7 in the harsher test) |
| Three pairs of 0.37-sun stars | 9.7% | 25 sigma | the same |
| One 0.37-sun star | 1.6% | 16 sigma | the same |
| One 0.30-sun star | 1.0% | 10.6 sigma | the same |

The weakest signals are the lower of the two tests described below.

**What is left:**

| Option in the entry | With the APOGEE spectrum |
|---|---|
| Neutron star or black hole | Possible |
| Two cool white dwarfs | Possible |
| 1.30-sun white dwarf with two 0.45-sun stars | Ruled out |
| Six 0.37-sun stars | Ruled out |

We cannot tell the two remaining options apart. White dwarfs are far too faint for this test.

## How we did it

- We took the combined APOGEE spectrum (signal-to-noise about 1240) and its best single-star model from SDSS DR17, and subtracted the model.
- Such models leave similar errors in similar stars. We learned these errors from 75 stars of the same type and removed them.
- Then we fitted the pattern "companion minus star" at every speed up to 250 km/s, for six kinds of companion from 3700 to 5600 K.
- For the fakes we used observed spectra of six real red dwarfs of about 3350 to 3500 K. These are cooler than any pattern in our search, so the search gets no unfair help.
- Each fake pair got a random inner orbit of 1 to 500 days, seen on the six real dates.
- The light of each red dwarf comes from standard brightness tables, the 2MASS brightness and the entry's distance. Our values are slightly lower than the entry's own, which makes the test stricter.

## Controls

- **A harsher test.** SDSS fits its model without knowing about a companion, so the model may hide part of it. We repeated everything while also letting the bright star's own model change in eight ways.
- **Fakes in other stars.** We added the same groups to 11 or 12 other stars that are as quiet as HIP 11526 by themselves. This is how often they still look as quiet afterwards:

| Added group | Simple test | Harsher test |
|---|---|---|
| Two 0.45-sun stars | 0% | 14% |
| Three pairs of 0.37-sun stars | 0% | 1% |
| One 0.45-sun star | 23% | 29% |

These stars mostly have weaker data (typical signal-to-noise 470), so the first table is the better guide.

- **Real binaries.** Some similar stars show strong second stars, up to 43 sigma. So the search finds real companions too.

## Limits

- The companion must lie inside the 2 arcsecond APOGEE fibre. The entry expects it within about 0.1 arcseconds for the shorter orbits.
- Red dwarfs in very tight pairs spin fast, which blurs their lines. We did not add this blur. It matters most for inner orbits of about one or two days.
- Before looking we set the detection level at 6 sigma, or higher if clean similar stars show more. They do, so 6.8 sigma does not count as a detection.
- We assumed that the companion moves within 15 km/s of the bright star, apart from the inner orbits.
- A single red dwarf well below 0.30 suns next to a heavy dark object could still hide.
- We had planned one cooler pattern for the search, but the archive list gave no star for it.
- We did not test the entry's mass or orbit. We also could not test its 2.888-day signal: six APOGEE speeds are too few.

## Next steps

- **Ultraviolet spectrum.** This separates two white dwarfs from a neutron star or black hole. The entry already plans it.
- **High-resolution images** are now less urgent for finding red dwarf groups, but still useful for a wider companion.
- **More speeds over the coming years** to fix the orbit and mass.
