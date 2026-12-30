---
id: ctb-102-kronberger-80
name: "The known star cluster Kronberger 80 probably lights the large gas bubble CTB 102, though perhaps not alone"
short_description: "A paper said the stars lighting CTB 102 hadn't been seen. They are probably the known cluster Kronberger 80."
claim: "The open star cluster Kronberger 80 probably ionizes the H II region CTB 102 (G092.920+02.823), though perhaps not alone. A paper of November 2026 (Booth and others, arXiv 2611.08181) says that the cluster ionizing CTB 102 'has not been observed'. Molina Lera and others (2019) had noted that Kronberger 80 lies in its vicinity, but not that it lights it. The cluster's middle lies 1.7 arcminutes from the middle of the bubble's dust. Five members have a middle speed of -61.0 km/s, the gas has -62.7 (28 in 100 unrelated far stars lie within 10 km/s of the gas, too, and the middle value of five such stars does in 39 of 100 cases). 62 members give a distance of 8.2 kiloparsecs (7.3 to 9.4) in Gaia DR4, and 4.3, the usual value for the bubble, lies 7.2 errors off. Four stars in and around the cluster show strong hot helium (He II at 4.763 and 3.09 µm) in SPHEREx pictures. The ultraviolet light of the stars that we can count is 0.3 to 1.5 times the need. Against it: the gas is brightest 11.3 arcminutes beside the cluster, where Marshall and others (2019) suspect another, hidden cluster. And gas that Booth and others count to the cavity above the bubble stands in front of or around the supernova remnant DA 530, which they put at 4.4 kiloparsecs. The link is probable, not shown."
claim_type: measurement
kind: ionizing-star-cluster
uat:
- H II regions
- Open star clusters
- Wolf-Rayet stars
- Massive stars
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-30'
status: candidate
viewer: data-plot
images:
  cutout: findings/assets/ctb-102-kronberger-80/map.webp
  cutout_label: "CTB 102 in infrared light, WISE (N up, E left). Red: warm dust. Dashed: the bubble's edge in a catalog of 2014. A to D: stars with hot helium. The bright cloud at the right is nearer"
  crosshair: false
  fov_arcsec: 3480
coords:
  ra_deg: 317.9589
  dec_deg: 52.3790
identifiers:
- "CTB 102"
- "Kronberger 80"
- "G092.920+02.823"
- "2MASS J21115250+5221478"
- "2MASS J21115122+5222474"
- "G092.8698+02.8370"
- "G093.0998+02.6854"
summary_rows:
- label: Speed of the cluster
  value: "-61.0 km/s"
  dim: "middle value of 5 members. The gas has -62.7 where its radio light is brightest. 28 in 100 unrelated far stars lie within 10 km/s of that, too, and the middle value of five such stars does in 39 of 100 cases"
- label: Distance of the cluster
  value: "8.2 kiloparsecs (7.3 to 9.4)"
  dim: "about 27,000 light years, from 62 members in Gaia DR4. 4.3 kiloparsecs, the usual value for the bubble, lies 7.2 errors off"
- label: Hot helium
  value: "4 stars"
  dim: "71 to 116 percent extra light at 4.76 µm and 48 to 80 at 3.09. None in 47 other stars measured the same way"
- label: Ultraviolet light
  value: "0.3 to 1.5 times the need"
  dim: "least values and middle values for the stars that we can count. 1.5 is generous for a cluster older than 5 million years. The four stars alone give about a third"
- label: Middle of the bubble
  value: "1.7 arcminutes from the crowded middle of the cluster"
  dim: "as drawn from the dust, whose radius is 25 arcminutes. The brightest radio light is 11.3 arcminutes off"
reproduce:
  command: python3 findings/code/ctb-102-kronberger-80/recount.py
  files:
  - path: findings/code/ctb-102-kronberger-80/chart.csv
    label: The numbers in the chart
  - path: findings/code/ctb-102-kronberger-80/recount.py
    label: Counts the numbers of the entry again (plain Python, no packages)
  - path: findings/code/ctb-102-kronberger-80/README.md
    label: "Method, marks, columns, and what the program doesn't count again"
  - path: findings/code/ctb-102-kronberger-80/members.csv
    label: "The 132 members: places, parallaxes, speeds, brightnesses"
  - path: findings/code/ctb-102-kronberger-80/other-far-stars.csv
    label: "769 other far stars around, for the speed test"
  - path: findings/code/ctb-102-kronberger-80/berkeley-55.csv
    label: "Berkeley 55, the cluster with a known distance"
  - path: findings/code/ctb-102-kronberger-80/helium.csv
    label: "Helium and hydrogen of 51 stars, both measurements"
  - path: findings/code/ctb-102-kronberger-80/helium-light.csv
    label: "The 3,266 single measurements of light behind it"
  - path: findings/code/ctb-102-kronberger-80/clusters-around.csv
    label: "332 known clusters in that part of the sky"
  data_inputs: "Gaia DR4 (ESA), SPHEREx pictures (IRSA and Amazon), 2MASS, AllWISE and the cluster list of Hunt and Reffert (2023) at VizieR, WISE catalog of H II regions (Anderson and others 2014)"
credit:
  observed_by: "Gaia (ESA, DPAC), SPHEREx (NASA, JPL-Caltech, IPAC), WISE, 2MASS"
  measured_by: "The gas: Arvidsson, Kerton and Foster 2009. The bubble's outline: Anderson and others 2014. The list of members: Hunt and Reffert 2023"
  found_by: "The cluster: Kronberger and others 2006. The far distance of the bubble: Arvidsson and others 2009 as a second possibility, Anderson and others 2014. Three of the four stars as possible young stars: Marshall and others 2019. Two of the four as Wolf-Rayet stars: Gaia's program (Frémat and others 2026), then Adhir Badul's lists of December 2026. Helium and carbon of G092.8698+02.8370 with SPHEREx: Adhir Badul, 16 December 2026. That the cluster lies beside the bubble: Molina Lera, Baume and Gamen 2019. That it probably lights it, and the helium of the other three stars: @emrgnt-cmplxty"
data:
  survey: "Gaia, SPHEREx, WISE, 2MASS"
  release: "Gaia DR4 (December 2026), SPHEREx quick release as served in December 2026, AllWISE, 2MASS point sources"
  usage_rules: "Gaia: credit ESA/Gaia/DPAC. SPHEREx, WISE and 2MASS are public, credit NASA/JPL-Caltech, IPAC, UCLA and UMass. Map: WISE pictures from the picture service of the CDS. Our tables, program, chart and text: CC BY 4.0."
known_check:
  date: '2026-12-30'
  sources:
  - "Skydex by the names of bubble, cluster and stars, and by place, in all texts and tables (state of 30 December 2026, 01:15 UTC)"
  - "arXiv (29 December 2026) and web searches (29 and 30 December) by the names of bubble and cluster"
  - "SIMBAD's papers on the bubble, the cluster and the four stars, P. Crowther's catalog of Wolf-Rayet stars (copy of 24 December 2026), and the archives of Keck and of the Canadian data center (Hubble, Gemini and others) for spectra"
  result: "Molina Lera and others (2019) write that the cluster lies in the vicinity of the H II region GAL 093.06+02.81, which is CTB 102. We found nobody who says that the cluster lights it, and no published spectrum of the four stars. Not visible to us: Shashish Vasireddi's table of 129 Wolf-Rayet candidates from SPHEREx (Zenodo 25466876, 21 December 2026), which is closed."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/ctb-102-kronberger-80/chart.csv", "x": "color_micrometers", "line": ["light"], "by": "star"}
    mode: "scatter"
    x_label: "Color of the light (micrometers)"
    y_label: "Light against the star's own even light"
    highlight_x: [4.735, 4.792]
    series:
      - label: "Star D"
        style: line
        points:
          [[4.57, 0.95], [4.59, 1.02], [4.61, 0.98], [4.63, 1.21], [4.65, 1.3], [4.67, 1.14], [4.69, 1.07], [4.71, 1.05],
           [4.73, 1.87], [4.75, 2.26], [4.77, 2.45], [4.79, 1.62], [4.81, 1.01], [4.83, 0.98], [4.85, 1], [4.87, 1],
           [4.89, 1.02], [4.91, 1], [4.93, 0.97]]
      - label: "Star A"
        style: line
        points:
          [[4.57, 0.98], [4.59, 1], [4.61, 1.03], [4.63, 1.18], [4.65, 1.23], [4.67, 1.2], [4.69, 1.03], [4.71, 0.99],
           [4.73, 1.47], [4.75, 2.12], [4.77, 2.14], [4.79, 1.25], [4.81, 1.04], [4.83, 0.99], [4.85, 1], [4.87, 1.02],
           [4.89, 1], [4.91, 1.01], [4.93, 0.98]]
      - label: "Star C"
        style: line
        points:
          [[4.57, 0.98], [4.59, 0.97], [4.61, 1], [4.63, 1.09], [4.65, 1.11], [4.67, 1.1], [4.69, 1.07], [4.71, 1.27],
           [4.73, 1.63], [4.75, 1.93], [4.77, 1.91], [4.79, 1.69], [4.81, 1.16], [4.83, 1.01], [4.87, 1.03], [4.89, 0.99],
           [4.91, 0.98], [4.93, 0.94]]
      - label: "Star B"
        style: line
        points:
          [[4.57, 0.99], [4.59, 1], [4.61, 0.99], [4.63, 1.16], [4.65, 1.26], [4.67, 1.23], [4.69, 1.06], [4.71, 1.05],
           [4.73, 1.4], [4.75, 1.77], [4.77, 1.74], [4.79, 1.33], [4.81, 1.04], [4.83, 1.01], [4.85, 0.99], [4.87, 1],
           [4.89, 1], [4.91, 0.99], [4.93, 0.96]]
      - label: "47 other stars"
        style: line
        points:
          [[4.57, 1], [4.59, 1], [4.61, 0.99], [4.63, 0.99], [4.65, 1], [4.67, 1], [4.69, 1.01], [4.71, 1.01],
           [4.73, 0.99], [4.75, 0.99], [4.77, 1], [4.79, 0.99], [4.83, 1.01], [4.85, 1], [4.89, 1], [4.93, 0.98]]
---

## Plain-language summary

**The known star cluster Kronberger 80 probably lights the large gas bubble CTB 102, though perhaps not alone.** CTB 102 is one of the largest clouds of glowing gas known. Very hot stars make it glow, but a paper of November 2026 says that their cluster hasn't been observed. Kronberger 80 stands near the middle of the bubble's dust and has about the speed of its gas. Four stars in and around it show strong hot helium, as rare and very hot Wolf-Rayet stars do. The cluster is about 27,000 light years away. If the two belong together, the bubble is nearly twice as far as that paper takes it to be.

**What speaks against it most:** the gas is brightest 11 arcminutes beside the cluster, where a paper of 2019 suspects another, hidden one. Gas that seems to belong to the bubble dims a supernova remnant that is thought to be near. The speed could agree by chance. And the stars that we can count give 0.3 to 1.5 times the light that the bubble needs.

**Ours** are the case that the cluster lights the bubble, a distance from Gaia's newest data, and the helium of three of the four stars. Others had named the cluster, the bubble, its far distance and all four stars, and noted in 2019 that the two lie side by side. AI agents of one model made and checked this. No astronomer checked it.

## What was missing

[Booth and others](https://arxiv.org/abs/2611.08181) described a huge cavity in the gas above CTB 102 in November 2026. They wrote:

> At a distance of 4.3 kpc, optical extinction effects are significant, and the stellar cluster ionizing CTB 102 has not been observed.

"Ionizing" means that hot stars make the gas glow with ultraviolet light, "extinction" is the dust in front, and 4.3 kpc (kiloparsecs) are 14,000 light years. The paper names no candidate.

Kronberger 80 is small and also behind much dust. The crowded middle that one sees lies 1.7 arcminutes from the middle of the bubble's dust, which a [catalog of 2014](https://arxiv.org/abs/1312.6202) drew with a radius of 25. The full moon is about 30 wide. We knew this before our plan, so it is no test. By chance one of the 332 known clusters in that part of the sky would lie so close in 1 of about 240 cases. Counted from the brightest radio light it is 1 of 5.

## Four tests

We wrote down every mark before we opened the data for it. The helium of A to D and the far distance in older lists we knew before.

| Test | Mark | Outcome |
|---|---|---|
| **1. Speed:** does the cluster move with the gas? | middle value of at least 3 members within 10 km/s | 5 members, -61.0 km/s, the gas -62.7. Passed |
| Is that worth something? | at most a third of other far stars within 10 km/s | 112 of 393, or 28 in 100. Passed. **But the middle of five such stars fits in 39 of 100 cases, which would miss the mark** (counted later) |
| **2. Distance:** can it be 4.3 kiloparsecs? | ruled out at 4 errors or more | 62 members give 8.2 (7.3 to 9.4), 7.2 errors off. Ruled out |
| Same program on Berkeley 55, known from Gaia's earlier data | within 3 errors | 0.0 errors off. Passed |
| **3. Hot helium** in 17 far stars drawn by lot | in none | in none. Passed |
| Another AI agent measures A, B, D and nine others without names | A and B clear, at most one of the nine | A, B and D clear, none of the nine. Passed |
| Does one more star show clear helium or hydrogen? | our forecast: yes, 75 in 100 | **None of 13. The forecast was wrong** |
| **4. Light:** is there enough? | "could be about enough" if middle values reach the need | 1.5 times the need, 0.3 with the least values. Could be about enough |

Speed here is toward us or away. The five members run from -83.4 to -44.9 km/s, and these two may not belong to the cluster. Nine more speeds, star A's among them, had errors above our limit of 5 and were left out, as planned. They scatter from -563 to 122.

## The four stars

| Star | Place (2000) | Extra light, 4.76 µm | 3.09 µm | Member of the cluster? |
|---|---|--:|--:|---|
| A | 21 11 52.50 +52 21 47.8 | 91 ± 2 % | 48 ± 5 % | listed (94 %), Gaia's distance value is disturbed |
| B | 21 11 51.19 +52 22 47.3 | 71 ± 2 % | 56 ± 4 % | not listed, in the middle, no usable distance |
| C | 21 11 22.24 +52 21 46.5 | 87 ± 3 % | 80 ± 4 % | listed (100 %), distance fits |
| D | 21 13 07.59 +52 25 34.4 | 116 ± 4 % | 68 ± 8 % | not listed, 12 arcminutes off, distance fits |

"Extra light" stands above the star's own even light in NASA's SPHEREx pictures. Both colors shine when helium that has lost both its electrons catches one again, which takes tens of thousands of degrees. The ± is the error: in two of three cases the true value lies within it.

The gray line in the chart is the middle of 47 other stars. None reaches our mark of 10 percent. One member comes to 7.2 ± 1.1. C and D also stand in our [earlier entry](https://skydex.org/helium-stars-outside-wolf-rayet-catalog#followup-around-the-strip-few-are-missing).

## What speaks against it

- **The gas is brightest beside the cluster.** Its radio light peaks 11.3 arcminutes from Kronberger 80, about 90 light years at this distance. [Marshall and others](https://arxiv.org/abs/1904.00529) found six young stars close together there in 2019. They call it "likely the site of an embedded massive protocluster", a heavy cluster still wrapped in its cloud. It could give part of the light.
- **The paper that we quote has an argument for the near distance.** Gas that Booth and others count to the cavity's near wall dims the radio light of DA 530, a supernova remnant four degrees from the cluster. So the remnant stands behind that gas. By its speed the gas would be 8.3 kiloparsecs away. But so far off the remnant would have implausible properties, so they put it at 4.4. If the bubble is at 8.2, the remnant must be about as far or farther, or that gas isn't the bubble's.
- **[Gupta and others](https://arxiv.org/abs/2504.15446) saw the cluster differently in 2025.** They found one star of the hottest type O, concluded that strong winds and intense ultraviolet light are lacking, and noted no radio light of glowing gas there. They don't mention the helium stars. And Marshall and others describe a bubble-like shape near the cluster in another radio map.
- **The same direction and speed don't prove the same place.** By the Milky Way's plain rotation, a cluster at 7.2 kiloparsecs, where a list had it, moves with about -61 km/s anyway. And 10 km/s are about 1 kiloparsec here, so cluster and gas could stand one behind the other.
- **The light may not be enough.** At 8.2 kiloparsecs the bubble needs 3.6 times what it needs at 4.3. The four stars give about a third of that if they are Wolf-Rayet stars of a middle kind ([Crowther 2007](https://arxiv.org/abs/astro-ph/0610356)). The rest must come from 30 to 38 members that look like hot stars. We counted each as an ordinary star of type O6.5 or a giant of type O8 ([Martins and others 2005](https://arxiv.org/abs/astro-ph/0503346)). In a cluster older than 5 million years few such stars are left, so 1.5 times is generous. With a third of that value it is 0.7 to 0.8. And Gaia's program puts 35 of the 38 below 7,000 degrees, too cool for this work. It says the same of A and D, so thick dust probably misleads it.
- **Two stars are used twice,** as cool ones for the speed and hot ones for the light. They can hardly be both. Without them the middle speed is 6.2 km/s from the gas, and the light hardly changes.
- **There is no real spectrum.** SPHEREx sees only coarse colors. That the four are Wolf-Rayet stars is likely, not shown. It is best founded for C, by its carbon light.
- **A, B and D are uncertain members.** Gaia's distance value for A is negative, so disturbed, and 4.5 errors off. It is the one star that our mean leaves out.
- **The ages in the papers differ.** In million years: 5 to 12.6 (Gupta), 10 to 30 (Molina Lera), about 300, or 50 to 1,700 (Hunt and Reffert), about 560 (Kharchenko and others 2013). Stars with such helium live some 3 to 7. Only the first value goes with them.

## Who saw what before us

- **Both together:** [Molina Lera, Baume and Gamen](https://doi.org/10.1093/mnras/stz1710) wrote in 2019 that the cluster lies "in the vicinity of the ionized H II region GAL 093.06+02.81", which is CTB 102. They don't say that the one lights the other.
- **The bubble:** [Arvidsson, Kerton and Foster](https://arxiv.org/abs/0906.0616) measured in 2009 how much light it needs. They took 4.3 kiloparsecs, and noted that it may belong to a farther spiral arm at about 7.0. Anderson and others (2014) have 8.2 ± 1.2, from the gas's speed.
- **The cluster:** [Kronberger and others](https://arxiv.org/abs/gr-qc/0511021) published it in 2006. Its distance in kiloparsecs: 5 (Kharchenko and others 2013), 10 (Cantat-Gaudin and others 2018), 7 (Molina Lera and others 2019), 7.2 ([Hunt and Reffert](https://arxiv.org/abs/2303.13424) 2023).
- **The stars:** Marshall and others listed A, B and D as possible young stars. Gaia's program ([Frémat and others 2026](https://arxiv.org/abs/2612.06096)) named C and D as Wolf-Rayet stars in December 2026.
- **[Adhir Badul](https://zenodo.org/records/25295652)** then listed C as a candidate and D on a side list, "CTB 102 field". On 16 December, before us, Badul measured C's helium (89 and 77 percent) and strong carbon light with SPHEREx. By the strict rule of that plan the outcome was "inconclusive".
- **[Shashish Vasireddi](https://doi.org/10.5281/zenodo.25466876)** posted 129 Wolf-Rayet candidates from SPHEREx on 21 December. The table is closed, so any of the four may be in it.

On 29 and 30 December 2026 we asked the web, arXiv, SIMBAD's papers on both, and all of Skydex. We found nobody who says that the cluster lights the bubble.

## What would settle it

- **A near-infrared spectrum of A or B.** At magnitudes 10.1 and 8.7 (2.2 µm) a telescope of 2 to 4 meters needs minutes. It shows the kind of star, its heat and its light.
- **Speeds of ten or more hot members.** Within 3 km/s of the gas, chance is much less likely. At 20 km/s off the idea is dead.
- **A near-infrared look at the brightest radio light:** do hot stars of another cluster hide there?

`recount.py` counts the numbers again. The README beside it has the methods, two slips, and what the program doesn't count.

Made with AI agents. No journal has reviewed it.
