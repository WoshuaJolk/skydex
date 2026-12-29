# Four-block extension, 29 December 2026

## What changed

This second sample contains 129 distinct Gaia DR4 sources. The original 126 are unchanged. The 129 here are unrelated to the original test of 129 fields that retained 126. Use the identifiers for joins and keep them as strings. Source positions are ICRS degrees from the input list. All additional stars have a DR4 VARIABLE flag. The best-class field was empty. The contribution is an analysis of periods, their reproducibility and possible additional frequencies.

The input was a selected set of 134 candidates from a wider short-period search. Five had agreement with a catalogue LS or hybrid period and were excluded. The first export used screening values for 23 sources. I filled the 23 empty frequency pairs from ls_frequency and hybrid_frequency in gaiadr4.vari_classifier_feature by source_id. All 129 retained rows now give both frequencies. The [classifier LS search](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html) stops at 25 cycles per day. This restriction does not describe every Gaia variability product.

The DR2 large-amplitude flag identifies 12 matches within 0.02 arcsec in [Mowlavi et al.](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A%2BA/648/A44/tabled1). A match there records variability. The catalogue and literature checks were incomplete, particularly SIMBAD. Neither the sample nor the individual periods carry a priority claim. Sampling, colour and power cuts make this sample unsuitable for estimating occurrence rates.

## Repeat the tests

Run the following from the repository root with Python 3 and NumPy. The code imports the existing score function from verify.py.

    python3 findings/code/gaia-four-block-periods/extension_check.py

This checks all four-block statistics from the two extension_g files, counts the independent comparisons from the external table and fits the two Gaia frequencies to the Gaia and TESS series for each of four targets. These are fixed-frequency checks. The script does not download the surveys or repeat the original candidate selection.

## Gaia measurements

The [ESA Gaia Archive](https://gea.esac.esa.int/archive/) provides Gaia DR4 epoch photometry. I used the G visit times in days from JD 2455197.5 (TCB). The two CSVs concatenate in numerical order. Each row contains a source ID, day, median G minus the measured magnitude in millimagnitudes (brighter up) and an error of 1085.7362 divided by G flux over error. I used finite values with positive errors and rejected points further from the median than five times the larger of 20 mmag and 1.4826 times the median absolute deviation.

I fitted a floating mean with inverse-variance weights over 0.05 to 100 cycles per day. I used a grid interval of one quarter of the inverse time span and refined local maxima. The two chronological halves were searched independently. Agreement requires the absolute frequency difference multiplied by the duration of that half in days to be less than 0.5. Nine fields fail at least one half. At the selected full-series frequency all 129 predict each of four successive equal-count groups better than a constant. Choosing the frequency on the full series makes this an internal consistency test.

In extension.csv, power and G_unweighted_power refer to the primary sinusoid. pp_mmag is its peak-to-peak amplitude. Phase shifts are in cycles. Gain is one minus the ratio of summed weighted held-out squared errors. The models in order are constant, primary sinusoid, primary plus second harmonic, then both plus terms at one half and three halves of the primary frequency. block1 through block4 compare the sinusoid with a constant. harmonic_gain and double_gain compare successive models. Each block count gives the number of improvements. scan_sig24 is phot_g_scanangle_sig24. Of the 129, 22 lack this diagnostic. None of the available values exceed the original 7.206 screen for G at least 15. neighbours_10as counts other Gaia sources within 10 arcsec in the input search. A zero does not establish a unique host.

## Other surveys

The file extension_external.csv contains one row per usable band or sector, including negative comparisons. The 68 fields with comparisons comprise 45 passes and 23 without a pass. Sixty-one others lack usable comparisons here, including requests that timed out. Each primary search used the external data alone. delta_bins is the absolute difference from the Gaia frequency times the external span. The comparison centres use the original screening periods rounded to six decimal minutes. A pass requires delta_bins below 0.5.

For [ZTF via IRSA](https://irsa.ipac.caltech.edu/docs/program_interface/ztf_lightcurve_api.html), I kept unflagged observations with magnitude errors between 0.00001 and 0.25 mag and object IDs with median separation below 1 arcsec. I kept the closest match per exposure, converted UTC MJD to barycentric TCB using the Palomar position and applied the Gaia clipping and search procedure. With 15 to 39 points I evaluated only the Gaia frequency. A blank blind period cannot pass. Power_at_G is the fixed-frequency GLS power.

For [TESSCut at MAST](https://mast.stsci.edu/tesscut/), I used 5 by 5 pixel full-frame cutouts at the listed coordinates. I retained quality-zero cadences with finite flux and rejected elevated backgrounds. After splitting at gaps, I subtracted a quadratic Savitzky-Golay trend over roughly 0.35 days and clipped each pixel at six robust scatter units. I removed four common components estimated beyond 2.25 pixels and used normalized Gaussian weights of width 0.78 pixel truncated at 1.85 pixels. The tess files contain the sector, BTJD and differential weighted flux in electrons per second. Their zero points differ from Gaia.

The TESS primary search ran from 3 to the lesser of 150 cycles per day and the cadence Nyquist limit. local_ratio is the amplitude at the candidate frequency divided by the median amplitude 3 to 100 resolution elements to either side, with the median converted to a Rayleigh scale. It is not a global significance. I also required local_ratio of at least 5 and the highest local-ratio pixel within 1 pixel of the predicted position. A TESS pixel can include several sources.

## Second frequencies

I subtracted the primary and its second and third harmonics from G and searched the residuals over the same range. I refined the primary locally in each TESS sector, subtracted the same harmonic family and searched from 5 to the lesser of 100 cycles per day and the cadence Nyquist limit. Four Gaia residual frequencies agree with a leading TESS residual peak in at least one sector to within half an inverse sector span. Secondary peak rankings can depend on removal of common trends. None led both half-series Gaia residual searches. These are candidates selected after examining multiple series.

The linked plots show one component at a time after simultaneous fits at the Gaia frequencies. Each panel retains the residuals. Gaia points are individual visits and TESS points show 24 bin means with standard errors. A plotted curve can be fitted even in a sector without a detection. The phase zeros differ by survey. For Gaia DR4 6252972624882824704 and neighbour 6252972624876567168, separate fits to G flux give second-frequency peak-to-peak amplitudes of 194 ± 13 and 3.7 ± 2.6 electrons per second (formal errors). For 6174231198437887232 the combined ZTF residuals instead peak at 54.154 minutes, about 1.003 cycles per day from the candidate secondary frequency. Daily sampling can produce this ambiguity.

The file extension_ztf_pairs.csv contains the two fields with ZTF pair tests. The time is BJD(TCB) minus 2457697.5. Magnitudes are median-subtracted with brighter positive. Fits use the reported magnitude errors. In each band I compared a constant plus the primary and two harmonics to the same model with an extra sinusoid at the Gaia residual frequency. For the combined search, fit a constant and the first three harmonics at the fixed Gaia primary in each band with inverse-variance weights. Pool the residuals with their errors and search a floating-mean sinusoid. Compare the local maxima near each pair of periods quoted in the text. In 3304671811776083072 the pooled residual peak differs from the Gaia secondary frequency by about 0.0034 cycles per day. Frequency agreement at the resolution of the full ZTF series is not established.

## Credit

Analysis by Xinghang Yu (@bestdo77), Tianjin University, with computational and editorial assistance from Codex. This work uses ESA Gaia data processed by DPAC, NASA TESS observations obtained from MAST and Zwicky Transient Facility data from IPAC/IRSA. The tables are derived measurements. See the [Gaia acknowledgements](https://www.cosmos.esa.int/web/gaia/credits), [TESS data products](https://archive.stsci.edu/missions-and-data/tess) and [ZTF survey](https://www.ztf.caltech.edu/) for survey information.
