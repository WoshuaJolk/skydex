# TIC 336601627.01 | Technical record

Saurabh Prakash · Independent Researcher · GitHub @lightninGod100

**Classification:** **Likely Planet, NOT statistically validated** (TRICERATOPS FPP = {fpp:.5f} ± {sf:.5f}, NFPP = {nfpp:.3f} without a contrast curve; validation requires FPP < 0.015 and NFPP < 0.001, plus high-resolution imaging to constrain an unresolved bound companion).

## Photometry and independence

The MAST footprint at (50.04404509°, +6.19745410°) returned S4, S31, S70, S71 and S109. The first four are TESS-SPOC search photometry (crowding-corrected for the bright G = {nb_g:.2f} neighbor {near:.1f}″ away, TIC contamination ratio 0.39). No S109 SPOC light curve appeared in the product search on 2026-12-30. For S109 we summed a two-pixel-radius circular aperture at the Gaia target on background-subtracted 13 × 13 TESSCut images, with **no crowding correction** for that neighbor (so S109 is on a slightly diluted scale compared to SPOC; applying the same uncorrected custom aperture to S4, S31, S70, and S71 gives 362, 429, 413, and 296 ppm). The S109 extraction script is not included here; `s109.csv` is the reduced light curve. The joint fit assumes a common apparent depth, so residual crowding can bias the geometry and radius.

Each CSV starts with finite, quality-zero samples. Normalize by a centered 0.6 d rolling median, discard 0.25 d after gaps over 0.3 d and clip asymmetric outliers. Weight by inverse variance using robust scatter inflated when transit-length bins show excess noise. At the hunt-only period {hunt:.9f} d and epoch BTJD {origin:.7f}, compare the {width:.3f} h box with baseline 0.75–2.5 box widths away.

| Sector | Depth ± error (ppm) | Sampled events |
|---|---:|---:|
{sectors}

The last row is the out-of-sample test (all {count} events: {hold} ppm; {raw:.1f}σ stored, {sig:.1f}σ from rounded integers; sector-agreement χ² = {chi:.2f}, p = {prob:.3f}). One discrepant event in S109 — Cycle 1966 at BTJD 4324.90 — measures {hold_out} ppm (5.1σ above the sector mean, shrinking to ~600 ppm in a 3.5–4 px aperture). **Excluding Cycle 1966 leaves {hold_clean} ppm ({sig_clean:.1f}σ across {count_clean} events; sector-agreement χ² = {chi_clean:.2f}, p = {prob_clean:.3f}).** Errors omit baseline uncertainty, systematics and search trials, so these local ratios cannot establish a global false alarm probability. Depth conventions: {depth} ppm is the initial hunt BLS depth, {hunt_all} ppm is the combined fixed-ephemeris box depth across S4–S71, and {td:.0f} ppm is the shape-fit input to TRICERATOPS. Odd/even tests use the hunt epoch as cycle zero ({odd} vs {even} ppm). At exact phase 0.5, the centered six-bin box gives {half} ppm (no local baseline), and the consistent local-baseline box gives {half_base} ppm ({half_base_snr:.1f}σ). The six-bin sliding box excludes 1.5 widths around primary and has peak {peak:.1f}σ at phase {phase:.3f} elsewhere.

## Geometry and timing

TIC v8.2 gives {teff} K, {M:.2f} M☉ and {R:.3f} ± {re:.3f} R☉. The hunt estimate is R★√depth = {size:.2f} R⊕. For all sectors we minimized weighted squared residuals within 0.135 d of predicted centers. We fixed the stellar density through Kepler's law, eccentricity to zero and quadratic limb coefficients to illustrative TESS values (0.4, 0.2). We used circle overlap, a small-planet local intensity approximation and 15 substeps per median cadence. The fit has a free constant per sector.

Radius ratio {k:.5f} ± {ek:.5f}, b = {b:.2f} ± {eb:.2f} (formal; 0.32–0.62 allowing for stellar density uncertainty), first-to-fourth contact {dur:.2f} h, radius **{joint:.2f} ± {joint_err:.2f} R⊕** (**{joint_clean:.2f} R⊕** excluding S109 Cycle 1966) without additional dilution. Formal local errors exclude limb and dilution uncertainty; stellar radius alone contributes ~7%.

BJD TDB = 2457000 + {t0:.7f} + E × {p:.10f}. Forecast errors propagate the full epoch–period covariance (stored in minutes and microdays) assuming linear timing. These are barycentric times, with no visibility filtering or allowance for timing variations.

## Localization and velocities

We use the saved five-sector difference-image reduction. For each usable event subtract the in-transit mean image from the average of the two flanking baselines. Stack with inverse noise weights. Fit a Gaussian point spread function with pointing tied to the direct Gaia scene and transform offsets using the image WCS. Off-phase images estimate scatter with a 1″ floor per axis. Combine positions by inverse variance and inflate variance for excess inter-sector scatter. The per-sector sky offsets in evidence.json are rounded [sector, east, north, east error, north error] in arcseconds. The separate detector offsets in diff use pixels. The orange star marks the target, and the ellipse shows marginal errors on the joint position.

The Gaia DR4 cone (63″ around the footprint query) gives source {source}, G = {g:.2f}, at {ra:.7f}°, {dec:.7f}° (J2017.5). Recentring on the source gives no other catalogued object within 28″. The nearest neighbor is a bright G = {nb_g:.2f} star {near:.1f}″ away (TIC contamination ratio 0.39), which the five-sector difference images rule out as the transit source. This test cannot exclude unresolved light.

Gaia DR3 RUWE {dr3:.2f} and non_single_star = {flag} belong to DR3. DR4 RUWE is {ruwe:.3f}. The DR4 two-body orbit TAP request returned HTTP 503 on GET and no rows on successful POST. Other NSS solutions remain possible. DR4 RV {rv:.2f} ± {erv:.2f} km/s. Across {nv} validity-flagged usable single-epoch velocities, sample scatter is {scatter:.2f} km/s versus median quoted error {med:.2f} km/s. We retain all valid epochs regardless of outlier status. These velocities cannot measure a small planet's mass.

## Statistical classification

[TRICERATOPS criteria](https://arxiv.org/abs/2002.00691) give **Likely Planet, NOT statistically validated**. The saved runs used S31, S70 and S71, the hunt period, {td:.0f} ppm input depth, 3 × 3 pixel apertures, Gaia backgrounds, no contrast curve and a stellar mass input of {mass:.3f} M☉ (the stellar radius reused as mass, distinct from the TIC mass {M:.2f} M☉ used above). These are separate diagnostics from the joint fit. See inputs.B for binned time offsets in days, normalized flux and error. Across {runs} runs of {draw:,} draws each, mean ± sample scatter is FPP {fpp:.5f} ± {sf:.5f}, NFPP {nfpp:.3f} ± {ns:.3f}. A planet on an unresolved secondary accounts for {stp:.5f} probability. Monte Carlo scatter excludes model uncertainty. Obtain high-resolution imaging and repeat with a contrast curve before reassessing validation.

## Prior search · 2026-12-30

Live GitHub Skydex PR/code search returned no matching finding by TIC, Gaia ID or 2MASS prefix (the Gaia ID appears once as a comparison star in another finding's data file). ExoFOP-TESS had no TOI, CTOI, listed planet or submitted file. NASA Exoplanet Archive `ps` and `toi` returned no match. VizieR CfA mirror `B/vsx/vsx` (60″) returned no catalogued variable. Zenodo, OpenAlex and arXiv returned no matching candidate. Automated cross-checks note a NED entry at the target star's own position and a ZTF alert 13″ away consistent with a bright-star artifact. SIMBAD (HTTP 404), DataCite (timeout/503) and ADS full text (HTTP 401) could not be queried. Priority remains provisional.

Data credits include NASA TESS, MAST, the TESS Science Processing Operations Center, ExoFOP, the NASA Exoplanet Archive, ESA Gaia and DPAC. See [MAST TESS](https://archive.stsci.edu/missions-and-data/tess), [Gaia Archive](https://gea.esac.esa.int/archive/) and [ExoFOP](https://exofop.ipac.caltech.edu/tess/target.php?id=336601627).
