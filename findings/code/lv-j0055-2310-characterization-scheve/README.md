# LV J0055-2310: code bundle

Characterization of a known dwarf galaxy from public HST/ACS data (GO-15922). Not a discovery. Nothing here was submitted or sent to anyone.

## Re-make the CMD, luminosity function and TRGB fit

```
uv run --with numpy --with scipy --with matplotlib python -I -X utf8 analyze.py
```

Reads `catalog_chip2_galaxy_chip.csv`, `catalog_chip1_field_chip.csv`, `region_raw.json`, `ridge.json`, `artificial_stars_summary.json`, `trgb_fit_result.json`, `trgb_bootstrap_m0.csv`. Writes `reproduced_fit.json` and `reproduced_cmd_lf_fit.png`. It takes about 30 s. Run on 2026-12-29 it printed: 479 stars in the fit range, m_TRGB = 23.790 (shipped 23.790), (F606W-F814W)_0 = 1.054, M_TRGB = -4.095, mu0 = 27.861 (shipped 27.861). The bootstrap values shipped in `trgb_bootstrap_m0.csv` give a median of 23.809 and a 68% range of 23.741-23.870; `--boot N` re-runs N bootstrap fits. The catalogues keep DOLPHOT's native three-decimal precision.

## What cannot be re-made from this folder

DOLPHOT photometry, artificial-star injection and the Legacy Surveys / GALEX / HIPASS measurements need the HST flc frames (MAST, GO-15922, je0y14010 and je0y14020) and the survey cutouts. The tables here are their outputs. The M_V, population, structure, HI and environment numbers are shipped as the JSON/text outputs of those steps (`populations_p2.json`, `structure_p2.json`, `hi_environment_p3.json`, `derived_with_adopted_MV.json`, `MV_*_output.txt`); `analyze.py` does not recompute them.

## Files

- `catalog_chip2_galaxy_chip.csv`, `catalog_chip1_field_chip.csv`: cut DOLPHOT photometry (columns described in the first line).
- `cmd_plot.csv`: the CMD points drawn in the Skydex viewer (galaxy region a < 60" and control field).
- `artificial_stars_summary.json`, `trgb_fit_result.json`, `trgb_bootstrap_m0.csv`, `region_raw.json`, `ridge.json`, `plume_stars.csv`: inputs and outputs of the TRGB step.
- `fig1`-`fig7`, `fig_env`: the figures (each < 500 KB).
- `figure_text_overlap_check.txt`: programmatic text-overlap check of the figure scripts (see below).
- `fig_mask_star_masked.jpg`: the adopted by-eye mask plus the masked Gaia foreground star (JPEG, 800 px wide, to fit the 150 KB limit). `MV_by_eye_star_masked_output.txt`: the adopted M_V run and its variants. `MV_by_eye_mask_no_star_mask_output.txt`: the previous run without the star mask (superseded). `gaia_star_and_red2_checks.txt`, `gaia_dr3_cone_70arcsec.tsv`: the evidence for the star and the second red source.

## Post-hoc choices (disclosed)

- The adopted M_V (-10.82 +/- 0.16) uses a by-eye mask that was chosen after the automatic mask (-10.65) was found to remove 54% of the dwarf's own g-band flux. The component list was fixed before the final run. Both values and the full variant spread (-10.56 to -10.91) are reported. The gap to the literature -10.12 stays unresolved.
- Post-hoc fix (found by a reviewer looking at the mask figure): the by-eye mask left a red Gaia DR3 foreground star (G 20.25, BP-RP 2.00, proper motion 5.3 mas/yr, 15.5 arcsec from the centre) unmasked inside 1 R_e. It is now masked with a 3.0 arcsec radius, a radius fixed in the plan before the rerun (2 and 4 arcsec give the same result). The adopted M_V does not change (-10.820 before and after; all variants move by <= 0.02 mag), because the clipped profile fit was already insensitive to the star. The curve of growth inside 1 R_e is 0.04 mag fainter. The blue Gaia source 7.4 arcsec out (proper motion consistent with zero) is kept as the dwarf's young knot. A second red compact source (about 7.4 arcsec W, 5.0 arcsec N of the centre; HST F814W ~20.9, F606W-F814W ~2.45 from aperture photometry) is NOT masked: it is not in the cut DOLPHOT catalogue, has no Gaia entry, and its colour and magnitude fit either a young red supergiant/AGB star of the dwarf or a foreground M dwarf, so its membership is undecided (masking it changes M_V by < 0.001 mag).
- The stellar mass, L_V and M_HI/M* in `derived_with_adopted_MV.json` were recomputed with the adopted photometry; the earlier values are in the same file under `previous_phase3`.
- Fake-star colour was set to 1.00 (not 1.20) from the raw CMD before the TRGB measurement (plan section 9; a test-design change, disclosed in the plan).

## Figure checks (what was and was not verified)

- Programmatic check (`figure_text_overlap_check.txt`): no overlapping text pairs and no text outside the canvas in fig1, fig2, fig3, fig5, fig6, fig7 and fig_env. It compares text with text only, not text with data, and it is not a visual check. fig4 was not covered.
- By eye: the image tool returned only a "loaded" notice, with no description, for almost every figure. The one exception is a zoomed crop of the left panel of fig5, which I could read: its "TRGB" label, plume/AGB labels and "RGB window: 479 stars" box are clear of the isochrones.
- `fig_mask_star_masked.jpg` was viewed after the rerun (the JPEG in this folder): a yellow circle sits on the red Gaia star, the blue knot and the second red source are outside any yellow contour, and the labels are readable; the red2 label overlaps a cyan ellipse line (not another label). The HST stamps of the star and the second red source (not shipped) were viewed: both are compact, isolated point-like sources.
- No visual verdict is available for fig1, fig2, fig3, fig4, fig6, fig7 and fig_env. Their labels were repositioned in code, but a person should look at them before submission. The fig5 copy in this folder is a 256-colour palette version of the original, made to fit the 150 KB limit; it was not viewed.

## Data acknowledgement

Based on observations made with the NASA/ESA Hubble Space Telescope, obtained from the Mikulski Archive for Space Telescopes (MAST) at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS 5-26555 (program GO-15922, PI R. B. Tully). Also: the Legacy Surveys (DR10), GALEX, and the HIPASS catalogue of Westmeier et al. (2017).
