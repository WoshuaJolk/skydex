# CANUCS DR1 directional magnification audit

The claim is about two stored column pairs. The map calculation tests a possible interpretation of a third column. It can fail without changing the byte comparison. All counts refer to table rows. A single source can have several lensed images.

## Reproduce the finding

Run from this directory with Python 3.11 or newer. Use a separate output directory for each run. The scripts never edit an input catalog. Keep the bundled CSVs alongside the scripts.

```sh
python3 replay.py
python3 -m pip install numpy
python3 audit.py --one --download --out one
python3 audit.py --download --out audit
```

* `replay.py` uses the standard library and an independent distance integral. It recomputes the spectroscopic selection counts from exported extrema and checks three sets of interpolated samples under both candidate orderings. Only a fresh map extraction tests the sky coordinates and pixels.
* `--one` checks the [Abell 370 central table](https://archive.stsci.edu/hlsps/canucs/dr1/a370/clu/hlsp_canucs_jwst-hst_multi_a370-clu_multi_v1_photometry-cat.fits.gz). Expect 13,567 stored rows, two exact pairs in every row and 9,872 inversions among 13,161 complete rows.
* The full run uses about 778 MB of public files. `--mast-only` uses about 306 MB and skips cuts that combine archives. Supply `--cache PATH` for local inputs or remove `--download` for offline operation. Store the original filenames from [inputs.csv](inputs.csv) in one directory. Lengths and SHA256 hashes pin the tested release. If a product changes, compare versions before interpreting any difference.
* Compare outputs with [fields.csv](fields.csv), [counts.csv](counts.csv), [thresholds.csv](thresholds.csv), [example.csv](example.csv) and [bound_selection.csv](bound_selection.csv). The optional readback below checks every source ID and all 12 magnification fields in both archives using two additional readers.

```sh
python3 -m pip install astropy scipy fitsio
python3 crosscheck.py
python3 ranks.py
```

The audit was run with Python 3.13, NumPy 2.5, SciPy 1.18, Astropy 8.0 and fitsio 1.4. This is a record of the test environment. No particular minor release is required.

## Direct controls

1. `catalog.py` walks each FITS binary table's TFORM widths and reads unscaled, big-endian 64-bit cells at distinct byte offsets. Offsets in `fields.csv` are zero-based within a row. In the first file investigated, MACS0416 CLU, the radial and tangential medians begin at 3574 and 3606. Comparing raw cells preserves missing-value bits. Source IDs and row order agree across archives.
2. The MAST and CANFAR tables are two distributions of one release. All 12 magnification columns match across them. At least one of the two photometry-use flags differs on 3,990 rows, so the whole files are not interchangeable. `lens_sha256` covers the 12 columns alone in row-major order, with best, 16, 50 and 84 for total, radial and tangential factors in sequence.
3. Of 119,232 complete rows, 13,288 are unity throughout. Among the other 105,944, the directions differ at best fit and at the listed 16th percentiles. Shifting the tangential columns by one row cyclically within each field's distinct subset leaves zero simultaneous matches. The best-fit total equals the absolute product of both directions to relative tolerance 1e-8. Neither control triplet has an inversion.
4. In each file, `crosscheck.py` also compares the 12 magnification columns against all scalar double columns (305 to 526 per file) where the two best-fit directions are finite and unequal. The two pairs above are the only exact column matches involving any magnification field on those rows.
5. An order check alone misses 4,047 distinct-direction rows. The repeated fields are present even when the displayed percentiles happen to increase. No assumption about parity, lens redshift or map pairing enters the equality test.

### Reading the groups

From `finite` through `high_z5`, each group adds cuts to the previous group. The rows labeled ALL sum fields once. The cuts are diagnostics of the same observations.

| Group | Additional requirement |
| --- | --- |
| finite | All 12 values finite |
| distinct | Best-fit radial and tangential factors differ |
| positive | All 12 factors strictly positive |
| clean | FLAG_NIRCAM true, FLAG_POINTSRC, FLAG_EXCLUDE and FLAG_HIGH_BCGCONTAMI false, USE_PHOT and USE_PHOT_APER03 true in both archives |
| spec | Positive Z_SPEC |
| high | Z_Q equals 3, the survey's high-quality class |
| high_z5 | Z_SPEC at least 5 |

The separate sensitivity group `high_any_sign` uses all `high` criteria except the positivity requirement. This lets through entries of either parity without selecting on the signs of the disputed percentiles.

The chart counts strict exceedances on the positive subset. The 8,830 twofold contradictions in the finite sample include signed cases. The chart's 8,791 difference at two is for the narrower positive sample. Neither count measures how many real galaxies a study missed.

### A conditional check without pairing any maps

Suppose the total M, radial R and tangential T factors satisfy M = |R T| on the same 100 equally weighted draws. Assume linear empirical percentiles. At least 68 draws have R in [R16,R84]. At least 84 have M ≥ M16, so at least 52 satisfy both constraints. The median of |T| must therefore be at least M16 / max(|R16|, |R84|). Intersecting the radial interval with M ≤ M84 gives an upper bound of M84 / min(|R16|, |R84|) when zero is outside that interval.

These inequalities use only the total and radial intervals. A signed median can behave differently if parity changes. [bound_selection.csv](bound_selection.csv) lists the 314 of 1,033 high-quality rows with lower bound above two and |listed T50| below two. Of these, 55 have Z_SPEC ≥ 5 and 298 still qualify when the lower bound must exceed 2.05 and the displayed magnitude must be below 1.95. This is a sensitivity check. It supplies neither a replacement median nor an uncertainty interval for a real galaxy.

## Optional original-map reproduction

`models.py` requires NumPy, SciPy and Astropy. First cache the catalogs. These examples show a single cluster and then all five. The second command reuses your own previously interpolated data. Set `--cache` consistently across commands if using a different directory. The five-cluster 600 mas extraction transfers about 14.2 GB, roughly 2.8 GB per cluster. The 200 mas checks use 4.38 GB more for MACS0417 and 4.41 GB for MACS1423. Use `--cluster macs0417` on `resolution.py` to run just the first. It retains sampled arrays only. To avoid any network access, supply the original cubes named in [maps.csv](maps.csv) in the cache, then omit `--download`.

```sh
python3 models.py --download --cluster macs0417 --out one-model
python3 models.py --download --reuse --out models
python3 resolution.py --download --reuse --out models
```

To rebuild **all** the derived tables, including the finer-resolution test, in one command from this directory, run `python3 audit.py --download --with-models --out rebuilt`. Allow about 23.7 GB of traffic on an empty cache. Readers interested only in the duplicate columns can stop after the one-file audit.

Omit `--reuse` to force a new interpolation. The script checks the original compressed product on ingestion. Derived caches are local conveniences and should only be reused if you created them. A new run should reproduce counts. Small floating-point differences can affect strict numerical cuts.

- **Inputs.** Use the 100 scalar shear and 100 convergence images at 600 mas per cluster, normalized at Dls/Ds = 1. Convert catalog positions to zero-based pixels using each FITS WCS. Bilinear interpolation is evaluated both directly and with SciPy. Adopt positive Z_SPEC, otherwise Z_ML, and a flat cosmology with matter fraction 0.3 and H0 = 70 km s⁻¹ Mpc⁻¹. Lens redshifts are 0.375, 0.396, 0.443, 0.543 and 0.545 for A370, MACS0416, MACS0417, MACS1149 and MACS1423. The MACS0416 [model parameter file](https://archive.stsci.edu/hlsps/canucs/dr1/macs0416/model/hlsp_canucs_jwst-hst_multi_macs0416-lenstool-param_multi_v1_model.txt) gives 0.396. The paper's cluster table gives 0.395. Use `--table-z` to test that alternative.
- **Calculation.** With b = Dls/Ds, convergence k and scalar shear g, use T = 1/[1 − b(k+g)], R = 1/[1 − b(k−g)] and M = |RT|. These are signed linear stretches and unsigned total magnification. See [an example of this convention](https://doi.org/10.3847/2041-8213/ae82fe). Compute linear percentiles across the 100 draws. Hold the source redshift fixed. The results concern released maps of the same lens models as the catalog and cannot establish a galaxy's true stretch.
- **Ordering.** HDU number need not identify the same draw in two files. We compared like numbers and also sorted the FITS DATE values within each product separately. DATE is a generation timestamp. Pairing by chronological rank is an inference motivated by the MACS0416 controls. Abell 370 was examined next, followed by the three models labeled preliminary. No row-by-row choice of order was made.
- **Control metric.** [map_controls.csv](map_controls.csv) reports the median of the maximum absolute fractional discrepancy across all six published radial and total percentiles. The denominator is the magnitude of the catalog value. Smaller is better. The `clu_all` and `ncf_all` subsets require finite and distinct catalog entries behind the lens. The `clu` and `ncf` subsets further require positive best-fit directions and positive factors in every realization under both orderings. Here `spec` and `high` restrict those stable rows to positive spectroscopic redshift or to the clean high-quality sample respectively. `away` requires the largest possible b(k+g) below 0.9.
- **Testing the label.** Compare each listed 16th percentile with the reconstructed 16th and 50th percentiles. The radial and total controls are expected to favor the 16th. For Abell 370 CLU, chronological matching favors the median for the tangential column in 9,488 of 9,614 stable rows. The analogous counts are 39 for radial and 2 for total. The strict one-part-per-billion comparison was added after examining MACS0417. Of 10,346 stable MACS0417 parallel-field rows, 8,065 pass all six controls and 8,064 of those match the median at that tolerance. Zero match the 16th percentile at that tolerance. At like HDU numbers zero pass the six controls there. This test is descriptive and the tolerance measures numerical agreement, not astrophysical precision.

### Rechecking the resolution

The high precision of the MACS0417 parallel-field comparison motivated a finer grid test in the same cluster. The overlap comparison [resolution.csv](resolution.csv) keeps exactly the same positions at both resolutions. It requires the same finite and distinct criteria, a source behind the lens, positive best-fit directions and positive draws in both orderings at **both** resolutions. The 200 mas map covers a smaller footprint. We did not choose a resolution separately for each entry based on its tangential values.

The first cluster motivated a second test. Before using the MACS1423 finer maps, we recorded the following prediction privately, after seeing its 600 mas results. For at least 90% of the eligible **central-field** rows, chronological matching at 200 mas would reproduce the six control percentiles and the tangential median to 1e-9. Fewer than 1% would match the controls and the 16th. Fewer than 1% would jointly match controls and median under either extension-number matching or the coarser chronological reconstruction. We retained the same cuts, interpolation and tolerance. This comparison uses another cluster from the same model author and processing chain.

| Central field | Eligible | 200 mas controls + median | 200 mas controls + 16th | 200 mas by extension, controls + median | 600 mas by date, controls + median |
| --- | ---: | ---: | ---: | ---: | ---: |
| MACS0417 | 10,782 | 10,781 | 0 | 0 | 1 |
| MACS1423 | 9,975 | 9,963 | 0 | 0 | 5 |

In these two central fields the listed lower percentile is closer to the reconstructed median in **all 20,757** eligible rows. In 20,744 it agrees with the median and all six controls within one part per billion. Of those, 15,173 differ from the reconstructed 16th by more than 1% of the reported value. These comparisons use the stored redshifts. Numerical precision tests the reproduction of the released quantities. It says nothing about comparable accuracy for a physical lens.

At 600 mas the strict comparison also works in part of the MACS1423 parallel field, with 7,065 joint matches. It gives none for A370, MACS0416 or MACS1149 on the stable subsets at that precision. The proposed interpretation of `MU_TAN_16` is strongest in the matching subsets. The byte equality and order failures cover the release.

### Changing the redshift precision and allowing negative stretches

This exploratory test began after we examined the one MACS0417 central-field miss. The catalog stores `Z_ML` as a single-precision number and `Z_SPEC` as a double. Rounding source redshifts to single precision before doing the calculation in double precision was a plausible way to test a possible conversion step. We have no evidence about the actual implementation beyond these comparisons.

[grid_check.csv](grid_check.csv) covers **both** central and parallel fields in these two clusters. Use 200 mas wherever all images cover the position and 600 mas elsewhere. Use all complete, distinct-direction entries behind the lens without a sign, quality or agreement cut. Keep the signs of the directional stretches even when they change between draws. Compare the same listed `MU_TAN_16` to the reconstructed p16 and p50 with the same relative tolerance. The `sample=all` rows give these results for DATE ranks.

| Cluster | Redshift | Eligible | Match p50 | Match p16 | Match all six controls and p50 |
| --- | --- | ---: | ---: | ---: | ---: |
| MACS0417 | Stored | 22,552 | 22,540 | 0 | 22,528 |
| MACS0417 | Rounded to binary32 | 22,552 | 22,552 | 0 | 22,540 |
| MACS1423 | Stored | 20,351 | 20,339 | 0 | 20,323 |
| MACS1423 | Rounded to binary32 | 20,351 | 20,351 | 0 | 20,335 |

The rounded reconstruction matches the median in all 42,903 rows, including 180 with changing tangential sign. The 28 rows missing at least one control all have some negative draws. The worst control discrepancy is below 3.5 parts per billion. Matching by extension number gives zero joint matches. The redshift and grid checks are alternative calculations on overlapping data. They cannot demonstrate the cause or establish that this interpretation extends to the other three models.

### Tests independent of the map correspondence

For b > 0, if b(min k + min g) > 0.5 and b(max k + max g) < 1, every possible pairing gives T > 2. This covers even combinations which are physically unrelated. The 10,000 combinations are an envelope around 100 candidate draws. They do not represent 10,000 realizations.

[map_selection.csv](map_selection.csv) gives **all** qualifying clean spectroscopic entries behind the lens with listed T50 below two, including the failures. [map_counts.csv](map_counts.csv) gives totals by group, plus a sensitivity check multiplying the two extreme sums by 0.98 and 1.02 respectively. These scale changes are stress tests, with no probability attached. The median bound and the all-pairs requirement are separate diagnostics.

| 600 mas sample | Listed median below 2 | Every combination above 2 | Also passes the catalog bound | Every combination after ±2% scale test |
| --- | ---: | ---: | ---: | ---: |
| High quality | 1,022 | 287 | 285 | 266 |
| High quality, z ≥ 5 | 184 | 53 | 52 | 50 |

The high-quality subset uses both archives' use flags, the four image flags, high-confidence spectroscopic redshift and positive distinct-direction cuts defined above. The last two columns each restrict the all-pairs column separately. Removing the positivity requirement increases the denominator from 1,022 to 1,080. Exactly the same 287 entries still pass, including the same 53 at z ≥ 5. These are finite-sample counts, with no model-independent estimate of lost targets.

For a finer test, `ranks.py` bounds the jth smallest sum over all bijections. Its minimum uses the j smallest elements of each array, pairing opposite ranks to minimize the largest of those sums. Its maximum uses the n−j+1 largest of each, again paired in reverse order to maximize their minimum. On the all-positive branch the stretch is monotone, so transform both extrema and interpolate adjacent ranks. The resulting percentile interval is conservative because the two adjacent extrema may use different bijections. Running `ranks.py` checks the bounds against 70,944 permutations of small test arrays. These tests of the label assume the supplied samples, redshift and interpolation.

### Worked cases and limitations

[map_examples.csv](map_examples.csv) gives two pairing estimates and the bounds. [sampled_values.csv](sampled_values.csv) preserves original extension numbers and the two separate DATE columns. Use `replay.py` to check the arithmetic. The cases illustrate different issues and were selected after inspecting the data.

* **2125450, A370.** Chosen for its large gap above the p16 ceiling among high-quality z ≥ 5 cases in the two published models. The listed 7.079 exceeds the conservative p16 upper bound of 6.963 and sits within the median envelope. Repeating with nearest-pixel or cubic interpolation (`--order 0` or `--order 3`) retains the discrepancy. The public v1 model constrains this calculation.
* **3113377, MACS0416.** The initial example. Its listed median 1.040 is below every reconstructed combination, but the listed 3.400 falls inside both p16 and p50 envelopes. This example alone cannot identify the meaning of the lower column.
* **1202834, MACS0417.** Lowest source number among the 14 high-quality z ≥ 5 parallel-field entries matching all six controls and p50 within one part per billion while differing from p16 by over 1%. Chronological matching gives p16 ≈ 1.221 and p50 ≈ 1.262. The latter agrees with the reported lower value. A change to the earlier literature redshift changes the last digits.

These checks do not identify the line of code that produced the release. Do not substitute one published column for another or relabel a column on the strength of this reconstruction. Resolving the cause requires the original paired samples or a corrected product from the survey team.

## Data and credit

[CANUCS DR1](https://doi.org/10.17909/18nv-np70) from MAST and [CANFAR](https://www.canfar.net/storage/vault/list/canucs/CANUCS_DR1/catalogs) is credited to [Sarrouh, Asada et al.](https://doi.org/10.3847/1538-4365/ae1611) and the CANUCS team. The observations include JWST GTO 1208, [JWST in Technicolor GO 3362](https://www.stsci.edu/jwst-program-info/program/?program=3362) and contributing HST and spectroscopic programs. The [MAST release](https://archive.stsci.edu/hlsp/canucs) specifies [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The tabulations, pixel interpolations and comparisons here are derived work.

Model credit goes to [Gledhill et al.](https://doi.org/10.3847/1538-4357/ad684a) for A370 and [Rihtaršič et al.](https://doi.org/10.1051/0004-6361/202451117) for MACS0416. The preliminary model descriptions credit Guillaume Desprez for [MACS0417](https://archive.stsci.edu/hlsps/canucs/dr1/macs0417/model/hlsp_canucs_jwst-hst_multi_macs0417-lenstool-readme_multi_v1_model.txt) and [MACS1423](https://archive.stsci.edu/hlsps/canucs/dr1/macs1423/model/hlsp_canucs_jwst-hst_multi_macs1423-lenstool-readme_multi_v1_model.txt), and Gregor Rihtaršič for [MACS1149](https://archive.stsci.edu/hlsps/canucs/dr1/macs1149/model/hlsp_canucs_jwst-hst_multi_macs1149-lenstool-readme_multi_v1_model.txt). See [prior-art.md](prior-art.md) for the search scope and distinctions from past work.
