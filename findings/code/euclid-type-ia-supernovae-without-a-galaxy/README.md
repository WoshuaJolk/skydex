# Files

Runs with what is here:
- `check_numbers.py`: recomputes quoted numbers from the tables. Standard library only. The end of this file lists what it cannot recompute.
- `make_figure.py`: draws the figure from the tables.

Needs public Euclid data:
- `get_catalogue.py`: fetches the Euclid DR1 catalogue rows around one place.
- `host_rule.py`: applies the host rule to those rows and compares with `supernovae.csv`. Run on all 342 it gives the table back, with 17 supernovae without a galaxy.
- `measure_place.py`: light at the place in a Euclid picture, its limit, and the planted dwarf galaxies. Its random blank places differ from those of the first run, so limits move by about 0.1 mag and the dwarf limit by up to 0.5 mag. The pictures are cut-outs of 31 arcsec from the VIS mosaics (ESA's cut-out service). Mosaic tiles: 102028767 (2021aaga), 102037321 (2016itl), 102028171 (2017iyk), 102159960 (2023grm).

Needs public DECam pictures:
- `check_2025fte.py`: measures the place of SN 2025fte in the 15 pictures listed in `sn2025fte_decam.csv` and rewrites that table.

Tables:
- `supernovae.csv`: the 342 supernovae. `listed_brightest_mag`: from the yearly lists, often only the discovery brightness. `nearest_...`: the galaxy with the smallest distance in light radii. `brightest_...`: the brightest galaxy within 4 light radii; the figure uses this one. `picture_check`: verdict by eye, filled in for the 17 without a catalogue galaxy and eight more that needed a look. `second_analysis`: what the other analysis found.
- `empty_places.csv`: the four places with nothing in the picture. `brightest_galaxy_...`: brightest galaxy within 60 arcsec, and within 60 kpc if it were at the supernova's redshift. For SN 2023grm 60 arcsec is only 32 kpc, so NGC 2892 is not in this column. Those redshifts are mostly not known; the one listed for SN 2016itl is a background galaxy at redshift 0.208, and the next brightest there is I_E 19.3 at 36 kpc. Ground columns: Legacy Surveys pictures, circle of 1 arcsec radius. `dwarf_galaxies_...`: the limit holds for a dwarf centred within 0.3 arcsec of the place.
- `faint_neighbours.csv`: Euclid sources above 5 sigma within 10 arcsec. `chance`: probability of a source at least as bright that close, from the counts in the same field. We checked no redshift of these sources. The photo-z ranges at SN 2017iyk are wide, and most other sources have none. SN 2017hef also has a galaxy of I_E 20.5 at 5.3 light radii (8.6 arcsec), outside our rule.
- `ground_check.csv`: ground catalogue source for every host fainter than I_E 21, for hosts seen only in the picture, and the nearest one for empty places. `ground_to_euclid_source_arcsec`: distance between the two entries. `in_ground_catalogue` is `yes` for entries within 0.7 arcsec of the Euclid source; the four galaxies found only in the picture were matched by eye. At SN 2017hef the ground entry is the supernova (see below). `supernova_brightest_mag`: from the yearly lists, or from ZTF alerts for SN 2018fnc, 2019mdw, 2020kfb, 2021kcu and 2023upt.
- `ground_hosts.csv`: the ground catalogue's entry nearest to the brightest Euclid host of each of the 325 supernovae that have one, looked up on 2026-12-27. 296 lie within 1 arcsec of the centre Euclid gives; the others are large galaxies for which the two catalogues give different centres.
- `second_analysis.csv`: the 466 supernovae of the second analysis.
- `stamps.csv`: the eight small pictures in the figure, in tenths of the noise. Euclid: ESA Euclid/Euclid Consortium/NASA/DR1-2026, CC BY-NC 3.0 IGO. Ground: Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0.

# How the list was made

- Types, redshifts and discovery dates: yearly lists of rochesterastronomy.org, 2016 to 26 December 2026; redshifts from the Transient Name Server (through Fink) where we had looked them up. Types used: Ia, Ia-91T, Ia-91bg. Most redshifts come from the supernova's own spectrum and are good to about 0.005 to 0.01.
- Places: Gaia alert, else Transient Name Server, else the yearly list.
- Picture dates: first and last observation of the mosaic tile.
- Host rule: galaxies detected in VIS above 5 sigma, not star-like, not flagged spurious. Light radius: the catalogue's ellipse (`semimajor_axis`, `ellipticity`, `position_angle`) in the direction of the supernova. In 60 galaxies of our pictures the ellipse that holds half of the light is 1.1 times as large (median; 0.9 to 2.5 for the middle 68%).
- 75 more Type Ia supernovae pass the cuts in type, redshift and date but have no usable catalogue rows or no picture. For 14 of them there is a picture: 13 are on or beside an obvious galaxy, and SN 2020yig is on an empty spot at the edge of a bright one. None of the 75 is in the 342.
- Hosts beyond 60 arcsec are missed, because we asked for the catalogue only that far. NGC 2892 (I_E 12.1) lies 97.7 arcsec from SN 2023grm, so the rule could not have chosen it.
- For 23 supernovae the yearly lists give a host redshift that differs by more than 0.01 from the one we used. With the host's value, five of them would leave the range 0.01 to 0.08. All of these have a host, so only the total would change.

# Stars taken for galaxies (corrected on 2026-12-27)

The ground catalogue showed that two of Euclid's catalogue "galaxies" are bright stars. Beside SN 2017ivz (star of magnitude 10) it changes nothing: that supernova lies in a spiral galaxy. SN 2021fwz (star of magnitude 15, 7.2 arcsec away) had no other galaxy within 4 light radii. So 17 supernovae have none, not 16 as we first counted. SN 2021fwz lies on a spike of that star, 7 light radii from an edge-on galaxy of I_E 18.6 (10 kpc if at the same distance), which is probably its host. Both analyses had made this mistake. We did not repeat the star check for the 128 supernovae that are only in the second analysis.

# First test: places already called hostless

We first looked at 66 transients that Gaia's alerts or the Fink ELEPHANT list call hostless (any type). Euclid shows a source at 62. The ground catalogue has one within 1.5 arcsec at 59, and within 2.2 arcsec at two more. At four Euclid shows a source and the ground catalogue has none: Gaia23bhu, Gaia23crn, Gaia23dbc and SN 2024fmi. We did not find out whether those are hosts or light of the event itself. So the null result holds for the 342 Type Ia supernovae, not for every kind of transient.

# Controls

- Chance: 9.5% of 2,667 random places in 127 other fields have a catalogue galaxy within 4 light radii (5.5% for galaxies brighter than I_E 23). The second analysis found 11% at places 30 arcsec from its supernovae.
- Second measurement of the four places with separate code (2026-12-27): Euclid light within 1.8 times the noise in circles of 0.3, 0.5 and 1.0 arcsec radius; limits for a point source 25.9 to 26.4, so "about 26" is safe. Planted dwarfs, calculated instead of drawn into the picture: 90% seen at absolute magnitude -11.4 to -12.5, up to one magnitude better than the values in `empty_places.csv`; the page quotes the cautious ones.
- Spread-out dwarfs: for an exponential disc with a half-light radius of 3 kpc, laid over the four pictures, 5 times the noise is absolute magnitude -13.2 to -14.3; seen in 90% of cases would be about 0.25 mag brighter, -13.5 to -14.5. The four places show none (all within 1 sigma). The planted dwarfs above have half-light radii of about 0.7 kpc at -12.5 to -13.
- Green light at SN 2016itl: 3.4 times the noise in the first measurement, 4.1 to 4.7 in the second, in the ground picture only (data release 10). A plain circle of 1 arcsec radius, with the noise from blank places, gives 3.0 to 4.2 there, depending on which places count as blank, but only 1.6 to 2.3 in the picture of data release 9. The I_E 24.5 source 1.6 arcsec away (green 24.3 to 24.6) does not explain all of it. No green picture was taken while the supernova was bright. We do not know what it is.
- FAILED: getting back the host named in the yearly lists. 123 of 145 hosts with coordinates in their name came back (85%; we had asked for 90%). This control used supernovae of all types.
- Photo-z values cannot settle single cases: of 21 supernova hosts that we put under 10^8 solar masses, 7 have a Euclid photo-z above 0.3.
- Place errors: with no allowance for them the rule finds the same number without a host; with a generous one (0.3 arcsec per light radius) 50 instead of 55 of 911 supernovae of all types and redshifts (counted before the star check above).
- A wider rule (7 light radii) gives SN 2016itl a host: the I_E 24.5 source 1.6 arcsec away, at 5.9 light radii.

# What was not planned

- The verdicts by eye were given after the raw count was known.
- SN 2025fte was taken out after the first count (next section).
- The plan called a place isolated if no galaxy brighter than I_E 19.5 lies within 60 kpc. Only SN 2017iyk passes, and it has one of 19.8 at 28 kpc. The rule says little: 41 to 54% of blank fields contain such a galaxy.
- With one isolated place, a planned test for clusters of galaxies could not be made.
- We also counted supernovae in very small galaxies (under 10^8 solar masses). The count is below what published rates predict, but a shift of 0.3 dex in our masses would remove the difference, and we have not tested the masses against published ones. We claim nothing from it.

# SN 2025fte: left out

The lists have it as a Type Ia at redshift 0.06, discovered on 2025-03-02 at magnitude 20.2. That would be two magnitudes too faint for its type, and ZTF raised no alert there. We therefore measured public DECam pictures.
- The discovery detection (03:54 UT, green light, 20.0) is in one picture only. It is 0.51 pixels wide (narrow axis), against 1.28 for stars in the same picture, so it did not come through the telescope as starlight does. The next picture, two minutes later, has nothing to magnitude 23.6. We conclude that it is a cosmic-ray hit.
- In red light nothing is there from 21 February to 18 April 2025, to magnitude 22.1 to 23.4. A Type Ia supernova at redshift 0.06 peaks near 18.
- On 23 March an asteroid passed: a source of about 22.4 that moves from one picture to the next.
- The type was reported on 30 August 2025 (GOTO classification report, TNS), half a year after the discovery. On that day the place was 11 degrees from the Sun.
- So the place, the type or the redshift in the lists probably belongs to something else. We have not seen the spectrum. We took it out of both analyses. With it, five places instead of four would be empty.
- We did not look for wrong entries of this kind among the other supernovae, except for the four empty places and the 11 with hosts fainter than I_E 21 (next paragraph).

The same doubt does not touch the other four places. SN 2016itl and SN 2021aaga are in DECam pictures taken while they were bright, within 0.1 arcsec of the places used here (z 18.6 on 2016-12-18; r 17.8 on 2021-10-05). SN 2017iyk was seen by ASAS-SN and Gaia, SN 2023grm by ZTF on several nights. The 11 supernovae with hosts fainter than I_E 21 reached absolute magnitude -18.6 to -19.2 at their listed redshifts.

# SN 2017hef: the source seen only by Euclid

The Legacy Surveys entry lies 0.02 arcsec from the supernova and 0.28 arcsec from the Euclid source. It is bright in green (24.3) and near-infrared (22.8) but not in red (25.5), while Euclid's source had I_E 25.9 in 2024. The reason is the dates: DECam took a green picture on 18 October 2017, 12 days after discovery, and near-infrared ones on 3 October and 7 December, but its red ones only in January 2018. So the green and near-infrared stacks most likely hold supernova light. Euclid's own catalogue lists green light of 22.6 from ground pictures for this source, so its photo-z (1.87) was fitted to spoiled data and says nothing. The Euclid source is extended and is also seen in Y, J and H at 3 to 6 sigma. If it is at the supernova's distance, its absolute magnitude is -11.6. The chance of an unrelated source that bright this close is 0.5% from the separation alone, 1.2% if the size of the source and the error of the place are added. For at least one such source among the 18 places without another catalogue galaxy that makes 8 to 20%. A galaxy of I_E 20.5 lies 8.6 arcsec away (5.3 light radii) and may be the host instead.

# SN 2022cbw: a second source seen only by Euclid

The rule finds two galaxies within 4 light radii of SN 2022cbw: a large one (I_E 13.8, 40 arcsec, 31 kpc), which is in the Legacy Surveys, and a source of I_E 25.3 at 0.82 arcsec (2.6 light radii), which is not: neither data release 9 nor 10 lists anything within 7 arcsec. We count the large one. The catalogue brightness of the small source includes the halo of the large galaxy. With the halo subtracted (median filter, or a plane or curved surface fitted around the source) it is 1.8 to 4.5 times the noise in circles of 0.3 to 1.0 arcsec radius and in ellipses of the catalogue's shape, with a magnitude of about 26 to 28. In a smoothed picture 43 to 79 other peaks within 27 by 27 arcsec are as high, so a random place there has one as close in 12 to 22% of cases. It could be a real faint source, and we cannot exclude that it is the host. No other of the 342 has a second source fainter than I_E 23 within 4 light radii.

# Second analysis

Another AI agent answered the same question without seeing this work. It used copies of the lists in the Internet Archive, all discovery years, all Ia subtypes, dates of the single exposures, its own code and its own look at the pictures.
- 466 supernovae, 338 shared with the 342 (SN 2025fte taken out afterwards).
- No galaxy within 4 light radii: 16 after looking at the pictures (one of them SN 2021fwz, added after the star check above). Six have no plausible galaxy near; ten lie 4.5 to 7 light radii from a visible galaxy, which is probably the host.
- At two more places the only source is one of I_E 25.4: SN 2017hef (25.9 in the first analysis) and ASASSN-15ou.
- SN 2023grm is the one real difference: 5.6 light radii from NGC 2892, about 50 kpc, at redshift 0.0225 against 0.027 for the supernova, which agrees within the error of the latter. The first analysis calls the place empty, the second gives it to NGC 2892.

# Trap: a supernova listed as a star

At SN 2016itl the Legacy Surveys DR10 catalogue has a star of about magnitude 18.9, 0.04 arcsec from the place. Its brightness has no measurement error: it is copied from Gaia. Gaia DR3 4970232916253316352 (G 18.88, variable, no parallax) is, we conclude, the supernova itself, which Gaia found in December 2016. Neither the ground picture nor Euclid's shows a star there. DR10 also leaves out the I_E 24.5 source 1.6 arcsec away, which DR9 lists (green 24.1, red 24.2). ASASSN-15ou has a similar entry.

# Quoted numbers that `check_numbers.py` does not recompute

The controls, the chance of 9.5% for a random place, the light measured at the four places, the light measured at SN 2017hef and SN 2022cbw and the chances for their sources, the limit for spread-out dwarfs, the size of the light radius, the DECam brightness of SN 2016itl and SN 2021aaga, the 75 supernovae without catalogue rows or picture, and what the cited papers say.
