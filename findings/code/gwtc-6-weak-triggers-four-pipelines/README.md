# Four LVK pipelines together, for the 1,322 below-threshold O4c triggers

`python3 check_numbers.py` recomputes the numbers of the entry from the attached tables (no downloads, no packages).

- `o4c_triggers.csv`: the 1,322 triggers. `share_*` = share of LVK's simulated weak O4c signals that score at least as high as this trigger (small = high in the list), for three trained models (forest, boosted, logistic; `share_mean` is their average), three simple rankings (highest p_astro, sum of p_astro, sum of log(1/FAR)) and a second, separately written analysis trained on O4c (`second_o4c`) or on O4a+O4b (`second_o4ab`). `pooled_rank_*` = place among all 4,363 triggers when the three runs are scored together. False-alarm rates are per day. `chirp_mass_*` = detector-frame chirp mass given by each pipeline, in solar masses. `planned_chance_*_43` and `_29` = chance from the planned model (calibrated on O4a+O4b, before the correction) if 43 or 29 of the triggers are real.
- `all_triggers.csv`: the same three models on all 4,363 below-threshold triggers of O4a, O4b and O4c.
- `outside_test.csv`: the 42 O4a events examined by Williams and Williams (arXiv:2611.16985, `verdict` is theirs; their glitches and pure noise are both 'noise'; the 6 'unclear' ones are left out of the test). `planned_*` = scores of the planned models, the test written down before it was run. `score_*` = the three final models, tried afterwards.
- `strain_check.csv`: 15 high-scoring triggers of the planned model and 15 random low-scoring ones in the public LIGO strain: matched filter with templates near the pipelines' own masses at the trigger and at 240 other times, chi-squared in 16 bands, 100 planted signals each. The trigger beats all 240 other times for all 15 high-scoring ones, but also for 7 of the 15 random ones, so this does not separate signals from noise. The code is not attached.
- `combine.py`: the three models, their comparison with the simple rankings, the leak test and the pooled scoring. Every trigger and simulated signal is scored by models that saw nothing from the same 10-day block (six folds, two shuffles).
- `stability.py`: the order of the six named triggers with six other random splits (one shuffle each) and five other mass mixes; the PyCBC stand-in on both sides; the outside test with the final models.
- `read_injections.py`: makes the input of `combine.py` from LVK's injection file (61 stretches of 8 MB, 11.7% of the rows).
- `gstlal_snr_check.py`: GstLAL's network SNR against the root-sum-square of its detectors.
- `make_figure.py`: the figure. `results.txt`: what the scripts printed on 2026-12-26.

`transfer_test.py` (written down before it was run) asks whether real mergers look like simulated ones in template spin, mass ratio, chirp mass and detector balance. It uses 259 of the 260 clear O4 events; the 260th was found by cWB only. `fresh_check.py` repeats the ranking in new code with its own mass mix and models. It gives 21 to 25% for the best 40 from FAR, SNR and chirp mass, 26 to 31% with spin and mass ratio added, 33 to 39% with the H1/L1 balance and cWB's mass added. The last step is suspect: 14.7% of MBTA's below-threshold O4c triggers list a second LIGO SNR below 3.5, against 0.8% of simulated ones. Without that input our three models give 26 to 32% (`stability.py ... balance`).

The code of the second analysis is not attached, only its scores. It used 672,000 rows of the injection file, boosted trees, more inputs (arrival times, Virgo SNR) and, for the score trained on O4c, random folds instead of 10-day blocks. For the score trained on O4a+O4b it read an older GWTC-5.0 table (Zenodo 20276130, file 59d160a18) than `combine.py` (20348004, file 29ebe06b7).

PyCBC's p_astro is not in the injection file. `combine.py` learns it from PyCBC's FAR and chirp mass in O4a+O4b. For real O4c triggers this stand-in and the listed value correlate at 0.64 (logits). With the stand-in on both sides the highest p_astro gives 3.6% (best 13) and 13.5% (best 40) instead of 5.3% and 14.5%.

Expected real mergers among the best k = (real mergers in the list) x (share of simulated weak signals scoring at least as high as the k-th trigger).

To rebuild from the start (about 15 minutes and 2 GB of memory once the files are there):

    P="uv run --python 3.12 --with h5py,numpy,pandas,pyarrow,scikit-learn,astropy python"
    $P read_injections.py samples-rpo4abc-1366933504-81649152.hdf injections.parquet
    $P combine.py <GWTC-4.1 table> <GWTC-5.0 table> <GWTC-6.0 table> injections.parquet .
    $P gstlal_snr_check.py <GWTC-4.1 table> <GWTC-5.0 table> <GWTC-6.0 table> injections.parquet
    $P stability.py <GWTC-4.1 table> <GWTC-5.0 table> <GWTC-6.0 table> injections.parquet . base     # then mix, balance, outside; about 8 minutes each for base and mix
    $P transfer_test.py <GWTC-4.1 table> <GWTC-5.0 table> <GWTC-6.0 table> injections.parquet
    $P fresh_check.py <GWTC-6.0 table> injections.parquet <GWTC-4.1 table> <GWTC-5.0 table>

Tables (`*-SearchSummaryTable.hdf5`): Zenodo 20276095 (GWTC-4.1, O4a), 20348004 (GWTC-5.0, O4b), 24406545 (GWTC-6.0, O4c). Injections: Zenodo 22286580 (4.4 GB). Adding the word `raw` to the `combine.py` command uses GstLAL's listed network SNR and shows the size of that trap.
