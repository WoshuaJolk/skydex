---
id: orion-ob1-1994-members-gaia-dr4
name: "About One in Seven Members of the 1994 Orion OB1 List Lie in Front of or Behind Orion (Gaia DR4)"
batch_count: 67
short_description: "A 1994 member list of bright young stars, tested with Gaia distances"
claim: "The 1994 list of bright stars in the Orion OB1 association calls 615 stars members, 67 possible members and 130 non-members, mostly from distances estimated from brightness and colour. By the rule written beforehand, 72 of 512 testable members lie nearer than 300 pc or farther than 500 pc, outside a window that holds the centres of Orion's groups (about 345 to 420 pc) but cuts off part of its foreground. After 16 doubtful rows were set aside, a step added after the run, it is 67 of 496: 42 nearer and 25 farther. The share is the same with a clean DR4 fit (50 of 366). In the same test 4.7 per cent of known young stars of Orion fall outside; if all of that were error of the test, it would account for about 23 of the 67. Another 355 of the 496 have both the distance and the motion of Orion's young stars. Of 55 possible members 36 lie outside, and of 104 non-members 85 do. So the list holds up well as a whole, and best for its hottest stars, but single stars should be checked. Of the 67, 36 have no earlier Gaia answer in the lists we could check. The list's totals are still in use."
claim_type: audit
kind: catalogue-test
uat:
  - "OB associations"
  - "Early-type stars"
  - "Stellar distance"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "Orion OB1"
  - "HD 32884"
  - "HD 35008"
  - "HD 37635"
  - "HD 38051"
  - "HD 289997"
  - "lambda Eri"
summary_rows:
  - label: "Called member, rule as written"
    value: "72 of 512 outside 300 to 500 pc"
    dim: "43 nearer, 29 farther"
  - label: "Called member, doubtful rows set aside"
    value: "67 of 496 outside"
    dim: "42 nearer, 25 farther; step added after the run"
  - label: "Clean DR4 fit"
    value: "50 of 366 outside"
    dim: "RUWE under 1.4"
  - label: "Called possible member"
    value: "36 of 55 outside"
  - label: "Called non-member"
    value: "85 of 104 outside"
    dim: "9 match Orion, about the field rate"
  - label: "Known young stars of Orion"
    value: "1,034 of 1,133 match Orion"
    dim: "53 outside the window (4.7 per cent)"
  - label: "Field stars away from Orion"
    value: "106 of 769 and 65 of 814 match"
    dim: "two comparison fields"
reproduce:
  command: "python3 findings/code/orion-ob1-1994-members-gaia-dr4/check.py"
  files:
    - path: findings/code/orion-ob1-1994-members-gaia-dr4/stars.csv
      label: "The 812 listed stars with their 1994 label and Gaia values"
    - path: findings/code/orion-ob1-1994-members-gaia-dr4/young_stars.csv
      label: "2,267 young stars of Orion with lithium, in two halves"
    - path: findings/code/orion-ob1-1994-members-gaia-dr4/field_stars.csv
      label: "1,584 field stars away from Orion"
    - path: findings/code/orion-ob1-1994-members-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/orion-ob1-1994-members-gaia-dr4/check.py
      label: "Recomputes the verdicts and counts (Python with numpy, a few seconds)"
  data_inputs: "VizieR J/A+A/289/101, J/AJ/156/84, J/AJ/157/85 and J/ApJ/752/59, read at the IDIA mirror (vizier.idia.ac.za) on 2027-01-01; SIMBAD; Gaia DR4 and DR3 source tables (ESA Gaia archive)"
credit:
  observed_by: "ESA Gaia"
  measured_by: "ESA Gaia DPAC"
  found_by: "The list and its labels are by Brown, de Geus and de Zeeuw (1994). Test by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4"
  release: "Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Kounkel et al. (2018, VizieR J/AJ/156/84), groups of Orion from Gaia DR2 and APOGEE"
    - "Zari et al. (2018, VizieR J/A+A/620/A172), young and hot stars within 500 pc from Gaia DR2"
    - "Semenko et al. (2022, arXiv:2207.00337), peculiar stars of Orion OB1 with Gaia EDR3 parallaxes"
    - "Oplistilova et al. (2023, arXiv:2301.10290), median DR3 distances of subgroups 1a and 1b"
    - "Quintana et al. (2025, arXiv:2512.05854), OB associations within 1 kpc"
    - "Hunt and Reffert (2023, VizieR J/A+A/673/A114), and the cluster memberships in SIMBAD's hierarchy table"
    - "Zenodo, DataCite, five web searches and the Skydex index, 2027-01-01"
  result: "We found no Gaia test of these labels star by star. Kounkel et al. (2018) have 265 of the 615 called members: 195 are in one of their Orion groups (3 of the 166 we kept lie outside our window), and 70 are marked field (12 of 46 outside). They do not name the other 350. Semenko et al. (2022) give Gaia distances for the peculiar stars of the list only, and already place HD 37151 near 231 pc. Oplistilova et al. (2023) took the median distance of the members of 1a and 1b (345 and 382 pc) and give no verdict for single stars. Zari et al. (2018) hold 523 of the 615 in a wide selection of hot and young stars that does not assign them to Orion. The table of Quintana et al. was not found on the mirror. Hunt and Reffert (2023) and other Gaia cluster lists in SIMBAD put some of the 67 in other groups or outside a named Orion cluster. Together these works say something about 31 of the 67 and nothing about 36 (column earlier_gaia_answer in stars.csv). The distances themselves were mostly public before: 54 of the 67 get the same verdict from Gaia DR3. NASA ADS was not read, and the arXiv search interface refused our request."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/orion-ob1-1994-members-gaia-dr4/chart.csv", "x": "distance_1994_pc", "y": ["distance_gaia_pc"], "by": "outcome", "log": ""}
    mode: "scatter"
    x_label: "Distance from brightness and colour, 1994 (pc)"
    y_label: "Distance from Gaia DR4 (pc)"
    series:
      - label: "called member, inside 300 to 500 pc or unclear"
        style: points
        points:
          [[457, 453], [275, 302], [263, 306], [331, 355], [347, 344], [398, 378], [316, 321], [398, 406], [275, 328], [288, 324], [363,
           322], [398, 397], [347, 348], [437, 465], [437, 373], [251, 332], [288, 295], [363, 389], [331, 383], [316, 383], [316,
           306], [380, 371], [251, 346], [398, 399], [398, 399], [417, 353], [380, 338], [437, 395], [347, 375], [363, 366], [275,
           344], [417, 404], [316, 316], [363, 342], [661, 426], [302, 354], [240, 335], [380, 368], [398, 398], [479, 416], [398,
           417], [251, 364], [437, 354], [302, 345], [363, 353], [363, 338], [380, 354], [263, 348], [331, 358], [417, 352], [457,
           347], [380, 362], [288, 339], [398, 354], [331, 498], [275, 372], [288, 409], [288, 351], [263, 350], [363, 343], [347,
           352], [380, 352], [240, 344], [363, 378], [347, 350], [363, 366], [316, 339], [347, 339], [347, 354], [316, 358], [380,
           358], [331, 361], [251, 345], [398, 352], [302, 361], [398, 377], [380, 351], [347, 364], [347, 365], [380, 354], [398,
           411], [347, 349], [347, 380], [398, 371], [363, 359], [457, 420], [437, 424], [229, 356], [479, 414], [288, 380], [380,
           453], [479, 374], [347, 352], [363, 353], [398, 368], [302, 362], [380, 373], [380, 380], [457, 419], [363, 423], [417,
           350], [251, 347], [457, 423], [398, 419], [417, 351], [457, 397], [331, 394], [479, 353], [398, 352], [398, 364], [347,
           357], [380, 361], [457, 419], [251, 415], [302, 302], [347, 329], [417, 454], [219, 402], [331, 404], [363, 393], [398,
           332], [417, 437], [240, 298], [316, 365], [240, 338], [398, 359], [347, 362], [288, 367], [398, 399], [251, 330], [251,
           321], [417, 423], [288, 460], [316, 326], [347, 369], [550, 453], [398, 395], [347, 328], [525, 407], [457, 456], [288,
           351], [363, 351], [302, 313], [417, 457], [263, 428], [263, 326], [437, 481], [302, 351], [302, 357], [437, 428], [302,
           351], [501, 448], [398, 509], [331, 347], [380, 370], [331, 331], [417, 336], [347, 354], [363, 340], [288, 384], [479,
           449], [437, 355], [363, 383], [363, 471], [457, 445], [417, 476], [363, 421], [525, 503], [288, 424], [331, 421], [363,
           346], [417, 414], [501, 425], [347, 363], [457, 418], [437, 429], [347, 425], [302, 423], [398, 415], [363, 439], [363,
           311], [263, 331], [275, 364], [363, 359], [302, 371], [275, 379], [457, 466], [347, 367], [363, 432], [363, 334], [398,
           418], [380, 413], [417, 388], [302, 429], [302, 383], [398, 346], [275, 371], [398, 426], [380, 416], [380, 413], [347,
           432], [263, 355], [479, 391], [275, 407], [380, 390], [288, 363], [363, 338], [240, 338], [288, 426], [331, 336], [331,
           475], [380, 371], [347, 357], [479, 415], [331, 366], [437, 419], [457, 413], [363, 354], [363, 366], [417, 427], [240,
           406], [363, 383], [550, 418], [417, 371], [437, 410], [380, 404], [263, 391], [501, 411], [275, 317], [302, 407], [288,
           333], [457, 412], [380, 406], [380, 417], [316, 439], [380, 392], [550, 427], [347, 350], [457, 407], [417, 420], [316,
           332], [251, 400], [457, 399], [363, 351], [398, 357], [302, 363], [363, 409], [380, 408], [479, 363], [479, 408], [347,
           339], [263, 316], [331, 304], [331, 333], [380, 358], [316, 332], [347, 334], [331, 327], [302, 305], [437, 313], [275,
           342], [347, 357], [302, 296], [347, 325], [331, 377], [331, 346], [380, 344], [417, 350], [331, 395], [316, 324], [363,
           324], [417, 347], [302, 296], [363, 358], [347, 346], [331, 350], [380, 352], [316, 324], [398, 445], [363, 336], [380,
           413], [380, 391], [347, 343], [380, 358], [363, 357], [380, 352], [288, 422], [251, 331], [457, 367], [417, 391], [417,
           390], [263, 397], [437, 385], [417, 401], [398, 376], [417, 407], [398, 414], [316, 375], [380, 305], [347, 337], [437,
           371], [398, 386], [437, 435], [417, 375], [363, 382], [316, 341], [263, 318], [275, 392], [437, 400], [251, 384], [347,
           394], [380, 388], [263, 403], [437, 398], [479, 387], [331, 359], [229, 396], [316, 417], [275, 399], [525, 399], [380,
           387], [347, 432], [398, 390], [398, 390], [363, 381], [331, 387], [437, 398], [302, 441], [219, 353], [457, 364], [501,
           403], [417, 392], [380, 369], [575, 403], [347, 395], [331, 388], [398, 404], [417, 388], [331, 344], [363, 435], [229,
           406], [437, 375], [347, 407], [380, 359], [380, 362], [288, 430], [363, 372], [479, 447], [275, 447], [363, 364], [347,
           381], [316, 361], [398, 396], [380, 366], [457, 416], [417, 384], [380, 371], [437, 408], [457, 404], [457, 432], [380,
           429], [302, 303], [479, 416], [331, 380], [479, 436], [479, 405], [380, 365], [288, 299], [347, 334], [479, 432], [316,
           377], [331, 327], [363, 344], [501, 472], [302, 304], [288, 301], [363, 466], [316, 308], [437, 445], [347, 306], [302,
           306], [575, 427], [398, 422], [288, 355], [380, 386], [331, 411], [380, 370], [417, 482], [316, 437], [525, 428], [331,
           342], [288, 368], [479, 486], [501, 500], [380, 357], [263, 380], [302, 430], [525, 503], [437, 428], [347, 389], [331,
           363], [437, 309], [550, 508], [479, 465], [417, 409], [380, 433], [302, 433], [479, 503], [302, 322], [479, 472], [363,
           416], [363, 397], [417, 471], [631, 396], [347, 402], [263, 347], [347, 299], [275, 391], [347, 411], [575, 407],
           [1148, 408], [10, 397], [759, 411], [575, 403], [575, 499], [347, 334], [316, 383], [347, 389], [398, 387]]
      - label: "called member, outside 300 to 500 pc"
        style: points
        points:
          [[302, 287], [251, 245], [288, 265], [501, 671], [263, 249], [200, 177], [575, 640], [525, 563], [575, 607], [240, 256], [240,
           270], [316, 277], [347, 249], [229, 195], [302, 281], [575, 553], [457, 632], [302, 263], [331, 275], [302, 280], [575,
           532], [501, 965], [479, 525], [251, 252], [479, 710], [151, 226], [166, 187], [275, 234], [263, 245], [302, 290], [275,
           208], [525, 568], [347, 273], [302, 293], [316, 294], [263, 260], [380, 589], [363, 705], [575, 552], [331, 283], [263,
           224], [302, 241], [363, 292], [263, 294], [275, 262], [229, 237], [240, 220], [288, 285], [209, 210], [550, 588], [240,
           198], [302, 286], [575, 836], [288, 288], [263, 266], [288, 256], [603, 653], [417, 561], [479, 565], [437, 706], [479,
           520], [263, 264], [437, 560], [417, 814], [479, 637], [263, 274], [331, 532]]
---

## Plain-language summary
Most of the bright blue stars around Orion's Belt and Sword were born together and form a loose family called Orion OB1. A study of 1994 decided which bright stars belong to it, mostly by estimating each star's distance from its brightness and colour. Gaia has now measured the distances directly. Most of the stars called members do lie at Orion's distance. About one in seven does not: 42 are in front of Orion and 25 are behind it.

## Methods
Brown, de Geus and de Zeeuw (1994) list 814 stars in four subgroups. A star is a member if its estimated distance lies within two spreads of its subgroup's mean, a possible member between two and three, and a non-member beyond that. The two-spread range runs from about 240 to 610 pc. Stars with outlying motions were also removed. The authors themselves wrote that such a selection lets in some field stars and cannot avoid it. They gave no rate, so the share found here can be read as a measurement of it.

Each star was found in DR4 through its catalogue number, or by position where SIMBAD gives no Gaia star. Two rows were left out as repeats or wrong matches, so 812 remain. A star was tested only if three times its parallax error is under 0.4 mas, judged before any parallax was opened. Errors were multiplied by RUWE where that is above 1, with a floor of 0.02 mas (0.1 mas for stars brighter than G = 6).

The rule was then written down. The window is 300 to 500 pc. The centres of Orion's groups lie at about 345 to 420 pc, but young groups extend in front of 300 pc, so the near edge cuts off part of the association's foreground, while the far edge does not cut off its far side. A star is nearer or farther if its parallax is outside the window by more than three errors. A star inside the window matches Orion if its speed across the sky differs by less than 10 km/s, with an allowance for errors, from the common motion of Orion's young stars. It is off in motion beyond 15 km/s, and unclear between the two.

The motion was fitted to half of a sample of faint young stars with lithium in their spectra (Briceno et al. 2019; Hsu et al. 2012). The other half was the first control: 1,034 of 1,133 match, and 53 lie outside the window. That is 4.7 per cent, just under the limit of 5 set beforehand, and the same rate among the 496 would be about 23 stars. We think the error of the test is smaller than that: 46 of the 53 are outside by more than ten errors, and the 45 near ones, at 95 to 289 pc, move differently from Orion's stars, so most are probably foreground stars. The second control was made of field stars like the listed ones in brightness and colour, from a field at the same distance from the Galactic plane on its north side and from another 40 degrees along the plane: 13.8 and 8.0 per cent match by chance.

After the run, stars with a doubtful identity (Gaia and 1994 brightness differ by over 0.6 mag, or a place outside Orion) and stars whose DR4 and DR3 parallaxes differ by over 5 errors were set aside, whatever their label. This removed 16 called members, 2 possible members and 1 non-member. The criterion for this step was not written beforehand, so both counts are given: 72 of 512 without it, 67 of 496 with it. Among the five outside stars it removes are theta2 Ori A, for which DR4 gives 10,700 pc, and a star matched to the wrong part of the sky.

## Results

Counts after the doubtful rows were set aside:

| 1994 label | Tested | Matches Orion | Nearer than 300 pc | Farther than 500 pc | Off in motion | Unclear or at the edge |
|---|---|---|---|---|---|---|
| member | 496 | 355 | 42 | 25 | 20 | 54 |
| possible member | 55 | 7 | 17 | 19 | 3 | 9 |
| non-member | 104 | 9 | 78 | 7 | 7 | 3 |

**Nearest and farthest.** The nearest called members are HD 32884 (177 pc), HD 36117 (187), HD 35008 (195) and HD 37635 (198). The farthest are HD 289997 (965 pc) and HD 38051 (836). In all, 31 are nearer than 280 pc and 21 farther than 550 pc, so most are not borderline. With a window of 280 to 550 pc the count is 42, with errors five times over 60. The bright star lambda Eri is at 273 pc (floor error 0.1 mas).

**By subgroup.** Called members outside the window are 25 of 191 in 1a, 7 of 91 in 1b, 35 of 204 in 1c and none of 10 in 1d.

**The estimated distances were good.** Many of the 42 nearer stars were put at 200 to 300 pc in 1994 too. They count as members there because the allowed range was wide: only 20 of the 496 lie outside that range (240 to 610 pc).

**Hot stars do better.** Above log Teff 4.1 (about 12,600 K) 7 of 157 called members lie outside, below it 60 of 339. This split was made after the result.

**Non-members.** Nine called non-members match Orion, among them HD 38563 in the nebula M78 and the variable star EY Ori. Nine of 104 is about what the field stars give by chance, so the list shows no clear loss of true members.

**Why it matters.** The list still supplies totals. Semenko et al. (2022, Table 4) use its member and possible member counts in each subgroup (267, 127, 276 and 14) to study how common peculiar and magnetic stars are at different ages. Among the tested stars of those totals 42 of 218 in 1a, 8 of 93 in 1b and 53 of 230 in 1c lie outside the window. If the totals are scaled by the share inside, the order of the three subgroups stays the same. We found no study since Gaia that uses the labels of the 36 stars one by one.

## Limits
- Matching Orion in distance and motion does not prove membership. Chance alone could supply about 15 to 27 of the 355.
- A star outside the window is not in the main groups of Orion, but one just beyond it (for example HD 37063, HD 34353 and HD 34240 at 293 to 294 pc) may belong to an outlying group. Kounkel et al. (2018) put the last two in groups.
- Stars off in motion may be close doubles or may have been thrown out of Orion. They are not counted among the 67.
- 119 called members were not in the final count: 103 have large errors, a DR4 warning or no DR4 match, and 16 were set aside. The Belt stars epsilon and zeta Ori are among the untested.
- Of the 67, 15 have no RUWE in DR4. HD 41335 (814 pc, a known double star) rests on a poor parallax and should be treated as open.
- With errors twice as large, 58 of the 67 remain outside. DR4 parallaxes of these members are typically 0.045 mas smaller than in DR3, for a reason we did not find. Shifts of all parallaxes from -0.05 to +0.10 mas give 65 to 71 outside.
- The list of 1994 was built on an earlier one (Warren and Hesser 1978), whose member table we could not open.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 2 January 2027: Reworded the description of the distance window in Methods, to say that its near edge cuts off part of the association's foreground. No count or result changed.
- 2 January 2027: Reworded the distance window in the claim in the same way. No count or result changed.
