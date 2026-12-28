# Files

- `check.py`: the numbers on the page, from the tables below.
- `match.py`: the comparison itself, from NASA's raw files. `python match.py pair` downloads about 22 MB and scores the pair and its closest rivals. The full scans download about 9 GB.
- `make_figure.py`: draws the figure from the tables.

| Table | Content |
| :--- | :--- |
| `swift_bursts.csv` | Swift-BAT bursts: folder in the archive, trigger time (Swift clock), start and stop of the burst in seconds, T90; "guess" = no interval in the BAT catalogue |
| `fermi_bursts.csv` | Fermi-GBM triggers: class, trigger time, T90 and its start, fluence, first bin, detectors used with file version |
| `swift_scores.csv` | each Swift burst against GRB 251115A (Fermi) |
| `fermi_scores.csv` | each Fermi burst against GRB 251214B (Swift) |
| `fermi_vs_fermi.csv` | each Fermi burst against GRB 251115A (Fermi); GRB 251214B is bn251214377, and bn251115139 is GRB 251115A against itself |
| `same_burst.csv` | bursts seen by both spacecraft, own Swift curve against own Fermi curve |
| `pairs_at_the_bar.csv` | unrelated Swift-Fermi pairs, any burst, with r256 >= 0.9662 and r64 >= 0.8738 |
| `entry_sample.csv` | the 341 of them that also pass the sample cuts of the parent entry (T90 6 to 25 s, Fermi fluence >= 2.5e-6 erg/cm2) |
| `curves.csv` | net counts in 0.256 s bins, for the figure |

`r256`, `r64`: highest correlation in steps of 0.256 s, and the highest in steps of 0.064 s within 0.3 s of that shift. `signal`: share of the variance that is not photon noise. The square root of the product of the two shares is the highest r to expect for equal shapes. `hardness_ratio`: counts above over below 50 keV, Swift divided by Fermi, divided by the same number for bursts seen by both (0.877). `fermi_two_pulses`: two peaks of at least 35% of the maximum with a dip to 20% or less between them.

Bursts seen by both were found by trigger times less than 300 s apart.

Raw Swift counts give r = 0.966 for the pair and reproduce the points plotted in the parent entry. The manuscript by Buccellato and colleagues calls that value mask-weighted; mask-weighted rates give 0.938 here (last line of `python match.py pair`).
