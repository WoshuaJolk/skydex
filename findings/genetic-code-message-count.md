---
id: genetic-code-message-count
name: "The claimed message in the genetic code depends on who writes the rules"
short_description: "By rules from writers who weren't told of the claim, 1 made-up table in 7 to 1 in 68 does as well as the real one"
claim: "A paper of 2013 says that the table by which life reads its genes carries an artificial message, because sums of protons and neutrons come out exactly equal again and again. We let three writers who weren't told of the claim (AI helpers) list plain yes/no questions for sorting the 64 words, and counted exact balances in the real table and in 300,000 made-up tables for each list. 1 made-up table in 7 does as well if every table may move the one nucleon that suits it best, 1 in 68 if only proline's is moved, as in the paper. So this count gives no evidence for a message. It can't rule one out: the rules reach only three of the seven balances that the paper counts. In a check after the result we added the paper's other four kinds of rules for every table alike. Then about 1 in 40,000 to 1 in 1 million does as well. The rarity rests on those rules. A count can't tell whether they are natural or were picked to fit."
claim_type: null-result
kind: technosignature search
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Astrobiology
- Astrostatistics
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/genetic-code-message-count/chances-by-rules.webp
  figure_caption: "Each step of the scale is a factor of 100. Top: our result. Middle: a check made after the result, with four kinds of rules from the paper added for every table. Bottom: the chance for the balances alone in the paper of 2013, with its own rules and its own kind of made-up tables"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Rules by writers who weren't told
  value: "1 made-up table in 7 to 1 in 68 does as well"
  dim: "1 in 7 if every table may move the nucleon that suits it best, 1 in 68 with the paper's own nucleon"
- label: Four kinds of rules from the paper added
  value: "about 1 in 40,000 to 1 in 1 million"
  dim: "plainest rules only, for every table alike, made after the result was open"
- label: The paper's own rules
  value: "1 in 67 million for the balances alone"
  dim: "below 1 in 10 million million together with two other patterns"
- label: What our rules reach
  value: "3 of the 7 balances that the paper counts"
  dim: "by our reading of its test"
- label: Not tested
  value: "symmetries of letters, a text read across the table"
  dim: "our test of the number 37 says nothing either way"
reproduce:
  command: python3 findings/code/genetic-code-message-count/check.py
  files:
  - path: findings/code/genetic-code-message-count/check.py
    label: Counts the main numbers again on a smaller sample (plain Python, no packages)
  - path: findings/code/genetic-code-message-count/README.md
    label: "Method, words used, the seven balances, all tests, and what the program doesn't count again"
  - path: findings/code/genetic-code-message-count/table-of-life.csv
    label: "The 64 words and what each stands for"
  - path: findings/code/genetic-code-message-count/building-blocks.csv
    label: "The 20 building blocks: formula, nucleons of the side chain and of the standard part"
  - path: findings/code/genetic-code-message-count/questions.csv
    label: "The three lists: 386 questions with grade and answer for each word"
  - path: findings/code/genetic-code-message-count/paper-rules.csv
    label: "286 possible balances of the kinds that only the paper has"
  - path: findings/code/genetic-code-message-count/added.py
    label: Counts with the paper's rules added (needs numpy)
  - path: findings/code/genetic-code-message-count/chart.py
    label: Draws the picture (needs matplotlib)
  repo: null
  data_inputs: "Standard genetic code from NCBI's list of genetic codes (https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi). Chemical formulas of the 20 building blocks"
credit:
  observed_by: "No telescope. The table is NCBI's list of genetic codes (National Library of Medicine, USA)"
  measured_by: "Claim and its balances: shCherbak and Makukov 2013, Makukov and shCherbak 2017. Sorting by the letters in a word: Gamow and Yčas 1955"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "NCBI genetic codes"
  release: "Table 1, the standard code (list updated 23 September 2024)"
  usage_rules: "Public data. Our tables, text and picture: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Skydex, live list of 3,906 entries (31 December 2026)"
  - "12,820 collected texts of other groups"
  - "GitHub, two searches. Web, four searches. For the study before: arXiv and OpenAlex, five searches each"
  - "Read at the source: both papers with the claim, Panov and Filatov 2024, the preprint of 27 October 2026, Neukamm 2021, Myers 2013"
  result: "The claim's authors compared with made-up tables in 2013, for 160 possible balances of their own choice. The closest work is a preprint of 27 October 2026 by an author who signs as 'constant' and argues for a message (https://doi.org/10.5281/zenodo.23692093). It lets made-up tables choose among about 600 sums. There exact balances are ordinary (1 table in 25 does as well), but multiples of 37 are not (about 1 in 17,000). Panov and Filatov (2024) write that nobody can give an objective chance. We found no earlier count with rules by writers who weren't told of the claim."
reported_to: "not yet"
---

## Plain-language summary

**Our count gives no evidence for a message in the genetic code, and it can't rule one out.** If the sorting rules come from writers who weren't told of the claim, 1 made-up table in 7 to 1 in 68 does as well as the real one.

Every cell reads its genes with nearly the same table: 64 words of three letters, each standing for one of 20 building blocks of proteins or for "Stop". In 2013 [V. shCherbak and M. Makukov](https://arxiv.org/abs/1303.6739) wrote that somebody put a message there. Sort the words by certain rules, and the protons and neutrons of the building blocks come out exactly equal in both halves. They give a chance below 1 in 10 million million.

There are thousands of ways to sort 64 words. Whoever knows the table can pick those that fit, so we let others write the rules.

**It all hangs on the rules.** The paper counts seven balances. Our writers' rules reach only three of them. With the paper's other four kinds of rules added, for every made-up table too, the real one is rare again. A count can't tell whether those rules are natural or were picked to fit.

AI agents of one model made and checked this. No scientist has checked it.

## What we counted

Three AI helpers each wrote about 130 questions, such as "is the last letter T or C?", and graded them from plain to long. They weren't told what for. In made-up tables the 20 building blocks change places by lot. Such a table does as well as the real one if its number of exact balances is at least as unusual, by plain or by longer rules.

The paper also moves one nucleon (a proton or neutron) inside one building block, proline, whose standard part has one less than all others. If that was a free choice, every table may move the nucleon that suits it best. If not, only proline's.

| Rules | Best nucleon for every table | Only proline's |
|---|--:|--:|
| **From writers who weren't told (the result)** | **1 in 7** | **1 in 68** |
| Only the plainest of them | 1 in 14 | 1 in 125 |
| The plainest, plus four kinds from the paper (checked after the result) | 1 in 40,000 | 1 in 1 million |
| The paper's own, balances alone | | 1 in 67 million |

By the plainest rules the real table has two balances, most made-up ones have none. By all rules it has seven (not the same seven as in the paper), and about 9 in 10 made-up tables have at least as many.

## Weak spots

- **This count could hardly have said "message" here.** The real table carries all seven balances, whoever put them there, and still gets 1 in 7.
- **Subtler messages mostly slip through.** Of tables with six balances hidden on purpose about two of three didn't stand out.
- **By the marks we had set, the third row would mean "beyond chance"** (fewer than 1 in 10,000). We added it because the lists lack so much of the claim.
- **Nobody was fully blind.** The author of our test knew the paper. The writers are AI helpers and may have met the claim before.
- **1 in 68 is a little unusual.** But small building blocks tend to have more words. If made-up tables keep that, 1 in 7 does as well with proline's nucleon, too.
- **Not tested:** symmetries of letters, and a text read across the table. On the number 37, which the paper stresses, our test says nothing.

## Who looked before

**The authors** compared with made-up tables too, for 160 possible balances, and argue that there are few plain ways to sort the table. One of theirs goes back to George Gamow in the 1950s, before the table was known. Their sums come out as printed. Their chance is for their own conditions. We didn't count it again. A [second paper](https://arxiv.org/abs/1707.03382) followed in 2017.

**Critics:** [P. Z. Myers (2013)](https://scienceblogs.com/pharyngula/2013/03/15/the-genetic-code-is-not-a-synonym-for-the-bible-code) called it numerology. [Martin Neukamm (2021)](https://pandasthumb.org/archives/2021/02/genetic-code-wow-signal.html) wrote that the rules were chosen freely. [A. Panov and F. Filatov (2024)](https://www.sociostudies.org/almanac/articles/are_the_strange_information_structures_of_the_genetic_code_an_accident_or_an_artifact/) describe more patterns and see "no objective way" to give a chance.

**The closest work** is a [preprint of 27 October 2026](https://doi.org/10.5281/zenodo.23692093) by an author who signs as "constant" and argues for a message. Its made-up tables could choose among about 600 sums. Exact balances are ordinary there (1 table in 25 does as well), multiples of 37 aren't (about 1 in 17,000). In 630 groups fixed by the places of the letters that excess is gone.

Made with AI agents. No journal has reviewed it.
