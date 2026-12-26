# Reproducing the NGC 752 velocity comparison

Run `python3 replay.py --results new.csv --figure new.webp` in this directory.
The calculation runs offline. The attached `summary.csv` uses the same seeds.
Tested on Python 3.12 with NumPy 2.5.5, pandas 3.1.2, Astropy 8.0.3, SciPy 1.18.0,
Numba 0.68.1 and Matplotlib 3.11.2. The last library is only needed for the image.

## Independent inputs

The six targets and comparison times come from the parent
[table](https://github.com/macrogrants/skydex/blob/main/findings/code/gaia-dr4-9d-chemodynamical-cluster-traceback/escaped_9d_siblings.csv)
by @SinatrasC with Paradigma Discovery Well. No parent orbit or chemistry score
enters the fit. Positions, proper motions, parallaxes, uncertainties, correlations
and radial velocities come from the public ESA Gaia Archive on 2026-12-26.
The primary inputs are DR4 at epoch J2017.5. Comparison positions and velocities
are DR3 at J2016.0. Equal IDs for the six stars passed a position check within
0.5 mas after propagation. Gaia uses cos(dec) for both pmra and the RA error
coordinate. The script applies this convention when drawing angles.

The two input CSVs are numerical selections joined across sources.

1. Save the parent table as `escaped_9d_siblings.csv` in a working directory.
2. Obtain [Hunt & Reffert 2024](https://doi.org/10.1051/0004-6361/202348662)
   from VizieR using the exports below. Keep the native TSV, including header
   comments, field names, units and the separator row.
3. Run `python3 build_inputs.py INPUT_DIR OUTPUT_DIR` on the working directory.
   Use the two emitted ADQL queries at [ESA TAP](https://gea.esac.esa.int/tap-server/tap)
   in asynchronous mode. Save the CSV exports as `gaia3.csv` and `gaia4.csv` in INPUT_DIR.
   The original requests were split between target IDs and cluster IDs. Combining
   them as here avoids extraneous round trips. Preserve 64-bit integer IDs.
4. Run the same command again to build `targets.csv` and `cores.csv` in OUTPUT_DIR.
   Replay uses the files next to the script. The J2016.0 comparison RV in the core
   table is a projection on a fixed sightline, in km/s.


The [VizieR IDIA mirror](https://vizier.idia.ac.za/viz-bin/asu-tsv) supplied these
exports using `-out.all`, `-out.max=30000` and exactly one equality filter per request.
The last three exports are only used for the optional earlier-work check.

| File | -source | Selection |
| --- | --- | --- |
| 686_NGC_752.tsv | J/A+A/686/A42/members | Name=NGC_752 |
| 686_Melotte_25.tsv | J/A+A/686/A42/members | Name=Melotte_25 |
| 691_NGC_752.tsv | J/A+A/691/A28/members | Cluster=NGC_752 |
| 691_Melotte_25.tsv | J/A+A/691/A28/members | Cluster=Melotte_25 |
| 694_Melotte_25.tsv | J/A+A/694/A258/members | Cluster=Melotte_25 |

## Selecting reference stars

Hunt & Reffert's `inrt=1` selects 196 and 386 stars inside the estimated tidal
radii of NGC 752 and the Hyades. Of these, respectively 194 and 369 have the
same DR4 identifier. Require DR3 position propagated to DR4 to agree within
100 mas, RUWE below 1.25, positive parallax, non-null tentative bias, at
least five RV transits, renormalised RV goodness of fit below 4 and all of
`unreliable_astrometry`, `rv_assumed_sb2`, and `has_systemic_rv` explicitly false.
For the attached core input require RV error below 1 km/s. This leaves 51
and 105 rows. For the principal analysis require RV error below 0.6 km/s,
then speed less than 2 km/s relative to the component-wise median core
velocity, with tentative bias subtracted. This one pass removes 3 of 28 and
0 of 94. The surviving IDs are fixed across parallax treatments. Giants
are the subset with DR4 gaia_source logg below 3.3 and BP−RP above 0.9.

The projected velocity is the dot product of each heliocentric Cartesian
velocity with the unit vector toward the Hunt & Reffert NGC 752 centre
(29.16006570°, +37.79271833°). It includes perspective effects. A velocity
swap replaces that one component in each draw. The reverse swap is a check.
The optional weighted swap uses weights 1/(RV_error² + 0.4²), in (km/s)⁻².
This dispersion floor illustrates sensitivity to weighting. No empirical
convective or gravitational shift correction is assumed.

## Dynamics and uncertainty

The reference point is the Cartesian mean position and velocity of each core
sample, bootstrapped over whole stars with replacement. This propagates sample
scatter, including random measurement scatter, without adding each member's
errors a second time. Cluster and target are drawn independently. Each target
gets a correlated Gaussian draw of all five Gaia astrometric coordinates and
an independent Gaussian RV. In the paired comparison the same target draws
and member indices are reused across raw and bias-subtracted runs. Both the
target and every reference star use the selected parallax treatment before
conversion to distance and velocity. See [ESA DR4 gaia_source](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html)
for the subtraction convention. The correction is tentative.

The force law implements the mass profile of [Gala MilkyWayPotential v1](https://gala.adrian.pw/en/latest/_modules/gala/potential/potential/builtin/special.html),
with a Miyamoto–Nagai disk, two Hernquist components and a spherical NFW halo.
In this implementation the circular speed at 8.178 kpc is 231.4 km/s.
We varied the NFW mass alone by ±12% as a sensitivity test. The frame is
Astropy Galactocentric with Sun–centre distance 8.178 kpc, Sun height 20.8 pc
and solar velocity (12.9, 245.6, 7.78) km/s. Leapfrog steps cover 300 Myr at
0.25 Myr spacing. The nominal solutions also run at 0.0625 Myr and with
SciPy DOP853, using the same acceleration. The primary grid differs from
DOP853 by less than 0.003 pc for HD 278427 in all four configurations.
That checks integration error only. No bar, spiral structure, mutual cluster
gravity, stellar encounters, binary modelling or spatially correlated Gaia
systematic uncertainties enter these runs.

## Reading summary.csv

Each row uses 8,192 draws. The giant and mixed tests use seed 17752. The
`six_rows` run uses fresh draws (seed 752), mixed reference stars and
bias-subtracted parallaxes for all six entries in the parent table.
The two additional entries in the CSV are comparison stars, outside the
parent's four headline candidates. The forward integrations use the very same
states. The isotropic control draws a uniform direction at each observed
relative speed and position. It quantifies a geometric coincidence rate
without modelling Galactic field selection or chemical tagging.

- d16/d50/d84 and v16/v50/v84 give closest-distance (pc) and corresponding
  relative-speed (km/s) percentiles. at16/at50/at84 give lookback times in
  Myr, with future epochs negative. Multiple passages can make times multimodal.
- p25, p10 and p5 give fractions passing within 25, 10 and 5 pc. p25time
  and p10time restrict the search to ±10 Myr around the published time,
  mirrored in the forward control. d25_v2 and p10_v2 also require relative
  speed below 2 km/s at closest approach. p_edge counts endpoint minima.
- The greatest possible binomial Monte Carlo standard error for 8,192
  draws is 0.56 percentage point. Modelling choices dominate this.

## Earlier-work check

Run `python3 position_check.py boffin.pdf INPUT_DIR` with qpdf installed.
Use [Boffin et al. 2022, arXiv v2](https://arxiv.org/pdf/2205.11949v2)
(SHA-256 3b9ae42d05c814ce66e75e4c31540b605e73b0dcfffc483b2b6c916e7096e40d).
It reads blue point translations from the sky panels in Figs. 3 and 4 and
calibrates using the tick coordinates. As a check, 438 and 307 positions
from the Hunt & Reffert sample are within 0.00001° in the RA/Dec plane.
The script computes true angular separations for the two targets. The
preprint describes 1,041 stars for the alternative selection, but only
999 plotted blue points were recovered in Fig. 4. A missing point is
therefore evidence only about plotted samples. See also
[Kos 2024](https://doi.org/10.1051/0004-6361/202449828) and
[Risbud et al. 2025](https://doi.org/10.1051/0004-6361/202453302).

Data credit goes to ESA's [Gaia mission](https://www.cosmos.esa.int/gaia)
and the Gaia Data Processing and Analysis Consortium, supported by national
institutions participating in the Gaia Multilateral Agreement. This work
used the VizieR catalogue service, CDS Strasbourg, via its IDIA mirror.


## Matched-giant chemical test

The orbital analysis defines the reference giants independently of abundances.
Run `python3 chemistry.py` for just the chemical results. The full replay also
prints these results. For an independent rebuild, run `python3 chemistry.py --query`
and submit the printed ADQL to ESA Gaia DR4 TAP. Save the CSV as `field.csv` in
the directory with `686_NGC_752.tsv`. Run `python3 chemistry.py --build INPUT_DIR new.csv`.
The query lists only the necessary fields. The original export included
additional unused quality and abundance columns.

The source ID range selects a swath of sky containing HD 278427 and NGC 752.
It is a convenience sample with no claim to be representative of all northern
stars. Of 7,457 rows in the archive window, 7,375 pass the additional Gaia
quality cuts in `build`. Requiring complete calibrated **and** uncalibrated
measurements leaves 6,450. This avoids a [known issue with calibrated-only
values](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrophysical_parameters/ssec_dm_ap_chem.html).
Exclude the target, Hunt & Reffert NGC 752 IDs and stars closer than 50 pc to
the 14-giant centre, leaving 6,404 comparison stars. Match within 125 K in
calibrated effective temperature, 0.20 dex in calibrated log g, 1.2 mag in G
and 0.8 mas in observed parallax. There are 872 controls. In `chemistry.csv`,
`dist` and `dv` are the current Cartesian separation (pc) and relative speed
(km/s) with the tentative parallax correction applied. These are the only
two columns in physical space here computed using corrected parallaxes.

Use calibrated [M/H], [α/Fe] and [Mg/Fe] for the search coordinates, then
[Fe/M], [Si/Fe], [Ca/Fe] and [Ti/Fe] for the four reserved coordinates. The
target's [M/H] and [α/Fe] in the parent table match the calibrated columns
in [Gaia ap_rvs](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrophysical_parameters/ssec_dm_ap_rvs.html).
The parent's exact core IDs, weighting and chemical distance are unavailable.
The statistic here answers how distinctive the observed match is under an
independent empirical measure. It does not reconstruct the parent's χ².

Compute the mean and sample covariance from 14 giants. To reduce sampling noise
in the off-diagonal terms, halve those terms and keep the diagonal unchanged.
The squared Mahalanobis distance is the quadratic form of the residual with
the inverse of this matrix. Use the corresponding principal submatrix for
any subset of abundances. Rank the target by how many controls have equal or
smaller distances. The printed columns describe the search, reserved and full
vectors. The conditional score is the full squared distance minus the search
squared distance. This measures what the reserved coordinates add after linear
prediction from the search coordinates, allowing for covariance. For the 175
controls with the smallest search distances, 113 score as close as the target
on this residual. Omitting each reference giant in turn gives 102–126. Of 14
giants evaluated one at a time against the other 13, 11 score at least as
close on the residual. The target is compatible with the measured scatter.

The residual rank depends strongly on two titanium lines. The cluster sample
SD of 0.032 dex in [Ti/Fe] is smaller than the target's half-width of 0.053 dex
between the reported 16th and 84th percentiles. Using that half-width as a
common floor on the Ti standard deviation gives 30 of 872 as close in all
seven coordinates and 76 of 175 in the residual test. The Ti endpoint runs
only vary the target's Ti and keep all other coordinates fixed. They show
sensitivity to one measurement and do not propagate a joint uncertainty.
Dropping Ti retrospectively gives zero of 872 as close on the remaining six
coordinates with the regularised covariance, but 34 with the full sample
covariance. The code shows the other omissions for comparison. Each giant and
the target use only one Mg line, and none has the best Mg upper-limit flag.
Dropping Mg leaves the [M/H] and [α/Fe] pair unusually close (2 of 872).

These ranks describe selected spectra. They do not estimate a survey-wide
false-positive rate. The limited field, temperature and magnitude cuts,
spectral correlations and unequal abundance errors matter. Nearby controls
might include real escapees. The test does not repeat the parent's action
selection, and the reserved lines were already considered by the parent.
Independent high-resolution Ti measurements for the star and giants would
address the dominant sensitivity directly.
