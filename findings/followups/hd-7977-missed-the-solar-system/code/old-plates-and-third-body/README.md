# HD 7977 on old plates, and a hidden third body

Follow-up to `hd-7977-missed-the-solar-system`. The scripts use `reproduce.py`, `image_model.py` and the tables of that entry. They need numpy and scipy.

```
python3 old_positions.py        # where the star stood on old plates and in catalogues, seconds
python3 fit.py                  # orbit and closest pass, with and without Gaia's images, about 10 minutes on 4 cores
python3 third_body.py           # what a hidden third body could still do, about 3 minutes
python3 known_pairs.py          # test of the image model on 14 known pairs, seconds
```

| File | What it is |
|---|---|
| `preregistration.md` | The six tests and their pass marks, written before the runs, with what had been seen already |
| `old_positions.py` | Downloads, measures and tests the old positions |
| `hamburg_offsets.csv`, `catalogue_offsets.csv` | The star and every comparison star, relative to their own Gaia DR3 lines |
| `old_positions.csv`, `old_position_years.csv` | The offsets that enter the fits, with the years behind each mean |
| `fit.py`, `fit_output.txt`, `fit_results.json` | Fits C and D and their variants |
| `closest_pass_samples.csv` | 1,500 draws of the closest pass from three fits |
| `third_body.py`, `third_body_output.txt`, `third_body_results.json`, `third_body_grid.csv` | Test F, and the misfit that each old source adds |
| `known_pairs.py`, `known_pairs.csv` | Test E |

## Choices that matter

- **Plates.** APPLAUSE DR4 detections, recalibrated with our own local solution per scan from Gaia DR3 stars. All settings were frozen on 111 comparison stars before HD 7977 was measured. The error is the scatter of those stars.
- **AG plates.** They are the plates behind the AGK2 and AGK3 catalogues, so those two catalogues are not used again.
- **Error margin.** Every new old-position error is raised by 20% in the fits, because the settings and the errors come from the same comparison stars. The Harvard and Tycho-2 errors are those of the parent entry.
- **Shared errors.** For the 26 stars measured on both the Harvard and the Hamburg Schmidt plates, the errors in east go together (rank correlation 0.48). The two are not fully independent.
- **1985 plates.** Two later Hamburg plates had been seen before the test was written. They are reported apart from the test and enter the fits.
- **Image errors.** Raised by 30%, because one of three newly added known pairs moves too fast in the image model (3.9 sigma). That is the rule written down beforehand.
- **Third body.** Assumed before the test: one system in four like this has an ordinary third star, one in 20 a white dwarf, one in 200 a neutron star. Periods follow Raghavan et al. (2010). A body on a wide orbit (beyond roughly 150 au) is only weakly limited by the data. It would seldom move the pair enough to matter.
- **Blind recalculation.** A second program, written from the data tables alone without sight of our result, gave 2.7 parsecs (95% 2.0 to 3.5) without the images, for straight paths through space. With a simple Galaxy it gave 2.9 (2.2 to 3.7). That code is not included.
