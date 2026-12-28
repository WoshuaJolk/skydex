# Peyton Survey, Data Release 1

Version 1.3, December 27, 2026. Jason Peyton, ORCID 0009-0000-3123-2144, ogiebo@gmail.com.

The Peyton Survey looks for anomalies, oddities and curiosities in public space data. This release holds 67 finds (Peyton-1 to Peyton-67) and 30 Voyager pictures (Peyton-P1 to Peyton-P30). **Every find is a candidate. No professional astronomer has reviewed any of it yet.** An AI model, Claude Opus 5.6 by Anthropic, ran the search, wrote the programs and drafted the paper. Jason Peyton started the survey and set its goals.

**Others came first for 29 of the 37 stars.** The columns `first_report` and `first_report_link` in `tables/peyton_catalog.csv` say who, when and where. Please cite them, not us, for the discovery of those stars.

## How to cite

- Paper: Peyton, J. 2026, The Peyton Survey: an unseen lens at least as heavy as the Sun, a dusty star with dips since 2001, and other oddities in public space data, alphaXiv, https://www.alphaxiv.org/abs/2612.peyton-survey-unseen-lens-dusty-star-oddities
- Data: Peyton, J. 2026, Peyton Survey, Data Release 1, version 1.3.

## What is in here

| Folder | Holds |
|---|---|
| `paper` | The paper as a PDF |
| `tables` | The lists and measurements described below |
| `lightcurves` | One file per star, Peyton-1 to Peyton-37, with every brightness measurement that was used |
| `figures` | The six figures of the paper |
| `code` | The programs, and a notebook with every cell of the first night's search |

Dates are Julian dates in days, positions are in degrees (J2000, Gaia epoch 2016 for the stars), masses are in solar masses, and angles are in milliarcseconds unless a column says otherwise.

## Tables

**`peyton_catalog.csv`**, 67 rows. `kind`, `object` (Gaia DR4 number or name in NED), position, `magnitude` and its band, `when`, `what` was seen, `seen_by` (telescopes that saw it), `listed_before`, `evidence`, `note`, and who reported it first. `evidence` is `strong` (a telescope other than Gaia saw the event as well, at three standard errors or more, and the height of the rise in its data agrees with the lens model within 10% or two standard errors once the light of neighboring stars is allowed for, or the thing is plain in a picture) or `fair` (clean data from one telescope, or a larger mismatch between two). It is about the event, not about the explanation.

**`peyton_pictures.csv`**, 30 rows. The Voyager pictures: title, what it shows, spacecraft, date and frame number.

**`lens_fits.csv`**, 28 rows. The lens model of each magnified star: date of closest approach, date of greatest light, `u0` (closest approach in Einstein radii), `tE_days` (Einstein time), and the size of the effect of the Earth's motion where it is part of the model (`piE_north`, `piE_east`). `chi2_lens`, `chi2_lens_with_earth_motion`, `chi2_lens_free_heights` and `chi2_gaussian_free_heights` compare the models. The last three columns give the rise in infrared light divided by the rise of the model. For Peyton-15 that comes from single exposures at 4.6 micrometers, for the others from stacked visits at 3.4.

**`lens_masses.csv`**, 7 rows. Einstein radius and mass of the lens, each with the range that holds 68% of the probability, for a dark lens and for one that may shine. `chi2_positions_without_lens` and `chi2_positions_with_lens` say how well Gaia's positions fit. Two masses are tentative. The mass of Peyton-1 has no upper limit and depends on assumptions (Table 3 of the paper).

**`lens_mass_test_events.csv`**, 8 rows. The same method on eight events published by Wyrzykowski et al. (2026, arXiv:2612.04044). The published masses are worked out here from their Einstein radius and parallax. The radius comes out within 15% in six of eight and the mass in four.

**`lens_like_rises_394.csv`**, 394 rows. Every star whose rise looked like lensing in the first quick fit, known events included. `chi2_per_point_lens` and `chi2_per_point_constant` compare a lens with a steady star. `blue_rise_over_model` and `red_rise_over_model` are the test of color. `same_in_all_colors` says whether an event that was on no list passed that test. `known_events` names matches on the first list of known events.

**`telescope_ratios.csv`**. For each lensing candidate that a camera on the ground could measure during its rise: the rise in the light of ASAS-SN or ZTF divided by that of the lens model, with its error and the number of points. Where neighbors shine into the same pixels, the ratio is lower, and `share_of_light` gives the part of the light within 16 arcseconds that belongs to the star, from the Gaia catalog. The infrared ratios are in `lens_fits.csv`. `gain_over_model` and `gain_error` leave the steady light of the neighbors out: they compare the light gained in ASAS-SN, in millijanskys, with what the lens model gives for the star’s own light, worked out from Gaia’s brightness and color. For the three stars without neighbors these formulas miss the light of the quiet star by 1% to 16%, which the errors leave out. For Peyton-17 and 24 it is no test, because the level of their neighbors drifts by more than the star’s rise.

**`peyton2_dips.csv`**, 28 rows. The dips of Peyton-2 since September 2018, as in Table A1 of the paper: date, lost light, telescopes and remarks.

**`peyton2_dips_second_measurement.csv`**, 32 rows. The same dips as another instance of the AI model measured them from the raw data without knowing our numbers, with start, lowest point, depth, the place on the sky from which the light was lost, and a verdict for each. Two low points that it calls doubtful are not in Table A1.

**`infrared_visits.csv`**, 895 rows. Light of the 28 magnified stars, of Peyton-2 and of its red neighbor on each half-yearly visit of WISE from 2010 to 2020, from the unTimely catalog (Meisner et al. 2023). `light` is divided by the median of the quiet visits (for Peyton-2 and its neighbor, of the visits before 2019). `lens_model` is the model at the times of the exposures. `share_of_light` is the part of the light at that spot that belongs to the star.

**`peyton1_positions.csv`**. Gaia DR4's position measurements of Peyton-1, as the archive gives them.

**`gaia_brightenings.csv`, `gaia_dips.csv`**. Stars with one rise or one dip in Gaia's record, before the final cuts.

**`roman_strangest_3000.csv`**. The 1,500 oddest-looking galaxies in each of the two Roman fields. `score` is the distance to the nearest neighbors in the shape numbers of the Zoobot network.

**`voyager_strangest_3000.csv`**. The 3,000 Voyager pictures least like any other, in order. `looked_at` marks the ones that were looked at.

**`gamma_ray_rhythms.csv`**. Best period between 1 and 40 hours for 6,267 variable stars in the error ellipses of unexplained gamma-ray sources.

## Light curves

Each file has the columns `survey`, `band`, `julian_date`, `unit`, `value`, `error` and `camera`. Surveys are Gaia DR4, ZTF, NEOWISE (single exposures), ASAS-SN Sky Patrol V3, ATLAS (Peyton-1 only, from the package of J. J. Kim), OGLE-IV (Peyton-32 only, in the I band, from the archive of Soszyński et al. 2026) and ASAS-3 (Peyton-2 only, divided by the light of 25 neighbors, with the file as downloaded beside it).

Two more files belong to Peyton-2. `Peyton-2 TESS hourly.csv` is its light on the full pictures of the TESS satellite in eight sectors, hour by hour, next to that of two steady neighbors. `Peyton-2 ASAS-SN visits.csv` has one line for each visit of ASAS-SN, divided by the light of neighboring stars; `use` says whether the visit is good.

ASAS-SN's pixels are large, so its light includes that of neighboring stars. Single NEOWISE exposures miss stars fainter than about magnitude 15 at 3.4 micrometers. Use `infrared_visits.csv` for those.

## Programs

Run them from the survey folder. Two settings say where files are: `PEYTON_WORK` is a folder for downloads and results, `PEYTON_SURVEY` the one with the lists. Put your own contact address where a program says CONTACT_EMAIL. The main ones are `gcone.py` and `gbulk.py` (read Gaia DR4), `final3.py` (light of an event), `joint3.py` (light and positions together), `untimely_reader.py` and `utlib.py` (stacked infrared visits), `roman_cut.py`, `roman_embed.py` and `plate.py` (Roman galaxies) and `voyager_embed.py`. The folder `second_check` holds the separate programs that measured Peyton-1 and Peyton-2 again. `peyton2_tess_dips.py` measures the dips of Peyton-2 in the TESS pictures, `asassn_gain.py` works out `gain_over_model`, `second_check/mass_by_telescope.py` shows which telescope moves the mass of the lens of Peyton-1, and `fig2_dusty_star.py` and `fig4_changing_stars.py` draw Figures 2 and 4.

## Where the data come from, and terms

Everything here was made from public archives: the ESA Gaia archive, IRSA (ZTF, NEOWISE, WISE, 2MASS and the unTimely catalog), ASAS-SN, ASAS-3, OGLE, the Mikulski Archive for Space Telescopes (TESS), the Roman archive at the Space Telescope Science Institute, the Ring-Moon Systems Node of the Planetary Data System, and the Fermi Science Support Center. If you use their measurements, please acknowledge them as each asks. The ATLAS measurements of Peyton-1 are from Kim, J. J. 2026, Zenodo, doi:10.5281/zenodo.25308510, under CC BY 4.0.

Our own part, the lists, fits, text, figures and programs, is under the license CC BY 4.0 (see `LICENSE.txt`). Roman pictures: NASA, STScI, Caltech/IPAC. Voyager pictures: NASA/JPL.

## Known limits

- MOA's list of alerts could not be read, and one list from ZTF only in part. More of the finds may be known. SIMBAD answered on December 26, 2026, through its copy at Harvard. Asked within 5 arcseconds of every find, it names nobody who had one of them first and is not credited here.
- Seven of the 28 lensing candidates rest on a single rise and its color, because the data cannot tell a lens from another shape: Peyton-10, 12, 19, 21, 25, 27 and 28.
- The 30 galaxies were chosen by eye. Their descriptions are impressions.

## Changes

- Version 1.3, December 27, 2026, with version 4 of the paper. In `peyton_catalog.csv`, Peyton-10 is called the brightest of the lensing events and no longer the brightest star of the list, Peyton-35 dimmed for about 25 days and not three weeks, the note on Peyton-4 names the infrared visit that does not fit the lens model, that on Peyton-23 says that its result comes from one fit, and Peyton-41 and 53 name the stray light in their pictures. The paper says that OGLE no longer gives a period for Peyton-32. No find, no grade and no measurement changed.
- Version 1.2, December 26, 2026, with version 3 of the paper. Peyton-36 stands in a second list of Yuriy Kochenin, of 5,229 stars, and not in the first one. `telescope_ratios.csv` has two new columns, `gain_over_model` and `gain_error`, which show how the light of neighbors was allowed for in the grades of Peyton-8, 26 and 27. The note on Peyton-29 says that it may be an outburst. The infrared rise of Peyton-2 is no longer called new, because a table of Yuriy Kochenin’s project has it, too. New program: `code/second_check/mass_by_telescope.py`. No find, no grade and no fit changed.
- Version 1.1, December 25, 2026, with version 2 of the paper. Peyton-2: version 1.0 had set aside real low nights of ASAS-SN as bad data and therefore gave the wrong order for 2019, called the years after 2020 quiet and expected the next dip in the middle of January. The dips measured by TESS and ASAS-SN, and another forecast, are in now. Credit for earlier reports that version 1.0 missed: Alan Shortz (Oddsky), Marino Kühne, Yuriy Kochenin, Carson Olafson, two volunteers of Planet Hunters TESS, R. Xu, the OGLE survey, Medford et al. and the project Exploring the Universe. The grades follow one rule: Peyton-15, 17 and 25 are `strong` now, Peyton-16, 23 and 29 `fair`. ASAS-SN also saw Peyton-19. New: light of Peyton-32 from OGLE, the light of Peyton-2 from TESS, and three tables.
