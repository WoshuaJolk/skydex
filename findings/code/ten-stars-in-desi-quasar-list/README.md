# Ten stars in DESI's list of quasars: tables and program

`python3 recount.py` counts the numbers of the entry again (plain Python 3, nothing to install). `python3 recount.py RA DEC` tells whether one of the 69 moving places lies within 5 arcseconds of a place in degrees. `python3 recount.py NUMBER` looks up a DESI target number or a Gaia DR4 number, and `python3 recount.py "RZ Leo"` one of the ten by name.

DESI's and Gaia's numbers have up to 19 digits. A spreadsheet rounds them, so open these columns as text.

## The list and the rule

- **List:** DESI's first data release, `QSO_cat_iron_cumulative_v0.fits` (2,182,309 rows, one for each object and pointing). Used: survey "main", no redshift warning (`ZWARN` = 0), red light brighter than magnitude 21.6, each object once, no object of DESI's trial phase, places closer than 1 arcsecond counted once. That leaves 848,865.
- **Clean Gaia source:** in `gaiadr4.gaia_source`, within 0.5 arcseconds of the listed place, RUWE (how badly a simple path fits) below 1.4 or blank, and a second peak in at most 2 in 100 pictures.
- **Moving:** any clean source whose motion is above 10 times its error, with the correlation of its two parts, and at least 3 mas a year.
- **Practice:** DESI's trial phase, 35,459 places with a clean source, 4 moving. The rule was fixed there.

## Tables

- **`stars-10.csv`**: the ten stars. Places are those of DESI's list, motions are Gaia's in thousandths of an arcsecond (mas) a year. `desi_spectype` is the column SPECTYPE, the word of DESI's main program. `motion_from_the_ground` is the second measurement. `named_as_a_kind_of_star` is what the lists asked on 29 December 2026 say. `name_in_inight_2026` is the name in the list of erupting stars by Inight and others (arXiv 2607.22836).
- **`movers-69.csv`**: all places where Gaia sees something move. `kind`: "star"; "taken back" (J1920+6158); "both" (star and quasar in one spectrum); "second source" (a quasar, and Gaia lists a second, moving source); "one source" (a quasar, one source); "not judged" (not among the 60 drawn). `word` is the word of the nameless look. `other_gaia_sources_G_at_arcsec` gives brightness and distance of other Gaia sources there.
- **`words-150.csv`**: the sheet without names: 60 that move and 90 known spectra. `what_it_was` was opened after the words were handed in. For sums of a star and a quasar the star's share of the light is given. `note` is what the judge wrote. "Hardly above the noise" was the judge's own remark for ten of the "both". For spectra 091 and 146 the note is left out here, because they need a closer look of their own.
- **`second-measurement-39.csv`**: motions from ground pictures of 1985 to 2019, measured without names and without Gaia's data for these objects: the eleven judged stars, 12 stars at the listed places of Fermi's blazars, 8 ordinary stars, 8 resting quasars. "Measured twice" means: the word is "moves" and both parts, east and north, lie within 3.5 errors of Gaia's. Seven of the ten meet this. The entry counts six, because at J1123-0254 the pictures show mostly the brighter neighbor.
- **`erupting-stars-5.csv`**: the five erupting stars of Inight and others that stand in the list as we used it. Our rule caught three. A colon behind the type (`type_there`) marks an uncertain one.
- **`counts-425.csv`**: the counts of each question to Gaia, 2,000 places at a time. **`accident.csv`**: moving stars within 0.5 arcseconds and fast stars 0.5 to 1.5 arcseconds away, for the quasars, for 20,000 places picked at random beside them, and for the trial phase. Beside places picked at random there are more stars, which would make 307 (237 to 391) expected by accident. DESI avoids quasars with a bright star in front, so the entry uses the count beside the quasars themselves.

## What the program doesn't calculate again

It starts from these tables. It doesn't load DESI's list or Gaia's, doesn't apply the rule to all 848,865 places, doesn't look at the spectra and doesn't repeat the second measurement. These numbers of the entry are told only: that the rule catches 24 of 41 ordinary stars of magnitude 19 to 21 (from DESI's trial phase), the 13.4 stars expected by accident among Fermi's blazars (107 at eight places beside each), the check for moonlight, and the hydrogen lines of J1123-0254. These three dark lines (H beta, gamma, delta) are 0.25, 0.23 and 0.27 deep, with errors of 0.02 to 0.04. At other places of the same spectrum the same measure scatters by 0.08. All three lines show in 14 of 14 known pairs of a white and a red dwarf, and in none of 14 plain red dwarfs.

## Changed after the count

- J1920+6158 was called a star and taken back afterwards, because its spectrum was taken at full Moon near dawn and is about 0.6 magnitudes too blue against pictures. By the plan's own rule it would stay, and the count would be eleven.
- J1123-0254 no longer counts as measured twice. By the mark set before it would.
- Its hydrogen lines were looked at only afterwards, without a mark.
- The number expected by accident is now counted beside the list's own quasars, not beside those of the trial phase. That makes it 88 instead of about 70.

Made with AI agents. No journal has reviewed it.
