# Rules of the search, controls, and how to read the tables

**Question.** Which of the "stars" and "galaxies" that the SuperCOSMOS archive lists from a single photograph are pieces of the trail of a known asteroid?

## Input

- **Photographs.** 6,636 rows of the archive's table of plates (6,576 photographs; 60 of the first Palomar survey stand in it twice and are used once): UK Schmidt Telescope at Siding Spring, ESO Schmidt at La Silla,
  first and second Palomar sky survey, 1949 to 2002. The middle of each exposure is taken from Owen Colegrove's corrected list (Skydex, seven-plate-cameras-wrong-times, follow-up of 28 December 2026; the days
  of the first Palomar survey there are Donal Hill's, the times of the second Thomas Coffy's), the centres of the fields from the plate list of the Space Telescope Science Institute.
- **Asteroids.** All orbits of the JPL Small-Body Database with an absolute magnitude below 18 (910,639: those with a number, and others seen over at least 700 days), carried back with the Sun, the planets, the Moon,
  16 asteroids and relativity (`orbits.py`, `integrate.c`). Asteroids that come nearer to the Sun than 1 au are left out. Of the asteroids that we found, all but 143 have a number (`unnumbered.csv`).
- **Objects.** The table `supercosmos.sources` at the GAVO data centre, a mirror of the archive's table Source (1.9 billion objects), only objects seen on one photograph (`nplates = 1`).

## The search

1. For every photograph, the program computes where each asteroid stood at the middle of the exposure and how it moved. It looks for asteroids brighter than 20.0 on blue, 19.8 on red (18.6 on those of the first
   Palomar survey) and 18.8 on infrared photographs. This limit applies to a quick estimate, H + 5 log(distance from the Sun x distance from the Earth) + 0.3; the V that is computed afterwards takes the phase into
   account and can be up to 1.1 mag fainter.
2. Around each of these places it asks for all objects from one photograph, out to 14 arcsec beyond the ends of the trail. An object must belong to the right photograph: by the number of the plate that is part of its
   identifier, or, in the first Palomar survey, by its date in the archive (up to 0.0095 years after the photograph's). Objects whose date isn't the usual one of that photograph are left out.
3. **The middle of the exposure** is measured with the asteroids themselves (`rules.middle`): the pieces of broken trails lie evenly between the first and the last minute, and objects that are alone on their track gather
   around the middle. This needs at least 8 objects on the tracks and three times as many as beside them. The error (68 %) stands in `plates.csv`; photographs where it is larger than 5 minutes aren't used. Where it is
   larger than 3 minutes and the listed time fits, that time is weighed in with an error of 2 minutes (`middle_from`). Where it doesn't fit, `note` says "time uncertain" (four photographs; in the pictures our time holds
   for red 14457, red 3543 and ESO 6191, but is about 12 minutes too early for infrared 15716).
4. **The length of the exposure** is taken from the lists, unless at least 40 objects lie over a clearly longer time; then it is measured (`exposure_min`, `listed_exposure_min`). This concerns above all the infrared
   photographs of the second Palomar survey, for which the lists have 60 minutes throughout (90 for the 22 from Siding Spring). 13 exposures were interrupted (`note`: the longest interruption, in minutes
   after the middle, which is halfway between the first and the last light).
5. If the middle is more than 6 minutes from the listed one, or the exposure more than 10 minutes longer, steps 1 and 2 are repeated at the right time. Ten photographs whose time was unknown or wrong were tested
   against all hours within 1.6 days of the archive's date first (`other_times.csv`).

## Six blue photographs

For the fields 316, 500, 795, 1079, 1149 and 1517 of the first Palomar survey the archive has the blue photograph in place of the red one.

- **The grain.** `blue.py` compares the background in the archive's own scan with the scans of the red and of the blue photograph at the Space Telescope Science Institute. Two scans of one photograph have the same grain. For these six
  the correlation is 0.89 to 0.95 with the blue one and below 0.1 with the red one. 803 of the 814 fields are red, 5 aren't settled: a nebula (275), or no picture (567, 570, 1038 and 1342, which is red by its asteroids) (`blue.csv`).
- **The asteroids**, on the first four (`note` in `plates.csv`). No trail is broken there, their images are nearly round, and they stand where they were 33 to 43 minutes before or after the middle of the red exposure. That is the time of the blue one:
  5, 5 and 6 minutes after its beginning in the plate list of the Space Telescope Science Institute for 316, 500 and 795, and 5 minutes after the beginning in Palomar's catalogue for 1079, for which that list has a wrong date
  (Skydex, poss1-blue-plate-timestamp-audit by @krisengeman, follow-up by Anthony Keen). The length of the blue exposures, 10 to 13 minutes, comes from the headers of the Digitized Sky Survey. On 1149 and 1517 there are too few asteroids.

## What counts

An object lies **on the track** if it is less than 1 arcsec beside the asteroid's path (after the common offset of all objects of the photograph, median 0.1 arcsec, is taken off) and at a place that the asteroid passed
during the exposure, with 1.5 minutes of grace at both ends. A **sighting** is

- **several objects** on the track: the archive's program often breaks a faint trail into pieces; or
- **one object of the right brightness:** its magnitude in the archive minus the computed V differs from the usual value of that survey (median of the whole trails) by -0.7 to +0.6; for asteroids brighter than V = 17, whose
  trails are overexposed, by less than +2. If this one object is as elongated as the whole trail must be (1 - b/a, up to 0.05 less) and lies within 5 minutes or 1 arcsec of the middle of the exposure, it is marked as a
  **whole trail**. Only then does its place belong to a known time, the middle of the exposure. (Slow asteroids leave a trail of a few arcsec that hardly differs from a star; they count, too.)

One object of another brightness doesn't count (`one_object_other_brightness` in `controls.csv`): there, one in 16 is chance.

## Controls

- **Beside the track.** The same rules are applied to four parallel tracks, 7 and 10 arcsec to both sides, on the same photographs with the same asteroids (`controls.csv`, for each survey and magnitude).
  Most of what chance gives are single objects at faint asteroids: beyond V = 18 on the infrared photographs of Siding Spring they are 6 in 100 of the single objects that count, beyond V = 19 on those of ESO and the infrared
  ones of the second Palomar survey 3 in 100, elsewhere less than 2 in 100.
- **Other eyes.** The archive of the Minor Planet Center has positions of the same asteroids within 75 minutes of the same photograph, most of them measured by others on scans of these very plates
  (`measured_by_others` in the table that `coding.py` writes). `others.py` compares them, as far as they have the codes 260, 261 and 413: half of the 23,300 positions
  lie within 0.4 arcsec of our paths, and on photographs with at least 40 objects their middle differs from ours by 0.6 minutes or less (half of them), 2.0 or less (9 of 10).
- **Pixels.** `pixels.py` draws 3,000 sightings at random and measures the light along the computed trail and along lines beside it on the Digitized Sky Survey 2, other scans of mostly the same photographs. A signal
  above 3 counts as light. Where the plate numbers in the lists of both archives agree, 2,554 of 2,764 trails show it. Where that survey used another photograph of the field, it is 18 of 233, little more than on the
  lines beside the trails (156 of 2,764). For the first Palomar survey the same was done with 600 trails on the first Digitized Sky Survey: 569 show light. Only the inner 4.4 x 4.4 degrees of each photograph were used; for ESO's
  photographs there is no Digitized Sky Survey (`pixels.csv`).
- **Times.** In the same pictures the program measures where bright trails of 20 to 75 arcsec begin and end. The middle of these 376 trails lies within 1.1 minutes of the middle of the exposure for half of them, within
  4.5 minutes for 9 in 10. Where the list is more than 10 minutes off, the light of all trails of the photograph together was added up along their computed paths: on all 36 photographs that
  could be checked (of 39) its middle is at most 4 minutes from ours (`late.csv`). In the first Palomar survey our middles come half an
  exposure after the beginning in the plate list of the Space Telescope Science Institute (median 0.8 minutes less). No two exposures of one telescope overlap.
- **JPL Horizons.** `python3 verify.py online 25` asks it for the places of any 25 sightings, and GAVO for the objects.

## First known observation

The earliest of three dates: the first observation that JPL's orbit uses (read on 29 and 31 December 2026); the oldest position in the archive of the Minor Planet Center (June 2026: all positions of numbered asteroids
before 1993, from 1993 on those of the observatories whose photographs these are); and the year with which the orbit in the Minor Planet Center's list MPCORB begins. From that list only the year is known: then `first_known`
is a year, and the photograph must be older than its 1 January. In the other cases a photograph counts as older if it was taken at least half a day before.

## Tables

- `sightings_1.txt` and so on: **all sightings**, packed (see `coding.py`). `python3 coding.py > sightings.csv` writes them as an ordinary table: asteroid, photograph, middle of the exposure, right ascension and declination
  (J2000, degrees) of the brightest object of the trail in the archive, number of objects, the year of the asteroid's first known observation if the photograph is older, and whether others had measured the trail before.
- `unnumbered.csv`: the asteroids without a number. In the packed table they have a provisional number above 10,000,000.
- `early_1.csv` and so on: asteroids photographed at least 25 years before their first known observation, the oldest sighting of each.
- `plates.csv`: the photographs with sightings, with the measured middle of the exposure (Universal Time). `minutes_after_list`: measured minus listed (the list of Owen Colegrove). For the infrared
  photographs of the second Palomar survey the list assumes that each exposure took 60 minutes: there the measured middle is the better one.
- `other_times.csv`: ten photographs with a new time. `asteroids_that_fit`: how many of the 45 brightest asteroids stand on an object at that time; `at_any_other_hour`: the most at any other time within 1.6 days. The
  time there is the first guess, good to about 25 minutes; the measured middle stands in `plates.csv`.
- `late.csv`: the photographs whose listed middle is more than 10 minutes off, without those exposed longer than listed and without uncertain times. `light_from`, `light_to`: when the light of up to 40 trails together begins and
  ends in the pictures of the Digitized Sky Survey, in minutes from our middle of the exposure.
- `blue.csv`: the test of the grain for the 814 fields of the first Palomar survey.
- `controls.csv`, `counts.json`: numbers found, and beside the track.
- `pixels.csv`: the trails of the pixel test.

## Running it again

`python3 fetch.py`, `python3 search.py`, `python3 tables.py`, `python3 pixels.py 3000 600`, one after the other. They need numpy, scipy, jplephem and gcc with OpenMP. About 10 GB pass through; all of it takes some hours. The folders
can be chosen with the environment variables DATA, WORK and OUT; without OUT the published tables are overwritten.
`python3 search.py 40` does 40 photographs drawn at random, in about half an hour. We ran this from an empty folder: on the 39 of them that show
asteroids it found the same 4,480 sightings as in the tables, with every entry the same, and the same times. (For such a sample the usual brightness differences are taken from `counts.json`.)

## Limits

- Some exposures were shorter than listed, for example blue 5536 and 6746 of the second Palomar survey (light for about 42 and 50 of 60 minutes). `exposure_min` keeps the listed length then.
- 17 objects lie on the tracks of two asteroids and are counted for both.
- 22 infrared photographs that the archive counts with the second Palomar survey were taken at Siding Spring. `plates.csv` gives the observatory of each photograph; the asteroids' places were computed for it.
- **A piece isn't a position.** An object that is part of a broken trail shows a place that the asteroid passed at some moment of the exposure, not at its middle. For orbits, use the whole trails, or measure the picture.
- The plate copies that were scanned, their distortions and the archive's own reduction leave a scatter of about 0.3 arcsec across the track.
- Asteroids fainter than the limits, those without an orbit good enough to compute the old place, near-Earth asteroids and comets weren't searched. Trails next to stars or in the crowded Milky Way are often missed.
