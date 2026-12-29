# Lights that Gaia saw come and go, first seen July 2014 to May 2017

No single light is shown to be an exploding star, and some entries may be false (see the entry).

```
python3 recount.py              counts the numbers of the entry again (plain Python 3, no packages)
python3 recount.py RA DEC       which of the 754 lights stand within 10 arcseconds of a place, in degrees
python3 recount.py NUMBER       looks up a Gaia DR4 number
```

## lights-754.csv, one row per light

| Column | Meaning |
|---|---|
| `gaia_dr4_source_id` | Number in Gaia's fourth release. Open it as text: a spreadsheet rounds 19 digits |
| `ra`, `dec` | Place in degrees (2000) |
| `first_seen`, `last_seen`, `days` | First and last sighting, and the time between them |
| `visits` | Visits of Gaia at which the light was found. Passes at most 1.5 days apart count as one visit |
| `peak_g` | Brightest measurement in Gaia's band G, in magnitudes (smaller is brighter). The true peak was often brighter |
| `fading_mag_per_day` | How fast it faded, in magnitudes a day |
| `color` | Gaia's color of the light, blue minus red (smaller is bluer). Unsafe for faint ones, empty if not measured |
| `galaxy_arcsec` | Distance to the nearest galaxy of the list GLADE+, up to 15 arcseconds. Empty: none. Entries that GLADE+ marks as quasars were left out |
| `galaxy_b_mag`, `galaxy_redshift` | That galaxy's blue brightness and its redshift in GLADE+. Many of these redshifts are only estimated from colors |
| `stands_in` | `none of the lists asked`, or the table that has it (asked on 29 December 2026). `Lang`: Brandon Lang's collection, with the official name |
| `known_object` | The known quasar or radio source at the same place (asked on 29 December 2026), with its redshift. Empty: none found |
| `dark_energy_camera` | What Brandon Lang and Derek Gathright found in pictures of that camera, from their own tables. Empty: we know of no such look |
| `caution` | `known quasar or radio source here` (8). `perhaps a known quasar` (1). `Gaia's computers: erupting double star (CV)` (1) and `Gaia's computers lean to a quasar` (12): from ESA's table `vari_classifier_result`, the second where its odds for a quasar or blazar are above 50 in 100 without a word for the kind. `three visits only` (378). `near a galaxy's center`: within 2 arcseconds (129). `fits with time turned around too` (248). `color is a fault`: below -1 or above 4 (15) |

## The other tables

- **measurements.csv**: every pass of Gaia between the first and the last sighting. `day` counts from 1 January 2010 (Julian date 2455197.5), as in Gaia's data. `g`, `bp`, `rp` are magnitudes. `g` empty: Gaia passed and listed nothing. We know these passes from a steady star close by.
- **empty-looks.csv**: how many passes without a light Gaia made before the first and after the last sighting, and on which days (same count of days, rounded, passes at most 1.5 days apart joined).
- **groups.csv**: how many lights of each group have a galaxy 2 to 15 arcseconds away or within 2 arcseconds.
- **counts.csv**: the sorting, the tests and the pieces of the sky. These are the counts that the search printed. Here they are only divided, not counted again.
- **reading-90.csv**: 90 light curves that an agent read without names, places or our word for them.

The rows `other-001` to `other-102` are the entries that came and went, but not with a simple fading. The test with time turned around needs them. They have no place here, because we compared only the 754 with the newest lists.

## The rule

- found at 55 in 100 or more of the passes in between. Only passes at which the light should have been brighter than magnitude 20.5 count. With fewer than four such passes all passes count
- at least three visits, within 400 days
- at least 10 passes before or after without the light
- never brighter again by more than 0.2 magnitudes on the way down, nor fainter on the way up
- fading by 0.003 to 0.060 magnitudes a day

The program rounds before it compares: the share and the brightening to a hundredth, the fading to four decimals. Taken strictly, 11 of the 754 would drop out: 6 by the share (6 of 11 passes), 1 by the brightening, 4 by the fading. Then 502 fit only forward, 241 both ways and 33 only backward, and the test with time turned around is still missed (7 x 33 = 231, 125 allowed). `recount.py` counts this, too.

Before the rule came a first selection in Gaia's tables `vari_summary` and `all_source_astrometry`: seen over at most 400 days and at least five times, changing by at least 0.4 magnitudes, first seen before 28 May 2017, without the label "supernova". Entries beside a star at least 3 magnitudes brighter and swarms of entries around one place were left out, and so was everything within 5 arcseconds of a light in one of the lists. We searched 467 of 480 equal pieces of the sky more than 22 degrees off the Milky Way. The other 13 were for practice.

## The share that behaves like exploding stars

In each of three groups of brightness (brighter than 18.5, 18.5 to 19.5, fainter): our share with a galaxy 2 to 15 arcseconds away, minus the share at places moved by 3 arcminutes, minus 0.23 for each light within 2 arcseconds of a galaxy's middle (centers whose place is measured badly), divided by the share of the known exploding stars minus the moved places. The range comes from drawing all lights again by lot 2,000 times. The program draws other lots than the search did, so the ends of the range can differ a little. Set against lights of this same search that do stand in lists, the share is 90 in 100 (75 to 109). The known quasars are among the 754 in all these counts, as planned before.

Data: ESA/Gaia/DPAC, fourth release. GLADE+ (Dálya and others 2022).

Made with AI agents. No journal has reviewed it.
