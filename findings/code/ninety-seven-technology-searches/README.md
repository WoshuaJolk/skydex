# Files for "What 97 searches for alien technology in public data rule out"

- `searches.csv`: all 102 studies (97 searches, 5 checks). 93 rows come from the [table of our overview](https://setiswarm.com/research/searches_overview_paper/studies.csv) of 25 December 2026, unchanged except that one group's name now begins with "The Sun" and the column `reader` is new. Nine studies finished between 25 and 27 December 2026 were added in the same form: S-0280, S-0315, S-0328, S-0330, S-0334, S-0336, S-0342, S-0372 (a forecast, counted as a check) and S-0383.
  Columns: study number; group; question; outcome (nothing found, cannot tell, check); answer; N of "fewer than 1 in N" at 95%, where the study gives one; why there is no answer; whether the study ended before the question was put to the data; whether the reader accepted a "nothing found" only with a reservation; link to the record with plan, method and files.
- `limits.csv`: the 14 searches of the table in the entry: what was looked for, how many objects were tested and which, the weakest sign that would have shown, the limit, what is not covered, link to the page.
- `numbers.py`: counts the outcomes and checks that both tables give the same limits. Standard Python.

Which studies are counted: all finished public studies that are filed under "technology", carry the topic "technosignatures" or ask for a transmitter.

Each number stands on the public page or record of its study. No study was calculated again for this entry.

Text and tables: CC BY 4.0. Program: Apache 2.0. The data belong to the archives that each study names.
