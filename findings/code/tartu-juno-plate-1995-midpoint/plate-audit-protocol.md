# APPLAUSE DR4 historical plate audit

The target is Tartu Old Observatory, archive 301. Audit every exposure with a plate record. This collection is outside the two Harvard corrections listed by Skydex. Compare any positive with the plate list from Damian Faye's APPLAUSE asteroid-clock audit before making a novelty claim.

## Screening rules

- Require a full timestamp for time-of-day tests. Do not treat date-only records as midnight observations.
- Flag invalid calendar dates, exposure and plate original dates differing by more than one day, and UT starts more than one calendar day from the exposure's original date. Allow a one-day shift for evening-date conventions.
- Compare each UT timestamp with its corresponding Julian date at a tolerance of 2 seconds. Compare end minus start with the logged duration at a tolerance of the greater of 120 seconds or 10% of the logged duration. Run the latter test on uninterrupted exposures with a positive duration and both times present.
- For observations labeled as direct sky photography, flag a midpoint when the Sun is above +5 degrees and separately when the recorded pointing is below -5 degrees. Use the site coordinates from the plate record. Exclude solar observations, calibration frames and missing coordinates. Geometry alone cannot establish a corrected timestamp.
- Screen for repeated full UT starts on three or more distinct plates. An overlap is a candidate only when the observations are physically incompatible or an original record contradicts the catalog.
- Where notes explicitly contain an ordinary Julian date, compare it with the corresponding exposure's UT bounds. Flag a discrepancy only when every parsed JD lies more than 15 minutes outside the observed interval. A JD cited in a note is a lead until its intended meaning is verified.
- Check candidates against neighboring plates and independent evidence. For stellar motion, require a date shift greater than a year and four standard deviations, verified independently on the plate. For asteroid dating, require at least one measured asteroid, a log-likelihood lead of at least 4 over the next night, and at least 15 scrambled fits. An internal inconsistency does not establish a corrected value.

## Controls

Use Tautenburg archive 401 and Faye's independently dated asteroid observations as a positive benchmark for a separate original-clock versus UTC check. Because the timestamp and JD can come from the same conversion, their agreement cannot validate the absolute UTC. Use neighboring plates, plus a fixed random sample of clean Tartu exposures, to check candidate patterns. Record missing inputs, actual sample sizes, and any controls that cannot run.

Schema inspection before candidate scoring found no populated method or object-type codes for Tartu. The archive paper describes this as a direct-imaging collection. For a conservative geometry screen, require a recorded pointing and exclude explicit solar, lunar, or calibration labels when present. Inspect the object and plate metadata of each geometry hit before interpreting it. Use start geometry only to triage missing midpoints, and mark it separately.

The first pass found the recorded pointing blank across the series. For the geometry follow-up use the center of each published astrometric solution, requiring every usable solution on a plate to meet the below-horizon threshold. Keep the same altitude cuts and exclude placeholders for which the original clock is missing. Apply the same missing-clock rule to the timestamp/Julian-date comparisons. Date-only placeholders are counted separately.

## Juno follow-up

The daylight screen flagged the second exposure of plate 1995, which is labeled (3) Juno. Use the public APPLAUSE source catalog and Horizons astrometric coordinates for observatory 075. Compare March 7–9 on a five-minute grid, retaining epochs with Juno above 10 degrees and the Sun below -6 degrees for the night ranking. Score the nearest non-Gaia-matched source separately for each astrometric solution. Use a five-arcsecond position uncertainty floor because of the four-arcsecond pixel scale. Apply the same score to 16 tracks with cross-track offsets of ±30, ±40, …, ±100 arcseconds. Check the best match against the valid first exposure before inferring a time from the second. A precise replacement requires reliable exposure-to-solution assignment, a source identification that survives controls, and independent evidence for the exposure bounds.
