# Files

Runs with what is here:
- `check_numbers.py`: recomputes quoted numbers from the tables. Standard library only. The end of this file lists what it cannot recompute.
- `make_figure.py`: draws the figure from the tables.
- `period.py`: finds the 1.7649 h period of the star left over from the second search in `leftover_star_ztf.csv` (ZTF, times corrected to the Sun, flagged points removed; read through the SNAD viewer).

Tables:
- `passing_stars.csv`: the 79 stars that passed a rule. `ha_ew`: H-alpha strength in Å (positive = emission). `paschen_step`: ln(light just short of 8206 Å / light just long of it). `ha_fwhm_km_s`: width from one Gaussian, not corrected for the instrument; empty if the line is below 5 sigma. `hb_fwhm_km_s`: the same for H-beta. `misfit_removed`: see below; the largest value over the star's spectra that passed. `misfit_removed_moving`: the same when the model may be shifted by up to 600 km/s. `class_source`: where the class comes from. `vsx_name`: name in the variable star index VSX for three of the four stars with narrow H-alpha.
- `recovery_models.csv`: how many planted spectra came back, per model and signal-to-noise bin (S/N is per 2 Å pixel). 64 models, each planted once in each of 993 real featureless white dwarf spectra (the 978 with a measurable S/N are counted). `misfit_above_0p548`: recovered plants in which a model removes more of the misfit than in any real star that passed.
- `planted_widths.csv`: H-alpha widths fitted to recovered plants with 3 Å lines, up to 60 per model, by the same fit as in `passing_stars.csv`.
- `planted_moving.csv`: a second, smaller planting of the same 64 models with 3 Å lines and random speeds up to 300 km/s, 50 spectra per model: 30 in the noise of featureless white dwarfs, 20 in random noise as strong as in stars of every kind (S/N above 5). Column names say what is counted; `misfit_removed` is for the best model at the signal's own speed.
- `planted_moved_step.csv`: a rough test, made by `plant_moved.py`, of what happens if the step is not at 8206 Å. In dense gas the last hydrogen lines merge and the step moves to longer wavelengths; the published spectra do not show this. 60 spectra per model, line width (3 and 8 Å) and case; counted at S/N 5 to 20. `published`: the models as they are. `moved`: electron density from the model's central density and temperature (Saha equation), merging after Hummer and Mihalas (1988). `moved_half`: half that electron density. The step then lies at about 8,400 to 8,900 Å. Two of the 64 models have no entry in the authors' density tables and are left out. The central hydrogen density is 1e14 to 1e16 per cubic cm in most models. The direction of the effect is safe, the percentages are not: another agent's version, with a simpler merging law, gave 39 to 77% at the full and half electron density for lines of 3 Å, and 28 to 64% for 8 Å.
- `limits.csv`: the 64 different models brighter than M_G 15 (the authors' list has 66; two pairs are repeated runs with the same result). Limits are per cubic parsec, 95%. `limit_uniform`: even density. `limit_disc300`: density in the middle plane of a disc with a 300 pc scale height, Sun in the middle plane. Both come from the same sum in `volume.py`. `_second` columns come from `volume_second.py`, a separate calculation with other sky cells. Empty: no limit.
- `searched_stars_map.csv`: number of searched stars by colour and absolute magnitude. `searched_stars_sn.csv`: the same stars by signal-to-noise. `spectra.csv`: the two spectra in the figure, in 6 Å bins.

How the tables were made (these need the public data, and run in the order listed): `select_sample.py`, `models.py`, `templates.py`, `score.py` (with `rebin.py`), `plant.py`, `recovery.py`, `volume.py`, `volume_second.py`, `plant_moved.py` (also needs the authors' `NuggetProperties.csv` files).

# Search rule

- Each model (M_G below 18, three line widths) times a cubic polynomial is fitted against a smooth fifth-order polynomial, 3,700 to 9,750 Å. D is the chi-square gained.
- Strict rule: D > 25, H-alpha emission above 3 sigma, light just short of 8206 Å higher by more than 8% and 3 sigma.
- Second rule: D > 25, at least 25 more than for the same model turned upside down, H-alpha and step together above 3 sigma, neither below -2 sigma. It was added after a first planting run and before any star of the sample was scored.
- Misfit removed = D / (chi-square of the smooth fit - number of pixels). This comparison, its form with moving models and the 400 km/s width test were set after we knew which stars had passed and their classes.
- With models at rest, 177 of the 35,638 spectra have D above 25, whatever their lines and step. We refitted the 88 that passed and 56 near misses (D above 25, at least 25 more than for the same model turned upside down, and at least 10% of the misfit removed; 144 spectra) with models shifted by -600 to +600 km/s in steps of 60. The most any model removes is 61.3% in the 79 stars (WDJ175034.37+235141.80, H-alpha 1,003 km/s wide) and 57.3% in the others. Of 2,959 recovered moving test signals, 2,947 exceed 61.3% (and 62%); 3 of the 2,959 would not have been picked for the refit. A model at rest is a poor match for a moving signal with narrow lines, so the comparison at rest is only valid for signals at rest.
- 88 spectra of 79 stars passed. One of the 993 featureless white dwarfs also passed without a planted signal.

# Recovery and line widths

- Recovery differs strongly from model to model, so each limit uses the recovery of its own model against S/N. A first version of the limits used one average curve; for models with weak lines that made limits up to 1.9 times too strong.
- The model at M_G 14.542 (H-alpha 0.7 Å, 6% brighter short of 8206 Å) was never recovered in 993 plants and has no limit.
- The model files give no line widths. Planted lines are 3, 8 or 20 Å wide (about 140, 370 and 910 km/s). Recovery above S/N 5 is 92, 91 and 91%.
- For gas at these temperatures and DESI's resolution we expect under about 250 km/s; plants with 3 Å lines give a median of 158. In seven models the fit gives more than 400 km/s, because carbon and nitrogen lines at 6580 and 6585 Å blend with H-alpha. So width alone does not exclude those models. Width and misfit together do: all 435 recovered 3 Å plants wider than 400 km/s, and all 242 in the moving set, had more of the misfit removed than any real star. In none of the 242 was H-beta wider than 400 km/s.

# Notes on single stars

- SDSS J124325.92+025547.5: H-alpha 161 Å within 15 Å of the line centre, more with the wings; Szkody et al. (2003) list 169 Å, and a ROSAT X-ray detection.
- The other three cataclysmic variables with H-alpha narrower than 400 km/s: MT Com (WDJ125510.56+264226.59) and V0516 Gem (WDJ075540.65+264618.65) are listed as dwarf novae in VSX (MT Com as uncertain); WDJ012008.20+185715.51 is not in VSX. The catalogue gives V0516 Gem its class with a confidence of 0.5 only.
- WDJ035904.39-040910.88: hydrogen white dwarf with narrow H-alpha, [N II] 6585 and [S II] 6718 and 6733 on top. Such lines come from very thin gas, so we read them as a nebula along the line of sight.
- WDJ123159.51+670918.91: class WD+MS in Swan et al.; we see a hot white dwarf with narrow emission lines and no red dwarf. WDJ165837.71+184727.33, the other WD+MS, does show a red dwarf.
- Gaia DR3 589499177798017024: the active galaxy is our own reading, from [O II], H-beta and [O III] at redshift 0.631.

# Independent checks

- Another agent repeated the search without seeing this one: its own line fit (H-alpha narrower than 400 km/s) and its own test for a drop at 8206 Å. No unexplained star was left. The only real drop was in SDSS J124325.92+025547.5. That repeat used a second form of the drop test, added after looking at spectra. Its limit at M_G 10-11, for objects with at least 20% nebular light, is 1.5e-8 per cubic parsec for a uniform density and 4.2e-8 for a 300 pc disc.
- A third agent planted models, drawn by its own code, in random noise as strong as in 1,907 spectra of all types: 89% recovered at S/N 5-8, 94% at 8-12, 97% at 12-20.
- A last check on 27 December 2026 scored all 35,638 spectra again with separately written code: the same 88 spectra and 79 stars passed. A Monte Carlo calculation of the limits, with the recovery table given here, gives 0.70 to 1.17 times the values in `limits.csv` for the even density and 0.57 to 1.14 times for the disc.

# The star left over from the second search: Gaia DR4 3722151325959203456

- Second search: 3,500 to 9,000 K, [Fe/H] above -1, more than 2.5 mag fainter than dwarfs of the same spectral temperature. 862 stars; 403 with Gaia DR4 parallaxes; 80 whose spectrum is as bright as Gaia says; 18 with the right colour; 6 without a neighbour's light. Of the 6: 2 bad parallaxes, 2 cool hydrogen white dwarfs, 1 white dwarf + red dwarf, and this star.
- Gaia DR4: G 16.99, BP-RP 0.67, parallax 0.970 +- 0.050 mas, RUWE 1.04.
- Period: 13.5984 per day in ZTF g, r and i. Gaia DR4 G photometry prefers the same value over its one-day neighbours. Two analyses give a half-range of 0.012 and 0.015 mag in g, 0.010 and 0.011 in r, 0.009 and 0.012 in i.
- Slow drift: monthly medians span 0.18 mag in g, 0.14 in r, 0.10 in i. By yearly medians it was 0.06 to 0.09 mag fainter in g in 2021-2024 than in 2018-2019. ZTF issued alerts for it (ZTF21aavpixt, 43 detections in ALeRCE, 2021 to 2025).
- H-alpha is in absorption: 2.4 Å against 3.7 to 5.9 Å in 25 DESI stars within 200 K (2.7 against 4.0 to 5.9 Å in a second measurement). Subtracting their average leaves 1.8 Å of emission, against at most 0.5 Å in any of the 25.
- Gaia DR4 has a row for it in vari_summary and a class (SOLARLIKE, probability 0.90) in vari_classifier_result, none in vari_short_timescale or vari_rotation_modulation. It is not in VSX or in the ZTF periodic variables of Chen et al. (2020).
- A thick nugget is not excluded: the published grid has a model at 6,605 K and M_G 7.6, close to this star's 6,600 K and 6.9.

# Quoted numbers that `check_numbers.py` does not recompute

The 35,638 spectra, the 250 km/s, the 10 Å of the models brighter than M_G 12 (from `models.py`), the results of the two other agents, the counts of the second search, the refit of the 144 spectra with moving models, everything on the left-over star except its period and half-range (`period.py`), and what the cited papers and catalogues say.
