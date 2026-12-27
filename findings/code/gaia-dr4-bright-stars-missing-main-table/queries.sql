-- Gaia archive (ESA), ADQL.  The entries brighter than G 17: 142,246 over the whole sky.
-- For an anonymous query add a range on source_id, for example one HEALPix level-4 pixel p (0 to 3071):
--   AND w.source_id BETWEEN p*2251799813685248 AND (p+1)*2251799813685248-1   (the same for d.source_id and l.source_id)
-- In crowded regions the anonymous limit of 60 s is too short for a level-4 pixel: take a level-6 pixel (range 140737488355328) or an account.
-- A star with more than one brightness record gives more than one row; our count takes it once.
-- Checked on pixels 2196 and 3034: the same 9 + 9 entries as in our count from the files.
SELECT w.source_id AS position_record, d.source_id AS brightness_record, w.ra, w.dec, l.phot_g_mean_mag
FROM gaiadr4.all_source_astrometry AS w
JOIN gaiadr4.all_source_astrometry AS d ON d.astrometric_duplicate_source_id = w.source_id
JOIN gaiadr4.all_source_photometry AS l ON l.source_id = d.source_id
WHERE w.astrometric_duplicate_source_id = w.source_id   -- the preferred record of the pair ...
  AND w.quality_flag = 0 AND w.in_gaia_source = 'false'  -- ... has a good position fit but is not in gaia_source
  AND d.source_id <> w.source_id AND d.quality_flag = 8  -- the other record: only fault is being the duplicate
  AND l.phot_g_mean_mag < 17

-- Comparison: brightness of random DR3 stars (we took random_index 2,000,000 to 5,999,999 in two halves; 348,012 are brighter than G 17,
-- so about 158 million of the 1,811,709,771 DR3 sources are)
SELECT phot_g_mean_mag FROM gaiadr3.gaia_source WHERE random_index >= 2000000 AND random_index < 4000000 AND phot_g_mean_mag < 17

-- ESA's own comparison of DR3 with the DR4 main table (every pair within 2 arcsec), for any list of DR3 numbers.  It gives no probable match
-- for any of the 4,631 different missing stars in random_sample.csv and missing_brighter_than_13.csv
SELECT dr3_source_id, source_id, angular_distance, magnitude_difference, probable_match FROM gaiadr4.dr3_neighbourhood WHERE dr3_source_id IN (3830286576563947136, 1337345927125084416)
