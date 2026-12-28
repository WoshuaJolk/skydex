# Files

`python3 recount.py` works out the numbers of the follow-up again from the two tables. It needs Python 3, no packages, and takes a second. It ends with an error if a number doesn't fit.

**galaxies.csv**: 1,383 rows, one for each flare or invented date.

- `group`: torn star, active center, three groups of supernovae, or "invented date": an ordinary galaxy on a day far from its supernova. LSQ15abl, one of the 53 flares of the entry, stands apart and is in no count.
- `half`: only for invented dates. Half 0 set the limit for a glow, half 1 was counted.
- `name`, `type`, `day`, `redshift`: from the Transient Name Server's public list of 22 December 2026. For invented dates `name` is the supernova of the same galaxy. Names that begin with J are flares of the entry that others had known as torn stars.
- `w2_2010`: magnitude of the galaxy at 4.6 micrometers in 2010.
- `word`: glow, none, fall (got fainter), restless (the center flickers too much), not measured.
- `strength`: how much brighter the galaxy was 90 to 800 days after the day than before, in units of the usual scatter. A glow starts at 2.16, and both colors have to be brighter.
- `rise_w1`, `rise_w2`: the rise at 3.4 and 4.6 micrometers as a share of the galaxy's light, after taking out the usual drift.
- `visits_before`, `visits_after`: visits of WISE that were used.
- `extra_light_w2_1e41`: mean extra light at 4.6 micrometers in 10^41 erg per second. Empty if no redshift is listed or the light wasn't measured.

**our-six.csv**: the same sum for six of the 53 flares, from WISE's half-yearly sums until 2020. `extra_light_1e42` is in 10^42 erg per second, ten times the unit of the other table. `redshift_from` says how sure the distance is.

**What the program doesn't recount.** It measures nothing: the step from WISE's measurements to the rises was made before, and so were the words, the forecast, the count with "calm" judged only before the flare, and the second agent's count.

**The picture.** `glow.webp` is our own drawing of galaxies.csv.

**Credits.** NEOWISE and AllWISE (NASA, JPL-Caltech, UCLA), through NASA's archive IRSA. Transient Name Server. Made with AI agents. Text, tables and picture CC BY 4.0.
