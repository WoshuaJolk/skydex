# HR 8077 and HR 9107: code and small tables

Made by AI agents (Claude) working for Haden Wasserbaech. All data are public. The raw files are not attached.

Run `uv run --with numpy python check.py`: it recomputes the main numbers from the tables here.

| File | What it is |
|---|---|
| `check.py` | Place and brightness of both companions in the maps, masses for both stars, chance of an unrelated star, eclipse depths, eclipse-time test, length of the 2.092-day eclipse cycle in 2022 and 2024, length of eclipse expected for two stars of 0.58 Suns |
| `map_hr8077.csv`, `map_hr9107.csv` | Speckle maps at 832 nm: light of a second star as a fraction of the bright one, per camera pixel (9.82 and 10.45 mas). Symmetric by construction |
| `eclipses.csv` | TESS 2-minute light of HR 8077 within 3 hours of 38 eclipses |
| `eclipse_times.csv` | Middle of each eclipse (BTJD = BJD - 2457000), error in days. The measuring error is about 9 seconds; 16 seconds were added (18 in all) so that the scatter fits the errors. The good chi-square is therefore built in and is no support for the result |
| `eclipse_times_2.csv` | The same, measured with separate code (39 eclipses; measuring error only) |
| `check2_results.txt` | Printed results of the later tests |
| `check2_reduce.py`, `check2_speckle.py` | Later tests from the raw frames: steadiness with time, sharpness and comparison stars, direction of the zenith, 562 nm with the place left free, planted companions |
| `check2_scale.py`, `gaia_pairs.csv` | Camera scale and north, measured again, and the Gaia DR4 pairs used |
| `check2_eclipses.py` | Eclipse times and timing test, separate code |
| `make_figure.py` | Draws the figure from these tables |
| `spk_ps.py` | Raw Gemini speckle file to mean power spectrum and directed cross spectrum |
| `bin.py`, `fast.py`, `side_fn.py`, `gen.py` | Fringe fit, map, planted companions, side of the companion |
| `zcal.py`, `affine.py` | Camera scale and north from pairs of stars in Gaia |
| `eclipse_timing.py` | Eclipse times from the TESS light-curve files |

Gemini files (Canadian Astronomy Data Centre): HR 9107 N20251212A0034, 0035; HR 8077 S20210921Z0470, 0471 (r = 832 nm, b = 562 nm).
Comparison stars: N20251212A 0008, 0016, 0020, 0049, 0078, 0086, 0090, 0135, 0188; S20210921Z 0451, 0458, 0479, 0501, 0511, 0517, 0521, 0529.
TESS: TIC 408294141, sectors 55 and 82; TIC 372131402, sectors 17, 57 and 84.

## Four separate analyses

The speckle frames were reduced four times with separate code: by the first team, by a second agent asked to break the result (4 and 3 comparison stars, own reduction of the raw frames), by a third that was not told what had been found, and by a fourth before posting (7 and 5 comparison stars, tests for artefacts, `check2_*`).

| | first | second | blind | fourth |
|---|---|---|---|---|
| HR 8077 separation (mas) | 121.4 +- 0.9 | 121.5 (121.2 to 122.0) | 121.5 +- 1.0 | 121.2 to 121.9 |
| HR 8077 position angle (deg) | 286.9 +- 0.5 | 287.0 (286.7 to 287.0) | 287.2 +- 0.5 | 286.8 to 287.1 |
| HR 8077 fainter by, 832 nm (mag) | 3.88 | 3.97 (3.93 to 4.03) | 3.9 +- 0.1 | 3.87 to 3.99 |
| HR 8077 side of the star | 0.0044 against 0.0005 | 0.026 against 0.003 | 1.55 +- 0.29 and 1.03 +- 0.31 (1 = this side) | not decided by its method |
| HR 9107 separation (mas) | 86.4 +- 1.3 | 86.3 (85.6 to 87.1) | 87.3 +- 1.5 | 84.8 to 87.3 |
| HR 9107 position angle (deg) | 128.2 +- 0.8 | 128.5 (127.2 to 128.7) | 128 +- 1 | 127.8 to 128.9 |
| HR 9107 fainter by, 832 nm (mag) | 3.45 to 3.80 | 3.68 (3.52 to 3.87) | 3.45 +- 0.15 | 3.47 to 3.80 |
| HR 9107 side of the star | 0.0086 against 0.0014 to 0.0018 | 0.030 against 0.015, up to 0.038 at other angles: not confirmed | 0.96 +- 0.14 and 0.96 +- 0.12 (1 = this side) | 0.013 and 0.017 +- 0.007: weak, 2 sigma in each file |

Side: the signal on the predicted side against the scatter at other angles; each analysis has its own scale. The second analysis gives the spread over two fits and the single files in brackets. It used the first team's image scale for HR 8077 and its own for HR 9107. Planted companions came back 30 times out of 30 per camera, on the right side 29 times (blind analysis), and 84 times out of 84 (HR 9107) and 60 out of 60 (HR 8077) in the fourth, which tested the place but not the side.

Predictions written down before the frames were downloaded: HR 9107 83.2 +- 1.5 mas at 128.3 +- 0.5 deg; HR 8077 117.9 +- 3.2 mas at 287.2 +- 1.0 deg.

## Tests against artefacts (fourth analysis)

- Steadiness: in five time blocks per file, four classes of image sharpness, with one comparison star at a time and in 12 other frequency ranges, HR 9107's companion stays within 84 to 88 mas and 3.36 to 3.91 mag, HR 8077's within 120 to 123 mas and 3.85 to 4.07 mag.
- The same place in the comparison stars: at most 0.004 of the star's light, against 0.034 to 0.041 for HR 9107 and 0.026 for HR 8077. One comparison star, HR 296, has a leftover of 0.019 at 64 mas, at nearly the same angle as HR 9107's companion, but nothing at the companion's distance (-0.004). In the companions' own files, other angles at that distance reach at most 0.0075.
- Zenith: HR 9107's companion lies 4.7 deg from the line to the zenith, HR 8077's 85 deg. The air spreads the light inside the filter by about 12 and 27 mas only. The comparison stars show nothing at the same angle to their own zenith line, and both companions stay when the smear is fitted freely (85 to 86 and 121 to 122 mas).
- 562 nm: HR 9107's companion is the strongest point with the place left free (78 to 84 mas in single files, 82 to 84 together, 4.7 to 4.9 mag). With other fit settings (number of slow terms, choice of comparison stars, frequency range) it stays the strongest point beyond about 70 mas in nearly all cases, but leftovers at 44 to 60 mas are often as strong or stronger, and the brightness runs from 4.0 to 5.1 mag. Nothing stands at 0.675 of the distance, where a speckle artefact would move.

## Things to know

- The velocity orbit of HR 8077 used here is that of Griffin (2011) as listed in the SB9 catalogue (Pourbaix et al. 2004); we could not open the paper itself.
- The image scale in the Gemini North file header (9.6 mas per pixel) is too small for the red camera. With it the companion of HR 9107 first came out at 79 mas. The scale was then measured from pairs of stars in Gaia (10.45 mas per pixel), after the companion had been seen, which gives 86 to 87 mas. The scale of Gemini South was measured the same way (9.82).
- For HR 9107 one of five pairs used for the image scale was dropped after its result was seen (its brighter star is itself a poor Gaia fit). Keeping it changes 86.4 to 87.2 mas.
- HR 9107's map has leftovers inside about 50 mas from the star. In some settings they are as strong as the companion or stronger, at another angle. The companion is the strongest point beyond 73 mas (7 pixels).
- HR 9107 at 562 nm: 4.4 to 4.85 mag fainter, with the place held at the one found at 832 nm (first and second analysis; not measured blind; for the place left free see above). HR 8077 at 562 nm: not usable.
- HR 9107 mass: from the separation alone it is 1.14 to 1.29 Suns, depending on the velocity orbit and the separation used; with the star's mass from its spectrum (0.99 or 1.03 Suns) it is 1.10 to 1.19. The page gives 1.1 to 1.3.
- X-rays: the earlier Skydex entry on HR 9107 found no ROSAT source. The second ROSAT catalogue has one, 2RXS J000453.2+343931, with 0.656 +- 0.049 counts per second; HR 8077 is 2RXS J210527.1+055731, with 0.323 +- 0.027.
- A lone white dwarf of 1.15 Suns would be about 9 mag fainter than either star at 30,000 K, about 8 at 60,000 K and still more than 7 at 100,000 K (black bodies, `check.py`).
- The first team's TESS scripts removed outliers and with them the eclipses of HR 8077. The blind analysis found them.
- The eclipse-time test was planned in writing, but after rough periods for both sectors had been seen, so it is not fully independent of them. The orbit it uses has no free parameters. Separate code gave s = 0.72 to 0.90 +- 0.20 to 0.24 over 12 choices of light curve, window and baseline (1 = the pair is the companion, 0 = unrelated, -0.86 = around the bright star), 3.2 to 4.4 sigma from 0; a bootstrap gives 0.77 (0.57 to 0.99).
- The orbit size in Gaia allows HR 8077's companion a light share of 0.007 +- 0.008, against about 0.018 expected: 1.4 sigma low. The Gaia DR4 light curve of HR 8077 (78 points) has too few points inside the eclipses to test them.
- `zcal.py` and `affine.py` need a table of Gaia DR4 positions and motions of the pairs (`gaia_pairs/`, not attached; the Gaia numbers are in the scripts). `check2_scale.py` runs with the attached `gaia_pairs.csv`; it gives 9.823 (three pairs) and 10.465 mas per pixel (two pairs).
