# How the balances were counted

`python3 check.py` counts the main numbers of the entry again: plain Python, no packages, no network, about half a minute. It uses fewer made-up tables than the entry (10,000 with proline's nucleon, 3,000 with the best nucleon, fixed seed), so its shares differ a little.

## Words used here

- **Word:** three letters from T, C, A, G. There are 64. Four words with the same opening two letters form a family.
- **Side chain and standard part:** every building block has a standard part of 74 protons and neutrons (proline 73) and a side chain of its own. Together they are called nucleons. The most common isotopes count.
- **Balance:** the side chains of two halves have exactly the same number of nucleons, or the side chains of a part have as many as its standard parts. A balance that follows from others doesn't count.
- **Full and short table:** in the full table every word counts. In the short one each building block counts once in each family.
- **Grade:** the writers gave each question a grade from 1 (plainest) to 3 (natural, but long). A rule is one question, or a part picked by one question and halved by another. Then the grades add up. Only rules up to grade 3 count.
- **Moved nucleon:** one proton or neutron goes from the side chain of a building block to its standard part, or back. With "none" that makes 41 choices. The paper moves one in proline, so that all standard parts have 74.
- **Made-up table:** the pattern of the real table stays and the 20 building blocks change places by lot.
- **As well as the real table:** at least as unusual, by whichever grade suits the table best. For list one that means two or more balances of grade 1, or eleven or more up to grade 2. Both are about equally rare (0.8 and 0.7 of 100, over all choices of the nucleon). Up to grade 3 no number is that rare.

## Result

| List | Questions | Balances in the real table: grade 1 / up to 2 / up to 3 | Middle made-up table | Best nucleon | Proline's nucleon |
|---|--:|---|---|--:|--:|
| one | 126 | 2 / 4 / 7 | 0 / 4 / 11 | **1 in 7.2** | **1 in 68** |
| two | 134 | 2 / 4 / 12 | 0 / 4 / 13 | 1 in 7.2 | 1 in 68 |
| three | 126 | 2 / 4 / 7 | 0 / 4 / 11 | 1 in 7.6 | 1 in 76 |

300,000 made-up tables for each list. The middle one of the three is the result, which was fixed beforehand. So were the marks: more than 1 in 100 means "chance is enough by this count", fewer than 1 in 10,000 "beyond chance by this count".

A second count for this entry, with a program written from the definition alone, gave the same balances and 1 in 7.1, 7.2 and 7.8 (4,000 tables a list, give or take 0.3) and 1 in 72 for list one (40,000 tables, give or take 3). By grade 1 alone it gave 1 in 14, 14 and 12 with the best nucleon. With proline's nucleon 91, 96 and 92 of 100 made-up tables have seven or more balances up to grade 3.

With no nucleon moved the real table has 1 / 6 / 11 balances in list one, and 1 made-up table in 4 does as well.

## The seven balances of the paper

The paper gives the real table a score of seven balances in its test, without listing them. By our reading they are:

| Where in the paper | What is equal | In our lists |
|---|---|---|
| Figure 7b | short table, families that are not all one building block: side chains = standard parts | grade 1 |
| Figure 8a | short table, words that begin with T or C: side chains = standard parts | grade 1 |
| Figure 8b | short table: words that begin with two letters from T, G = two letters from C, A | grade 3 |
| Figure 5b | words with two different letters: doubled letter T or C = doubled letter A or G | two questions of grade 2, so grade 4: not counted |
| Figure 5a | words with one or with three different letters, halved by exchanging letters | none |
| Figure 6 | every word counted once for each of its letters: all side chains = standard parts of C, G and A | none |
| Appendix D | all 61 building blocks linked to a ring, as in a cell, proline as it is | none |

Figure 5b also shows three equal parts, and the paper names more sums. They aren't in its test.

**The four missing kinds added.** This was done after the result was open. For every table alike we added 286 possible balances of the kinds in figures 5a, 5b, 5c and 6 (`paper-rules.csv`) and the ring to the 141 of grade 1 in list one. The real table then has six (seven with figure 8b, which is grade 3). The program ran twice, with other random numbers. Among 33.6 million made-up tables with proline's nucleon 27 have six or more (16 of 16.5 million and 11 of 17.2 million): 1 in 1.2 million, give or take a fifth. Among 9.04 million with their best nucleon 220 do (102 of 3.84 million and 118 of 5.20 million): 1 in 41,000, give or take 7 in 100. If grades 2 and 3 counted too, it could be up to three times as many. `added.py` repeats it for as long as you like: `python3 added.py 60 1`.

## Tests with tables made on purpose

| What was hidden | Stood out as rarer than 1 in 100 (best nucleon) |
|---|---|
| Nothing (10,000 tables a list) | 0.4 to 0.6 of 100 |
| Five balances by grade 1 | all 60 |
| Six balances by rules up to grade 2 | 36, 35 and 28 of 100 (168 tables). Second count, list one: 17 of 60 |
| Figures 7b, 8a and 8b | 2 of 60, the middle one gets 1 in 7 (second count) |

- **Small building blocks have more words.** If they change places only with others that have as many words, 1 made-up table in 7 does as well with proline's nucleon and 1 in 2.3 with the best one (list one).
- **The number 37** divides 46 to 48 of about 1,600 sums, in made-up tables 42 to 46. Our test would hardly ever notice multiples of 37 hidden on purpose, so this says nothing.

## Files

- `table-of-life.csv`: `word`, `letter_of_block` (usual one-letter name, `*` for Stop), `block`. From [NCBI's list of genetic codes](https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi), table 1.
- `building-blocks.csv`: `letter`, `block`, `formula`, `side_chain`, `standard_part` (nucleons).
- `questions.csv`: `list`, `grade`, `question`, `yes_for_the_64_words` (1 or 0 in the order of the words in `table-of-life.csv`). The writers knew the letters only as 1, 2, 3, 4 and the building blocks as "labels". T, C, A, G are put back here.
- `paper-rules.csv`: `figure`, `rule`, `compares_with` (`side chains`: both sides are side chains, `parts`: the right side is standard parts), `left` and `right` (how often each word counts).
- `check.py`, `added.py` (numpy), `chart.py` (matplotlib, Pillow).

## Not counted again by check.py

The 300,000 tables a list, lists two and three with made-up tables, the shares with the paper's rules added, tables made on purpose, the "same number of words" case, the number 37, and the chances printed in the papers.

## Credit

Claim and balances: V. shCherbak and M. Makukov, [2013](https://arxiv.org/abs/1303.6739) and [2017](https://arxiv.org/abs/1707.03382). Sorting words by the letters in them: G. Gamow and M. Yčas, 1955, named in the paper of 2013. Even split into whole and divided families: Yu. Rumer, 1966.
