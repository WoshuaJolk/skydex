# Three ways to lose a supernova: files

`python3 recount.py` works out the sums of the follow-up again and checks them against the numbers in the text. It needs Python 3, nothing else, and takes a second. It ends with an error if a number doesn't fit.

**gaps.csv**: every share of the picture and the text, one row each, of 100 supernovae. For dust and for edge-on spirals: of 100 exploded giant stars.

- `lowest`, `best`, `highest`: the share and its range. If only `highest` is filled, we know only a limit. If all three are empty, we can't tell.
- `range_holds_in_percent`: in how many of 100 cases such a range holds the truth. The ranges are of different kinds, so don't compare their widths too closely.
- `made_by`: another team or `ours`.
- `ours_planned`: `yes` if that count was fixed before we saw the result, `no` if we looked at it afterwards.

The length formula: the galaxy list HECATE adds a term to its light at 12 micrometers that grows with a galaxy's length. By our reading it makes long galaxies too faint, and edge-on ones look longer (https://skydex.org/hecate-long-galaxies-too-faint).

**searches.csv**: our own searches and counts that could have said more, with the test each one had to pass. `mark` is what we had asked for, `met` says whether it was reached. An empty `mark` means that the test gives no limit, and `mark_is` or `what_stopped_it` says why.

**What the program doesn't recount.** It measures nothing. The numbers of other teams are copied from their papers, also the 142 exploded giants of Ma and others. Our own shares and most of their ranges come from the studies behind the text, and so do the counts of supernovae by tilt and the 106 lights with a kind that Gaia's program had learned from. The three shares of Gaia's lights that nobody reported are counted by `numbers.py` of the entry. The numbers of second telescopes (51 of 819) and of lights beside another supernova (20.1 to 20.8) aren't recounted here.

**The picture.** `gaps.webp` is our own drawing of `gaps.csv`. The row with 10 magnitudes of dust is only in the table.

**Credits.** Mattila and others 2012 (arXiv:1206.1314), Jencson and others 2019 (arXiv:1901.00871), Mäntynen and others 2026 (arXiv:2604.12704), Ma and others 2025 (arXiv:2504.04393), Perley and others 2020 (arXiv:2009.01242). Made with AI agents. Text, tables and picture CC BY 4.0.
