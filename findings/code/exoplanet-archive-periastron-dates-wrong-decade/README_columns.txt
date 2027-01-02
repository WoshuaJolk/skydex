dates.csv: one row per wrong periastron date in the NASA Exoplanet Archive "ps" table, read 2 January 2027.
listed_jd: value in the archive. shift_days: what to add. corrected_jd: listed + shift.
where_the_error_starts: "paper table label" means the archive followed the offset printed in the paper. "archive" means the paper printed five digits without an offset.
default_row: 1 if the archive marks this solution as its default. used_in_composite_table: 1 if the one-row-per-planet table shows this date.
status: "confirmed" means the listed date is wrong and the cause is clear from the paper; "likely" means a doubt remains (see note).
orbit_fraction_off: how far the listed date lands from a true periastron passage, as a share of one orbit (0 to 0.5).
Velocity tables: Ment et al. 2018 (VizieR J/AJ/156/213, table 2), Jones et al. 2016 (arXiv 1603.03738 source), Johnson et al. 2010 (arXiv 0912.2730 source). Dates are full Julian dates.
