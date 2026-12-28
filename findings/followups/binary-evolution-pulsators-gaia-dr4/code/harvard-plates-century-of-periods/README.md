# Files

- `periods.py`: run it in this folder (`uv run --with numpy,pandas python periods.py`, about two minutes). It prints every measured number of the page and writes `periods.json`.
- `periods_output.txt`: its output.
- `plates_<star>.csv`: Harvard plate magnitudes from DASCH DR7 (APASS calibration, `magcal_magdep`): time, blue magnitude, quoted local scatter, plate series, plate number.
- `asassn_<star>.csv`: ASAS-SN Sky Patrol V3 magnitudes, bands V and g, fetched 28 December 2026 (release 85548276addd484b).
- `asas3_v0739pup.csv`: ASAS-3 V magnitudes, grades A and B.
- `periods.json`, `make_figure.py`: numbers for the figure and the script that draws it.

# Cuts

Plates: a measured magnitude, time known to better than 0.05 d, quoted scatter under 0.5 mag, within 1 mag of the median, at least 8 plates of the same series in the block (6 in the short windows). ASAS-SN: quality 0, detected, within 0.6 mag of the median of its camera and field.

# Times

All times are BJD (TDB). The dates in DASCH light curves already contain the light-travel correction to the Sun: compared with the plate dates in the DASCH exposure list, the correction appears with a factor of 0.999. Only the step from UT to TDB was added. Two of our earlier analyses added the correction a second time; a test shows that this changes no block period by more than 0.02 s.

James Guillochon found that DASCH gives two plates of 1926 a date 6.5 hours off, because the southern telescopes had not yet moved from Arequipa to Bloemfontein (correction of 26 December 2026 to the follow-up on PM 1-23). Leaving out all V0739 Pup plates of 1925 to 1927 changes its 1922-1954 period by 0.03 s.

# Method

One constant period for each block of years, two harmonics, and a free brightness level for every plate series. Trial periods lie within 30 s of today's period. The cuts, the blocks, the range of trial periods and the comparison stars were fixed before any plate magnitude was read. The first program, written then, also let the period change steadily within a block; this last one does not, and its periods differ from the first by 0.3 s or less. The short windows and the way the error is found were chosen later. The error is the larger of two values: the scatter when nights are resampled, and the scatter for planted waves of constant period. It does not include the star's own wandering within the block. For V0739 Pup after 1954 this gives 0.30 s. When nights or years are resampled and 6 s to either side are searched, the middle 68% of the copies spans 0.5 to 0.6 s and the full scatter is 0.42 s (nights) or 0.92 s (years), because a few copies jump to a far peak.

# Comparison stars

SX UMa, TV Boo and T Sex were chosen before any plate magnitude was read: first-overtone RR Lyrae stars of similar brightness with old photographic periods. The rule written in advance asked for the GCVS period within 1 s on the plates of 1954 to 1990. TV Boo passes (+0.03 s); T Sex (+1.2 s) and SX UMa (+2.7 s) do not. The Hipparcos periods of 1991 (0.3247060, 0.3071395 and 0.3125570 d for T Sex, SX UMa and TV Boo) lie within 0.4 to 0.8 s of the plate periods. We changed to that comparison after seeing the comparison stars and before searching the two target stars.

For T Sex in 1922-1954 two periods 2.1 s apart fit almost equally well (gain 386 and 360), because its period changed within the block; only its first and last blocks are used on the page.

# Four analyses

Seconds longer than the ASAS-SN g period of 2018-2026, from four separate programs on the same plates. The third was run by an agent that was not told the expected result; the fourth is `periods.py`.

| Block | V1047 Cas | V0739 Pup |
| --- | --- | --- |
| before 1922 | 3.46, 3.47, 3.50, 3.51 | 3.49, 3.53, 3.43, 3.53 |
| 1922 to 1954 | 2.16, 2.35, 2.32, 2.33 | 2.23, 2.19, 2.13, 2.17 |
| after 1954 | 1.34, 1.22, 1.28, 1.35 | 0.87, 1.21, 1.16, 1.16 |

Other settings of the first two programs gave values between 3.46 and 3.55, 2.10 and 2.35, and 1.22 and 1.35 for V1047 Cas, and between 3.46 and 3.53, 2.19 and 2.26, and 0.87 and 1.21 for V0739 Pup.

# Third body

If the whole change were light travel time on a round orbit seen over half a turn, the line-of-sight speed would have changed by 36 km/s. With 1.5 solar masses for the known pair, the third body would need at least 54 to 56.
